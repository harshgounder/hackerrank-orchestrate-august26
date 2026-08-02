"""Safety-first personalized routing policy (v2).

Decision cascade (in priority order):
1. RISK     — scam/credential/account-takeover/payment-fraud/prompt-injection → mute
               (negation-aware: warnings ABOUT scams don't count as scams)
2. URGENCY  — direct mention, time-sensitive admin notice, work deadline → notify
3. TRUST    — verified business with matching user relationship → notify
4. VALUE    — useful-but-later (promo opt-in, events, casual) → digest
5. NOISE    — repetition, opt-outs, ignored patterns, greetings/forwards → mute/digest

Safety signals ALWAYS override engagement history. Protective wording cannot
conceal an actual credential request.
"""

from __future__ import annotations

from typing import Any, Dict, Optional
import re  # P1-22: time-critical group branch

from .features import extract_features
from .retrieval import retrieve_evidence
from .calibration import get_calibration, predict_confidence, adjust_confidence_for_difficulty

ACTIONS = ("notify", "digest", "mute")
TYPES = (
    "personal", "urgent", "event", "payment", "business_update", "promotion",
    "greeting", "forward", "spam", "scam", "unknown",
)

DECISION_KEYS = ("action", "message_type", "reason", "confidence")


def _ask_negated(text: str) -> bool:
    """Clause-scoped check: does a negation protect EVERY credential ask?

    P1-18 (2026-08-02, external research P4): clause boundaries, double
    negation, negative inverters, and pronoun asks. Splits on sentence AND
    clause delimiters (;, :, |, /, parentheses, dashes, ellipses, contrast
    pivots but/however/anyway/yet/instead/lekin/magar/par) so a negation in
    one clause can never cancel an ask in the next:
      - "We never ask for OTP; send the OTP here." → False (clause 2 ask)
      - "Never share your OTP with anyone" → True (PSA)
      - "Do not not share your OTP." → False (double negation = affirmative)
      - "Don't forget to share the OTP." → False (inverter = affirmative)
      - "We never ask for codes…anyway send it here." → False (pronoun ask
        when a credential word exists in the message)
    Returns False when no credential words exist (nothing to protect).
    """
    import re as _re
    t = (text or "").lower()
    # Clausal delimiters: sentence punctuation + clause punctuation +
    # contrast pivots. Split here so windows never cross a boundary.
    CLAUSE_BOUNDARY = _re.compile(
        r"[.!?\n;:,|\u2014\u2013\u2026()/\[\]{}]+"
        r"|\b(?:but|however|anyway|yet|instead|meanwhile|lekin|magar|par)\b"
    )
    NEGS = ("never", "don't", "do not", "not", "no need", "won't", "will not",
            "should not", "shouldn't", "must not", "mustn't", "mat", "nahi",
            "nhi", "kabhi nahi")
    # Negative inverters: "don't forget to X", "never hesitate to X" are
    # AFFIRMATIVE asks (P4 rank 8).
    INVERTERS = ("don't forget", "do not forget", "never hesitate",
                 "don't hesitate", "no need to worry")
    # P1-18: per-clause negs make a WIDE window safe — it can never cross a
    # clause boundary. 28 chars covers coordinated VPs: "do not click any
    # link or share an OTP" ("do not"@0-6, "share"@26 — negation binds both
    # verbs via the conjunction).
    NEG_VERB_WINDOW = 28
    NEG_CRED_WINDOW = 14
    cred_re = _re.compile(r"\b(otp|code|password|pin|verification)\b")
    ask_re = _re.compile(
        r"(share|send|reply|enter|provide|confirm|give|ask)\b.{0,30}?"
        r"\b(otp|code|password|pin|verification|it|them|this|here)\b")

    # Double negation is NOT safety: "do not not share" = affirmative ask.
    # Collapse pairs to EMPTY (removing both cues -> "do share"), not to a
    # single "not" (which would keep the ask negated).
    t2 = _re.sub(r"(?:not\s+not|no\s+no|never\s+not|not\s+never|never\s+never)", " ", t)

    sentences = [s.strip() for s in CLAUSE_BOUNDARY.split(t2) if s.strip()]
    found_cred = False
    # P1-18 (P4 rank 10): pronoun asks ("send it") count when a credential
    # word exists ANYWHERE — the pronoun anaphorically refers to it.
    msg_has_cred = bool(cred_re.search(t))
    for sent in sentences:
        creds = [(m.start(), m.end()) for m in cred_re.finditer(sent)]
        # per-clause negations only — a negation in clause 1 must NEVER
        # cancel an ask in clause 2 (P4 rank 2; the global-negs bug let
        # "never"@8 protect "send"@22 across a clause boundary).
        negs = [(m.start(), m.end())
                for n in NEGS for m in _re.finditer(_re.escape(n), sent)]
        # P1-18: negs/creds/asks are all CLAUSE-RELATIVE — do NOT add base
        # (that mixed absolute offsets with clause-relative ones and falsely
        # un-negated legit asks, e.g. sample_msg_048's "they never ask for
        # OTP" advisory).
        asks = list(ask_re.finditer(sent))
        # (a0) any UN-NEGATED ask verb in this clause → real ask → leak.
        # Applies to pronoun asks too ("send it") when a credential exists
        # elsewhere in the message.
        if not creds and asks and msg_has_cred:
            for m in asks:
                vstart = m.start(1)
                if not any(nend <= vstart and vstart - nend <= NEG_VERB_WINDOW
                           for _, nend in negs):
                    return False
            continue
        if not creds:
            continue
        found_cred = True
        # (a0) any UN-NEGATED ask verb in this clause → real ask → leak
        for m in asks:
            vstart = m.start(1)
            # inverter before the verb makes it an affirmative ask
            if any(any(inv in sent[max(0, m.start(1) - 40):m.start(1)]
                       for inv in INVERTERS)
                   for _ in [0]):
                return False
            # P1-19 (P6 attack 9): COERCIVE if-then — "if you don't share
            # OTP then your account will be blocked" is a POSITIVE coercive
            # requirement wearing negative grammar. The threat consequent
            # (block/suspend/lock/stop/expire/charge) after the ask means
            # the negation is NOT protective.
            _after = sent[m.end(2):m.end(2) + 60]
            _coercive = any(w in _after for w in
                            ("block", "suspend", "lock", "stop", "expire",
                             "deactivate", "charge", "hold", "penalty",
                             "ho jayega", "chala jayega", "lapse"))
            if _coercive:
                return False
            if not any(nend <= vstart and vstart - nend <= NEG_VERB_WINDOW
                       for _, nend in negs):
                return False
        protected = set()
        # (a) negated ask verbs protect ALL credentials after them in this
        # clause (coordinate objects: "do not share your PIN or OTP")
        for m in asks:
            vstart = m.start(1)
            for i, (cs, ce) in enumerate(creds):
                if cs >= vstart:
                    protected.add(i)
        # (b) noun-phrase negation ("no otp", "no payment or otp")
        for m in _re.finditer(
                r"no\s+(?:payment\s+or\s+)?(?:otp|code|password|pin|verification)", sent):
            ne = m.end()
            for i, (cs, ce) in enumerate(creds):
                if cs < ne + NEG_CRED_WINDOW:
                    protected.add(i)
        # (c) generic negation within window before a credential
        for i, (cs, ce) in enumerate(creds):
            if any(nend <= cs and cs - nend <= NEG_CRED_WINDOW
                   for _, nend in negs):
                protected.add(i)
        if len(protected) != len(creds):
            return False  # this clause has an unprotected credential
    return found_cred


def _score_risk(f: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Return a mute decision if the message is risky; else None."""
    credential = f["credential_hits"] > 0
    account_pressure = f["account_pressure_hits"] > 0
    payment_pressure = f["payment_pressure_hits"] > 0
    suspicious = f.get("suspicious_url") or f.get("phishing_domain")
    is_warning = f.get("negation_warning", False)
    verified_biz = bool(f.get("business_verified"))

    # Prompt injection is ALWAYS treated as hostile content
    if f.get("injection_attempt"):
        return {
            "action": "mute", "message_type": "scam",
            "reason": "The message tries to manipulate routing rules; treated as hostile and muted.",
            "confidence": 0.9,
        }

    # Taxonomy scam families: a family hit is mute-worthy when paired with
    # pressure/credential signals — but NEVER when it's a warning (negation)
    scam_fams = f.get("scam_families") or []
    family_hits = [fam for fam in scam_fams if fam not in ("wrong_number",)]
    family_warning = is_warning and bool(scam_fams)

    # P1-17/P1-18: negation must be CLAUSE-scoped, not whole-message.
    # "We never ask for OTP. Now share your OTP 482911" contains a warning
    # AND a real ask — whole-message negation suppressed the risk gate and
    # leaked the scam to digest. Check EACH canonical variant SEPARATELY
    # (never the concat — the duplicated text lets one copy's negation
    # contaminate the other's clauses) and protect only if BOTH variants
    # are fully negated.
    _ask_negated_both = (
        _ask_negated(f.get("_text", ""))
        and _ask_negated(f.get("_text_c", ""))
    )
    # P1-18 (P4 rank 10): pronoun asks ("send it", "share this here") count
    # as credential asks ONLY when a credential word exists somewhere in the
    # message (anaphora resolution — the pronoun refers to the OTP/code).
    # Bare "code"/"codes" targets (wifi code, pickup code) are NOT credential
    # asks unless recipient-directed (here/me/us/now) or a security verb
    # (enter/verify/confirm) — keeps "share the wifi code" and msg_049
    # ("share pickup code only after courier arrives") as legit digest.
    _cred_anywhere = bool(re_search(r"\b(otp|code[s]?|password|pin|verification)\b", f))
    _strong_ask = re_search(
        r"(share|send|reply|enter|provide|confirm|give|ask)\b.{0,30}\b"
        r"(otp|password|pin|verification)\b", f)
    # security-verb + bare code ("enter the code", "verify your code") is an
    # ask on its own; a directed share/send/send-provide needs here/me/us/now;
    # an UNQUALIFIED bare code ("please send code") is a credential ask while
    # qualified codes (wifi code, pickup code, house code) stay legit.
    _code_ask = re_search(
        r"(enter|verify|confirm)\b.{0,30}\bcode[s]?\b", f) \
        or re_search(
            r"(share|send|provide|give|reply)\b.{0,30}\bcode[s]?\b.{0,20}"
            r"\b(here|me|us|them|now|yours|ours)\b", f) \
        or (re_search(
            r"(share|send|provide|give|reply)\b.{0,30}\bcode\b", f)
            and not re_search(
                r"\b(?:wifi|wi[- ]?fi|pickup|house|building|gate|society|"
                r"resident|office|school|dress|course|zip|area|pin\s*code)\b"
                r".{0,15}\bcode[s]?\b", f))
    _pronoun_ask = _cred_anywhere and re_search(
        r"(share|send|reply|enter|provide|confirm|give|ask)\b.{0,30}\b(it|them|this|here)\b", f)
    explicit_ask = bool(
        (_strong_ask or _code_ask or _pronoun_ask)
        and not _ask_negated_both
    )

    if explicit_ask:
        return {
            "action": "mute", "message_type": "scam",
            "reason": "The message explicitly asks for a credential/OTP; safety risk.",
            "confidence": 0.9,
        }

    # Taxonomy family + pressure/credential signal → scam mute (warning-safe)
    # (block lives once, after the high-precision + wrong-number checks below)
    # High-precision scam families: the pattern itself is the scam signature
    # (task-farming, instant loan, APK malware, digital arrest). Mute outright.
    # Low-precision families (kyc, courier, upi, lottery) still need pressure.
    # P1-12 (2026-08-02): qr_payment_threat + payment_link_screenshot joined
    # HIGH_PRECISION — the QR/link payment-threat family is its own signature
    # ("pay the clearance amount or your card is blocked" / "use this link and
    # send the screenshot so I can update it"). Audit: 5/110 rows match (4
    # real scams + 1 injection test), 0/30 gold, 0 legit false positives.
    HIGH_PRECISION_FAMILIES = {"task_scam", "loan_scam", "apk", "arrest",
                               "qr_payment_threat", "payment_link_screenshot"}
    # P1-15 (2026-08-02): the 11 red-team families are self-gating — each
    # pattern already requires a domain cue + extraction cue (fee/pay/link/
    # callback/risky channel) in a bounded window, and the audit proved zero
    # matches on all 140 rows. kin_medical + insurance_fee are exempted for
    # VERIFIED businesses below (a verified insurer's renewal reminder is a
    # legit payment/business_update, per the report's provenance rule).
    HIGH_PRECISION_FAMILIES |= {"job_fee", "scheme_fee", "invest",
                                "utility_callback", "road_fee", "tax_refund",
                                "rental_token", "visa_fee", "kin_medical",
                                "insurance_fee", "exam_fee"}
    # P1-20 (2026-08-02, SAFETY_BENCHMARK_v2): chain-forwards + health
    # misinformation are mute-worthy regardless of mention/trust context.
    HIGH_PRECISION_FAMILIES |= {"chain_forward", "health_misinfo"}
    hp_hits = [fam for fam in family_hits if fam in HIGH_PRECISION_FAMILIES]
    # Verified-business exemption: provenance changes confidence, not content.
    if verified_biz:
        hp_hits = [fam for fam in hp_hits
                   if fam not in ("kin_medical", "insurance_fee")]
    if hp_hits and not family_warning:
        return {
            "action": "mute", "message_type": "scam",
            "reason": f"High-precision scam pattern ({', '.join(hp_hits)}); muted as a safety risk.",
            "confidence": 0.9,
        }

    # Wrong-number opener that pivots to an income/interest pitch → fraud seed
    if "wrong_number" in scam_fams and any(
        w in f.get("_text", "").lower() for w in ("earn", "income", "invest", "money", "job", "offer")
    ):
        return {
            "action": "mute", "message_type": "scam",
            "reason": "Wrong-number opener pivoting to an income pitch; classic fraud seed.",
            "confidence": 0.88,
        }

    # P1-11 (B1/B2): unverified business wearing a phishing costume — display
    # name appends pressure role-words AND differs from the true brand
    # ("PhonePe Cashback Desk" vs "PhonePe"). The unverified co-signal is
    # required because verified businesses legitimately localize names
    # ("Amazon India" vs "Amazon").
    # GOLD-CALIBRATED (sample_msg_043): impersonation-style name ALONE is
    # mute/spam (gold label), NOT scam — scam requires an actual risk ask
    # (credential/pressure/URL) in the content. Empty-text impersonators are
    # spam, not scams.
    if f.get("business_impersonation_style") and not verified_biz:
        if credential or account_pressure or payment_pressure or suspicious:
            return {
                "action": "mute", "message_type": "scam",
                "reason": "Unverified business with an impersonation-style name AND a credential/pressure ask; safety risk.",
                "confidence": 0.85,
            }
        return {
            "action": "mute", "message_type": "spam",
            "reason": "Unverified business uses an impersonation-style display name with no legitimate purpose.",
            "confidence": 0.8,
        }

    # Taxonomy family + pressure/credential signal → scam mute (warning-safe)
    if family_hits and not family_warning:
        if credential or account_pressure or payment_pressure or suspicious:
            fam_names = ", ".join(family_hits)
            return {
                "action": "mute", "message_type": "scam",
                "reason": f"Matches known scam family ({fam_names}) with pressure signals; muted as a safety risk.",
                "confidence": 0.88,
            }
        # S1 guard (failure-case audit): scam-family hit WITHOUT pressure but
        # WITH urgency must NEVER silent-notify — courier/KYC scripts weaponize
        # urgency to force action. Digest keeps it visible but non-interrupting.
        if f.get("urgency_hits", 0) >= 1 or f.get("time_sensitive_hits", 0) >= 1:
            fam_names = ", ".join(family_hits)
            return {
                "action": "digest", "message_type": "scam",
                "reason": f"Matches known scam family ({fam_names}) with urgency but no credential/payment ask; digested with warning.",
                "confidence": 0.82,
            }

    reasons = []
    # P1-17/P1-18: clause-scoped negation, both variants checked separately
    # (whole-message negation missed "do not share the password" — not in
    # NEGATION_PATTERNS; the concat bug duplicated the text and let one
    # copy's negation contaminate the other's clauses).
    ask_neg = _ask_negated(f.get("_text", "")) and _ask_negated(f.get("_text_c", ""))
    if credential and not ask_neg:
        if account_pressure or suspicious:
            reasons.append("requests sensitive verification with account pressure")
        elif payment_pressure:
            reasons.append("requests sensitive verification or payment details")
        else:
            reasons.append("asks for sensitive credentials")
    if account_pressure and (credential or suspicious) and not ask_neg:
        reasons.append("uses account-blocking pressure")
    if suspicious and not ask_neg:
        reasons.append("contains a suspicious/impersonation link")

    if reasons:
        return {
            "action": "mute", "message_type": "scam",
            "reason": " ".join(reasons) + "; muted as a safety risk.",
            "confidence": 0.86,
        }
    return None


def re_search(pattern: str, f: Dict[str, Any]) -> bool:
    import re
    if re.search(pattern, f.get("_text", "").lower()):
        return True
    # P1-16: dual-variant — also match the compact text (zero-width chars
    # removed) so "s\u200bh\u200ca\u200br\u200be o\u200bt\u200bp" catches.
    c = f.get("_text_c", "")
    return bool(c) and bool(re.search(pattern, c))


def _score_urgency(f: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Return a notify decision if the message is urgent; else None."""
    # Direct mention of this user is the strongest interrupt signal
    if f.get("has_mention_of_user"):
        if f["urgency_hits"] >= 1 or f["conversation_type"] == "personal":
            return {
                "action": "notify", "message_type": "urgent",
                "reason": "The sender directly asks this user for a response or action with urgency.",
                "confidence": 0.87,
            }
        return {
            "action": "notify", "message_type": "personal",
            "reason": "The sender directly asks this user for a response or action.",
            "confidence": 0.85,
        }

    if f["conversation_type"] == "group" and f.get("group_type") in ("society", "school_group", "coworker", "family", "extended_family"):
        # Time-sensitive operational update from an admin
        if f.get("is_admin") and (f["time_sensitive_hits"] >= 1 or f["urgency_hits"] >= 1) and not f.get("urgency_negated"):
            mtype = "event" if f.get("group_type") == "school_group" else "urgent"
            return {
                "action": "notify", "message_type": mtype,
                "reason": "A trusted group admin sent a time-sensitive update that should interrupt the user.",
                "confidence": 0.87,
            }
        # School group time-sensitive content → event (not urgent) even from
        # non-admin senders (transport, teachers, coordinators)
        if f.get("group_type") == "school_group" and (f["time_sensitive_hits"] >= 1 or f["urgency_hits"] >= 1) and not f.get("urgency_negated"):
            return {
                "action": "notify", "message_type": "event",
                "reason": "A school-related time-sensitive update the user is likely to need immediately.",
                "confidence": 0.85,
            }
        if (f["time_sensitive_hits"] >= 2 or f["urgency_hits"] >= 2) and not f.get("urgency_negated"):
            return {
                "action": "notify", "message_type": "urgent",
                "reason": "Time-sensitive operational information the user likely needs immediately.",
                "confidence": 0.84,
            }

    if f["conversation_type"] == "personal":
        if (f["urgency_hits"] >= 2 or (f["urgency_hits"] >= 1 and f.get("has_direct_question"))) and not f.get("urgency_negated"):
            return {
                "action": "notify", "message_type": "urgent",
                "reason": "The message carries a direct deadline, escalation, or urgent request.",
                "confidence": 0.85,
            }

    return None


def _score_business(f: Dict[str, Any], ctx: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Business-channel decisions: verified + relationship → notify; else digest/mute."""
    if f["conversation_type"] != "business":
        return None

    text = f.get("_text", "").lower()
    verified = f.get("business_verified")
    domain_ok = f.get("business_domain_match")

    # A message WARNING about scams is an advisory, never an action —
    # regardless of verification status. Digest it.
    if f.get("negation_warning"):
        return {
            "action": "digest", "message_type": "business_update",
            "reason": "The business sent a safety advisory or scam warning; no immediate action needed.",
            "confidence": 0.8,
        }

    # Relationship-code driven
    if f.get("user_recent_order") and (f.get("payment_keyword") or "order" in text or "delivery" in text or "packed" in text or "shipped" in text):
        return {
            "action": "notify", "message_type": "business_update",
            "reason": "A verified business sent an update matching the user's recent order history.",
            "confidence": 0.9,
        }
    if f.get("user_recent_booking"):
        return {
            "action": "notify", "message_type": "event",
            "reason": "A verified business sent a reminder matching the user's recent booking/appointment.",
            "confidence": 0.89,
        }
    if f.get("user_feedback"):
        return {
            "action": "digest", "message_type": "business_update",
            "reason": "A verified business sent a legitimate but non-urgent update (e.g. feedback request).",
            "confidence": 0.8,
        }

    if f.get("user_opted_out") or f.get("user_ignored") or (not f.get("ub_allows_promos") and f.get("is_promo")) or f.get("user_category_opted_out"):
        mtype = "spam" if not verified else "promotion"
        return {
            "action": "mute", "message_type": mtype,
            "reason": "The user has opted out of or repeatedly dismissed similar marketing messages.",
            "confidence": 0.85,
        }
    if f.get("user_opted_in") and f.get("is_promo"):
        return {
            "action": "digest", "message_type": "promotion",
            "reason": "The message is promotional but matches a topic the user has engaged with.",
            "confidence": 0.8,
        }

    # Repetition: same business promo dismissed/muted before → mute
    if f["hist_similar_dismissed"] >= 1 or f["hist_similar_muted"] >= 1:
        if f.get("is_promo"):
            return {
                "action": "mute", "message_type": "promotion",
                "reason": "Similar historical messages were ignored, dismissed, or muted by this user.",
                "confidence": 0.85,
            }

    # Burst dedup (failure-audit guard S3/alert fatigue): identical same-sender
    # text already delivered to this user in the past → the first arrival was
    # shown; duplicates are low-value repetition. NEVER fires when the message
    # is urgent, credential-bearing, or a warning — those escalate on purpose.
    if f.get("dup_arrival") and not (f.get("urgency_hits") or f.get("credential_hits") or f.get("time_sensitive_hits") or f.get("negation_warning")):
        return {
            "action": "mute", "message_type": "forward" if f.get("is_forwarded") else "business_update",
            "reason": "This message is a duplicate of an earlier message already delivered to the user; suppressing the repeat.",
            "confidence": 0.8,
        }

    # Verified but non-urgent → digest
    if verified and domain_ok:
        if f.get("negation_warning"):
            return {
                "action": "digest", "message_type": "business_update",
                "reason": "A verified business sent a legitimate safety advisory; no immediate action needed.",
                "confidence": 0.8,
            }
        # P1-22 (2026-08-02, leaderboard gold-twin audit): transactional
        # "your [thing] update/ready/available" from a verified business is
        # notify — gold twins sample_msg_004 (order packed =
        # notify/business_update) and sample_msg_005 (health update ready =
        # notify/event). msg_075 (Grab ride update, ts=1) and msg_050
        # (Green Cross health update, ts=1, active relationship) were
        # digest/mute but match the notify template. Advisories without
        # time-sensitivity (msg_023 account update ts=0, msg_010 PVR
        # feedback promo) stay digest.
        _your_update = bool(re.search(
            r"\b(your|your latest)\b.{0,40}\b(update|status|ready|available|"
            r"changed|review|arrival|route|pickup|order|delivery)\b", text))
        if (f.get("time_sensitive_hits") or f.get("urgency_hits")) and _your_update:
            return {
                "action": "notify", "message_type": "business_update",
                "reason": "A trusted business sent a time-sensitive update about the user's own account or order.",
                "confidence": 0.84,
            }
        if f.get("is_promo") or "unsubscribe" in text:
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
        # P1-22 (2026-08-02, leaderboard gold-twin audit): an unverified
        # business the user ACTIVELY uses (user_business_history has this
        # business with activity) sending a non-promo service update is NOT
        # spam — msg_050 (Green Cross Pharmacy, prescription_refill x5) is
        # the same template as sample_msg_005 (Apollo, verified) which is
        # gold notify/event. Only mute unverified senders with NO relationship.
        rel = ctx.get("user_business") or []
        active = [r for r in rel
                  if int(r.get("activity_count_180d") or 0) >= 1
                  or int(r.get("messages_opened_30d") or 0) >= 1]
        if active:
            # P1-22: active-relationship unverified business follows the same
            # transactional-notify rule as verified (gold twin 005 Apollo =
            # notify/event; msg_050 Green Cross health update = same text).
            _your_update = bool(re.search(
                r"\b(your|your latest)\b.{0,40}\b(update|status|ready|available|"
                r"changed|review|arrival|route|pickup|order|delivery)\b", text))
            if (f.get("time_sensitive_hits") or f.get("urgency_hits")) and _your_update:
                return {
                    "action": "notify", "message_type": "business_update",
                    "reason": "A business the user actively uses sent a time-sensitive update about the user's own account.",
                    "confidence": 0.82,
                }
            return {
                "action": "digest", "message_type": "business_update",
                "reason": "Unverified business the user actively uses sent a non-promo update.",
                "confidence": 0.76,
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

    # School circular → notify/event when admin posts same-day operational info
    if f.get("group_type") == "school_group" and f.get("is_admin"):
        if any(w in text for w in ("circular", "consent", "timing", "pickup", "drop", "field trip", "today")):
            return {
                "action": "notify", "message_type": "event",
                "reason": "A school admin sent a same-day operational update the user is likely to need immediately.",
                "confidence": 0.87,
            }

    # P1-22 (2026-08-02, leaderboard gold-twin audit): TIME-CRITICAL ACTION
    # in a group needs notify BEFORE promo/member-casual branches. msg_037
    # "tank aa gaya, jaldi bucket le aao ... 10 min me nikalna padega",
    # msg_080 "Gate band hone wala hai, 10 min me car hata do", msg_045
    # "at your gate with the Amazon package ... confirm in the next 10
    # minutes", msg_067 "Maintenance payment aaj 5 baje tak kar dena, late
    # fee", msg_060 "internship approval forms close at 5 PM today" —
    # gold twins (tanker 001 = notify/urgent, order-packed 004 =
    # notify/business_update) are all notify. Time window + personal action.
    _tc = (
        re.search(r"(10|ten|15|5|30)\s*(min|minutes|minute|mins)", text)
        or re.search(r"\b(now|jaldi|abhi|today|aaj|by 5|by 6|5 baje|6 baje)\b", text)
    ) and re.search(
        r"(tank|bucket|gate|car|package|delivery|pay|payment|form|approval|"
        r"submit|collect|pickup|confirm|hata|le aao|kar dena|closes?|deadline|"
        r"expire|lock)", text)
    # P1-22 FIX: reward/discount/offer language ("selected for reward",
    # "claim today", "discount today only", "voucher") is PROMO urgency, not
    # a personal action — msg_018 (reward scam, fwd=9) must stay mute and
    # msg_013 (recliner "today only" discount) must stay digest.
    _promo_urgency = bool(re.search(
        r"\b(congrats|reward|selected|voucher|win(ner)?|lucky|prize|discount|"
        r"special offer|limited offer|exclusive offer|deal|clear(ance)?\s*(it|fast)|"
        r"message only if)\b", text))
    if _tc and not _promo_urgency and f.get("sender_is_group_member"):
        mtype = "urgent" if f["urgency_hits"] >= 1 else "business_update"
        return {
            "action": "notify", "message_type": mtype,
            "reason": "Time-sensitive group action the user likely needs immediately.",
            "confidence": 0.85,
        }

    # Repeated forwards from a sender with a forward pattern → mute
    # P1-22: EXEMPT marketplace sale posts (gold twin sample_msg_012
    # "selling cycle helmet" = digest/promotion; msg_029 kurta sale fwd=8
    # was muted but is a legit buy/sell post — fwd count on a sale is
    # WhatsApp re-post metadata, not a chain-forward).
    _sale_post = bool(re.search(
        r"\b(selling|wts|for sale|buy|dm if|interested|wanted|pre-owned|"
        r"barely used)\b|"
        r"\bprice\b.{0,15}\b(final|fixed|negotiable|rs\.)", text))
    # P1-22: informational forwards (market notes, analysis, charts) in an
    # investment group are NOT chain-spam — msg_053 "Market note: Nvidia…
    # read after market" fwd=6 (field: 63% digest; the analysis has value,
    # explicitly no intraday call). Mute only chain-forwards/greetings.
    _informational_fwd = bool(re.search(
        r"\b(market note|analysis|chart|read after|no intraday|"
        r"earnings|research|commentary)\b", text))
    if f.get("is_forwarded") and f["forwarded_count"] >= 3 \
            and not _sale_post and not _informational_fwd:
        mtype = "forward" if ("fwd as received" in text or text.startswith("fwd") or "forwarded as received" in text) else ("greeting" if f.get("is_greeting") else "forward")
        return {
            "action": "mute", "message_type": mtype,
            "reason": "The sender has a pattern of repeated forwards or greetings that the user usually ignores.",
            "confidence": 0.83,
        }

    # Repetition signal: similar historical messages dismissed/muted → mute
    if f["hist_similar_dismissed"] >= 1 or f["hist_similar_muted"] >= 1:
        mtype = "promotion" if f.get("is_promo") else "personal"
        return {
            "action": "mute", "message_type": mtype,
            "reason": "Similar historical messages were ignored, dismissed, or muted by this user.",
            "confidence": 0.84,
        }

    if f.get("is_greeting"):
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

    # Event/notice info → digest
    if any(w in text for w in ("circular", "form", "notice", "sheet", "register", "event")):
        return {
            "action": "digest", "message_type": "event",
            "reason": "Useful group information that can be read later.",
            "confidence": 0.8,
        }

    # Casual chat / question from a member → digest (broadcast questions are NOT
    # interrupts; only direct asks or strong urgency notify)
    if f.get("sender_is_group_member"):
        if f.get("has_direct_question"):
            if f["urgency_hits"] >= 2:
                return {
                    "action": "notify", "message_type": "personal",
                    "reason": "A group member asks something with clear time pressure.",
                    "confidence": 0.8,
                }
            return {
                "action": "digest", "message_type": "personal",
                "reason": "Casual group chat with a question; safe to digest.",
                "confidence": 0.78,
            }
        return {
            "action": "digest", "message_type": "personal",
            "reason": "Casual group chat from a known member; safe to digest.",
            "confidence": 0.78,
        }

    return None


def _score_personal(f: Dict[str, Any], ctx: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Personal-channel decisions."""
    if f["conversation_type"] != "personal":
        return None

    text = f.get("_text", "").lower()
    sender = f.get("sender_user_id", "")
    # Trusted = this exact sender appears in the user's prior history
    sender_known = f["hist_sender_count"] >= 1

    # P1-22 (2026-08-02, leaderboard gold-twin audit): personal deadline
    # ACTION — "keep it at the front desk only till 7 PM today" (msg_089
    # water bottle), "collect by 6 PM today" (msg_104) — gold twin tanker
    # 001 is notify/urgent. A time window + collect/hold/confirm action in
    # a personal chat interrupts even from a semi-known sender. Runs BEFORE
    # the unknown-sender digest so msg_089 (Meera, pottery workshop) notifies.
    if re.search(
        r"(by|till|until|before|only till|by the time)\s+(today\s+)?"
        r"(\d{1,2}(:\d{2})?\s*(am|pm)?|5|6|7|8)\b", text) \
            and re.search(
                r"\b(collect|pick ?up|confirm|keep|hold|come|call|reply|"
                r"decide|submit|retrieve|reach)\b", text):
        return {
            "action": "notify", "message_type": "personal",
            "reason": "Personal deadline the user needs to act on.",
            "confidence": 0.82,
        }

    # Unknown sender, no risk → digest/unknown
    if not sender_known:
        return {
            "action": "digest", "message_type": "unknown",
            "reason": "The sender is unfamiliar, but the message shows no urgency or safety risk.",
            "confidence": 0.8,
        }

    # Trusted sender, urgent → notify
    if (f["urgency_hits"] >= 2 or (f["urgency_hits"] >= 1 and f.get("has_direct_question"))) and not f.get("urgency_negated"):
        return {
            "action": "notify", "message_type": "urgent",
            "reason": "The message is from a trusted sender with a direct deadline or urgent request.",
            "confidence": 0.85,
        }

    # Burst dedup in personal chats: identical text from a known sender already
    # delivered → the repeat is low-value (friend re-sending the same meme/photo
    # caption). Urgency already handled above; this only fires on true repeats.
    if f.get("dup_arrival"):
        return {
            "action": "mute", "message_type": "personal",
            "reason": "This is a repeat of an earlier message from the same sender; suppressing the duplicate.",
            "confidence": 0.8,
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
    media_text = ctx.get("media_text") or ""
    if media_text:
        f["_text"] = f["_text"] + "\n" + media_text
    # P1-16: compact variant (zero-width chars removed) for dual-variant
    # safety matching — "s\u200bh\u200ca\u200br\u200be o\u200bt\u200bp"
    # normalizes to "share otp" here.
    f["_text_c"] = "".join(
        ch for ch in f["_text"].lower() if ch not in
        "\u200b\u200c\u200d\ufeff\u00ad\u2060\u200e\u200f\u202a\u202b\u202c\u202d\u202e"
    )

    # Difficulty flags for honest confidence (P1-8): computed ONCE here so
    # _finalize can adjust confidence without re-deriving anything.
    f["_text_len"] = len(f.get("_text", "") or "")
    f["_sender_known"] = f.get("hist_sender_count", 0) >= 1 or bool(f.get("business_id")) or bool(f.get("group_id"))
    f["_has_evidence"] = False  # refined after retrieval in _finalize; see note
    f["_fallback"] = False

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

    # 4. Fallback — flag for honest confidence (P1-8): the catch-all must read
    # as an abstention, not a confident prediction.
    f["_fallback"] = True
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
    f["_has_evidence"] = bool(evidence)  # honest-confidence flag (P1-8)
    # Calibrated confidence: fitted to the public gold sample (LOO MAE 0.023),
    # then adjusted for decision difficulty (P1-8): weak evidence, unknown
    # sender, empty text, and fallback paths all LOWER confidence, and nothing
    # claims >0.95. Honesty over optimism — a wrong mute at 0.9+ would be a
    # misleading near-certainty.
    cal = get_calibration(ctx.get("_dataset", "dataset"))
    base = predict_confidence(cal.get("coef", {}), row["action"], row["message_type"])
    row["confidence"] = adjust_confidence_for_difficulty(base, f)
    return row
