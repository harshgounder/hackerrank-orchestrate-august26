"""ML baseline: does a data-driven classifier agree with the rule cascade?

Builds a numeric feature matrix from the 30 public sample rows, trains a
logistic regression on the gold `action` labels, and evaluates with
leave-one-out CV (n=30 → honest small-sample estimate). Reports coefficients
to show WHICH signals carry weight in the data — grounding the rule cascade
in fitted math instead of hand-set lexicons.

Caveat (stated loudly): n=30 with ~20 features is extreme small-sample ML.
This is a diagnostic cross-check, NOT the primary router. The rule cascade
is the primary (it encodes domain structure the data is too small to learn).
LOO-CV on 30 rows has high variance; treat numbers as directional.
"""

from __future__ import annotations

import csv
import os
import sys
from collections import Counter

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from router.context import load_dataset, build_message_context
from router.features import extract_features

# Feature vector — interpretable signals, all numeric
FEATURES = [
    "is_promo", "is_greeting", "is_forwarded", "forwarded_count",
    "urgency_hits", "time_sensitive_hits", "credential_hits",
    "account_pressure_hits", "payment_pressure_hits",
    "injection_attempt", "suspicious_url", "negation_warning",
    "has_direct_question", "has_mention_of_user",
    "sender_is_group_member", "is_admin",
    "business_verified", "business_domain_match",
    "hist_sender_count", "hist_business_count",
    "hist_similar_muted", "hist_similar_dismissed",
    "user_recent_order", "user_recent_booking", "user_opted_in",
    "user_opted_out", "user_ignored", "user_feedback",
]

ACTION_ORDER = ["notify", "digest", "mute"]


def build_matrix(dataset: str):
    ds = load_dataset(dataset)
    rows = list(csv.DictReader(open(os.path.join(dataset, "sample_messages.csv"), encoding="utf-8")))
    X, y, ids = [], [], []
    for r in rows:
        if not r.get("action"):
            continue
        msg = {k: r.get(k, "") for k in [
            "message_id", "user_id", "conversation_type", "group_id", "business_id",
            "sender_user_id", "created_at", "message_text", "media_type", "media_id",
            "forwarded_count"]}
        ctx = build_message_context(ds, msg)
        f = extract_features(ctx)
        X.append([float(f.get(k, 0) or 0) for k in FEATURES])
        y.append(r["action"])
        ids.append(r["message_id"])
    return np.array(X), np.array(y), ids


def _softmax(z):
    e = np.exp(z - z.max(axis=1, keepdims=True))
    return e / e.sum(axis=1, keepdims=True)


def train_lr(X, y, lam=1.0, iters=2000, lr=0.05, seed=0):
    """Multinomial logistic regression via gradient descent (numpy-only)."""
    rng = np.random.default_rng(seed)
    K = len(ACTION_ORDER)
    n, d = X.shape
    # standardize
    mu = X.mean(axis=0)
    sd = X.std(axis=0) + 1e-9
    Xs = (X - mu) / sd
    W = rng.normal(0, 0.01, (d, K))
    Y = np.zeros((n, K))
    for i, a in enumerate(y):
        Y[i, ACTION_ORDER.index(a)] = 1.0
    for _ in range(iters):
        P = _softmax(Xs @ W)
        grad = Xs.T @ (P - Y) / n + lam * W
        W -= lr * grad
    return W, mu, sd


def predict_lr(X, W, mu, sd):
    Xs = (X - mu) / sd
    P = _softmax(Xs @ W)
    return [ACTION_ORDER[i] for i in P.argmax(axis=1)], P


def loo_cv(X, y):
    """Leave-one-out cross-validation for multinomial LR."""
    preds = []
    for i in range(len(y)):
        mask = np.ones(len(y), bool)
        mask[i] = False
        W, mu, sd = train_lr(X[mask], y[mask])
        p, _ = predict_lr(X[i:i + 1], W, mu, sd)
        preds.append(p[0])
    return preds


def main():
    X, y, ids = build_matrix("dataset")
    n, d = X.shape
    print(f"matrix: {n} rows x {d} features")
    print(f"action balance: {dict(Counter(y))}")

    # Full-fit coefficients (directional evidence)
    W, mu, sd = train_lr(X, y, lam=1.0)
    print("\nlogistic regression coefficients (action | feature):")
    for j, feat in enumerate(FEATURES):
        coefs = ", ".join(f"{ACTION_ORDER[k]}={W[j, k]:+.2f}" for k in range(3))
        print(f"  {feat:28s} {coefs}")

    # LOO-CV accuracy
    preds = loo_cv(X, y)
    acc = sum(p == t for p, t in zip(preds, y)) / len(y)
    print(f"\nLOO-CV action accuracy (LR): {acc:.1%} ({sum(p == t for p, t in zip(preds, y))}/{len(y)})")
    print("\nconfusion (rows=pred, cols=gold):")
    print(f"{'':10s}" + "".join(f"{a:>9s}" for a in ACTION_ORDER))
    for p in ACTION_ORDER:
        row = [sum(1 for i in range(n) if preds[i] == p and y[i] == g) for g in ACTION_ORDER]
        print(f"{p:10s}" + "".join(f"{c:9d}" for c in row))

    # Oracle check: majority class baseline
    maj = Counter(y).most_common(1)[0][0]
    maj_acc = sum(1 for a in y if a == maj) / len(y)
    print(f"\nmajority-class baseline: {maj_acc:.1%} (always '{maj}')")


if __name__ == "__main__":
    main()
