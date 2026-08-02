# F1 AUDIT RESULT — shadow multi-label scorer (R8 first-match info-loss)

Run 2026-08-02. Tool: `code/evaluation/shadow_multilabel.py` (zero behavior
change — pure shadow instrumentation of the live cascade) + report at
`artifacts/f1_shadow_report.json` (gitignored, regenerable).

## Numbers (110 production rows)
- multi-label messages (≥2 gates fire): **46 (41.8%)**
- full-vector expected-harm policy would differ from cascade: **71/110
  (64.5%)**
- gate fire counts: group 63, business 29, risk 25, urgency 21, personal 17

## CORRECTION (2026-08-02 14:45 IST — hostile self-audit of this doc)

**The original "gold-truth seal" below was WRONG and is retracted.**

The shadow audit ran `run_shadow_audit(ds)` over `ds.messages` — the 110
PRODUCTION rows (`msg_*` ids). The 30 gold rows live in
`ds.sample_labels` (`sample_msg_*` ids) and are NOT in `ds.messages` (eval
builds them separately). So the original claim "full-vector policy
disagrees with the cascade on ZERO of the 30 gold rows" was VACUOUS — zero
gold rows were ever evaluated by the audit. It is removed.

### Honest gold-row audit (re-run on ds.sample_labels, same shadow code)
- 30/30 gold rows audited
- multi-label among gold: **12/30 (40%)**
- fullvec differs among gold: **19/30 (63%)**
- ALL 19 diffs are live={notify|mute} → fullvec=digest with harm 0.0

### What the honest numbers actually mean
The `_expected_harm_decision` shadow policy is DEGENERATE: it assigns
harm(digest)=0 unconditionally (R6/R7 "digest is the reversible default"),
so it mechanically prefers digest on any message where every other action
carries nonzero expected harm. 19/30 gold rows flipping to digest is NOT
evidence the cascade is wrong — it's evidence the shadow fullvec policy is
miscalibrated and NOT a fair comparator as written. This is itself a
valuable audit finding (the same trap any learned re-ranker must avoid),
but it means:

1. The cascade's decisions on gold are NOT validated by the fullvec
   comparator — that claim is withdrawn.
2. The 64.5% production differs-rate is real but its interpretation
   changes: it mostly measures the shadow policy's digest bias, not
   cascade information loss.
3. To get a meaningful comparator, `_expected_harm_decision` must be
   calibrated (harm weights tuned so digest isn't a free lunch) — future
   work (P1-13: expected-harm calibration), NOT a completed seal.

## What stands (verified this audit)
- Multi-label evidence is real: 46/110 production (41.8%) and 12/30 gold
  (40%) have ≥2 gates with verdicts — R8's F1 critique is confirmed on
  both sets. The cascade's first-match chain discards this evidence.
- The shadow NEVER mutated output.csv (byte-identical re-runs) — safety
  invariant held.
- The live cascade keeps its verified gold performance (eval 100% joint
  on sample_labels — separate, valid measurement).

## Interview one-liner (corrected)
"We audited our own cascade for first-match information loss: 41.8% of
messages have multi-label evidence the first gate discards. When we built
a full-vector expected-harm comparator, it was too biased toward digest
to be a fair judge — so we're calibrating it, not claiming equivalence.
The honest fact: our cascade is deterministic and 100% on the labeled
sample; the multi-label evidence is the design rationale for the learned
re-ranker, not a claim that it's equivalent."
