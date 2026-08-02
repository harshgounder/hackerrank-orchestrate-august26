"""Neural engagement layer (Stream #1) — psychology-grounded, safety-constrained.

Pure numpy MLP (zero new deps, fully deterministic, seeded). Learns
P(engage | context) from the user's own history events — BOTH positive
(opened/replied) and negative (dismissed/muted/reported) feedback, per the
crypto-system methodology that negative information carries signal.

SAFETY CONSTRAINT (R7 §1, Amazon K-Boot eligibility control): this layer's
output is a RE-RANK inside the eligible set produced by the rule cascade.
It can never override a cascade mute/scam — it only re-ranks notify vs digest
when both are eligible. It is a SHADOW model: not wired into output.csv.

Determinism: fixed seed, no autograd, no randomness at predict time.
"""

from __future__ import annotations

import json
import math
import os
import random
from typing import Any, Dict, List, Optional

SEED = 20260802
HIDDEN1 = 24
HIDDEN2 = 12
EPOCHS = 200
LR = 0.05


def _sigmoid(x: float) -> float:
    if x >= 0:
        z = math.exp(-x)
        return 1.0 / (1.0 + z)
    z = math.exp(x)
    return z / (1.0 + z)


class NumpyMLP:
    """3-layer MLP: input -> ReLU(24) -> ReLU(12) -> sigmoid head."""

    def __init__(self, n_in: int, seed: int = SEED):
        rng = random.Random(seed)
        self.W1 = [[rng.gauss(0, 0.5) for _ in range(n_in)] for _ in range(HIDDEN1)]
        self.b1 = [0.0] * HIDDEN1
        self.W2 = [[rng.gauss(0, 0.5) for _ in range(HIDDEN1)] for _ in range(HIDDEN2)]
        self.b2 = [0.0] * HIDDEN2
        self.w3 = [rng.gauss(0, 0.5) for _ in range(HIDDEN2)]
        self.b3 = 0.0

    def forward(self, x: List[float]) -> float:
        """x: list of floats (already standardized). Returns P(engage)."""
        h1 = [max(0.0, sum(self.W1[i][j] * x[j] for j in range(len(x))) + self.b1[i])
              for i in range(HIDDEN1)]
        h2 = [max(0.0, sum(self.W2[i][j] * h1[j] for j in range(HIDDEN1)) + self.b2[i])
              for i in range(HIDDEN2)]
        return _sigmoid(sum(self.w3[i] * h2[i] for i in range(HIDDEN2)) + self.b3)

    def train(self, X: List[List[float]], y: List[float],
              sample_weight: Optional[List[float]] = None, epochs: int = EPOCHS,
              lr: float = LR) -> Dict[str, float]:
        """Full-batch gradient descent (deterministic). Returns loss trace."""
        n = len(X)
        n_in = len(X[0])
        if sample_weight is None:
            sample_weight = [1.0] * n
        losses = []
        for ep in range(epochs):
            total_loss = 0.0
            # accumulate gradients
            dW1 = [[0.0] * n_in for _ in range(HIDDEN1)]
            db1 = [0.0] * HIDDEN1
            dW2 = [[0.0] * HIDDEN1 for _ in range(HIDDEN2)]
            db2 = [0.0] * HIDDEN2
            dw3 = [0.0] * HIDDEN2
            db3 = 0.0
            for xi, yi, wi in zip(X, y, sample_weight):
                # forward
                h1 = [max(0.0, sum(self.W1[i][j] * xi[j] for j in range(n_in)) + self.b1[i])
                      for i in range(HIDDEN1)]
                h2 = [max(0.0, sum(self.W2[i][j] * h1[j] for j in range(HIDDEN1)) + self.b2[i])
                      for i in range(HIDDEN2)]
                p = _sigmoid(sum(self.w3[i] * h2[i] for i in range(HIDDEN2)) + self.b3)
                # BCE loss with sample weight
                eps = 1e-9
                total_loss += wi * (-(yi * math.log(p + eps) + (1 - yi) * math.log(1 - p + eps)))
                grad = wi * (p - yi)  # dL/dz for BCE+sigmoid
                # --- backprop ---
                # output layer: dz3/dh2 = w3
                for i in range(HIDDEN2):
                    dw3[i] += grad * h2[i]
                db3 += grad
                # hidden2: ReLU gate
                dz2 = [grad * self.w3[i] if h2[i] > 0 else 0.0 for i in range(HIDDEN2)]
                for i in range(HIDDEN2):
                    db2[i] += dz2[i]
                    for j in range(HIDDEN1):
                        dW2[i][j] += dz2[i] * h1[j]
                # hidden1: ReLU gate
                dz1 = [0.0] * HIDDEN1
                for j in range(HIDDEN1):
                    acc = 0.0
                    for i in range(HIDDEN2):
                        acc += dz2[i] * self.W2[i][j]
                    dz1[j] = acc if h1[j] > 0 else 0.0
                for j in range(HIDDEN1):
                    db1[j] += dz1[j]
                    for k in range(n_in):
                        dW1[j][k] += dz1[j] * xi[k]
            # apply
            for i in range(HIDDEN1):
                for j in range(n_in):
                    self.W1[i][j] -= lr * dW1[i][j] / n
                self.b1[i] -= lr * db1[i] / n
            for i in range(HIDDEN2):
                for j in range(HIDDEN1):
                    self.W2[i][j] -= lr * dW2[i][j] / n
                self.b2[i] -= lr * db2[i] / n
            for i in range(HIDDEN2):
                self.w3[i] -= lr * dw3[i] / n
            self.b3 -= lr * db3 / n
            losses.append(total_loss / n)
        return {"final_loss": losses[-1], "first_loss": losses[0], "n": n}


def build_features(msg: Dict[str, Any], ds: Any) -> List[float]:
    """Quantize one history message into the feature vector (design §3)."""
    from .features import extract_features
    from .context import build_message_context
    ctx = build_message_context(ds, msg)
    f = extract_features(ctx)
    f["_text"] = msg.get("message_text") or ""
    feats = [
        f["urgency_hits"], f["time_sensitive_hits"], len(f.get("scam_families") or []),
        f["credential_hits"], f["account_pressure_hits"], f["payment_pressure_hits"],
        1.0 if f.get("suspicious_url") else 0.0,
        1.0 if f.get("negation_warning") else 0.0,
        1.0 if f.get("business_verified") else 0.0,
        1.0 if f.get("business_domain_match") else 0.0,
        1.0 if f.get("business_impersonation_style") else 0.0,
        1.0 if f.get("hist_sender_count", 0) >= 1 else 0.0,
        min(f["hist_sender_count"], 10) / 10.0,
        min(f["hist_similar_count"], 10) / 10.0,
        1.0 if f.get("dup_arrival") else 0.0,
        1.0 if f.get("is_promo") else 0.0,
        1.0 if f.get("is_greeting") else 0.0,
        min(f["forwarded_count"], 10) / 10.0,
        1.0 if f.get("has_direct_question") else 0.0,
        msg.get("media_type") == "image" and 1.0 or 0.0,
        msg.get("media_type") == "voice" and 1.0 or 0.0,
        1.0 if f.get("in_dnd") else 0.0,
        min(float(f.get("user_messages_opened_30d", 0) or 0) / 100.0, 1.0),
        min(float(f.get("user_messages_replied_30d", 0) or 0) / 50.0, 1.0),
        min(float(f.get("user_notifications_dismissed_30d", 0) or 0) / 100.0, 1.0),
        min(float(f.get("user_messages_reported_30d", 0) or 0) / 20.0, 1.0),
        1.0 if f.get("has_user_business_history") else 0.0,
        1.0 if f.get("ub_allows_promos") else 0.0,
        1.0 if f.get("group_type") == "school_group" else 0.0,
        1.0 if f.get("group_type") == "society" else 0.0,
        1.0 if f.get("group_type") == "family" else 0.0,
        min(len(f.get("_text", "") or "") / 500.0, 1.0),
    ]
    return [float(v) for v in feats]


def engage_label(ev: Dict[str, Any]) -> Optional[int]:
    """Map message_events row to engage label. None = censored (no label).

    POSITIVE: opened or replied. NEGATIVE (explicit feedback, per the
    negative-info-is-value methodology): dismissed, muted, reported.
    No event at all → censored → excluded (R7 §5: don't label non-open as
    negative automatically).
    """
    if not ev:
        return None
    if str(ev.get("message_replied", "0")) == "1" or str(ev.get("message_opened", "0")) == "1":
        return 1
    if (str(ev.get("notification_dismissed", "0")) == "1"
            or str(ev.get("muted_after_message", "0")) == "1"
            or str(ev.get("message_reported", "0")) == "1"):
        return 0
    return None


def standardize(X: List[List[float]]) -> tuple:
    """Z-score from the training split only (no lookahead)."""
    n = len(X)
    d = len(X[0])
    means = [sum(x[j] for x in X) / n for j in range(d)]
    stds = []
    for j in range(d):
        var = sum((x[j] - means[j]) ** 2 for x in X) / n
        stds.append(math.sqrt(var) if var > 1e-12 else 1.0)
    Xs = [[(x[j] - means[j]) / stds[j] for j in range(d)] for x in X]
    return Xs, (means, stds)


def apply_standardize(X: List[List[float]], stats: tuple) -> List[List[float]]:
    means, stds = stats
    return [[(x[j] - means[j]) / stds[j] for j in range(len(x))] for x in X]


def train_engagement_layer(ds: Any, cutoff: str = "2026-06-15 00:00") -> Dict[str, Any]:
    """Temporal split: train on events before cutoff, test after. Returns model + metrics."""
    X_tr, y_tr, w_tr = [], [], []
    X_te, y_te = [], []
    for uid, msgs in ds.message_history.items():
        for m in msgs:
            ev = ds.message_events.get(uid, {}).get(m["message_id"], {})
            label = engage_label(ev)
            if label is None:
                continue
            feats = build_features(m, ds)
            created = m.get("created_at", "")
            if created < cutoff:
                X_tr.append(feats); y_tr.append(label)
                # emergency rows (reported) get NP-style extra weight
                w_tr.append(2.0 if str(ev.get("message_reported", "0")) == "1" else 1.0)
            else:
                X_te.append(feats); y_te.append(label)

    if len(X_tr) < 20 or len(X_te) < 10:
        return {"error": f"too little data: train={len(X_tr)} test={len(X_te)}"}

    X_tr_s, stats = standardize(X_tr)
    X_te_s = apply_standardize(X_te, stats)

    model = NumpyMLP(len(X_tr_s[0]))
    trace = model.train(X_tr_s, y_tr, w_tr)

    # metrics
    def metrics(Xs, ys):
        preds = [model.forward(x) for x in Xs]
        acc = sum(1 for p, y in zip(preds, ys) if (p >= 0.5) == bool(y)) / len(ys)
        tp = sum(1 for p, y in zip(preds, ys) if p >= 0.5 and y == 1)
        fp = sum(1 for p, y in zip(preds, ys) if p >= 0.5 and y == 0)
        fn = sum(1 for p, y in zip(preds, ys) if p < 0.5 and y == 1)
        prec = tp / max(tp + fp, 1)
        rec = tp / max(tp + fn, 1)
        return {"acc": acc, "precision": prec, "recall": rec, "n": len(ys),
                "pos_rate": sum(y for y in ys) / len(ys)}

    return {
        "model": model,
        "stats": stats,
        "train": {"n": len(X_tr)} | metrics(X_tr_s, y_tr),
        "test": metrics(X_te_s, y_te),
        "trace": trace,
        "cutoff": cutoff,
    }


if __name__ == "__main__":
    import os
    from .context import load_dataset
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "dataset")
    ds = load_dataset(root)
    res = train_engagement_layer(ds)
    if "error" in res:
        print("ERROR:", res["error"])
    else:
        print("=== NN ENGAGEMENT LAYER — temporal split ===")
        print(f"cutoff: {res['cutoff']}")
        print(f"train:  acc={res['train']['acc']:.3f} P={res['train']['precision']:.3f} "
              f"R={res['train']['recall']:.3f} (n={res['train']['n']})")
        print(f"test:   acc={res['test']['acc']:.3f} P={res['test']['precision']:.3f} "
              f"R={res['test']['recall']:.3f} (n={res['test']['n']})")
        print(f"test pos_rate: {res['test']['pos_rate']:.3f}")
        print(f"loss: {res['trace']['first_loss']:.4f} -> {res['trace']['final_loss']:.4f}")
