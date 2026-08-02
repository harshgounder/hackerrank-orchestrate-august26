# 12_STREAM2_OLD_PROJECT_INTEGRATION.md

You are a behavioral-quant research analyst. Context: we are integrating
qualities from the user's OLD projects into our WhatsApp notification router
(HackerRank Orchestrate Aug 2026: text/image/voice → notify/digest/mute,
per-user). The old projects (in `oldprojectsthatcanbereferencedhere/`):

1. **crypto-forecasting** (18 files, phoenix v3.5→v8 lineage + Multi-Modal
   Probabilistic Forecasting System 2.0, 689L) — the quantize-everything /
   relate-everything-in-equations / even-wrong-info-is-signal methodology
   (Medallion-style). Key applicable pieces we identified: **DQS data-quality
   scoring** (completeness/staleness/consistency/cross-source agreement,
   geometric mean, <0.70 = degraded feature), **PIT feature store** (strict
   event_timestamp < as_of_timestamp — we already enforce this), failure-mode
   hierarchy with bounded forward-fill, "Data Integrity Before Model
   Complexity".
2. **human deposition** (30KB doc) — 10-dimension/102-quality character
   typology + 8 cross-dimensional archetypes (Wounded Healer, Brilliant
   Destroyer, Hungry Ghost, Benevolent Machiavel...). Applicable: **Dark-
   dimension sender profiling** (Machiavellianism/Narcissism → scam
   manipulation patterns), archetype-based sender modeling.
3. **adaptive life intelligence (NEXUS)** (1649L) — Bayesian IRT skill
   updates with population priors (θ_prior ~ N(pop_mean, pop_var); sparse-
   data borrowing), skill decay curves, pairwise correlation matrix, context-
   entanglement (never model user in isolation).
4. **artificial human character dev plan** (7 paras) — diary→skills/habits/
   talent tracking; effort-vs-latent-aptitude distinction; environment
   entanglement.

RESEARCH QUESTIONS (all with real URLs, V/C/U tags):

PART A — DATA QUALITY SCORING (the highest-priority integration):
1. Real implementations of data-quality scoring for ML pipelines: how do
   production systems (Google TFX Data Validation, Great Expectations,
   Deequ, whylogs, Evidently) compute completeness/staleness/consistency/
   cross-source agreement? What are the actual formulas (not marketing)?
2. How should a "reliability" score differ from "completeness"? (missingness
   vs untrustworthiness — the user's math research proposed (x,o,r) triples).
3. DQS thresholds in practice: what's the standard degraded-feature cutoff?
   How do systems handle degraded features (drop / downweight / flag)?
4. Any real system that routes on data-quality-weighted signals (ad-tech
   CTR prediction, fraud detection) — how do they weight low-quality inputs?

PART B — DARK-TRIAD SENDER PROFILING (scam manipulation):
5. The Dark Triad (Machiavellianism, Narcissism, Psychopathy) in online
   scam texts: measurable linguistic markers? (urgency-fabrication,
   authority-claiming, scarcity, social-proof, reciprocity pressure).
6. Cialdini's 7 persuasion principles quantified in text: is there published
   work scoring persuasion tactics in messages? (urgency, authority, social
   proof, scarcity, liking, consistency, unity).
7. Real scam-detection features beyond URLs: linguistic pressure scoring,
   request-grammar detection (imperative + credential noun), emotional
   contagion markers. What's published?

PART C — SPARSE-DATA PER-USER MODELS:
8. Hierarchical Bayesian / empirical-Bayes shrinkage for per-user models
   with sparse data: concrete formulas (partial pooling, Stein shrinkage,
   beta-binomial with population prior). When does shrinkage beat per-user
   MLE?
9. IRT (Item Response Theory) for engagement: can a 1PL/2PL IRT model score
   "user ability to engage" × "message difficulty" × "sender discrimination"
   like NEXUS scores skills? Published examples in non-education domains?
10. Population priors for engagement rates: published base rates for
    notification open/click/dismiss per message category?

PART D — CONTEXT ENTANGLEMENT:
11. How should environmental context (time, DND, group dynamics, relationship
    codes) enter a per-user model without overfitting? Published hierarchical
    or mixed-effects models for notification/attention?

DELIVERABLE: write
docs/scouting/data-deposit/stream2/OLD_PROJECT_INTEGRATION_RESEARCH.md
with every claim tagged V/C/U + URL, explicit equations where they exist,
and a final "directly applicable to our router" table ranking each finding
by integration value (1-10) + implementation sketch. Minimum 25 URLs. Use
the search/extract tools — do NOT write from memory. Append a dated log
entry to ~/hackerrank_orchestrate_august26/log.txt.
