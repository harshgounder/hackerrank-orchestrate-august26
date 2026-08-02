# DEEP ANALYSIS — Prompt-12 research (Quality-Weighted Behavioral Modeling)

Analyzed 2026-08-02 14:00 IST. 629 lines / 277 refs, read in full to EOF.

===

## What it corrects in MY implementations (2 real corrections + 3 reframes)

### C1 — [REAL] Dark-Triad scorer over-reaches (rank 15/15, 2/10 value)
Your report's "Detect Tactics, Not Personalities" is a direct hit on my
`code/router/darktriad.py`: SD3 is a 27-item self-report, NOT a validated
single-message classifier; inferring "Machiavellian sender" from one WhatsApp
message exceeds the evidence. **Fix: reframe the module as manipulation-TACTIC
detection** (urgency, authority, scarcity, social proof, credential request,
threat, reward, unity — the Cialdini seven + credential asks), never a
personality label. The lexicons I wrote are mostly tactic-phrases anyway.

### C2 — [REAL] DQS "0.70 degraded" presented as a standard
Your finding: no production stack (TFDV/Deequ/GX/whylogs/Evidently) has a
universal 0.70 cutoff; `mostly`/comparators/drift-thresholds have different
meanings. **Fix: relabel 0.70 as an internal action boundary, keep all
components observable (already done), shadow-test before any routing impact.**

### R1 — [REF] Cialdini: urgency is NOT an 8th principle
Your report: urgency encodes separately (as scarcity/distraction
operationalization). My `cialdini.py` must not present urgency as a Cialdini
principle — it's an orthogonal pressure feature. Fix: verify the module's
principle list = exactly the official seven; urgency stays a separate feature.

### R2 — [REF] Sender profile = tactic posterior, not archetype
Replace "archetype identity" with an auditable sender-state vector: tactic
frequencies, recent anomalies, relationship verification, source reliability,
uncertainty. Archetype names = internal design vocabulary only.

### R3 — [REF] 0.70 + "no direct CTR weighting precedent"
Your report: no public production model multiplies features by one composite
DQS; the correct analogues are Snorkel/Dawid-Skene/truth-discovery (learn
source reliability, fuse with uncertainty). My `dqs.py` already fuses via
reliability-weighted log-odds (the right pattern) — document the distinction.

## What it CONFIRMS (already implemented)
- **(x,o,r) triples** — my features/nn_layer_v3.1: x=value, o=observation
  mask, r=reliability ✓
- **Beta-binomial shrinkage with kappa fallback** — my `fit_hyperprior`
  (MOM + kappa=10) matches the report's `E[p|data] = λ(y/n) + (1-λ)μ_c` ✓
- **Hard DND/safety gates BEFORE learning** — my cascade (risk first,
  urgency, then channels) ✓
- **Partial pooling for cold start** — category/cohort priors ✓
- **Censored feedback** — nn_layer_v3.1 s_m gate ✓

## What it ADDS (new work items, ranked by the report's table)
| # | Item | Report rank | Action |
|---|---|---|---|
| 1 | Contract-first quality gates (schema/PIT/privacy/impossible-value → quarantine BEFORE scoring) | 10/10 | NEW: `contracts.py` — cheap per-event checks |
| 2 | Category-specific beta-binomial priors (not one global prior) | 10/10 | NEW: fit per category on history |
| 3 | Reliability-aware evidence fusion (Snorkel-style learned source weights) | 9/10 | PARTIAL: dqs.py has static weights; add learned confusion later |
| 4 | Interpretable request-pressure feature `I(imperative)·I(credential/PII)` | 8/10 | NEW: features.py |
| 5 | 1PL engagement decomposition (θ_u − b_m) | 7/10 | DEFER: needs identifiability test + repeated exposure |
| 6 | Contextual mixed-effects model | 9/10 | DEFER: production workhorse, offline-first |
| 7 | Micro-randomized policy learning | 7/10 | DEFER: needs live deployment |

## Decision-ready summary
The minimum viable architecture the report prescribes is EXACTLY what we
built: `contracts → (x,o,r) evidence → hierarchical prediction → hard policy
gates → notify/digest/mute`. The 3 fixes (Dark-Triad→tactics, DQS-0.70
relabel, Cialdini-7-exact) are cheap and correct; the 2 high-value additions
(contract gates, category priors) are next.
