# 11_NN_V2_BUILD_RESEARCH.md

You are a behavioral-quant research analyst. Context: we are rebuilding a
neural engagement layer for a WhatsApp notification router (text/image/voice
→ notify/digest/mute, per-user). The layer implements an "interrelated math"
framework: quantize psychology × urgency × scam-risk × engagement × identity
into bounded features, relate them in explicit equations (trust-modulated
urgency, prospect-theory perception, scam-modulated urgency, promo tolerance,
Horvitz ECI, censored-feedback gate), then a numpy MLP learns P(engage) with
a safety-constrained objective. The math framework (already researched,
VERIFIED) is at docs/scouting/data-deposit/neural-math/MATH_FRAMEWORK.md —
READ IT FIRST. Your job: research the CONSTANTS and IMPLEMENTATION GAPS the
framework flagged as [INFERRED], so the builder has real numbers and real
methods instead of guesses.

PART A — PROSPECT-THEORY PARAMETERS (the urgency→perception mapping):
Research the canonical K&T/Tversky-Kahneman value-function parameters
(α, γ, λ). What are the accepted values from the 1992 Tversky-Kahneman
estimation (usually α=γ=0.88, λ=2.25)? How were they estimated (lottery
experiments)? What are the sensitivity ranges reported in replications?
How should urgency/deadline pressure map onto this (time-pressure → risk
seeking — cite the OBHDP 2012 finding)? Give explicit recommended values
for our router's u_perceived = u^γ / (u^γ + λ·(1-u)^γ) with justification.

PART B — ECI WITHOUT SENSORS (Horvitz cost in OUR data): The framework's
ECI = Σ_j p(A_j|E)·u(D_i,A_j) assumes attention-state probabilities from
sensory streams. We have NO sensors — only message metadata (created_at
hour, group vs personal vs business, DND window, user engagement rates,
message type). Research how deployed systems approximate interruption cost
without sensors: time-of-day interruptibility curves (what do studies say
about attention/availability by hour? any canonical curves for office vs
personal?), do-not-disturb/window logic, the cost of different message types
(urgent vs promo vs personal) if studied. Deliver: a table of
[hour_of_day → relative interruption cost] we can adopt, with sources.

PART C — ENGAGEMENT-RATE PRIORS + SHRINKAGE: Our per-user engagement base
rates are noisy (some users have 5-15 history events). Research empirical
Bayes / hierarchical shrinkage for per-user rates (James-Stein, beta-binomial
conjugate with global prior — what prior α0, β0 from population rates?).
Also: what are published baseline engagement rates for notifications
(open rates, tap rates for messaging apps if any — industry benchmarks)?
Deliver: recommended global prior construction from our own 40-user
population + shrinkage formula, with sources.

PART D — LEARNING-OBJECTIVE CONSTANTS: The framework's loss is
L = L_engage + λ_s·L_safety + λ_i·L_interrupt + λ_c·L_calib + λ_r·R(w).
Research how to choose the λ weights: any published practice for
safety-constrained learning (Meta's Thompson-sampling-with-safety, Neyman-
Pearson thresholds, constrained MDP Lagrangian multipliers)? Recommended
starting λ values and an ablation order to validate them. Also: how should
the safety term look for our case (scam-ask must be unmuteable — a hard
mask vs a soft hinge penalty)? Cite the sources that justify your choice.

PART E — VERIFICATION METHODS (brief): For our B5 plan (temporal replay,
calibration curves/ECE, per-relation ablation, poisoning test, IPS off-policy
eval) — for each, the standard implementation + acceptance criterion from
literature (e.g., what ECE threshold is "well calibrated", how to structure
an ablation to attribute value per equation, how to test poisoning
resistance of a logistic/MLP weight update). Cite sources.

OUTPUT: write to
docs/scouting/data-deposit/neural-math/CONSTANTS_RESEARCH.md
(create dir if needed). Every claim tagged VERIFIED/CORROBORATED/UNVERIFIED
with URL. Minimum 20 real URLs. Append a dated log entry to
~/hackerrank_orchestrate_august26/log.txt (prefix 2026-08-02).
Use search/extract tools (Parallel keys lines 5-8 of ~/Desktop/parallel spams
via POST https://api.parallel.ai/v1/search {"search_queries":[...]}; rivalsearch
MCP; firecrawl/web_extract BROKEN — do not use). No fabrication.
