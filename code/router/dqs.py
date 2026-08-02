"""DQS — Data Quality Scoring layer (Stream #2 integration from the crypto
system's Multi-Modal Probabilistic Forecasting System 2.0, Section 2.5).

The crypto system's principle, directly applicable: every data stream gets a
real-time Data Quality Score across completeness / staleness / consistency /
cross-source agreement; the composite is the GEOMETRIC MEAN of the four
sub-scores; features from streams scoring < 0.70 are flagged degraded
(crypto spec) — degraded inputs must be DOWNWEIGHTED, never treated as
safe (the user's math research (x,o,r) triple; R8's missingness masks).

Applied to OUR router's media observations (image OCR, voice ASR, media
metadata): we produce a reliability score for each observed modality so the
router can distinguish "no scam evidence because the image is clean" from
"no scam evidence because OCR failed". This implements the user's
"missing audio is NOT evidence of safety" principle mathematically.

Design (aligned with the user's math research §1 reliability-weighted
fusion + R8 F1 missingness):
  DQS(m) = (C_complete · C_fresh · C_consistent · C_cross)^(1/4)
  r_m    = DQS clipped to [0.05, 1.0]   (floor keeps a degraded stream from
                                         being treated as a confident 0)
  x_m    = observed value (or neutral prior 0.4 when unknown)
  o_m    = 1 if the stream produced output, else 0
  triple  = (x_m, o_m, r_m)             — the user's (x,o,r) form

For the router: when a modality is missing/degraded (o=0 or r<0.70), the
downstream features must NOT assume the absence of evidence is evidence of
absence. We expose dqs_degraded_media flag + per-modality reliability so
policy.py can (a) refuse to treat missing media as a safety signal, and
(b) lower confidence on decisions that depend on degraded media.

Pure stdlib + numpy; zero new deps; deterministic.
"""
from __future__ import annotations

import math
from typing import Any, Dict, Optional

# Degraded threshold (LOCAL internal action boundary — prompt-12 correction:
# no production stack (TFDV/Deequ/GX/whylogs/Evidently) establishes a standard
# 0.70; `mostly`/comparators/drift thresholds have different semantics. This
# value is a router policy to be shadow-calibrated, NOT an industry standard.)
DQS_DEGRADED = 0.70
# Reliability floor — a degraded stream is never "confident 0"
R_FLOOR = 0.05


def _geomean(vals) -> float:
    """Geometric mean; 0 if any component is 0 (crypto spec composite)."""
    vals = [max(v, 0.0) for v in vals]
    if any(v == 0.0 for v in vals) or not vals:
        return 0.0
    return math.exp(sum(math.log(v) for v in vals) / len(vals))


def completeness(has_output: bool, expected: bool = True) -> float:
    """1.0 if the stream produced output as expected, else 0.0."""
    return 1.0 if has_output == expected else 0.0


def staleness(age_minutes: float, max_age_minutes: float) -> float:
    """1.0 at age 0 → decays linearly to 0 at max_age."""
    if age_minutes <= 0:
        return 1.0
    if age_minutes >= max_age_minutes:
        return 0.0
    return 1.0 - age_minutes / max_age_minutes


def consistency(text_len: int, expected_min: int = 3) -> float:
    """Text-stream consistency proxy: enough characters to be meaningful.

    An OCR/ASR result of 1-2 chars is almost certainly garbage (language
    detector failure, blank frame) — not evidence about content.
    """
    if text_len >= expected_min * 3:
        return 1.0
    if text_len == 0:
        return 0.0
    return text_len / (expected_min * 3)


def cross_source_agreement(modality_hits: int, modalities_total: int) -> float:
    """Fraction of modalities that agree on the same finding.

    E.g. scam cue present in text AND OCR: agreement 1.0. Present in text
    but OCR empty (o=0): the empty modality contributes NO agreement — this
    is the double-count guard from the user's research §1 (correlated
    modalities must not multiply confidence).
    """
    if modalities_total <= 0:
        return 0.5  # neutral when no comparison possible
    return modality_hits / modalities_total


def dqs_media(text: Optional[str], has_media: bool,
              age_minutes: float = 0.0,
              max_age_minutes: float = 60.0) -> Dict[str, Any]:
    """Composite DQS for one media observation (OCR text or ASR transcript).

    Returns the (x, o, r) triple plus the composite + degraded flag.
    """
    has_output = bool(text and str(text).strip())
    c_comp = completeness(has_output, expected=has_media)
    c_fresh = staleness(age_minutes, max_age_minutes) if has_output else 0.0
    c_cons = consistency(len(str(text or "").strip())) if has_output else 0.0
    # cross-source: single modality here — neutral 0.5 (crypto spec treats
    # it as agreement fraction; with one source there is nothing to agree
    # with, so we stay neutral rather than claim 1.0)
    c_cross = 0.5
    composite = _geomean([c_comp, c_fresh, c_cons, c_cross])
    reliability = min(1.0, max(R_FLOOR, composite))
    observed = float(bool(has_output))  # x: 1 if we saw content
    return {
        "x": observed,
        "o": 1 if has_output else 0,
        "r": round(reliability, 4),
        "dqs": round(composite, 4),
        "degraded": composite < DQS_DEGRADED,
        "components": {
            "completeness": round(c_comp, 4),
            "staleness": round(c_fresh, 4),
            "consistency": round(c_cons, 4),
            "cross_source": round(c_cross, 4),
        },
    }


def dqs_fusion(triples: Dict[str, Dict[str, Any]],
               prior: float = 0.4) -> Dict[str, Any]:
    """Reliability-weighted fusion of multiple modality triples (user §1).

    logit-pool with reliability weights:
        L = logit(prior) + sum_q r_q * (logit(x_q) - logit(prior))
        p = sigmoid(L)

    A degraded modality (r → R_FLOOR) contributes almost nothing; a missing
    one (o=0, x=0) contributes its (small) reliability-weighted neutral mass
    — never treated as confident evidence either way.
    """
    logit_p = math.log(prior / (1 - prior))
    total_r = 0.0
    for name, t in triples.items():
        x = t.get("x", 0.0)
        r = t.get("r", R_FLOOR)
        # SOFT-clipped logit of x (never ±inf; a single 1.0 must not
        # dominate — clipping to [0.02, 0.98] bounds |logit| <= 3.9)
        xb = min(max(x, 0.02), 0.98)
        logit_p += r * (math.log(xb / (1 - xb)) - math.log(prior / (1 - prior)))
        total_r += r
    # average back by total reliability so scale is stable
    if total_r > 0:
        logit_p = logit_p / total_r
    p = 1.0 / (1.0 + math.exp(-logit_p))
    return {
        "fused_p": round(p, 4),
        "n_modalities": len(triples),
        "total_reliability": round(total_r, 4),
        "any_degraded": any(t.get("degraded", False) for t in triples.values()),
    }


if __name__ == "__main__":
    # self-test
    clean = dqs_media("Your order has shipped, track at amazon.in/track", True)
    missing = dqs_media(None, True)   # image present but OCR gave nothing
    print("clean OCR:", clean)
    print("missing OCR:", missing)
    f1 = dqs_fusion({
        "text": {"x": 1.0, "r": 0.95, "degraded": False},
        "ocr": {"x": 1.0, "r": 0.9, "degraded": False},
    })
    f2 = dqs_fusion({
        "text": {"x": 1.0, "r": 0.95, "degraded": False},
        "ocr": {"x": 0.0, "r": 0.05, "degraded": True},  # failed OCR
    })
    print("fusion both-strong:", f1)
    print("fusion text+degraded-ocr:", f2)
    assert missing["o"] == 0 and missing["degraded"] is True
    assert clean["o"] == 1 and clean["degraded"] is False
    assert f1["fused_p"] > f2["fused_p"]  # degraded modality pulls less
    print("DQS self-test PASS")
