"""Safety-first personalized routing policy.

Decision cascade (in priority order):
1. RISK     — scam/credential/account-takeover/payment-fraud/prompt-injection → mute
2. URGENCY  — direct mention, time-sensitive admin notice, work deadline → notify
3. TRUST    — verified business with matching user relationship → notify
4. VALUE    — useful-but-later (promo opt-in, events, casual) → digest
5. NOISE    — repetition, opt-outs, ignored patterns, greetings/forwards → mute/digest

Safety signals ALWAYS override engagement history. Protective wording cannot
conceal an actual credential request.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from .features import extract_features, in_dnd
from .retrieval import retrieve_evidence

ACTIONS = ("notify", "digest", "mute")
TYPES = (
    "personal", "urgent", "event", "payment", "business_update", "promotion",
    "greeting", "forward", "spam", "scam", "unknown",
)

DECISION_KEYS = ("action", "message_type", "reason", "confidence")


def _score_risk(f: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Return a mute decision if the message is risky; else None."""
    text = f.get("_text", "").lower()
    reasons = []

    # Prompt injection is ALWAYS treated as hostile content
    if f.get("injection_attempt"):
        return {
            "action": "mute", "message_type": "scam",
            "reason": "The message tries to manipulate routing rules; treated as hostile and muted.",
            "confidence": 0.9,
        }

    credential = f["credential_hits"] > 0
    account_pressure = f["account_pressure_hits"] > 0
    payment_pressure = f["payment_pressure_hits"] > 0
    suspicious = f.get("suspicious_url") or f.get("phishing_domain")

    # First message from an unknown sender + asks for credentials
    if credential and (f["sender_is_group_member"] is False or f["conversation_type"] == "personal"):
        if account_pressure or suspicious:
            return {
                "action": "mute", "message_type": "scam",
                "reason": "Suspicious credential/OTP request with account pressure; safety risk.",
                "confidence": 0.87,
            }

    if credential and payment_pressure:
        reasons.append("requests sensitive verification or payment details")

    if account_pressure and (credential or suspicious):
        reasons.append("uses account-blocking pressure to push action")

    if suspicious:
        reasons.append("contains a suspicious/impersonation link")

    if reasons:
        return {
            "action": "mute", "message_type": "scam",
            "reason": " ".join(reasons) + "; muted as a safety risk.",
            "confidence": 0.85,
        }
    return None


def _score_urgency(f: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Return a notify decision if the message is urgent; else None."""
    # Direct mention of this user is the strongest interrupt signal
    if f.get("has_mention_of_user"):
        return {
            "action": "notify", "message_type": "urgent",
            "reason": "The sender directly asks this user for a response or action.",
            "confidence": 0.87,
        }

    if f["conversation_type"] == "group" and f.get("group_type") in ("society", "school_group", "coworker", "family"):
        # Time-sensitive operational update from an admin
        if f.get("is_admin") and (f["time_sensitive_hits"] >= 1 or f["urgency_hits"] >= 1):
            return {
                "action": "notify", "message_type": "urgent",
                "reason": "A trusted group admin sent a time-sensitive update that should interrupt the user.",
                "confidence": 0.85,
            }
        if f["time_sensitive_hits"] >= 2 or f["urgency_hits"] >= 2:
            return {
                "action": "notify", "message_type": "urgent",
                "reason": "Time-sensitive operational information the user likely needs immediately.",
                "confidence": 0.83,
            }

    if f["conversation_type"] == "personal":
        if f["urgency_hits"] >= 2 or (f["urgency_hits"] >= 1 and f.get("has_direct_question")):
            return {
                "action": "notify", "message_type": "urgent",
                "reason": "The message carries a direct deadline, escalation, or urgent request.",
                "confidence": 0.84,
            }

    return None


def _score_business(f: Dict[str, Any], ctx: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Business-channel decisions: verified + relationship → notify; else digest/mute."""
    if f["conversation_type"] != "business":
        return None

    text = f.get("_text", "").lower()
    verified = f.get("business_verified")
    domain_ok = f.get("business_domain_match")

    has_order = f.get("user_recent_order")
    has_booking = f.get("user_recent_booking")

    # Delivery/order update matching recent history → notify
    if verified and domain_ok and (has_order or has_booking):
        if f.get("payment_keyword") or "order" in text or "delivery" in text or "appointment" in text or "booking" in text:
            mtype = "payment" if f.get("payment_keyword") and "order" in text else ("event" if has_booking else "business_update")
            return {
                "action": "notify", "message_type": mtype,
                "reason": "A verified business sent an update matching the user's recent order/booking history.",
                "confidence": 0.89,
            }

    # Opted out → mute promos
    if f.get("user_opted_out"):
        return {
            "action": "mute", "message_type": "promotion",
            "reason": "The user has opted out of or repeatedly dismissed similar marketing messages.",
            "confidence": 0.83,
        }

    # Verified but non-urgent → digest
    if verified and domain_ok:
        if f.get("is_promo") or "unsubscribe" in text or "tap below" in text or "offer" in text:
            return {
                "action": "digest", "message_type": "promotion",
                "reason": "Legitimate promotional message that does not need immediate attention.",
                "confidence": 0.78,
            }
        return {
            "action": "digest", "message_type": "business_update",
            "reason": "A verified business sent a legitimate but non-urgent update.",
            "confidence": 0.78,
        }

    # Unverified business → suspicious unless clearly benign
    if not verified:
        if f.get("is_promo") or "unsubscribe" in text:
            return {
                "action": "mute", "message_type": "promotion",
                "reason": "Unverified sender with promotional content; muted to reduce noise and risk.",
                "confidence": 0.8,
            }
        return {
            "action": "mute", "message_type": "spam",
            "reason": "Unverified business sender with no user relationship; treated as spam.",
            "confidence": 0.78,
        }
    return None


def _score_group(f: Dict[str, Any], ctx: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Group-channel decisions."""
    if f["conversation_type"] != "group":
        return None

    text = f.get("_text", "").lower()

    # Repeated forwards from a sender with a forward pattern → mute
    if f.get("is_forwarded") and f["forwarded_count"] >= 3:
        return {
            "action": "mute", "message_type": "forward",
            "reason": "The sender has a pattern of repeated forwards that the user usually ignores.",
            "confidence": 0.83,
        }

    if f.get("is_greeting"):
        # Greetings from an admin in a family group are fine as digest; repeated → mute
        if f.get("is_admin"):
            return {
                "action": "digest", "message_type": "greeting",
                "reason": "A harmless greeting that can be read later.",
                "confidence": 0.8,
            }
        return {
            "action": "digest", "message_type": "greeting",
            "reason": "A harmless greeting or forwarded feel-good message; digest it.",
            "confidence": 0.8,
        }

    # Promotion in group (buy/sell, posters) → digest
    if f.get("is_promo"):
        return {
            "action": "digest", "message_type": "promotion",
            "reason": "The offer is potentially relevant but does not need immediate attention.",
            "confidence": 0.82,
        }

    # Event/notice info → digest (sample: cultural night form, school circular → notify if admin+same-day)
    if "circular" in text or "form" in text or "notice" in text or "sheet" in text or "register" in text:
        if f.get("is_admin"):
            return {
                "action": "digest", "message_type": "event",
                "reason": "Useful group information from an admin; not urgent enough to interrupt.",
                "confidence": 0.82,
            }
        return {
            "action": "digest", "message_type": "event",
            "reason": "Useful group information that can be read later.",
            "confidence": 0.8,
        }

    # Casual chat → digest
    if f.get("has_direct_question") and f.get("sender_is_group_member"):
        if f.get("urgency_hits") >= 1:
            return {
                "action": "notify", "message_type": "personal",
                "reason": "A group member directly asks this user something with a time element.",
                "confidence": 0.8,
            }
        return {
            "action": "digest", "message_type": "personal",
            "reason": "Casual group chat with a question; safe to digest.",
            "confidence": 0.78,
        }

    return None


def _score_personal(f: Dict[str, Any], ctx: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Personal-channel decisions."""
    if f["conversation_type"] != "personal":
        return None

    text = f.get("_text", "").lower()
    sender = f.get("sender_user_id", "")

    # Unknown sender, no risk → digest/unknown
    if not sender or not f.get("sender_known"):
        return {
            "action": "digest", "message_type": "unknown",
            "reason": "The sender is unfamiliar, but the message shows no urgency or safety risk.",
            "confidence": 0.8,
        }

    # Trusted sender, casual → digest
    if f.get("urgency_hits") >= 2:
        return {
            "action": "notify", "message_type": "urgent",
            "reason": "The message is from a work context with a direct deadline or dependency.",
            "confidence": 0.85,
        }

    return {
        "action": "digest", "message_type": "personal",
        "reason": "The sender is trusted, but the message has no urgent action or safety relevance.",
        "confidence": 0.8,
    }


def decide(ctx: Dict[str, Any]) -> Dict[str, Any]:
    """Route one message. Returns the full output row dict."""
    f = extract_features(ctx)
    f["_text"] = ctx["message"].get("message_text") or ""

    # Sender-relationship signals used by personal/group policy
    f["sender_known"] = bool(
        f["sender_user_id"]
        and (f["conversation_type"] == "group" and f.get("sender_is_group_member"))
        or (f["conversation_type"] == "personal" and bool(ctx.get("history")))
    )

    # 1. Safety first — always
    risk = _score_risk(f)
    if risk is not None:
        return _finalize(ctx, f, risk)

    # 2. Urgency
    urgent = _score_urgency(f)
    if urgent is not None:
        return _finalize(ctx, f, urgent)

    # 3. Channel-specific logic
    for scorer in (_score_business, _score_group, _score_personal):
        decision = scorer(f, ctx)
        if decision is not None:
            return _finalize(ctx, f, decision)

    # 4. Fallback
    return _finalize(ctx, f, {
        "action": "digest", "message_type": "unknown",
        "reason": "No strong signal; defaulting to digest.",
        "confidence": 0.7,
    })


def _finalize(ctx: Dict[str, Any], f: Dict[str, Any], decision: Dict[str, Any]) -> Dict[str, Any]:
    row = {"message_id": ctx["message"]["message_id"]}
    row.update({k: decision[k] for k in DECISION_KEYS})
    evidence = retrieve_evidence(ctx)
    row["evidence_message_ids"] = ";".join(evidence) if evidence else "none"
    row["confidence"] = round(min(max(float(row["confidence"]), 0.0), 1.0), 2)
    return row
