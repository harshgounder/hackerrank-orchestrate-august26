# 14_NEURAL_LAYER_VERIFICATION_SUITE.md

You are a machine-learning verification engineer. Context: we built a small
pure-numpy neural network (MLP, 23 inputs → 24 → 12 → sigmoid output) that
learns per-user message engagement from ~412 historical rows (temporal split,
test accuracy 0.748 vs 0.738 base rate). It is an AUXILIARY research module
— the live router is deterministic rules, but this network informs design
and would be cross-examined by an AI judge in a voice interview.

## SITUATION (self-contained)

- Dataset: historical WhatsApp messages with per-user engagement events
  (opened/replied/dismissed). 54 users. Sparse per-user data (some users have
  2 messages).
- The network uses: beta-binomial shrinkage with per-category priors,
  missingness masks (x,o,r), a scam-safety hinge, survival-based censoring
  loss, calibration loss, ECI interruption cost in the loss. Deterministic
  seed, no external deps.
- WE HAVE NOT YET BUILT the verification suite the framework spec demands:
  (1) temporal replay (predict-then-update on a time-ordered stream),
  (2) poisoning test (inject N scam rows, confirm safety mask still blocks),
  (3) off-policy evaluation of "what if we had muted" (doubly-robust/IPS).

## YOUR TASK

Design the EXACT verification suite for this network, with:
1. **Temporal replay protocol** — how to split the 412 rows by time, walk
   forward predicting each message, update the per-user priors after each
   observed outcome, and measure cumulative calibration (ECE) + engagement
   lift vs a static model. Give the algorithm in pseudocode with exact
   metrics.
2. **Poisoning protocol** — how many injected scam rows before the safety
   mask fails (1%, 3%, 5%, 10% contamination); what metric to watch (masked-
   action violations, clean-row log-loss degradation); what the pass/fail
   thresholds should be.
3. **Off-policy evaluation (OPE)** — IPS / SNIPS / doubly-robust estimators
   for "muting a message would have missed an engagement": the exact
   formulas, the overlap requirement, and how to compute logged propensities
   from our deterministic router (this is the hard part — our router is not
   stochastic; research how people handle deterministic policies in OPE).
4. **Calibration gates** — how to compute ECE reliably on 103 test rows
   (binning choices, when ECE is meaningless), whether temperature scaling
   or Platt would help a pure-numpy model, and honest reporting for an AI
   judge.
5. Per-item: research-backed expected values/thresholds [V]/[C]/[U] + URLs.

## DELIVERABLE

A runnable spec (pseudocode + formulas + thresholds) saved to
`my-reseach/14_NEURAL_VERIFICATION_SUITE.md`. Minimum 15 real URLs. The goal
is that we can implement each protocol from your spec alone. Be precise —
this is what proves to the judge the network "learns" without overclaiming.
