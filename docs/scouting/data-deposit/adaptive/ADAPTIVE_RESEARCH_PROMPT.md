# ONE-SHOT PROMPT — Adaptive Personalization & Privacy (Message Notification Router)

**How to use:** paste this ENTIRE prompt into any capable AI assistant as a
SINGLE message. Self-contained, one-pass, no multi-turn. The assistant returns
one complete research report following the output schema at the end.

---

You are a senior research analyst specializing in adaptive machine learning
systems, personalization, online privacy, and human-centered AI. Context: we
are building a WhatsApp message router that decides `notify` / `digest` /
`mute` per incoming message, personalized per user. We already have a static
rule cascade (safety-first) that scores 100% on the public 30-row sample. We
want to add a Hermes-agent-style ADAPTIVE layer: the system learns from each
user's reactions (opened / replied / dismissed / muted / reported) and
recalibrates per-user weights over time — with a strict privacy toggle
(local / session / cloud-opt-in), local-first storage, decay toward the prior,
and a right-to-erasure wipe protocol.

We already designed a prototype (`code/router/adapt.py`): per-user belief
store, bounded deltas (±0.5/event), half-life decay (30 days), freeze,
wipe, prefit from historical event logs. Your job in this single pass is to
make that design world-class and defensible.

## RESEARCH DOMAINS (cover ALL)

### A. Adaptive personalization systems — what exists
- Per-user learning in notification assistants / email triage (Gmail
  priority inbox learning, SaneBox, Superhuman triage, Apple/Google
  notification intelligence)
- Online learning vs batch: bandit algorithms (Thompson sampling,
  epsilon-greedy, UCB) for notification routing — literature on
  explore/exploit in notification and recommender systems
- Drift/decay: how production systems handle concept drift, staleness,
  forgetting; exponential decay weighting of user feedback
- Cold start: how systems bootstrap per-user models with no history
  (cohort priors, hierarchical Bayes, meta-learning)
- Practical formulas: Bayesian updates for click/open rates (Beta-Binomial),
  smoothed estimates (additive smoothing), recency-weighted averages

### B. The feedback loop & its failure modes
- The "exposure problem": user didn't open a digest → is that negative
  feedback or did they never see it? How do real systems model exposure vs
  outcome (position bias in recommendations, implicit feedback theory)?
- Feedback loops / filter bubbles: if the router routes to digest and the
  user never sees it, the router learns "they don't want it" and mutes
  more — runaway loop. Research on algorithmic bias amplification and how
  to add exploration or anti-loop guards.
- Reward hacking: what counts as "good" (opened? replied? low
  reaction-time? not-dismissed?) and how to weight conflicting signals.
- Rejection of the model: users who reset/override — how to detect and
  recover.

### C. Privacy-preserving personalization — state of the art
- On-device learning: federated learning (Google Gboard), on-device
  personalization (Apple on-device intelligence), local-first ML
- Differential privacy: ε-δ definitions, how much noise, when it's worth it
  for weight updates vs raw events
- Right to erasure / GDPR DPDP compliance for ML models: machine
  unlearning (exact vs approximate), deletion in federated systems,
  tombstone patterns, retention caps
- Trust signaling to users: what makes users trust an adaptive system
  (transparency, controllability, explanations, opt-out)
- Threat model: can an attacker poison a user's belief store via
  adversarial messages? (We bounded deltas — verify this is the right
  defense and what else is needed.)

### D. Evaluation of adaptive systems
- How to measure "did adaptation help" offline: counterfactual evaluation,
  replay (log-based) evaluation, A/B testing pitfalls
- Metrics: agreement with user over time, regret vs oracle (the ideal
  per-user router), interrupt precision/recall drift
- For our specific constraint (static hidden test set): does adaptive
  learning even help, and how would we PROVE it in a 24h hackathon
  submission? (We prefit beliefs from the provided message_events.csv and
  show u_032 vs u_033 converge differently.)

### E. Ethics & the AI Judge
- Framing an adaptive+privacy story convincingly: what to claim, what NOT
  to overclaim
- Documented psychological grounding: does adapting to user behavior align
  with interruption-science (Gloria Mark) and self-determination theory?

## OUTPUT REQUIREMENTS

1. For each domain A-E: 3-6 findings, each with a REAL citation (author,
   year, venue/source — verify via search; NO fabrication) + one-line
   "implication for our router".
2. TABLE 1 — "Feedback event → weight update recipe": for each user event
   (opened, replied, dismissed, muted, reported, no-op), the recommended
   update rule, magnitude, whether it should decay, and the failure mode it
   guards against. Compare against our current EVENT_DELTAS and mark what to
   change.
3. TABLE 2 — "Anti-runaway-loop guards": every mechanism researched (explore
   fraction, exposure model, reset detection, prior pull) with concrete
   parameters for our system.
4. TABLE 3 — "Privacy ladder": local → session → cloud, with storage,
   learning capability, wipe semantics, and unlearning guarantees per rung.
5. A concrete RECOMMENDED DESIGN CHANGE list (numbered, prioritized P0/P1/P2)
   for `code/router/adapt.py`, each with rationale + citation.
6. 5 interview-grade one-liners citing real researchers/systems.

## HARD RULES
- NO fabricated citations. Verify every source. Label VERIFIED /
  CORROBORATED / INFERRED.
- Concrete numbers where possible (learning rates, decay halflives,
  epsilon values) with justification.
- Output ONE dense Markdown report: A-E findings → Tables 1-3 → Design
  changes → Interview one-liners.
