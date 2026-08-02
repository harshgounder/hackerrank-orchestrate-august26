# DESIGN — Stream #1: Psychology-Grounded, Safety-Constrained Neural Router

**Status:** DESIGN (build follows)
**Spec sources:** R7 (safety-constrained learning layer, 163 refs) · R2 (psychology,
202 refs) · R6 (two-axis urgency/scam) · crypto-system methodology (quantize →
relate → negative-info-is-value) · our cascade (risk→urgency→channel) + entity
identity layer (relationship codes, verified/domain, sender history, dup arrival).

---

## 1. Why a neural layer, and why NOT wired into output.csv

**What the judge rewards** (may26 rubric §1): "clear separation of concerns...
justified choice of technique." A pure rule cascade is explainable but static;
a pure NN is not explainable. R7's conclusion: the endpoint is a **layered
controller** — rules define feasibility, NP-calibration protects emergencies,
selective prediction routes uncertainty to digest, and a contextual bandit
optimizes only among safe reversible choices.

**Decision:** build the NN as the R7 **Phase-1 shadow model** — it learns
`P(engage | context, route)` and a personalized `digest/notify` re-rank, but
**never overrides** the safety cascade (same discipline as adapt.py). The
hidden test scores ONE deterministic run of the cascade; the NN is the
learning layer that would take over in production after OPE validation.

## 2. The quantize → relate → negative-info-is-value methodology (from the crypto system)

The crypto system's core axiom (per user brief, Medallion-style): **everything
is interrelated; even wrong or negative information carries signal.** Adapted
to message routing:

1. **Quantize everything.** Every observable becomes a bounded scalar in [0,1]
   or a logit: urgency hits, scam-family hits, sender history counts, verified
   status, domain match, relationship codes, media presence, DND state,
   forwarded count, dup-arrival flag. No field is dropped because it seems
   irrelevant — a "useless" field that correlates with outcome is signal.
2. **Relate in equations.** Instead of hand-tuned `if` chains, learn
   `score = σ(W₂·φ(W₁·x))` — the NN IS the equation relating all quantized
   signals. The psychology findings become ARCHITECTURE priors (see §3), not
   hardcoded constants.
3. **Negative info is value.** Dismissed/muted/reported messages are TRAINING
   examples, not noise. A message the user ignored is information about the
   sender, the content, and the user's state — the model must update on it.
   This mirrors the crypto system treating "wrong prediction" as a learning
   event, and R5's "miss-risk budget."

## 3. Feature vector (quantized, psychology-grounded)

| # | Feature | Source | Psychology anchor |
|---|---|---|---|
| 1 | urgency_hits (logit) | features.py | R2: interruption cost |
| 2 | time_sensitive_hits | features.py | R2: deferral ok |
| 3 | scam_family count | features.py | R6: two-axis pA |
| 4 | credential_hits | features.py | R6 |
| 5 | account_pressure_hits | features.py | R6 |
| 6 | payment_pressure_hits | features.py | R6 |
| 7 | suspicious_url (0/1) | features.py | R6 |
| 8 | negation_warning (0/1) | features.py | R2: warning≠scam |
| 9 | business_verified (0/1) | features.py | R2: trust gate |
| 10 | domain_match (0/1) | features.py | B1/B2 |
| 11 | impersonation_style (0/1) | features.py | B1/B2 |
| 12 | sender_known (0/1) | hist_sender_count | R2: familiarity |
| 13 | hist_sender_count (logit) | features.py | R5: person≠urgency |
| 14 | hist_similar_count | features.py | R5: repetition |
| 15 | dup_arrival (0/1) | features.py | S3: alert fatigue |
| 16 | is_promo (0/1) | features.py | R5 |
| 17 | is_greeting (0/1) | features.py | R5 |
| 18 | is_forwarded + count | features.py | R5 |
| 19 | has_direct_question | features.py | R2 |
| 20 | media_type (one-hot 3) | features.py | modality |
| 21 | in_dnd (0/1) | features.py | R2: quiet hours |
| 22 | user_open_rate_30d | users.csv | R3: behavior |
| 23 | user_reply_rate_30d | users.csv | R3 |
| 24 | user_dismiss_rate_30d | users.csv | R3: fatigue |
| 25 | user_report_rate_30d | users.csv | R6: safety |
| 26 | relationship code (one-hot 5) | user_business | R5: context |
| 27 | ub_allows_promos (0/1) | user_business | R5: consent |
| 28 | group_type (one-hot 6) | groups.csv | R2: social context |
| 29 | group_muted (0/1) | groups.csv | R5 |
| 30 | text_len (logit) | features.py | R7: OOD |

~40 dims after one-hots. Standardized (z-score from training split only —
**no lookahead**, per crypto-system pre-flight §1-5 and our S6 discipline).

## 4. Architecture (numpy MLP — zero new deps, deterministic)

```
x (40d) → Layer1 (ReLU, 24) → Layer2 (ReLU, 12) → heads:
           ├─ h_engage  = σ(w·z)      → P(engage | context, route)
           ├─ h_notify  = σ(w·z)      → P(would act if notified)
           └─ h_digest  = σ(w·z)      → P(would act if digested)
```

- **Why numpy, not torch/sklearn:** submission zip must stay <50 MB and the
  judge rewards lean engineering. numpy is already the runtime dep. A 3-layer
  MLP is ~40 lines of numpy — fully deterministic (seeded init, no autograd
  nondeterminism), inspectable, erasable. Torch adds ~2 GB and a non-determinism
  surface for zero accuracy gain at n=412.
- **Training target (the "negative info is value" part):** multi-task on
  message_events — `message_opened` and `message_replied` are positive engage
  labels; `notification_dismissed`, `muted_after_message`, `message_reported`
  are NEGATIVE engage labels (explicit feedback, not censoring). Training
  includes both directions explicitly.
- **Safety constraint (R7 §1, Amazon K-Boot Eligibility Control):** the NN's
  output is a RE-RANK inside the eligible set produced by the cascade. If the
  cascade says `mute/scam`, the NN cannot override. The NN only re-ranks
  notify vs digest when both are eligible. This is the "eligibility before
  optimization" principle — the exact architecture Amazon published.
- **Loss:** weighted binary CE on engage label; emergency rows (vn_002-type)
  get the NP-style high weight (asymmetric error control, R7 §3).

## 5. Evaluation (no self-deception)

- Train/test split: **temporal** — train on message_history events before a
  cutoff, test on events after. NO random split (crypto-system pre-flight:
  lookahead contamination kills validity).
- Report: accuracy, P/R on engage, per-sender-group calibration, and the
  **contrast check** — does the model's P(engage) for u_032 (opens seller msgs)
  exceed u_033's (mutes them) on the SAME messages? That's the adaptation proof.
- Compare vs cascade-only as the frozen baseline (R7 §6: conservative bandit
  requires cumulative performance ≥ fraction of baseline).

## 6. Deliverables

1. `code/router/nn_layer.py` — the numpy MLP (train + predict + re-rank).
2. `code/evaluation/nn_eval.py` — temporal split, metrics, contrast check.
3. `docs/NN_LAYER_DESIGN.md` + CHANGE_LOG entry + checkpoint.
4. NOT wired into `output.csv` (shadow model, same discipline as adapt.py).

## 7. Risks / honesty

- n=412 events is SMALL. The NN may not beat the cascade on accuracy — that's
  fine and honest: it's the learning layer that WOULD take over after OPE, and
  its value is the P(engage) signal + adaptation proof, not a headline number.
- We will NOT claim "neural routing beats rules" in the interview unless the
  temporal evaluation actually shows it. The safe claim: "rules guarantee
  safety; the neural layer learns engagement preferences and is validated
  offline before any production authority."
