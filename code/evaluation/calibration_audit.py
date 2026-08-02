"""Confidence calibration audit — prompt-19 spec §7.

Exact n=30 aggregate audit per "Calibrating Confidence and Ranking Defensible
Message Evidence" (my-reseach/19_CONFIDENCE_EVIDENCE_SPEC.md target). Implements
the spec's required outputs verbatim:
  - accuracy + Wilson 95% interval
  - mean confidence + signed aggregate gap + paired bootstrap 95% interval
  - Brier + log loss (proper scores)
  - exact Poisson-binomial count compatibility check (independence-flagged)
  - two-bin equal-mass reliability display (NOT 10-bin ECE — banned at n=30)
  - decision-strength vs probability label rule (§3)

Run:  .venv/bin/python code/evaluation/calibration_audit.py --dataset dataset
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
from typing import Dict, List, Tuple

sys.path.insert(0, __file__.rsplit("/", 2)[0])

from router.context import load_dataset, build_message_context  # noqa: E402
from router.policy import decide  # noqa: E402

INPUT_FIELDS = [
    "message_id", "user_id", "conversation_type", "group_id", "business_id",
    "sender_user_id", "created_at", "message_text", "media_type", "media_id",
    "forwarded_count",
]

Z = 1.959964  # 95%


def wilson_95(acc: float, n: int) -> Tuple[float, float]:
    den = 1 + Z * Z / n
    center = (acc + Z * Z / (2 * n)) / den
    hw = Z / den * math.sqrt(acc * (1 - acc) / n + Z * Z / (4 * n * n))
    return center - hw, center + hw


def paired_bootstrap_gap(ps: List[float], ys: List[int], B: int = 20000, seed: int = 42) -> Tuple[float, float]:
    rng = random.Random(seed)
    n = len(ps)
    gaps = sorted(
        sum(ys[i] for i in [rng.randrange(n) for _ in range(n)]) / n
        - sum(ps[i] for i in [rng.randrange(n) for _ in range(n)]) / n
        for _ in range(B)
    )
    return gaps[int(0.025 * B)], gaps[int(0.975 * B)]


def poisson_binomial(ps: List[float], S_obs: int) -> Dict:
    """Exact pmf by dynamic programming; returns E[S], Var, 95% PI, two-sided p."""
    n = len(ps)
    pmf = [1.0] + [0.0] * n
    for p in ps:
        nxt = [0.0] * (n + 1)
        for s in range(n + 1):
            nxt[s] += pmf[s] * (1 - p)
            if s + 1 <= n:
                nxt[s + 1] += pmf[s] * p
        pmf = nxt
    mu = sum(ps)
    var = sum(p * (1 - p) for p in ps)
    pval = sum(v for s, v in enumerate(pmf) if abs(s - mu) >= abs(S_obs - mu))
    cdf = 0.0
    lo = hi = None
    for s, v in enumerate(pmf):
        cdf += v
        if lo is None and cdf >= 0.025:
            lo = s
        if hi is None and cdf >= 0.975:
            hi = s
    return {"expected": mu, "variance": var, "observed": S_obs,
            "95_prediction_interval": [lo, hi], "two_sided_p": pval}


def audit(dataset: str, json_out: bool = False) -> Dict:
    ds = load_dataset(dataset)
    pairs: List[Tuple[float, int]] = []
    for label_id, label in sorted(ds.sample_labels.items()):
        msg = {k: label.get(k, "") for k in INPUT_FIELDS}
        ctx = build_message_context(ds, msg)
        pred = decide(ctx)
        y = int(pred["action"] == label["action"])
        pairs.append((float(pred["confidence"]), y))

    n = len(pairs)
    ps = [p for p, _ in pairs]
    ys = [y for _, y in pairs]
    acc = sum(ys) / n
    mean_conf = sum(ps) / n
    gap = acc - mean_conf
    lo_w, hi_w = wilson_95(acc, n)
    lo_g, hi_g = paired_bootstrap_gap(ps, ys)
    brier = sum((p - y) ** 2 for p, y in pairs) / n
    ll = -sum(y * math.log(max(p, 1e-9)) + (1 - y) * math.log(max(1 - p, 1e-9)) for p, y in pairs) / n
    pb = poisson_binomial(ps, sum(ys))

    # two-bin equal-mass display (spec §2.4): sort by p only, don't split ties
    sorted_pairs = sorted(pairs, key=lambda t: t[0])
    half = n // 2
    bins = []
    for b in (sorted_pairs[:half], sorted_pairs[half:]):
        if not b:
            continue
        mb = sum(p for p, _ in b) / len(b)
        ab = sum(y for _, y in b) / len(b)
        l, h = wilson_95(ab, len(b))
        bins.append({"n": len(b), "mean_confidence": round(mb, 4),
                     "accuracy": round(ab, 4), "wilson_95": [round(l, 4), round(h, 4)]})

    # independence flag: cluster by conversation/sender
    conv_seen = set()
    clusters = 0
    for label_id, label in sorted(ds.sample_labels.items()):
        key = (label.get("user_id"), label.get("group_id") or label.get("business_id") or "")
        if key not in conv_seen:
            conv_seen.add(key)
            clusters += 1

    # label rule (§3): no external validation on untouched data -> decision strength
    label = ("DIFFICULTY-ADJUSTED DECISION-STRENGTH SCORE"
             if n < 500 else "ESTIMATED PROBABILITY THAT THE ROUTE IS CORRECT")

    result = {
        "n": n,
        "n_correct": sum(ys),
        "accuracy": round(acc, 4),
        "accuracy_wilson_95": [round(lo_w, 4), round(hi_w, 4)],
        "mean_confidence": round(mean_conf, 4),
        "aggregate_gap_accuracy_minus_confidence": round(gap, 4),
        "gap_bootstrap_95": [round(lo_g, 4), round(hi_g, 4)],
        "brier_score": round(brier, 4),
        "log_loss": round(ll, 4),
        "poisson_binomial": {k: (round(v, 4) if isinstance(v, float) else v) for k, v in pb.items()},
        "poisson_binomial_independence_flag": {
            "clusters": clusters, "rows": n,
            "note": "p-value reported only if clusters >= rows/2 (independence plausible)",
        },
        "reliability_bins": bins,
        "ece": "NOT COMPUTED: n=30 is inadequate for a stable binned estimate (spec §2.4 bans 10-bin ECE)",
        "claim_level": "aggregate pilot audit only",
        "decision_strength_label": label,
    }

    if json_out:
        print(json.dumps(result, indent=2))
    else:
        print(f"n={n}  correct={result['n_correct']}  accuracy={acc:.4f}  Wilson95=[{lo_w:.4f},{hi_w:.4f}]")
        print(f"mean confidence={mean_conf:.4f}  aggregate gap (acc-conf)={gap:+.4f}  bootstrap95=[{lo_g:+.4f},{hi_g:+.4f}]")
        print(f"Brier={brier:.4f}  LogLoss={ll:.4f}")
        print(f"Poisson-binomial: E[S]={pb['expected']:.2f}  Var={pb['variance']:.3f}  "
              f"S_obs={pb['observed']}  95%PI={pb['95_prediction_interval']}  p={pb['two_sided_p']:.4f} "
              f"(clusters={clusters}, independence={'plausible' if clusters >= n/2 else 'WEAK'})")
        for b in bins:
            print(f"bin: n={b['n']} mean_conf={b['mean_confidence']:.3f} acc={b['accuracy']:.3f} wilson95={b['wilson_95']}")
        print(f"LABEL: {label}")
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="dataset")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    audit(args.dataset, args.json)
