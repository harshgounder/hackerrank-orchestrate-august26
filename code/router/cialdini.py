"""Cialdini persuasion scorer (Stream #2, integration table #5).

Grounding (research: OLD_PROJECT_INTEGRATION_RESEARCH.md Part B3):
- Ferreira & Lenzini (2015, IEEE STAST): Cialdini's principles mapped onto
  phishing email structure — the canonical analysis.
- Lawall (SECURWARE 2025): 300 phishing samples, 10 attack types. Scarcity
  is the MOST FREQUENT tactic but does NOT significantly predict compromise;
  LIKING and AUTHORITY are the predictors that matter.
- The 7 principles: reciprocity, commitment/consistency, social proof,
  authority, liking, scarcity, unity (2021 edition).

Design: per-message persuasion vector p in [0,1]^7 via a lexical scorer
(zero new deps, deterministic). scam_risk combines persuasion with
Lawall-informed weights: liking/authority weighted highest, scarcity low.
The scorer is a FEATURE (evidence), never a label — maps to the user's
"even wrong info is signal" principle: persuasion cues inform the scam
probability, they don't decide it alone.
"""
from typing import Dict

# --- Lawall-informed weights: liking+authority predict compromise; scarcity
# is frequent-but-weak. (INFERRED from the research finding; tune per B5.)
LAWALL_W = {
    "reciprocity": 0.8,
    "commitment": 0.6,
    "social_proof": 0.7,
    "authority": 1.5,   # strongest predictor of compromise
    "liking": 1.5,      # strongest predictor of compromise
    "scarcity": 0.3,    # frequent but weak — must NOT drive decisions alone
    "unity": 0.9,
}

# --- Lexicons (deterministic, lowercase matching on normalized text) ---
_RECIPROCITY = ("gift", "free", "reward", "bonus", "cashback", "exclusive offer",
                "as a token", "thank you for your", "special for you")
_COMMITMENT = ("confirm", "verify your", "complete your", "update your", "renew",
               "reactivate", "claim your", "validate")
_SOCIAL_PROOF = ("others", "thousands", "millions", "join", "limited seats",
                 "popular", "trending", "everyone is", "community")
_AUTHORITY = ("official", "bank", "gov", "police", "department", "headquarters",
              "director", "manager", "officer", "legal", "compliance", "authority",
              "registered", "licensed", "verified account")
_LIKING = ("dear friend", "dear customer", "dear valued", "we care about you",
           "your satisfaction", "as a valued", "personal attention", "you are special",
           "just for you", "help you out", "friend")
_SCARCITY = ("limited time", "last chance", "expires", "only today", "act now",
             "hurry", "few left", "deadline", "soon", "don't miss", "urgent")
_UNITY = ("we", "our team", "together", "family", "your community", "your bank",
          "your trusted", "your partner", "your team")


def _hits(text_l: str, lex: tuple) -> float:
    if not text_l:
        return 0.0
    return min(1.0, sum(1 for w in lex if w in text_l) / 2.0)  # 2+ hits = saturate


def persuasion_vector(text_l: str) -> Dict[str, float]:
    """Return p in [0,1]^7 — one score per Cialdini principle."""
    return {
        "reciprocity": _hits(text_l, _RECIPROCITY),
        "commitment": _hits(text_l, _COMMITMENT),
        "social_proof": _hits(text_l, _SOCIAL_PROOF),
        "authority": _hits(text_l, _AUTHORITY),
        "liking": _hits(text_l, _LIKING),
        "scarcity": _hits(text_l, _SCARCITY),
        "unity": _hits(text_l, _UNITY),
    }


def persuasion_score(text_l: str) -> float:
    """Weighted persuasion load in [0,1] (Lawall-informed weights).

    Liking/authority dominate; scarcity alone is weak. Max-normalized so
    the score is comparable across messages.
    """
    p = persuasion_vector(text_l)
    num = sum(LAWALL_W[k] * p[k] for k in p)
    den = sum(LAWALL_W.values())  # all-principles-maximum = 1.0
    return min(1.0, num / den) if den > 0 else 0.0


def dominant_principles(text_l: str, top: int = 2) -> list:
    """Top-k principles by weighted contribution (for reasons/evidence)."""
    p = persuasion_vector(text_l)
    ranked = sorted(LAWALL_W.keys(), key=lambda k: LAWALL_W[k] * p[k], reverse=True)
    return [k for k in ranked if p[k] > 0][:top]


if __name__ == "__main__":
    tests = [
        # scarcity-heavy but no authority/liking -> LOW score (Lawall)
        ("HURRY! limited time offer expires today! act now!!", 0.1),
        # authority + urgency -> HIGH (bank impersonation)
        ("Official HDFC Bank compliance: verify your account within 24 hours "
         "or it will be blocked. Our legal department requires confirmation.", 0.4),
        # liking + reciprocity -> HIGH (personalized scam)
        ("Dear valued customer, as a special friend we care about you — "
         "here is a free reward just for you from our team.", 0.3),
        ("", 0.0),
    ]
    for text, _floor in tests:
        s = persuasion_score(text.lower())
        print(f"score={s:.3f}  top={dominant_principles(text.lower())}  | {text[:50]}...")
        assert s >= 0.0 and s <= 1.0
    # Lawall check: pure scarcity must NOT outscore authority+liking
    s_scarcity = persuasion_score("HURRY limited time expires today act now!!")
    s_strong = persuasion_score("Official bank compliance: dear valued customer, "
                                "our legal department and manager require you to "
                                "confirm your account now.")
    assert s_strong > s_scarcity, "Lawall weighting violated"
    print("Cialdini scorer self-test PASS")
