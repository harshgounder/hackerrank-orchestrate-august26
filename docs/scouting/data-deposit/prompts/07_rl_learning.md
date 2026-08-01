# 07_RL_LEARNING_PROMPT

You are a machine-learning research analyst. A team is building an AI "message
notification router" (WhatsApp): every incoming message (text / image / voice
note) is routed to notify / digest / mute, personalized per user, with scam and
urgency detection. We already have: a static safety-first rule cascade (100%
on the public sample), a per-user heuristic weight store (`adapt.py`), and a
privacy protocol (local-first, opt-in, wipe-right). We want to upgrade the
learning layer to something principled.

Research and report on the following, with real citations (URLs) and
VERIFIED/CORROBORATED/INFERRED labels on every claim — no fabrication:

1. **Contextual bandits for notification routing**: how multi-armed bandit /
   contextual bandit methods (LinUCB, Thompson sampling, nonparametric
   variants) are used for routing, personalization, and notification
   scheduling. Find production case studies (Amazon customer-service routing,
   Google, Meta, notification scheduling startups). For each: formulation
   (arms/context/reward), eligibility/safety constraints, cold-start handling,
   and results.

2. **Interruption-cost reinforcement learning**: Horvitz's expected-value-of-
   interruption work and successors — how the cost of interrupting a user is
   modeled and traded off against message value. Find the exact equations if
   possible. How would you frame notify/digest/mute as an MDP or bandit with
   interruption cost as reward shaping?

3. **Cost-sensitive classification with asymmetric errors**: methods for when
   false negatives (missed emergencies) and false positives (unwanted
   interruptions) have very different costs — Neyman-Pearson classification,
   cost-sensitive learning, threshold optimization. Give a concrete recipe for
   setting the digest-vs-notify threshold to bound the missed-emergency rate.

4. **Calibrated abstention / learning to defer**: selective prediction,
   rejection learning, deferral — how models abstain when uncertain and what
   the theory guarantees. Map to "low confidence → digest (reversible) not
   mute (irreversible)".

5. **Online learning from logged feedback**: off-policy evaluation (importance
   sampling), learning from implicit signals (opens, replies, dismissals,
   mutes, reports) without explicit labels. Gmail Priority Inbox (per-user
   P(act) models), Meta/Apple notification learning. How to train an
   "action-probability" model per user from behavioral events only.

6. **Bandits for notification timing/delivery**: delivery-time optimization,
   quiet hours, digest batching as a bandit problem.

7. **Evaluation protocols**: how to measure a personalized router offline
   (counterfactual eval, replay) and online (A/B, bandit regret) when the
   ground truth is user behavior, not labels.

Deliverables:
- A 6-section markdown report (one per topic), dense, with real URLs.
- A final "recommended architecture" section: exactly how we should rebuild
  our learning layer (contextual bandit + eligibility control + cost-aware
  threshold + abstention) with a step-by-step migration path from our current
  heuristic weights, including cold-start and privacy constraints.
- A "top 10 papers" list with one-line why-it-matters each.
- 3 interview-grade one-liners ("our learning layer is X because Y, per Z").
