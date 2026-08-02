# 09_NEURAL_ROUTER_MATH_RESEARCH.md

You are a mathematical-modeling research analyst. The goal: design the
**mathematical core** of a personalized notification router that fuses human
psychology × urgency × scam-risk × engagement into ONE interrelated system of
equations — the way Renaissance's Medallion fund treated ALL data (including
noise and errors) as signal. The system routes WhatsApp messages to
notify/digest/mute for each user.

This is a RESEARCH + MATH-DESIGN task. You produce (a) verified evidence about
how prior systems did the math, and (b) a concrete mathematical framework we
can implement.

## WORKING TOOLS
- Parallel.ai search API: 4 live keys, lines 5-8 of ~/Desktop/parallel spams.
  POST https://api.parallel.ai/v1/search with {"search_queries": ["query"]},
  header "Authorization: Bearer <key>". Results under .results[].url/title/excerpts.
  Rotate keys on failure (insufficient_credit → next key).
- Parallel extract: POST https://api.parallel.ai/v1/extract {"urls":["..."]} → results[].excerpts.
- rivalsearch MCP tools: web_search, social_search, github_search (no auth).
- Firecrawl/web_extract is BROKEN (billing) — do not use.
- If a search fails after key rotation, note it UNVERIFIED rather than inventing.

## PART A — EVIDENCE: HOW THE MATH WAS ACTUALLY DONE (25-45 verified findings)

Research and document, with equations where available and real URLs, how each
of these did its math:

1. **Renaissance Technologies / Medallion** (Jim Simons): the folklore + any
   published accounts (Gregory Zuckerman's "The Man Who Solved the Market",
   interviews, Simons Foundation materials). Specifically: how they treated
   ALL data as signal; quantization of raw data; harvesting weak correlations
   across hundreds of signals; the idea that WRONG predictions are information
   (error-driven adaptation); how they combined heterogeneous signals into one
   model (linear + nonlinear, factor models, signal fusion). Get the actual
   documented principles, not hype.

2. **Interruption science math** (Microsoft Research — Eric Horvitz, Shamsi
   Iqbal, Paul Koch; CMU — Anind Dey, James Fogarty; 1999-2015 era):
   Expected Cost of Interruption (ECI), the cost-vs-value tradeoff equation,
   bounded deferral, alert minimization. Find the actual formulas and
   published results.

3. **Urgency & attention economics math**: how urgency is modeled
   mathematically (deadline models, queueing theory for interruptions,
   "attention as resource" models), and the psychology→math mapping of
   urgency (Kahneman/Tversky prospect theory applied to urgency perception,
   dual-system fast/slow).

4. **Spam/scam detection math**: Bayesian spam filtering (Paul Graham's A
   Plan for Spam, the naive-Bayes probability equations), logistic regression
   features for phishing (browser-based heuristics, URL/lexical features),
   ensemble/threat-scoring math (CVSS v4 severity scoring formula),
   trust/authority scoring math. How probability scores combine multiple
   weak signals.

5. **Engagement prediction math**: Gmail Priority Inbox (P(user acts |
   message) — the actual logistic-regression formulation, per-user vs global
   features), Meta push-delivery optimization (their published/briefed
   approach), Android Smart Message Ranking (ASMR — on-device ranking math),
   contextual bandits (LinUCB, Thompson sampling) for notifications,
   multi-armed bandit applications to content selection.

6. **Multi-modal fusion math**: how text+image+voice signals are combined in
   equations — weighted evidence combination, Dempster-Shafer theory,
   Bayesian fusion, log-odds aggregation, confidence-weighted ensembling.
   What the failure modes are (double-counting, correlated signals).

7. **The "everything is interrelated" methodology**: correlation/covariance
   structure, factor analysis, PCA, copulas, information theory (mutual
   information) applied to combining signals; the math of learning from
   NEGATIVE evidence (Bayesian updating with negative observations,
   importance sampling, the log-loss view of "errors are information").

## PART B — SYNTHESIS: THE INTERRELATED MATH FRAMEWORK (the deliverable)

Design a concrete mathematical framework for OUR router, with every step as
an explicit equation. The system routes each message m for user u to
action a ∈ {notify, digest, mute} + a message-type label. Design:

1. **Quantization scheme**: a spec that maps every qualitative construct
   (psychology: urgency, trust, reciprocity, interruption-cost; content:
   scam-risk, credential-pressure, promo-ness; identity: verified, domain-
   match, relationship-code, sender-history; context: time-of-day, DND,
   burst) into bounded numeric features with justification for each scale.

2. **The interrelation equations**: ONE coherent system of equations showing
   how these features relate to each other (e.g. urgency is modulated by
   trust: effective_urgency = f(raw_urgency, trust); scam-risk modulates
   urgency downward; engagement-history modulates promo tolerance). Every
   relation must be justified by Part A evidence. Negative/censored evidence
   must appear explicitly (e.g. "no reply within window" as an observation,
   not an absence).

3. **The decision function**: the math that maps the interrelated feature
   vector to notify/digest/mute with a calibrated confidence — whether that
   is a linear score, logistic, MLP, or hybrid (deterministic safety mask +
   learned re-rank). Give the exact objective function for learning, with
   terms for: engagement likelihood, safety (never-notify-scam), cost of
   interruption (Horvitz-style), and calibration.

4. **Uncertainty + the negative-information principle**: how the model
   represents what it doesn't know (entropy/confidence), how it learns from
   wrong predictions (what the loss says about a wrong mute), and how
   censored/absent feedback is treated mathematically (R7's "no-op is 0.00,
   not negative" vs the Medallion "absence is signal" — resolve the
   tension explicitly with math).

5. **Verification plan**: how to test this math is working (temporal-split
   replay, calibration curves, ablation of each relation, poisoning test).

## OUTPUT
Write the full report to
/home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/neural-math/MATH_FRAMEWORK.md
(create the dir). Also append a log entry to
/home/liebert511/hackerrank_orchestrate_august26/log.txt (date prefix
2026-08-02). Every claim V/C/U tagged with URL. Equations in LaTeX/plaintext.
Minimum 25 real URLs. Separate VERIFIED from INFERRED at the end.
Use the tools — do not write from memory.
