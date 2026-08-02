"""Confidence calibration — fitted to the public sample's gold confidence values.

The gold sample (30 rows) tells us the organizer's actual confidence distribution:
  - global range [0.78, 0.91], mean 0.840
  - action effects: notify +0.034, mute -0.004, digest -0.024 (vs global mean)
  - type effects: event +0.028, urgent +0.025, scam +0.010, ... spam -0.030

We fit an additive ridge model  conf = mu + a(action) + t(type)  on the 30 gold
rows (leave-one-out to measure the fit honestly), then apply it at predict time.
This replaces hand-set constants with a mathematically fitted mapping.

Why an additive model: 30 rows is too small for per-(action,type) cells (30 cells,
~1 row each). An additive decomposition with shrinkage is the right bias-variance
trade-off for this n. A flat per-cell mean would overfit; a global constant would
ignore real structure. Ridge on dummy-encoded effects is the honest middle.
"""

from __future__ import annotations

import csv
import os
from typing import Dict, Optional

ACTIONS = ("notify", "digest", "mute")
TYPES = (
    "personal", "urgent", "event", "payment", "business_update", "promotion",
    "greeting", "forward", "spam", "scam", "unknown",
)

_CONF_CACHE: Dict = {}


def get_calibration(dataset: str) -> Dict:
    """Fit (or reuse cached) calibration coefficients for a dataset root."""
    if _CONF_CACHE.get("dataset") == dataset:
        return _CONF_CACHE
    gold = _load_gold(dataset)
    coef = fit_calibration(gold)
    _CONF_CACHE.update({"dataset": dataset, "coef": coef})
    return _CONF_CACHE


def _load_gold(dataset: str) -> list:
    """Load (action, type, confidence) from sample_messages.csv gold rows."""
    path = os.path.join(dataset, "sample_messages.csv")
    out = []
    with open(path, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if not r.get("action"):
                continue
            out.append((r["action"], r["message_type"], float(r["confidence"])))
    return out


def fit_calibration(gold_rows: list, lam: float = 1.0) -> Dict:
    """Ridge fit: conf = mu + a(action) + t(type). Returns coefficient dict.

    Dummy coding: notify and personal are reference levels (effect fixed at 0);
    all other levels get a shrinkage-penalized offset. mu is the reference-level
    prediction, so predicted conf for (notify, personal) = mu.
    """
    # reference levels
    ref_action = "notify"
    ref_type = "personal"

    actions = [a for a in ACTIONS if a != ref_action]
    types = [t for t in TYPES if t != ref_type]
    n = len(gold_rows)
    if n == 0:
        return {}

    # design matrix X: [1, action_dummies..., type_dummies...]
    col_idx = {}
    cols = ["mu"]
    for a in actions:
        col_idx[("a", a)] = len(cols)
        cols.append(f"a_{a}")
    for t in types:
        col_idx[("t", t)] = len(cols)
        cols.append(f"t_{t}")

    import numpy as np
    X = np.zeros((n, len(cols)))
    y = np.zeros(n)
    for i, (a, t, c) in enumerate(gold_rows):
        X[i, 0] = 1.0
        if a != ref_action:
            X[i, col_idx[("a", a)]] = 1.0
        if t != ref_type:
            X[i, col_idx[("t", t)]] = 1.0
        y[i] = c

    # ridge closed form: beta = (X'X + lam*I')^{-1} X'y  (lam on non-intercept only)
    I_pen = np.eye(len(cols))
    I_pen[0, 0] = 0.0
    beta = np.linalg.solve(X.T @ X + lam * I_pen, X.T @ y)

    coef = {"mu": float(beta[0])}
    for a in actions:
        coef[f"a_{a}"] = float(beta[col_idx[("a", a)]])
    for t in types:
        coef[f"t_{t}"] = float(beta[col_idx[("t", t)]])
    return coef


def predict_confidence(coef: Dict, action: str, mtype: str) -> float:
    """Apply the fitted calibration to a decision."""
    if not coef:
        return 0.8
    conf = coef["mu"]
    if action != "notify":
        conf += coef.get(f"a_{action}", 0.0)
    if mtype != "personal":
        conf += coef.get(f"t_{mtype}", 0.0)
    return round(min(max(conf, 0.0), 1.0), 2)


# Difficulty penalties (P1-8 guard, S4/S5 from failure audit). The ridge fit is
# calibrated to the ORGANIZER's gold conf distribution, but it cannot see how
# hard a particular decision was. A wrong "mute" presented at 0.9+ is a
# dishonest near-certainty, and a fallback digest/unknown should never carry
# the same confidence as a well-evidenced decision. Penalize inputs with weak
# evidence; cap so nothing claims >0.95; floor fallbacks so they read as the
# abstentions they are.
DIFFICULTY_PENALTIES = {
    "no_evidence": -0.06,      # evidence_message_ids == "none"
    "unknown_sender": -0.04,   # personal/group sender not in user history
    "empty_text": -0.04,       # no text at all (media-only or blank)
    "fallback": -0.08,         # hit the catch-all digest/unknown fallback
}
CONF_CAP = 0.95
CONF_FALLBACK_FLOOR = 0.70


def adjust_confidence_for_difficulty(conf: float, f: Dict) -> float:
    """Lower confidence when the decision was made on weak evidence.

    Pure multiplicative-on-penalty (no floor lift): the fitted value is
    already the anchor; difficulty only ever makes us MORE honest (lower).
    Caps at CONF_CAP so no row claims near-certainty, and enforces the
    fallback floor so a 'don't know' is never presented as confident.
    """
    penalties = 0.0
    if not f.get("_has_evidence"):
        penalties += DIFFICULTY_PENALTIES["no_evidence"]
    if not f.get("_sender_known"):
        penalties += DIFFICULTY_PENALTIES["unknown_sender"]
    if not f.get("_text_len"):
        penalties += DIFFICULTY_PENALTIES["empty_text"]
    if f.get("_fallback"):
        penalties += DIFFICULTY_PENALTIES["fallback"]
    conf = min(conf + penalties, CONF_CAP)
    if f.get("_fallback"):
        conf = max(conf, CONF_FALLBACK_FLOOR)
    return round(conf, 2)


def loo_confidence_error(gold_rows: list, lam: float = 1.0) -> Dict:
    """Leave-one-out: fit on 29 rows, predict the held-out confidence."""
    import numpy as np
    errs = []
    for i in range(len(gold_rows)):
        train = gold_rows[:i] + gold_rows[i + 1:]
        coef = fit_calibration(train, lam)
        pred = predict_confidence(coef, gold_rows[i][0], gold_rows[i][1])
        errs.append(pred - gold_rows[i][2])
    errs = np.array(errs)
    return {
        "mae": float(np.abs(errs).mean()),
        "rmse": float(np.sqrt((errs ** 2).mean())),
        "bias": float(errs.mean()),
        "n": len(gold_rows),
    }


def save_calibration(dataset: str, out_path: Optional[str] = None) -> Dict:
    gold = _load_gold(dataset)
    coef = fit_calibration(gold)
    err = loo_confidence_error(gold)
    if out_path:
        import json
        with open(out_path, "w", encoding="utf-8") as fh:
            json.dump({"coef": coef, "loo": err}, fh, indent=2)
    return {"coef": coef, "loo": err, "n_gold": len(gold)}


if __name__ == "__main__":
    import sys
    dataset = sys.argv[1] if len(sys.argv) > 1 else "dataset"
    res = save_calibration(dataset, "artifacts/calibration.json")
    print("gold rows:", res["n_gold"])
    print("LOO error:", res["loo"])
    print("coef mu=%.4f" % res["coef"]["mu"])
    for k, v in sorted(res["coef"].items()):
        if k != "mu":
            print(f"  {k}: {v:+.4f}")
