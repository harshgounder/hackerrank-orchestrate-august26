# Phase 3 — Math & ML Grounding of the Router

Goal: replace hand-set constants with fitted math wherever the data allows, and
prove the rule cascade's signal directions with an independent data-driven
model. Also: calibrate `confidence` and `evidence_message_ids` to the gold
sample's actual distributions.

## 1. Confidence calibration (fitted, not hand-set)

The public sample carries the organizer's gold `confidence` values. We fit an
additive linear model `conf = mu + action_effect + type_effect` (ridge, LOO).

- LOO error: MAE 0.023, RMSE 0.029, bias +0.002 (n=30)
- Effects match intuition: event +0.015, scam +0.011 (higher certainty); digest
  −0.042, spam −0.013 (lower)
- Production distribution: mean 0.838, range 0.81–0.87 vs gold mean 0.840,
  range 0.78–0.91 ✅

## 2. ML baseline (independent cross-check of the cascade)

28 interpretable features → multinomial logistic regression on the 30 gold rows,
LOO-CV:

- LOO-CV action accuracy 70% vs majority-class 36.7% (2× signal)
- Fitted coefficients CONFIRM cascade directions:
  - notify: urgency_hits +0.13, has_mention +0.13, is_admin +0.11
  - mute: credential_hits +0.13, hist_similar_muted/dismissed +0.14,
    forwarded_count +0.10
  - digest: negation_warning +0.08, user_feedback +0.07
- The rules encode the same structure the data points to; the cascade is not
  arbitrary. (n=30 → LR variance is high; the cascade's 100% joint is the
  stronger estimator, as the ablation writeups also found.)

## 3. Evidence retrieval calibration (red-team driven)

Gold evidence profile (31 cited IDs across 30 rows): 100% same-user, 61%
same-sender, 23% same-business; text-sim median 0.33; mean 1.11 IDs/row;
~7% rows have `none`.

Red-team audit found our production output was OVER-RETRIEVING: mean 2.85
IDs/row, 100/110 rows with 3 IDs, 0% `none` — the opposite of the gold profile.
Since organizers confirmed evidence is scored on RELEVANCE (not exact-ID match),
noise dilution hurts. Fixes:

1. max_ids 3 → 2 (gold max), threshold 0.25 → 0.45
2. Dropped event-signal bonuses from retrieval scoring (they inflate scores
   without adding relevance; events drive the DECISION, not the cited IDs)
3. Second ID only when score >= 0.7 (data-driven bar from the 1.11 mean)

Result: production mean 1.10 IDs/row (gold 1.03–1.11), none-rate 8.2% (gold
6.7%), distribution {0:9, 1:81, 2:20} — mirrors gold. Joint stays 100%.

## 4. Honest caveats

- All fitting is on n=30 public rows; hidden-set distributions may differ.
- Exact-ID evidence recall (60.7%) is NOT the metric organizers use — relevance
  is. We optimize for the gold's sparsity + relevance profile.
- LR coefficients are directionally informative, not calibrated probabilities.

Files: `code/router/calibration.py`, `code/evaluation/ml_baseline.py`,
`code/router/retrieval.py`.
