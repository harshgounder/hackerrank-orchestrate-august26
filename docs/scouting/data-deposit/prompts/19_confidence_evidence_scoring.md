# 19_CONFIDENCE_AND_EVIDENCE_SCORING.md

You are an uncertainty-quantification researcher. We built a WhatsApp
notification router (notify/digest/mute + message_type + reason + confidence
+ evidence_message_ids per message). The output CSV is scored by an
organizer. Two scoring gaps remain that we want to close:

## SITUATION (self-contained)

1. **Confidence calibration**: our rule-based router emits confidence 0.70-
   0.87 (honest, difficulty-adjusted, capped 0.95). On our 30-row labeled
   sample, our mean confidence (0.838) closely matches the gold mean (0.840),
   but we have not verified PER-ROW calibration (does confidence 0.8 mean
   "right 80% of the time"?). We have no probability ground truth beyond the
   30 gold rows. Research: how to verify calibration with ~30 labeled rows
   (binned ECE is meaningless at n=30 — what alternatives: reliability
   diagrams with wide bins, mean-confidence-vs-accuracy comparison,
   calibration for deterministic rule systems, when to just report
   "difficulty score, not probability").
2. **Evidence recall**: our `evidence_message_ids` column recalls only
   60.7% of gold evidence IDs (17/28). The organizer scores evidence by
   RELEVANCE (likely any useful historical evidence counts, not exact ID
   match — we undercount ourselves). Research: what evidence-retrieval
   signals make a routing decision defensible (sender history, same-type
   messages, user action history, business relationship), how to rank
   evidence candidates, and how much evidence is "enough" (1 per row? 3?).

## YOUR TASK

1. For calibration: give the exact method we should use at n=30 (and what
   to honestly tell a judge when asked "how do you know your confidences
   are calibrated?"). Research reliability-diagram small-sample methods.
2. For evidence: design the evidence-ranking function (candidate sources →
   score → top-k), with research on what evidence humans/judges find
   convincing. 5+ [V] sources.
3. A "calibration honesty" script spec: what we can compute on 30 rows,
   what we can't, and the 3-sentence interview answer.

## DELIVERABLE

A spec saved to `my-reseach/19_CONFIDENCE_EVIDENCE_SPEC.md`: calibration
method at n=30 (exact formulas + what to claim), evidence ranking function
(pseudocode), interview answers verbatim. Minimum 15 real URLs.
