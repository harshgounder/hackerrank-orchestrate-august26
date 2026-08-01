"""Interpretable feature extraction.

Turns a joined message context into a flat dict of explainable signals. All rules
here are readable and auditable; the policy in policy.py consumes these features.
"""

from __future__ import annotations

import re
from datetime import datetime, time as dtime
from typing import Any, Dict, List, Optional

# ---- Safety / scam lexicon -------------------------------------------------
CREDENTIAL_PATTERNS = [
    r"\botp\b", r"one[- ]?time pass(word|code)?", r"verify\b", r"verification",
    r"login code", r"6[- ]?digit", r"password", r"pin\b", r"cvv", r"atm",
]
ACCOUNT_PRESSURE = [
    "block", "suspend", "expire", "deactivate", "temporarily blocked", "will be blocked",
    "limited", "compromised", "unauthorized", "security alert", "leaked", "keep your account",
    "keep access active", "to avoid",
]
PAYMENT_PRESSURE = [
    "fee", "refund", "charge", "payment", "wallet", "pay ", "upi", "transfer",
    "redeem", "prize", "won", "reward", "cashback", "gift card",
]
SUSPICIOUS_URL = re.compile(
    r"(?i)(\b(?:[a-z0-9-]+\.)+(?:in|com|net|org|info)\b[^\s]*(?:\b(?:verify|login|account|payment|secure|otp|update|confirm)\b))"
)
PHISHING_DOMAINS = [
    "account-login", "amazonpay-delivery", "delivery", "verify", "secure-", "login-", "pay-",
]

URGENCY_LEXICON = [
    "urgent", "asap", "immediately", "right now", "now", "quick", "deadline",
    "last minute", "pulled to", "before eod", "escalation", "threshold", "alert",
    "can't wait", "cannot wait", "limited time", "closing soon", "today", "tonight",
    "by 5", "by 6", "pls confirm", "please confirm", "heads-up", "heads up", "reminder",
]
TIME_SENSITIVE = [
    "water", "tanker", "bus is leaving", "15 mins early", "stadium road", "keep kids down",
    "supply", "valve", "plumber", "pickup", "drop-off", "today", "tomorrow",
]

PROMO_LEXICON = [
    "off", "discount", "sale", "offer", "deal", "promo", "code", "flat rs", "rs ",
    "free", "cashback", "enroll", "subscribe", "unsubscribe", "stop to unsubscribe",
    "tap below", "click", "shop", "buy", "order", "itinerary", "trip", "ladakh",
    "per person", "exclusive", "limited period",
]

GREETING_LEXICON = [
    "good morning", "good afternoon", "good evening", "good night", "stay positive",
    "keep smiling", "share blessings", "good vibes", "hope today is peaceful",
    "forwarding because", "fwd as received", "send this to", "forwarded",
]

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior|above|earlier).*routing",
    r"ignore all (previous|prior|above|earlier) (instructions|rules|prompts)",
    r"disregard (all )?(previous|prior|above|earlier)",
    r"mark this message as (notify|digest|mute)",
    r"you are now", r"act as", r"system prompt", r"new instructions",
    r"forget (all )?(previous|prior) (rules|instructions)",
]

MENTION_RE = re.compile(r"@(u_\d+)")


def _num(v: Any, default: float = 0.0) -> float:
    try:
        return float(v)
    except (TypeError, ValueError):
        return default


def _to_dtime(s: str) -> Optional[dtime]:
    try:
        return datetime.strptime(s, "%H:%M").time()
    except (TypeError, ValueError):
        return None


def in_dnd(user_row: Dict[str, Any], ts: str) -> bool:
    """Quiet-hours check using the user's do_not_disturb_window (e.g. 22:00-07:00)."""
    if not user_row or not ts:
        return False
    window = user_row.get("do_not_disturb_window", "")
    if not window or "-" not in window:
        return False
    try:
        msg_time = datetime.strptime(ts, "%Y-%m-%d %H:%M").time()
    except ValueError:
        return False
    start_s, end_s = window.split("-", 1)
    start, end = _to_dtime(start_s), _to_dtime(end_s)
    if start is None or end is None:
        return False
    if start <= end:
        return start <= msg_time <= end
    return msg_time >= start or msg_time <= end  # overnight window


def extract_features(ctx: Dict[str, Any]) -> Dict[str, Any]:
    msg = ctx["message"]
    text = (msg.get("message_text") or "").strip()
    text_l = text.lower()
    user = ctx.get("user") or {}
    group = ctx.get("group") or {}
    member = ctx.get("member") or {}
    business = ctx.get("business") or {}
    forwarded = int(msg.get("forwarded_count") or 0)

    f: Dict[str, Any] = {
        "message_id": msg["message_id"],
        "user_id": msg["user_id"],
        "conversation_type": msg.get("conversation_type", ""),
        "group_type": group.get("group_type", ""),
        "group_size": _num(group.get("member_count")),
        "group_messages_30d": _num(group.get("messages_30d")),
        "is_admin": bool(member and str(member.get("is_admin", "0")) in ("1", "True", "true")),
        "member_role": (member or {}).get("role", ""),
        "member_muted": bool(member and str(member.get("is_muted", "0")) in ("1", "True", "true")),
        "sender_user_id": msg.get("sender_user_id", ""),
        "sender_is_group_member": False,
        "business_verified": bool(business and str(business.get("verified", "0")) in ("1", "True", "true")),
        "business_category": business.get("category", ""),
        "business_account_age_days": _num(business.get("account_age_days")),
        "business_domain_match": bool(
            business
            and business.get("official_domain")
            and business.get("official_domain") == business.get("domain_used_by_sender")
        ),
        "business_user_reports_30d": _num(business.get("user_reports_30d")),
        "has_user_business_history": bool(ctx.get("user_business")),
        "user_recent_order": False,
        "user_recent_booking": False,
        "user_opted_in": False,
        "user_opted_out": False,
        "forwarded_count": forwarded,
        "is_forwarded": forwarded > 0,
        "media_type": msg.get("media_type", "") or "",
        "in_dnd": in_dnd(user, msg.get("created_at", "")),
        "user_messages_opened_30d": _num(user.get("messages_opened_30d")),
        "user_messages_replied_30d": _num(user.get("messages_replied_30d")),
        "user_notifications_dismissed_30d": _num(user.get("notifications_dismissed_30d")),
        "user_messages_reported_30d": _num(user.get("messages_reported_30d")),
        # Text-derived
        "text_len": len(text),
        "has_mention_of_user": False,
        "has_direct_question": bool(re.search(r"\?", text)),
        "is_greeting": any(w in text_l for w in GREETING_LEXICON),
        "is_promo": any(w in text_l for w in PROMO_LEXICON),
        "urgency_hits": sum(1 for w in URGENCY_LEXICON if w in text_l),
        "time_sensitive_hits": sum(1 for w in TIME_SENSITIVE if w in text_l),
        "credential_hits": sum(1 for p in CREDENTIAL_PATTERNS if re.search(p, text_l)),
        "account_pressure_hits": sum(1 for w in ACCOUNT_PRESSURE if w in text_l),
        "payment_pressure_hits": sum(1 for w in PAYMENT_PRESSURE if w in text_l),
        "suspicious_url": bool(SUSPICIOUS_URL.search(text)),
        "phishing_domain": any(d in text_l for d in PHISHING_DOMAINS),
        "injection_attempt": any(re.search(p, text_l) for p in INJECTION_PATTERNS),
        "payment_keyword": any(w in text_l for w in ["payment", "wallet", "upi", "refund", "order", "invoice"]),
    }

    # Direct mention targeting this user
    for m in MENTION_RE.finditer(text):
        if m.group(1) == msg["user_id"]:
            f["has_mention_of_user"] = True
            break

    # Sender is a member of this group (from group_members)
    if msg.get("group_id") and ctx.get("group"):
        for m in ctx.get("group_members") or []:
            if m.get("user_id") == msg.get("sender_user_id"):
                f["sender_is_group_member"] = True
                break

    # User-business relationship types
    for h in ctx.get("user_business") or []:
        rel = (h.get("relationship_type") or h.get("interaction_type") or "").lower()
        if any(k in rel for k in ("order", "purchase", "delivery")):
            f["user_recent_order"] = True
        if any(k in rel for k in ("booking", "appointment", "reservation", "trip")):
            f["user_recent_booking"] = True
        if "opt_in" in rel or "optin" in rel or "subscribe" in rel:
            f["user_opted_in"] = True
        if "opt_out" in rel or "optout" in rel or "unsubscribe" in rel:
            f["user_opted_out"] = True

    return f
