# EXTERNAL RESEARCH PROMPT 5 — Benchmark standards & scoring-contract validation

Run in ANY capable LLM. Self-contained — no files needed. Goal: validate and
sharpen the exact benchmark/scoring standards for a hidden-test message router
submission, so our claims survive cross-examination.

## Context
HackerRank Orchestrate (Aug 2026) — "Message Notification Router". We build a
WhatsApp notify/digest/mute classifier. Submission = `output.csv` (110
messages: action, message_type, reason, confidence 0-1, evidence_message_ids).
Hidden ground truth exists; scoring considers (per the official statement):
correctness of action, correctness of message_type, usefulness/consistency of
reason, relevance of evidence ids, reasonable confidence calibration. A
30-minute AI-judge voice interview follows, probing our methodology.

## We already have (do not re-derive, critique instead)
- Real-Gold-30: the public 30-row sample; we score joint 100.00%, evidence
  recall 60.71% (17/28), cost 0.0 under the 10:3:1 matrix.
- Cost matrix (from our own research): notify→digest=1, digest→mute=1,
  scam→digest=3, 10:3:1. Composite S_raw = 30U+15T+10J+10K+10E+7.5P+7.5M+5R+5I.
- Calibration audit: Wilson 95% CI, Brier, LogLoss, Poisson-binomial count
  check (S_obs=30 vs E[S]=24.76, p=0.012 → underconfident), two-bin
  reliability; label = "decision-strength score", not probability.
- Safety heuristic on the unlabeled 110: scam-type must never be
  notify/digest; urgent-type must never be mute.
- Rival comparison: raw per-message matrix vs 40+ harvested submissions.

## Questions — answer each with [V]/[C]/[U] and exact reasoning

1. **What is the MOST LIKELY official scoring scheme** for a HackerRank
   multi-output CSV (action+type+reason+confidence+evidence)? Search your
   knowledge of HackerRank data-science challenge conventions and this
   challenge family (Orchestrate 24h hackathons, june edition = image
   evidence review). Weighted F1? Accuracy on action, type, joint?
   Exact-match? How do reason/confidence/evidence typically enter?
2. **What would a 30-minute AI voice judge probe** about a submission like
   ours? List the 20 most likely questions, and for each the best 2-3
   sentence answer given our actual numbers (100% joint on gold, underconfident
   calibration, evidence recall 60.71%, deterministic rule-based, 59 tests,
   7/7 mutation kill, cost 0.0).
3. **Are there legitimate, defensible ways to estimate our hidden-set score**
   from Real-Gold-30 + the unlabeled 110? (e.g., agreement with the crowd —
   we measured best rival agreement 58.2% joint). What's the honest
   uncertainty band? How do we present it without overclaiming?
4. **Confidence calibration**: is underconfidence (p=0.012 Poisson finding)
   a scoring liability or asset? What does "reasonable confidence
   calibration" mean operationally for a hidden grader — plausible
   monotonicity, rank ordering, caps, or true probability?
5. **The reason column**: how is "usefulness and consistency" scored? Exact
   keywords? Style match with the gold sample? Give a defensible strategy
   for reason text (we currently emit templated explanations) and 5 example
   gold-style reasons for: notify/urgent, digest/payment, mute/scam,
   digest/business_update, mute/spam.
6. **Evidence**: relevance scoring (gold mean 1.11 ids/row, 2/30 none). Is
   precision or recall weighted? Is "none" ever correct? Best strategy given
   our 60.71% recall — and is padding ever safe?
7. **Top-10 list of hidden-grader behaviors** that would change our
   strategy, with the probability weight of each and the correct response.
8. **Interview traps**: 5 ways a participant overclaims (e.g. "my accuracy is
   100%"), and the exact reframe that keeps us honest while strong.

Deliverable: markdown, numbered, [V]/[C]/[U]-tagged, no vague advice.
