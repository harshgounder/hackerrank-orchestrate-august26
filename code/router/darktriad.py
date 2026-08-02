"""Dark-Triad sender profiling (Stream #2, integration table #6).

Grounding (research: OLD_PROJECT_INTEGRATION_RESEARCH.md Part B2, the user's
deposition typology Dark dimension):
- Psychopaths Online (Stanford, 2018): psychopathy leaves linguistic traces in
  email/text — first-person pronoun suppression, emotion-word anomalies.
- LIWC narcissism markers (Sage 2019/2020): first-person singular density,
  self-referential phrasing.
- Lawall (SECURWARE 2025) + Ferreira & Lenzini: persuasion structure in
  phishing — authority/liking/urgency framing.
- Hancock et al.: deception linguistics (word-count dips, pronoun shifts).

Design: per-sender Dark-Triad exposure in [0,1]^3 (Mach/Narc/Psycho) computed
from their message history text — a SENDER-level feature, distinct from the
message-level Cialdini score. Feeds the trust/sender-history features. It is
EVIDENCE, never a label; a sender with high Dark exposure gets their messages
evaluated with lower trust, but each message still gets the full cascade.

Deterministic, zero new deps, seeded nothing.
"""
from typing import Dict, List

# --- Machiavellianism: strategic manipulation, reciprocity framing,
#     long-term games, exploitation vocabulary ---
_MACH = (
    "trust me", "you can trust", "between us", "our little secret", "do me a favor",
    "in return", "you owe", "quid pro quo", "be discreet", "keep this quiet",
    "advantage", "opportunity for you", "exclusive chance", "don't tell anyone",
    "help me help you", "win-win", "special arrangement", "privileged",
)
# --- Narcissism: self-focus, entitlement, grandiosity (LIWC markers) ---
_NARC = (
    "i am the", "i deserve", "i know best", "trust my judgment", "my expertise",
    "unlike others", "ordinary people", "everyone wants", "i alone",
    "my reputation", "i guarantee", "personally guarantee", "i am offering",
    "you're lucky", "once in a lifetime", "genius", "perfection",
)
# --- Psychopathy: emotional flatness, dominance, risk-taking, no remorse ---
_PSYCH = (
    "i don't care", "whatever it takes", "no consequences", "rules don't apply",
    "everyone does it", "no one will know", "get over it", "stop worrying",
    "don't overthink", "just do it", "nobody gets hurt", "easy money",
    "risk nothing", "guaranteed win", "impossible to lose", "trust the process",
)


def _exposure(text_l: str, lex: tuple, hits_for_1: float = 2.0) -> float:
    if not text_l:
        return 0.0
    n = sum(1 for w in lex if w in text_l)
    return min(1.0, n / hits_for_1)


def dark_exposure(text_l: str) -> Dict[str, float]:
    """Per-sender Dark-Triad exposure in [0,1]^3 from one text blob."""
    return {
        "mach": _exposure(text_l, _MACH),
        "narc": _exposure(text_l, _NARC),
        "psycho": _exposure(text_l, _PSYCH),
    }


def dark_triad_score(text_l: str) -> float:
    """Combined Dark-Triad load in [0,1] (max of dimensions — any one
    elevated dimension is a signal; mean would dilute a psychopath who
    scores 0 on mach)."""
    e = dark_exposure(text_l)
    return min(1.0, max(e.values()))


def sender_dark_profile(history_texts: List[str]) -> Dict[str, float]:
    """Aggregate a sender's history into one stable profile: per-dimension
    max (a sender who EVER showed the pattern carries the risk forward),
    plus a message count so callers can shrink toward the prior."""
    agg = {"mach": 0.0, "narc": 0.0, "psycho": 0.0}
    n = 0
    for t in history_texts:
        if not t:
            continue
        n += 1
        e = dark_exposure(t.lower())
        for k in agg:
            agg[k] = max(agg[k], e[k])
    agg["n_messages"] = float(n)
    agg["score"] = min(1.0, max(agg["mach"], agg["narc"], agg["psycho"]))
    return agg


if __name__ == "__main__":
    t1 = "i guarantee you'll win, easy money, no one will know, trust me"
    t2 = "limited time offer, act now, don't miss this deal"
    t3 = ""
    for t in (t1, t2, t3):
        e = dark_exposure(t)
        print(f"score={dark_triad_score(t):.3f} dims={ {k: round(v,2) for k,v in e.items()} } | {t[:40]}")
        assert 0.0 <= dark_triad_score(t) <= 1.0
    prof = sender_dark_profile([t1, t2, t3])
    assert prof["score"] >= dark_triad_score(t1), "history max must dominate"
    print(f"sender profile: { {k: round(v,3) for k,v in prof.items()} }")
    print("Dark-Triad scorer self-test PASS")
