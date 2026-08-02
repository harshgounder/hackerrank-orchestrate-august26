# DEEP ANALYSIS — "A Safety-Constrained Mathematical Router for WhatsApp" (your prompt-9 research)

Analyzed 2026-08-02 12:00 IST. 507 lines / 136 refs / 36 verified findings /
3 case studies / full quantization + equation system + constrained objective
+ 12 falsification tests. Read line-by-line to EOF.

## What this report is (and what it corrects in MY earlier work)

| Item | My MATH_FRAMEWORK.md (subagent) | YOUR report | Verdict |
|---|---|---|---|
| Medallion "errors are signal" | repeated as a Medallion principle (folklore risk) | **Finding #4: explicitly NOT supported by any disclosed spec — error-driven learning is supported independently by proper-loss math, don't attribute it to Medallion** | YOUR report is more honest — I must stop attributing that line to Medallion |
| ASMR (Android Smart Message Ranking) | flagged [U] | **Finding #25: "Do not cite ASMR as established"** — same conclusion, independent | consistent |
| Quantization | bare values | **(x, o, r) triples: value + observation mask + reliability; unknown = (0.5, 0, 0) — never encode unknown as safe** | YOUR report is strictly better — missing audio ≠ evidence of safety |
| Trust | raw feature | **beta-binomial shrinkage** `(a_T+n_good)/(a_T+b_T+n_good+n_bad)` | better (sparse-history safe) |
| Scam model | Bayesian weak-signal combination | **calibrated sigmoid WITH interaction term** `z_S^T M_S z_S` (pressure×domain-mismatch) | better — captures the interactions my P1-11 gate found empirically |
| Fusion | plain feature stack | **covariance-aware factor layer** — correlated cues (same scam word in text+OCR+caption) must NOT multiply confidence | MY v2 HAS THIS BUG — double-counting |
| Censored feedback | s=0 → drop from loss | **survival analysis** `L_surv = -δ log h(T) - log Surv(T)` — absence is information without being mislabeled rejection | YOUR report resolves R7-vs-Medallion BETTER than my v2 |
| Urgency floor | none | **epsilon_T floor** — unknown sender doesn't auto-lose ALL urgency | my v2 had this implicit; theirs is explicit |
| Decision | binary p(engage) | **3-action utility Q(a)** = p_eng·Value − ECI − C_delay − ScamCost − FatigueCost − PromoCost + λ_up·uplift | mine was a single prob; theirs is a proper decision |
| Confidence | none | **entropy + ensemble variance + reliability product** | mine had NO confidence output — gap |
| Wrong mutes | not addressed | **doubly-robust off-policy** — only REVEALED outcomes count (user later opens/mutes/search) | correct — never invent counterfactuals |
| Objective | 5 terms | **10-term constrained objective** incl. L_surv, L_Brier, λ_DR J_DR, covariance penalty, with hard serving constraints | theirs is the complete spec |

## The 3 case studies (what they lock in for OUR design)

1. **Horvitz/Iqbal → digest is bounded deferral, not a low score** — "delivery at the
   next estimated breakpoint subject to a message-specific maximum delay." Our
   digest tier IS this. Verified: `ECI(a,E)=Σ_c P(c|E) C_int(a,c)`.
2. **Graham/Ma/EigenTrust → content and identity must stay SEPARATE intermediates.**
   "Verification raises trust; it does not set scam probability to zero." Our
   verified-business gate already does this correctly. Credential pressure +
   identity mismatch is the top interaction (matches our P1-11 finding).
3. **Gmail vs Meta → two engagement targets**: P(act) first, causal uplift only
   where identifiable. We have the P(act) data (message_events); uplift needs
   experiments we don't have — use P(act) only, honestly.

## Actionable delta for nn_layer_v2 (upgrades worth building)

P0 (correctness bugs in my v2):
1. **Missingness masks (x,o,r)** — media/OCR/ASR unknown ≠ safe. Directly fixes
   the "empty transcript flag" gap from the failure audit too.
2. **Covariance-aware fusion / double-count audit** — the correlation-stress
   test (same scam cue in text+OCR must not double confidence). My v2 stacks
   features; a repeated cue inflates p. Need factor layer or at minimum a
   correlation stress TEST.
3. **Survival-based censoring** instead of s=0 drop — L_surv term.

P1 (design upgrades):
4. **Beta-binomial shrinkage** for trust/reciprocity/sender-history (sparse data).
5. **Scam interaction term** z^T M z (pressure × domain-mismatch) — formalizes
   our empirical P1-11 gate.
6. **3-action Q(a) utility** with ECI/delay/scam/fatigue/promo cost terms +
   confidence output (entropy×ensemble-var×reliability).
7. **epsilon_T urgency floor** — explicit.

P2 (verification):
8. Add their 12 falsification tests where data supports (temporal replay ✓,
   calibration ✓, relation ablation ✓ (done), correlation stress (new),
   poisoning test (new), wrong-mute audit (new)).

## What NOT to change (report agrees with our architecture)

- Deterministic safety mask OUTSIDE the learned ranker (their §5 — same as our B3.1)
- Safety first, engagement second; engagement must never reward a scam
- Calibrated probabilities over raw scores (we do this in calibration.py)
- Honest framing: don't attribute "errors are information" to Medallion (their #4)
- Don't cite ASMR as established (their #25)

## Verdict

Your report is the authoritative spec for the router math. It corrects 2 of my
claims (Medallion attribution, ASMR), exposes 2 real bugs in my v2 (no
missingness masks, no double-count protection), and upgrades the design in 5
substantive ways (survival censoring, Q(a) utility, shrinkage, interaction
term, confidence). Next step: v2.1 implementing P0+P1, with the 12-test
verification plan.
