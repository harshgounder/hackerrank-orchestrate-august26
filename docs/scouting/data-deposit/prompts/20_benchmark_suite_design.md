# 20_BENCHMARK_SUITE_DESIGN.md

You are an ML evaluation-systems researcher. We built a WhatsApp message-
notification router (notify/digest/mute + message_type + reason + confidence
+ evidence_message_ids per message) for a hackathon. The organizer evaluates
us on a HIDDEN test set we cannot see. We want to build OUR OWN benchmark
suite — both component-level (each capability in isolation) and one main
end-to-end benchmark for the whole problem — so we can measure regressions,
prove capability, and defend every number in a 30-minute AI-judge voice
interview.

## SITUATION (self-contained — we cannot see your screen)

- System: offline, deterministic rule cascade. Inputs: text + optional image
  (OCR) + optional voice note (ASR). Output: per-message action/type/reason/
  confidence/evidence-ids. 110 production messages; 30-row labeled sample
  (gold: action+type 100% correct); 44 edge tests; 8 pytest smoke tests;
  canonical verify command runs all of them.
- Capabilities we want to benchmark separately:
  A. Scam/risk detection (precision + recall on scam families)
  B. Urgency detection (family emergency, money loss, time-sensitive)
  C. Message-type classification (personal/group/business/promo/alert/scam)
  D. Personalization (per-user consistency; same content different sender)
  E. Media understanding (OCR on images, ASR on voice notes)
  F. Confidence calibration (does 0.8 mean right ~80%?)
  G. Evidence retrieval (evidence_message_ids relevance)
  H. Determinism + robustness (byte-identical reruns; adversarial inputs)
  I. Safety (0 scam rows ever notified; mute never blocks true emergency)
- We have NO labels beyond the 30 gold rows — so component benchmarks need
  SYNTHETIC test sets we generate ourselves, with honest "synthetic" labeling.

## YOUR TASK — design the benchmark suite

1. **Component benchmarks (A–I)**: for each, give:
   - The metric(s) that matter (precision/recall/F1, macro vs micro,
     cost-weighted accuracy — research which is standard for imbalanced
     multi-class routing)
   - A concrete synthetic test-set recipe we can BUILD (25-50 items each;
     how to generate: template families, mutation, real-data sampling)
   - A pass/fail threshold that is DEFENSIBLE (not arbitrary)
2. **Main end-to-end benchmark**: one composite score over all capabilities
   that we can run on any input set. Research options:
   - Accuracy (action+type) on labeled sets
   - Cost-sensitive scoring (false-notify cost vs false-mute cost vs
     false-digest) — research what cost matrix the notification literature
     uses (missed emergency ≫ unwanted interruption ≫ wrong delay)
   - Calibration term + safety term + evidence term
   - How Kaggle/HackerRank-style competitions weight multi-output rows
   - Whether macro-F1, weighted-F1, or accuracy is the standard for this
     exact shape (110 rows, 3 actions, ~6 types)
3. **Regression harness**: how to make the suite catch silent regressions
   (like the media-cache bug that changed 16 rows without any test failing)
   — differential testing (old output vs new), golden-file testing, property
   tests. Research real tools (pytest-regressions, hypothesis, snapshottest)
   and what we can do with zero new dependencies.
4. **Honest reporting**: how to present component-benchmark numbers in an
   interview when the test sets are synthetic (the 3-sentence answer).
5. For each: [V]/[C]/[U] + URLs.

## DELIVERABLE

A spec saved to `my-reseach/20_BENCHMARK_SUITE_SPEC.md` with: the A–I
component table (metric + recipe + threshold), the main-benchmark composite
formula (exact weights + rationale), the regression-harness design, and
interview answers verbatim. Minimum 20 real URLs (prioritize Kaggle/
HackerRank scoring docs, cost-sensitive learning papers, notification-
interruption cost studies, pytest-regressions/hypothesis docs).
