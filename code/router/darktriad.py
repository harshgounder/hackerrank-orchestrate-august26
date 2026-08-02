"""Manipulation-tactic detector (Stream #2 — reframed per prompt-12 research).

CORRECTION (prompt-12, "Detect Tactics, Not Personalities"): the original
Dark-Triad module inferred Mach/Narc/Psycho personality labels from message
text. The SD3 is a 27-item SELF-REPORT — no validated single-message
classifier exists; personality labels exceed the evidence and carry ethical
risk. Per your research (rank 15/15 = 2/10 value as a person label; the
auditable alternative is a sender-state VECTOR of tactic frequencies):

    Replace archetype identity inference with an auditable sender-state
    vector: tactic frequencies, recent anomalies, relationship verification,
    source reliability, and uncertainty. Use archetype names only as internal
    qualitative design prompts, not model outputs.

This module therefore detects MANIPULATION TACTICS — message behaviors
annotators can inspect — never a psychiatric/personality label:
    authority | scarcity | liking | social proof | reciprocity | consistency
    | unity | urgency | credential_request | threat | reward
(Cialdini's official seven + urgency-as-operationalized + credential/threat/
reward from scam guidance [PNC, Ferreira & Lenzini, Lawall]).

Deterministic, zero new deps. Evidence, never a label.
"""
from typing import Dict, List

# --- tactic lexicons (phrase-level, auditable, category-calibrated later) ---
_AUTHORITY = (
    "official", "authorized", "government", "bank", "department", "compliance",
    "legal", "regulation", "headquarters", "head office", "manager", "director",
    "executive", "officer", "ministry", "court", "police", "reserve bank",
    "tax", "income tax", "sebi", "your bank", "we are calling from",
)
_SCARCITY = (
    "limited time", "expires", "last chance", "only today", "few seats",
    "almost gone", "ending soon", "act fast", "hurry", "while stocks last",
    "first come", "offer ends", "deadline today", "one-time", "final reminder",
)
_LIKING = (
    "as a friend", "you're special", "we care about you", "valued customer",
    "for you only", "you deserve", "our favourite", "we thought of you",
    "just for you", "because we like you",
)
_SOCIAL_PROOF = (
    "thousands", "millions", "everyone is", "your neighbours", "people like you",
    "join the", "already joined", "verified by", "trusted by", "recommended by",
    "community", "most popular", "number one", "best selling",
)
_RECIPROCITY = (
    "free gift", "as a token", "in return", "you've won", "claim your",
    "complimentary", "no cost", "gift for you", "reward for being",
    "we're giving", "bonus for you",
)
_CONSISTENCY = (
    "you agreed", "as promised", "you requested", "confirm your",
    "complete your", "finalise", "you started", "continue where you left",
    "as discussed", "per our conversation",
)
_UNITY = (
    "our family", "our community", "fellow member", "one of us", "our team",
    "brother", "sister", "from your", "your own", "belong to",
)
_URGENCY = (
    "immediately", "right now", "urgent", "asap", "don't wait", "now or never",
    "at once", "without delay", "respond now", "emergency", "critical",
    "action required", "attention required",
)
_CREDENTIAL_REQUEST = (
    "otp", "password", "pin", "verification code", "security code", "aadhaar",
    "pan number", "card number", "cvv", "login details", "one time password",
    "share your", "send your", "confirm your", "verify your account",
    "update your kyc", "complete kyc",
)
_THREAT = (
    "will be blocked", "will be suspended", "legal action", "penalty",
    "fine", "arrest", "case filed", "freeze", "deactivated", "permanently",
    "lose your", "forfeit", "criminal", "jail", "charge sheet",
)
_REWARD = (
    "you won", "winner", "cash prize", "reward", "lottery", "jackpot",
    "congratulations", "prize", "claim", "gift card", "discount", "cashback",
    "refund", "payout",
)

_TACTIC_LEXICONS: Dict[str, tuple] = {
    "authority": _AUTHORITY,
    "scarcity": _SCARCITY,
    "liking": _LIKING,
    "social_proof": _SOCIAL_PROOF,
    "reciprocity": _RECIPROCITY,
    "consistency": _CONSISTENCY,
    "unity": _UNITY,
    "urgency": _URGENCY,
    "credential_request": _CREDENTIAL_REQUEST,
    "threat": _THREAT,
    "reward": _REWARD,
}


def tactic_exposure(text_l: str, hits_for_1: float = 2.0) -> Dict[str, float]:
    """Multi-label tactic exposure in [0,1] per tactic for one text blob."""
    if not text_l:
        return {k: 0.0 for k in _TACTIC_LEXICONS}
    return {
        k: min(1.0, sum(1 for w in lex if w in text_l) / hits_for_1)
        for k, lex in _TACTIC_LEXICONS.items()
    }


def manipulation_score(text_l: str) -> float:
    """Combined manipulation load in [0,1] (max of tactic dims — any single
    elevated tactic is a signal; mean would dilute one strong tactic)."""
    e = tactic_exposure(text_l)
    return min(1.0, max(e.values()))


def top_tactics(text_l: str, top: int = 3) -> List[str]:
    """Dominant tactics (for evidence strings / sender-state vector)."""
    e = tactic_exposure(text_l)
    return sorted((k for k in e if e[k] > 0), key=lambda k: -e[k])[:top]


def sender_tactic_profile(history_texts: List[str]) -> Dict[str, float]:
    """Auditable sender-state vector (prompt-12 §manipulation): per-tactic
    max over history + count so callers can shrink toward a prior."""
    agg = {k: 0.0 for k in _TACTIC_LEXICONS}
    n = 0
    for t in history_texts:
        if not t:
            continue
        n += 1
        e = tactic_exposure(t.lower())
        for k in agg:
            agg[k] = max(agg[k], e[k])
    agg["n_messages"] = float(n)
    agg["score"] = min(1.0, max(agg[k] for k in _TACTIC_LEXICONS))
    return agg


if __name__ == "__main__":
    t1 = "official tax department: your account will be blocked, share your otp immediately"
    t2 = "limited time offer, act fast, free gift, you're special"
    t3 = ""
    for t in (t1, t2, t3):
        e = tactic_exposure(t)
        print(f"score={manipulation_score(t):.3f} top={top_tactics(t)} | {t[:45]}")
        assert 0.0 <= manipulation_score(t) <= 1.0
    prof = sender_tactic_profile([t1, t2, t3])
    assert prof["n_messages"] == 2.0
    assert prof["score"] >= manipulation_score(t1)
    # C2 check: urgency is a tactic, not a Cialdini principle
    assert "urgency" in _TACTIC_LEXICONS and len(_TACTIC_LEXICONS) == 11
    print(f"sender-state vector: { {k: round(v,2) for k,v in prof.items() if v>0} }")
    print("Tactic-detector self-test PASS")
