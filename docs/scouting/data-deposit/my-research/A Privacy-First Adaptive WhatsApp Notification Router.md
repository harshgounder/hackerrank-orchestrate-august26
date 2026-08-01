# A Privacy-First Adaptive WhatsApp Notification Router

## Executive Summary

- **Keep Safety Static, Personalize The Margin**: Gmail Priority Inbox demonstrates that importance is personal and can be learned from user actions, but notification mistakes can have asymmetric costs -> retain the current safety-first cascade as an immutable envelope and let adaptation change only noncritical `notify` versus `digest` decisions.
- **Treat Silence As Missing Data**: implicit-feedback research shows that a missing action can mean rejection or non-exposure, while ranking research documents position bias -> give `no-op` a **0.00** update unless presentation is known, and even then do not treat it as an explicit preference.
- **Replace Raw Deltas With Confidence-Weighted Evidence**: a reply is stronger evidence than an open, while mute and report are explicit scoped commands -> use proposed soft deltas from **+0.05 to +0.20**, but move mute/report into persistent sender, thread, or class policy state.
- **Retain The 30-Day Half-Life, Not For Every Signal**: concept-drift research supports forgetting stale behavior, but an explicit mute is a command rather than a transient observation -> decay soft evidence toward the prior with the existing **30-day half-life** and preserve hard preferences until the user reverses or resets them.
- **Explore Only Inside A Safety Envelope**: contextual bandits need exploration to learn, yet random notification can itself impose harm -> start with an **INFERRED 2%** exploration rate on uncertain, non-safety traffic, cap it at **one event per user per day**, and never explore into `mute` or override an urgent rule.
- **Local-First Makes Erasure Credible**: Apple documents the privacy value of on-device processing, while GDPR Article 17 and India's DPDP Act require erasure in applicable circumstances -> make local mode the default, session mode ephemeral, and cloud learning explicit opt-in with processor deletion and backup-expiry procedures.
- **Differential Privacy Is For Shared Learning, Not A Tiny Local Store**: Google reports more than 20 differentially private Gboard language models with `rho-zCDP` values from **0.2 to 2** -> do not add utility-destroying noise to one user's local updates; apply formally accounted privacy only if statistics cross users or leave the device.
- **Bounded Deltas Are Necessary But Insufficient**: clipping limits one update, but an attacker can send many messages and accumulate influence -> add authenticated event provenance, idempotency, sender/category rate caps, quarantine for reports, and a cumulative **+/-0.5 per sender-category per day** cap.
- **A Static Hidden Test Cannot Prove Adaptation**: a one-shot test has no temporal treatment, exposure, or response loop -> preserve the static router's hidden-test behavior and prove adaptation separately with chronological, predict-then-update replay for `u_032` and `u_033`, without claiming convergence until the supplied event log actually shows it.

All numeric router parameters proposed below are labeled **INFERRED** unless a source specifically establishes the number. They are defensible starting points for a hackathon prototype, not universally optimal constants.

## A. Per-User Learning Without Replacing the Safety Cascade

### 1. VERIFIED - Gmail shows why importance needs a per-user model

Aberdeen, Pacovsky, and Slater's 2010 Google Research paper describes Gmail Priority Inbox as predicting the probability that a user will act on a message. It combines global learning with a frequently updated per-user model because email importance is highly personal [a_per_user_learning_without_replacing_the_safety_cascade[0]] [12]. This is a close production analogue for message routing: sender, thread, prior actions, and user-specific behavior can be more informative than one universal weight vector.

**Case study.** Gmail did not discard general knowledge when personalization began. It used global information as a starting point and then incorporated individual behavior, an architecture that avoids both cold-start paralysis and immediate overfitting. Its online update design also illustrates why a compact sufficient-statistic store is more practical than repeatedly batch-training over all raw mail.

For this router, the static cascade should remain the source of safety constraints. The adaptive model should produce a bounded correction to a noncritical base score, for example `final_score = base_score + clamp(personal_delta, -margin, +margin)`, rather than learning permission to bypass fraud, abuse, emergency, or user-authored mute rules.

**Implication for our router:** use a global or cohort prior plus a per-user correction, but never let personalization override the safety envelope.

### 2. VERIFIED - Beta-Binomial updating supplies a transparent cold-start formula

For Bernoulli evidence, a `Beta(alpha0, beta0)` prior and `s` positive plus `f` negative observations produce `Beta(alpha0+s, beta0+f)`. The posterior mean is `(alpha0+s)/(alpha0+beta0+s+f)`, explicitly shrinking sparse users toward the prior [a_per_user_learning_without_replacing_the_safety_cascade[1]] [52].

The router should maintain separate sufficient statistics for interpretable targets such as `P(reply within horizon | notified, exposed, context)` and `P(dismiss | notified, presented, context)`. It should not collapse open, reply, dismiss, mute, and report into one undifferentiated success counter. An **INFERRED** prior effective sample size of 8, fitted from a privacy-safe cohort, is a reasonable prototype default; a uniform `Beta(1,1)` fallback is preferable where no legitimate cohort exists.

**Implication for our router:** bootstrap from a conservative prior and let personal evidence dominate only after the effective sample size grows.

### 3. CORROBORATED - online learning handles drift; batch prefit handles initialization

Gama et al.'s 2014 ACM Computing Surveys review defines concept drift as a change in the data-generating relationship over time and distinguishes abrupt, gradual, incremental, and recurring change [a_per_user_learning_without_replacing_the_safety_cascade[2]] [1]. Batch prefit is useful for initialization and reproducibility, while predict-then-update online learning is necessary for behavior that changes after deployment.

The existing half-life can be implemented exactly as `w(t) = w_prior + (w_last - w_prior) * 2^(-age_days/30)`. This is a design choice, not a literature-derived optimum. It means an unsupported soft deviation is halved after 30 days and continues toward, rather than past, its prior.

**Implication for our router:** retain chronological prefit, then update online and decay soft evidence toward its prior; do not shuffle event logs.

### 4. VERIFIED - Thompson sampling, epsilon-greedy, and UCB solve different exploration problems

Li, Chu, Langford, and Schapire framed personalized recommendation as a contextual-bandit problem at WWW 2010 A Contextual-Bandit Approach to Personalized News Article Recommendation. Epsilon-greedy explores at a fixed rate and is simple but wastes trials on clearly inferior actions. UCB chooses actions using optimistic confidence bounds but can behave aggressively when uncertainty is large. Thompson sampling draws from a posterior and naturally reduces exploration as evidence accumulates.

None of these algorithms makes notification exploration harmless. Their reward is also only as valid as the exposure and outcome instrumentation. For a 24-hour prototype, deterministic soft updates plus a tiny randomized tie-breaker are easier to audit than a full bandit. Thompson sampling is a P2 option after propensities and outcome windows exist.

**Implication for our router:** implement auditable constrained exploration first; defer a full contextual bandit until rewards and exposure are trustworthy.

### 5. CORROBORATED - commercial products support the pattern but not the claimed effect size

SaneBox describes classifying email using past interaction and user corrections, while Superhuman's Split Inbox exposes explicit user-controlled triage categories [a_per_user_learning_without_replacing_the_safety_cascade[3]] [124] [a_per_user_learning_without_replacing_the_safety_cascade[4]] [125]. Apple's privacy documentation presents on-device processing as a way to personalize without routinely exposing data to a server [a_per_user_learning_without_replacing_the_safety_cascade[5]] [23]. These are useful architecture precedents, but their public product pages are not independent evidence that a particular update magnitude or router accuracy will generalize.

**Implication for our router:** cite these systems as precedents for learning plus control, not as proof that the prototype improves WhatsApp outcomes.

## B. Exposure-Aware Feedback Prevents Self-Reinforcing Mutes

### 1. VERIFIED - an absent action is not an observed negative preference

Hu, Koren, and Volinsky's 2008 ICDM work emphasizes that implicit-feedback events have different confidence levels and that missing observations are not equivalent to explicit dislikes [b_exposure_aware_feedback_prevents_self_reinforcing_mutes[0]] [57]. Wang et al. further model implicit feedback as dynamically missing not at random: missing entries can mix unexposed items with genuine negative preference Modeling Dynamic Missingness of Implicit Feedback for Recommendation.

A router therefore needs distinct states: `assigned`, `delivered`, `presented`, `opened`, and `acted`. A message placed in a digest but never presented supplies no evidence that the user disliked it. Even a presented no-op is ambiguous because the user may have been busy, already understood the preview, or intended to return later.

**Implication for our router:** set `no-op` to zero and condition dismiss/open interpretation on recorded presentation and a declared outcome window.

### 2. VERIFIED - position bias requires logged propensities, not guessed corrections

Wang et al.'s 2018 WSDM study shows that interaction data are biased by presentation position and uses inverse-propensity weighting to correct learning-to-rank estimates [b_exposure_aware_feedback_prevents_self_reinforcing_mutes[1]] [30]. The notification analogue is routing bias: `notify` is immediately visible, `digest` may be seen later, and `mute` creates almost no chance of an observed positive response.

Inverse-propensity weighting is valid only when the probability of the logged action is known and every evaluated action has adequate support. It cannot repair a deterministic history that never exposed an alternative.

**Implication for our router:** log the selected action and its probability on every eligible decision; do not infer propensity after the fact.

### 3. VERIFIED - a digest-to-mute feedback loop can amplify its own mistake

Mansoury et al.'s 2020 CIKM simulations show that recommender feedback loops can amplify popularity bias, reduce aggregate diversity, homogenize users, and affect minority users more strongly [b_exposure_aware_feedback_prevents_self_reinforcing_mutes[2]] [26]. A notification router has an even sharper loop: routing to digest reduces exposure; interpreting the resulting silence as rejection reduces future exposure again.

**Case study.** Suppose two equally interested users receive the same class of family messages. The router notifies one and digests the other due to a small initial score difference. The first user generates opens and replies; the second produces no event because the digest is never viewed. If no-op is negative, identical preferences diverge into opposite learned profiles. The model has learned its own treatment, not the second user's preference.

The guard is structural: no learned transition into `mute` from implicit evidence, minimum eligible exposure, prior pull, hysteresis, and scoped exploration. More data alone will not fix a policy that suppresses its own labels.

**Implication for our router:** make learned `mute` impossible without an explicit user command or static safety rule.

### 4. CORROBORATED - reward signals measure different constructs

An open measures attention, not value. A reply is stronger evidence that the message deserved engagement, but a delayed reply does not prove that immediate interruption was warranted. A dismissal can mean poor timing rather than low message importance. A mute is an explicit routing preference; a report is primarily a sender/safety signal. Pielot, Vradi, and Park's 2018 MobileHCI study of dismissed notifications reinforces that notification handling and conversion differ by notification type [b_exposure_aware_feedback_prevents_self_reinforcing_mutes[3]] [33].

Rewarding short reaction time would invite the router to maximize interruption rather than welfare. A multi-objective record should therefore retain reply, open, dismiss, override, and latency separately, with no single engagement score treated as ground truth.

**Implication for our router:** optimize constrained agreement and user control, not raw opens or fastest response time.

### 5. CORROBORATED - repeated overrides are evidence of model rejection or drift

Hariri et al.'s 2015 IJCAI work treats preference change as a detection problem followed by adaptation [b_exposure_aware_feedback_prevents_self_reinforcing_mutes[4]] [41]. Rani, Chu, and Mei's 2022 CHI study examines how levels of user control affect context-aware recommender effectiveness and understandability [b_exposure_aware_feedback_prevents_self_reinforcing_mutes[5]] [44].

An **INFERRED** practical detector is three explicit contradictions in seven days for the same belief scope. On trigger, freeze that scope, pull it halfway toward the prior, show a correction prompt, and require a new explicit choice. A global reset should clear learned beliefs without silently deleting hard safety blocks that the user did not ask to remove.

**Implication for our router:** treat overrides as high-confidence labels and repeated contradictions as a request to stop or relearn, not as noise.

## C. A Three-Rung Privacy Ladder Makes Erasure Defensible

### 1. VERIFIED - Gboard demonstrates federated, on-device learning at production scale

Hard et al. described federated training for Gboard mobile-keyboard prediction in 2018, keeping training data on devices while aggregating model updates [c_a_three_rung_privacy_ladder_makes_erasure_defensible[0]] [107]. Xu et al.'s 2023 ACL Industry Track paper reports deployment of more than 20 Gboard language models with formal differential-privacy guarantees, using DP-FTRL and privacy guarantees expressed as `rho-zCDP` from **0.2 to 2** Federated Learning of Gboard Language Models with Differential Privacy.

**Case study.** Gboard separates local examples from shared model improvement: devices train locally, while the server receives protected updates rather than raw typing data. This reduces, but does not eliminate, server-side privacy risk. Federated learning alone is not differential privacy, and secure aggregation and formal accounting address different parts of the threat model.

The proposed router is much smaller. If all personal beliefs remain on one device, federation and DP add complexity without creating a meaningful privacy benefit. They matter only if the product later learns a cross-user prior or exports aggregate telemetry.

**Implication for our router:** default to local sufficient statistics; add federation only for a clearly stated population-learning purpose.

### 2. VERIFIED - differential privacy is a release guarantee, not a noise setting

For neighboring datasets `D` and `D'`, an `(epsilon, delta)` differentially private mechanism bounds the change in any output probability by a multiplicative `exp(epsilon)` term plus `delta`. Epsilon is cumulative privacy loss and delta is a small failure probability; both require an accountant and an adjacency definition [c_a_three_rung_privacy_ladder_makes_erasure_defensible[1]] [72].

Andrew et al.'s 2021 NeurIPS paper shows that user-level DP federated learning clips each user's update and that adapting the clipping threshold to the median update norm can work across realistic tasks [c_a_three_rung_privacy_ladder_makes_erasure_defensible[2]] [69]. Clipping is a sensitivity bound; it is not DP without calibrated noise and composition accounting.

For cloud aggregate experiments, an **INFERRED** launch gate is a documented user-level accountant with a predeclared budget, for example `epsilon <= 4, delta <= 1e-6` over a 90-day window. That number is a conservative product proposal, not a value established by Gboard or NIST, and should change only after privacy and utility review.

**Implication for our router:** do not claim DP for bounded deltas; claim it only when clipping, noise, adjacency, composition, epsilon, and delta are all specified.

### 3. VERIFIED - local deletion is simple; shared-model deletion is not

GDPR Article 17 creates a right to erasure subject to stated exceptions [c_a_three_rung_privacy_ladder_makes_erasure_defensible[3]] [66]. The UK ICO explains that erasure is not absolute and that organizations must address recipients, processors, and applicable exceptions ICO Right to Erasure Guidance. India's Digital Personal Data Protection Act, 2023 provides for consent withdrawal and erasure when consent is withdrawn or the purpose is no longer served, unless retention is legally necessary [c_a_three_rung_privacy_ladder_makes_erasure_defensible[4]] [95].

These sources do not, by themselves, certify this application as compliant. The product still needs jurisdiction-specific legal analysis, identity verification, processor contracts, retention schedules, and documented exceptions.

**Implication for our router:** implement one wipe coordinator covering raw events, beliefs, derived features, caches, replicas, processors, and backup expiry, then return a deletion receipt.

### 4. VERIFIED - SISA accelerates retraining but does not make every deletion exact

Bourtoule et al.'s SISA method shards, isolates, slices, and aggregates training so deletion requires retraining only affected components. The paper reports unlearning speedups of **4.63x** on Purchase and **2.45x** on SVHN for its evaluated settings Machine Unlearning. Exact retraining without the deleted data remains the clearest reference guarantee. Approximate or certified removal needs a stated metric and proof; deleting a database row while retaining its model influence is not exact unlearning.

The simplest defensible hackathon architecture avoids the problem: cloud mode stores a per-user model but does not feed it into a shared global model. Wipe then deletes that user's state. If shared learning is later introduced, record training lineage and use exact retraining, SISA-style isolation, or a formally evaluated unlearning method.

**Implication for our router:** promise exact deletion only inside a defined storage boundary; do not call approximate influence reduction an exact wipe.

### 5. CORROBORATED - clipping does not stop repeated personalization poisoning

Blanchard et al.'s 2017 NeurIPS Krum paper and Yin et al.'s 2018 ICML work on coordinate-wise median and trimmed mean show why robust learning needs more than bounding a single contribution [c_a_three_rung_privacy_ladder_makes_erasure_defensible[5]] [115] [c_a_three_rung_privacy_ladder_makes_erasure_defensible[6]] [118]. Those papers address distributed Byzantine workers, not malicious WhatsApp senders, so applying them here is an analogy rather than direct validation.

An attacker can repeatedly send messages engineered to elicit opens or dismissals, replay event identifiers, or cause a report to change global user weights. Defenses should include signed provenance from the client UI, deduplication, per-sender/category cumulative caps, quarantine, high-risk feature isolation, and a viewable update ledger.

**Implication for our router:** keep the +/-0.5 event clip, but add cumulative influence limits and source-scoped updates before calling the store poisoning-resistant.

## D. Logged Propensities Turn A Demo Into Evidence

### 1. VERIFIED - replay is valid only for actions the logger actually sampled

Li et al.'s contextual-bandit work introduced an unbiased replay-style evaluation using randomized logged traffic A Contextual-Bandit Approach to Personalized News Article Recommendation. Replay accepts a logged event when the candidate policy chooses the same action as the logger; otherwise it cannot observe the counterfactual reward.

A deterministic production log offers little or no support for unchosen actions. Evaluating a policy that mutes where the logger always notified is not possible merely by replaying the resulting reply.

**Implication for our router:** log randomized eligible decisions and their probabilities; label unsupported counterfactuals as unavailable.

### 2. VERIFIED - IPS and doubly robust estimators trade bias against variance

Inverse propensity scoring weights an observed reward by the target-policy probability divided by the logging-policy probability. Small propensities can create extreme variance. Dudik, Langford, and Li's 2011 ICML doubly robust estimator combines a reward model with propensity weighting and is consistent when either the reward model or the logging-policy model is correct under its assumptions [d_logged_propensities_turn_a_demo_into_evidence[0]] [7]. Agarwal et al. extend logged-bandit evaluation to multiple loggers with different data quality [d_logged_propensities_turn_a_demo_into_evidence[1]] [10].

**Implication for our router:** report replay first, then clipped/self-normalized IPS and doubly robust estimates with confidence intervals only after propensities and overlap checks exist.

### 3. CORROBORATED - use metrics that separate preference, interruption, and safety

The primary metrics should be prequential agreement with explicit user choices; Brier score or log loss for calibrated event probabilities; interrupt precision and recall on defensible labels; override and reset rate; action mix; and safety-rule violations. Cumulative regret can be defined as the sum of the reward difference between an oracle action and the selected action, but the oracle must be specified and should not be silently fitted on the same data used to score the router.

Because opens and replies do not perfectly label interruption value, report each outcome separately. Include per-user distributions and worst-decile outcomes so a good population average cannot hide minority harm documented in recommender feedback loops [d_logged_propensities_turn_a_demo_into_evidence[2]] [26].

**Implication for our router:** publish a metric panel, not one engagement number.

### 4. INFERRED - a static hidden test cannot demonstrate adaptive benefit

The 30-row public sample and a similarly static hidden set can test deterministic routing logic and safety invariants. They contain no online treatment sequence, reliable exposure, or post-decision response, so they cannot identify whether adaptation helped. Changing hidden-test behavior to showcase personalization could sacrifice the existing static score without producing causal evidence.

**Implication for our router:** keep adaptation disabled or neutral for users with no prior history, preserving the static router's hidden-test contract.

### 5. INFERRED - the 24-hour proof should be a chronological, prequential case study

Use `message_events.csv` as follows:

1. Sort by `user_id`, event timestamp, and stable event ID. Never shuffle.
2. Before each event, record the static decision, current beliefs, adaptive decision, chosen-action probability, and predicted event probabilities.
3. Reveal the event, apply exactly one idempotent update, and record the after-state.
4. Plot `u_032` and `u_033` belief trajectories side by side using the same prior and features.
5. Compare static and adaptive prequential agreement, cumulative overrides, Brier score, action mix, and safety violations.
6. Run ablations: no decay, no exposure guard, no prior pull, and no adaptation.
7. Add property tests proving bounds, deterministic replay, freeze, wipe, and safety-envelope invariance.

The demonstration may say the users diverge only if the replay actually shows different supported trajectories. It must not claim causal improvement, live A/B validation, or convergence based solely on prefit.

**Implication for our router:** make the evidence reproducible and longitudinal while explicitly separating demonstration from causal proof.

## E. Autonomy, Interruption Cost, And Honest AI-Judge Claims

### 1. VERIFIED - interruption has measurable human cost

Mark, Gudith, and Klocke's 2008 CHI experiment found that people compensated for interrupted work by working faster but reported more stress, frustration, time pressure, and effort [e_autonomy_interruption_cost_and_honest_ai_judge_claims[0]] [81]. The mechanism matters: a fast reply can coexist with a worse experience, so reaction time is an unsafe standalone reward.

**Case study.** An engagement optimizer might interpret immediate replies as success and send more notifications. Mark's result exposes the conflict: faster completion can be compensation for interruption rather than benefit. The appropriate objective is therefore constrained utility, where timely response is balanced against dismissals, overrides, interruption volume, and user control.

**Implication for our router:** never optimize reaction time alone; include interruption burden and explicit preference constraints.

### 2. CORROBORATED - notification receptivity depends on context and communication type

Pielot et al.'s one-week 2014 MobileHCI study of 15 users examined real-world mobile notifications and argued that avoiding interruptions may be more viable for professional communication than for personal communication An In-Situ Study of Mobile Phone Notifications. Mehrotra et al.'s 2016 CHI field study likewise analyzed cognitive and physical context in notification receptivity [e_autonomy_interruption_cost_and_honest_ai_judge_claims[1]] [78].

These studies support context-aware design but do not validate sender identity, message content, or phone telemetry as unrestricted features. Context collection must remain purpose-limited and visible to the user.

**Implication for our router:** use coarse, local context only when it materially changes routing and can be explained.

### 3. VERIFIED - self-determination theory makes autonomy a design requirement

Ryan and Deci's 2000 American Psychologist account of self-determination theory identifies autonomy, competence, and relatedness as basic psychological needs supporting self-motivation and well-being [e_autonomy_interruption_cost_and_honest_ai_judge_claims[2]] [86]. For an adaptive router, autonomy means opt-in and override; competence means an understandable control model; relatedness cautions against silently suppressing personally important communication.

User-controllable recommender research also finds that control changes how people understand and evaluate personalization [e_autonomy_interruption_cost_and_honest_ai_judge_claims[3]] [112] [e_autonomy_interruption_cost_and_honest_ai_judge_claims[4]] [44].

**Implication for our router:** expose `Why this route?`, `Always notify`, `Digest this`, `Mute`, `Freeze learning`, `Reset`, and `Delete my data` controls.

### 4. INFERRED - the AI-Judge story must distinguish design evidence from outcome evidence

Safe claims are: the prototype is exposure-aware; soft updates are bounded and decay; explicit commands are scoped and persistent; local mode avoids server-side personal learning; wipe is tested within a declared boundary; and the replay demonstrates user-specific state trajectories. Unsafe claims are: adaptation improves well-being; the model understands importance; DP or federation is already implemented; wipe removes influence from a shared model; the system is GDPR/DPDP compliant; or `u_032` and `u_033` converge differently without showing the event trace.

**Implication for our router:** frame the submission as a testable, privacy-first control architecture, not as proven behavioral benefit or legal certification.

## TABLE 1 - Feedback Event -> Weight Update Recipe

`EVENT_DELTAS` values are not included in the prompt, so exact row-by-row comparison is impossible. The only known current property is the **+/-0.5 per-event bound**. The recommendations below replace any unconditional global delta with exposure-aware, scoped evidence.

| Event | Recommended update | Proposed magnitude | Scope and precondition | Decay? | Comparison with current design | Failure mode guarded |
|---|---|---:|---|---|---|---|
| `opened` | Weak positive evidence for visibility/interest; do not equate with interruption value | **+0.05, INFERRED** | Only if delivered and presented; sender-category-context belief | Yes, 30-day half-life | Keep below current +/-0.5 bound; lower any larger unconditional open delta | Preview opens, accidental taps, engagement hacking |
| `replied` | Positive evidence for message importance; full update only inside declared response horizon | **+0.20, INFERRED**; optionally +0.10 if delayed | Sender/thread/category; never changes safety policy | Yes, 30-day half-life | Keep bounded; separate prompt reply from delayed reply | Mistaking eventual relevance for need to interrupt now |
| `dismissed` | Weak negative timing evidence, not global disinterest | **-0.05, INFERRED** | Only after confirmed presentation of a notification; local context and category | Yes, 30-day half-life | Change any unconditional or global negative delta to scoped weak evidence | Busy-user punishment and timing/importance conflation |
| `muted` | Install explicit hard policy plus optional soft audit statistic | **Hard mute** plus **-0.35, INFERRED** scoped statistic | Exact sender/thread/category selected by user; authenticated UI event | Hard policy: no. Soft statistic: yes | Do not represent mute only as a decaying weight | Router relearning against an explicit command |
| `reported` | Quarantine/block sender or safety class; do not lower general interrupt preference | **Hard quarantine** plus **-0.50, INFERRED** on sender/spam feature only | Authenticated report; deduplicate and review appeals | No automatic decay; user/admin reversal | Retain max bound but isolate from global beliefs | Attacker using reports to poison unrelated routing |
| `no-op` | No preference update | **0.00** | Record exposure state and evaluation-window expiry only | Not applicable | Change any negative no-op delta to zero | Exposure bias and digest-to-mute runaway loop |

The central change is semantic rather than numerical: explicit commands become durable policy, while ambiguous behavior remains weak, scoped, and decaying.

## TABLE 2 - Anti-Runaway-Loop Guards

| Guard | Concrete prototype parameter | Status and evidence | Implementation effect |
|---|---|---|---|
| Immutable safety envelope | Adaptive layer may alter only noncritical `notify`/`digest` margins; never bypass explicit mute, report quarantine, emergency, abuse, or fraud rules | **INFERRED** from asymmetric notification risk | Preserves the validated static cascade |
| Four-stage exposure model | Store `assigned_at`, `delivered_at`, `presented_at`, and `acted_at`; no-op is zero without presentation | **CORROBORATED** by implicit-feedback MNAR and position-bias research Wang et al. | Separates policy treatment from user outcome |
| Constrained exploration | **2%** of uncertain eligible traffic; at most **1/user/day**; only between notify and digest; never into mute or safety classes | **INFERRED** launch default; contextual-bandit mechanism from Li et al. | Creates limited support without uncontrolled interruption |
| Propensity logging | Log probability for every action, including deterministic actions as 1.0; version the policy | **VERIFIED** requirement of replay/IPS/DR evaluation | Makes later off-policy evaluation auditable |
| Uncertainty gate | Explore only when top two eligible action scores differ by less than **0.10, INFERRED** | **INFERRED** | Avoids wasting exploration on obvious choices |
| Prior pull | `delta_t = delta_0 * 2^(-age_days/30)` around the prior | Existing 30-day design; concept-drift rationale is **CORROBORATED** [table_2_anti_runaway_loop_guards[0]] [1] | Prevents stale behavior from becoming permanent |
| Prior strength | Cohort prior with effective sample size **8, INFERRED**; `Beta(1,1)` fallback | Bayesian shrinkage is **VERIFIED**; strength is proposed [table_2_anti_runaway_loop_guards[1]] [52] | Stabilizes cold start |
| Hysteresis | Require a **0.15, INFERRED** margin to cross an action threshold; retain prior route inside the band | **INFERRED** | Stops notify/digest oscillation |
| No implicit learned mute | Soft behavior can reduce notify to digest, but only explicit mute/report or static policy can enter mute | **INFERRED**, motivated by exposure-loop evidence | Blocks the most harmful self-confirming transition |
| Cumulative influence cap | Maximum absolute change **0.5 per sender-category per user per day, INFERRED** | Clipping rationale **CORROBORATED** by robust-learning research | Prevents repeated-message accumulation |
| Event deduplication | Unique event ID, policy version, signed client provenance; exactly-once reducer | **INFERRED security control** | Blocks replay and forged feedback |
| Reset detector | **3 explicit contradictions in 7 days, INFERRED** for the same scope -> freeze and correction prompt | Preference-change mechanism **CORROBORATED** by [table_2_anti_runaway_loop_guards[2]] [41] | Recovers from drift or model rejection |
| Delayed-credit windows | Open horizon **24 hours** and reply horizon **72 hours, both INFERRED**; preserve raw latency | **INFERRED** | Reduces arbitrary credit assignment |
| Minimum evidence | No personalized threshold shift until **4 exposed events, INFERRED** in the relevant scope | **INFERRED** | Limits one-event overfitting |
| Kill switch | Per-user freeze plus global adaptive-feature flag; static fallback is deterministic | Existing freeze, strengthened | Enables safe rollback |
| Monitoring | Per-user calibration, action mix, override rate, worst-decile agreement, safety violations | **INFERRED**, supported by feedback-loop minority effects | Detects aggregate success masking user-level harm |

These values should be configuration, not constants hidden in code. The replay harness should sweep them and publish sensitivity rather than presenting one setting as scientifically optimal.

## TABLE 3 - Privacy Ladder

| Rung | Storage | Learning capability | Wipe semantics | Honest unlearning guarantee | Main trade-off |
|---|---|---|---|---|---|
| **Local - default** | Encrypted on-device belief store; hardware-backed key where available; exclude raw events from cloud backup by default; proposed raw-event retention **30 days** | Persistent per-user adaptation and local prefit; optional nonpersonal packaged prior | Delete raw events, beliefs, derived features, caches, audit references, and the encryption key; recreate a clean prior | **Exact within the declared app/device state boundary** if no personal contribution entered a shared model; device backups must be included or excluded explicitly | Best balance of personalization and erasure; no cross-device learning |
| **Session** | RAM only; no disk, backup, or server persistence | Learns during the active session; starts from prior next session | Zero references and terminate session; process restart is fallback | **Exact for retained product state**, subject to crash dumps and platform telemetry being disabled or separately governed | Strongest persistence minimization, weakest long-term personalization |
| **Cloud opt-in** | Encrypted, pseudonymous per-user state; separate identity map; proposed raw-event cap **30 days** and documented backup expiry; processor inventory | Cross-device personal model; population prior only under separate consent and privacy design | Delete active replicas and processor copies, revoke keys, create a nonpersonal tombstone to prevent resurrection, expire backups on schedule, issue receipt | Exact for isolated per-user state after all copies expire. **Not exact for a shared model** unless retrained without the user or processed by a validated exact/certified unlearning method | Enables portability and population learning but creates breach, linkage, retention, and unlearning risk |

Differential privacy can limit what a shared aggregate reveals, but it is not a substitute for deleting identifiable raw events or honoring a valid erasure request.

## Prioritized Changes To `code/router/adapt.py`

The source file was not provided, so these recommendations compare only with the described prototype: per-user beliefs, +/-0.5 events, 30-day decay, freeze, wipe, and prefit.

1. **P0 - Introduce an exposure-aware event schema.** Add `event_id`, `user_id`, `message_id`, `sender_scope`, `assigned_action`, `action_probability`, `delivered_at`, `presented_at`, `acted_at`, `event_type`, `policy_version`, and `source_provenance`. Rationale: implicit feedback is MNAR and position-biased [prioritized_changes_to_code_router_adapt_py[0]] [30].

2. **P0 - Separate hard preferences from soft beliefs.** Store `always_notify`, explicit mute, block, report quarantine, freeze, and legal hold in a policy table. Keep opens/replies/dismissals in a decaying statistical table. Rationale: a user command should not disappear because an exponential clock ran out.

3. **P0 - Replace unconditional `EVENT_DELTAS` with a reducer.** Implement Table 1, including zero for no-op, presentation preconditions, sender/category scope, and exactly-once event handling. Rationale: implicit signals have different confidence [prioritized_changes_to_code_router_adapt_py[1]] [57].

4. **P0 - Add cumulative influence limits.** Keep the existing per-event +/-0.5 clip, then add per-sender/category/day and global/day budgets. Reject duplicates and quarantine anomalous event rates. Rationale: clipping one contribution does not stop repeated poisoning [prioritized_changes_to_code_router_adapt_py[2]] [118].

5. **P0 - Enforce a safety-envelope API.** Have the static cascade return `allowed_actions`, `base_action`, and `reason_codes`; allow adaptation to choose only inside `allowed_actions`. Add a property test that no belief state can override hard constraints.

6. **P0 - Make wipe transactional and testable.** Freeze updates, enumerate all personal artifacts, delete active state and processor copies, revoke keys, write a nonpersonal tombstone, schedule backup expiry, and return a receipt. Test that replaying old events after wipe cannot resurrect beliefs. Rationale: applicable erasure duties extend beyond one table ICO guidance.

7. **P1 - Store Bayesian sufficient statistics.** Maintain prior and decayed positive/negative counts by scoped feature instead of only an opaque accumulated delta. Expose posterior mean, effective sample size, and uncertainty. Rationale: Beta-Binomial updating makes cold-start shrinkage inspectable [prioritized_changes_to_code_router_adapt_py[3]] [52].

8. **P1 - Centralize decay around the prior.** Apply lazy decay from the last-update timestamp using `2^(-age/30)` and test monotonic convergence, clock skew, and long inactivity. Never decay explicit mute/report state.

9. **P1 - Add deterministic constrained exploration and propensity logs.** Seed the pseudo-random decision by a stable experiment key for reproducible replay. Start at the proposed 2% eligible rate and make it kill-switchable. Rationale: off-policy evidence requires known logging probabilities Li et al., 2010.

10. **P1 - Detect rejection and preference drift.** Count scoped explicit contradictions, freeze at the proposed three-in-seven-day trigger, and offer `keep learning`, `use my correction`, or `reset this preference`. Rationale: preference-change systems separate detection from adaptation [prioritized_changes_to_code_router_adapt_py[4]] [41].

11. **P1 - Rebuild prefit as predict-then-update replay.** Sort chronologically, calculate each prediction before consuming its outcome, partition train/evaluation by time, and retain a static baseline. This prevents future-event leakage and demonstrates actual learning rather than a fitted end state.

12. **P1 - Add a reproducible evaluation harness.** Produce per-user trajectories, prequential agreement, calibration, Brier score, overrides, action mix, safety violations, and static/adaptive ablations. Add replay, self-normalized IPS, and doubly robust estimates only when logged support exists [prioritized_changes_to_code_router_adapt_py[5]] [7].

13. **P2 - Build user-facing explanations and controls.** Return concise reason codes such as `digest: usually dismissed during work hours`, plus correction, freeze, scoped reset, global reset, privacy-mode switch, and erase controls. Rationale: autonomy and competence are central to self-determination theory [prioritized_changes_to_code_router_adapt_py[6]] [86].

14. **P2 - Add cloud learning only behind separate consent.** First ship isolated per-user cloud state. Introduce cross-user learning only with contribution clipping, secure aggregation where appropriate, formal DP accounting, model lineage, retention controls, and an unlearning plan. Gboard is a production precedent, not a shortcut Xu et al., 2023.

15. **P2 - Version every belief and policy transformation.** Store schema, prior, reducer, threshold, and privacy-policy versions. Migration must preserve hard commands, and rollback must reconstruct the exact static decision. This is essential for audit, deletion, and experiment interpretation.

## Five Interview-Grade One-Liners

1. "Aberdeen, Pacovsky, and Slater showed with Gmail Priority Inbox that importance is personal, so our adaptive layer learns a bounded user correction rather than replacing the safety cascade" [five_interview_grade_one_liners[0]] [12].
2. "Hu, Koren, and Volinsky warned that implicit feedback carries varying confidence, so an unseen digest is missing exposure, not a negative label" [five_interview_grade_one_liners[1]] [57].
3. "Gloria Mark's interruption research shows that faster response can coexist with greater stress, so reaction time cannot be our sole reward" [five_interview_grade_one_liners[2]] [81].
4. "Google's Gboard team deployed more than 20 formally private language models, but for our tiny local belief store the best first privacy mechanism is not exporting the data" Xu et al., ACL Industry Track, 2023.
5. "Dudik, Langford, and Li made off-policy evaluation doubly robust, but no estimator can recover a counterfactual action that had no logging support" [five_interview_grade_one_liners[3]] [7].

## Synthesis

| Architecture | Mechanism | Scope and time horizon | Safety posture | Privacy and erasure | Evidence and trade-off |
|---|---|---|---|---|---|
| Static safety cascade | Deterministic rules and thresholds | Global, immediate | Strongest and easiest to test | Minimal learning state | Preserves the current sample score but cannot adapt to stable personal differences |
| Bounded Bayesian/EWMA layer | Scoped sufficient statistics, confidence-weighted events, decay to prior | Per user, days to months | Safe when constrained to allowed actions | Local state is easy to wipe | Interpretable and hackathon-ready, but depends on valid exposure and reward semantics |
| Contextual bandit | Thompson, UCB, or epsilon-based action selection with logged probabilities | Per decision, long-term regret | Exploration creates interruption risk | Requires richer event logs; may remain local | Learns counterfactual support but is harder to explain and evaluate safely |
| Federated/cloud learning | Local training plus shared aggregation, optionally DP and secure aggregation | Population priors and cross-device use | Adds distributed attack surface | Raw data can stay local, but shared-model erasure becomes difficult | Powerful at scale, as Gboard shows, but excessive for a local prototype |

The central tension is that adaptation needs informative treatment variation, while notification exploration can impose the very interruption cost the router is meant to reduce. This rules out unconstrained bandit optimization. The right compromise is a static safety envelope with sparse, logged exploration only in noncritical uncertainty bands.

A second tension separates forgetting from control. Decay is appropriate for weak observations because preferences and routines drift. It is inappropriate for explicit mute, report, or always-notify commands because silently forgetting them undermines autonomy. The architecture must therefore maintain two state machines: durable user policy and decaying probabilistic belief.

A third tension is privacy versus population learning. Local-first learning offers the clearest wipe and minimizes data movement, but it cannot improve a global prior from all users. Federated learning and DP can reduce disclosure when that capability becomes necessary; neither makes consent, retention, deletion, or poisoning disappear. In particular, exact local deletion and exact removal from a shared model are different claims.

The recommended architecture is therefore: **static safety cascade -> allowed-action set -> local Bayesian/EWMA personal correction -> hysteresis -> optional 2% constrained experiment -> exposure-aware event reducer**. Session mode drops persistence; cloud mode syncs isolated state only after opt-in. A shared model remains P2 until privacy accounting, lineage, and unlearning are real.

For the hackathon, this architecture creates a stronger story than a more sophisticated algorithm: it preserves the known static behavior, demonstrates two reproducible user trajectories, makes every adaptive update inspectable, and states exactly what the evidence does and does not prove.

## References

1. *A survey on concept drift adaptation*. https://dl.acm.org/doi/10.1145/2523813
2. *A survey on machine learning for recurring concept drifting ...*. https://www.sciencedirect.com/science/article/pii/S0957417422019522
3. *Shrinkage and empirical Bayes*. https://www2.stat.duke.edu/~pdh10/Teaching/732/Notes/shrinkage.pdf
4. *1 A Survey on Concept Drift Adaptation - Mykola Pechenizkiy*. https://mpechen.win.tue.nl/publications/pubs/Gama_ACMCS_AdaptationCD_accepted.pdf
5. *Understanding beta binomial regression (using baseball ...*. http://varianceexplained.org/r/beta_binomial_baseball
6. *Doubly robust off-policy evaluation with shrinkage*. https://dl.acm.org/doi/abs/10.5555/3524938.3525788
7. *Doubly Robust Policy Evaluation and Learning*. https://icml.cc/2011/papers/554_icmlpaper.pdf
8. *Doubly robust off-policy evaluation with shrinkage*. https://arxiv.org/abs/1907.09623
9. *Counterfactual Risk Minimization - ACM Digital Library*. https://dl.acm.org/doi/10.1145/2740908.2742564
10. *Effective Evaluation Using Logged Bandit Feedback from ...*. https://arxiv.org/pdf/1703.06180.pdf
11. *The Learning Behind Gmail Priority Inbox*. https://storage.googleapis.com/gweb-research2023-media/pubtools/pdf/36955.pdf
12. *The Learning Behind Gmail Priority Inbox - Google Search*. https://research.google.com/pubs/archive/36955.pdf
13. *Nextcloud Mail introduces Machine Learning for Priority ...*. https://nextcloud.com/blog/nextcloud-mail-introduces-machine-learning-for-priority-inbox
14. *http://platform.tracxn.com/a/d/company/531acf0fe4b0f7e16618b212/sanebox#a:about*. http://platform.tracxn.com/a/d/company/531acf0fe4b0f7e16618b212/sanebox#a:about
15. *Tips to manage important or sensitive emails*. https://support.google.com/a/users/answer/11349123?hl=en
16. *Exploration vs. Exploitation in Recommendation Systems*. https://www.shaped.ai/blog/explore-vs-exploit
17. *A contextual-bandit approach to personalized news article ...*. http://dl.acm.org/doi/10.1145/1772690.1772758
18. *Bias and Debias in Recommender System: A Survey ...*. https://dl.acm.org/doi/10.1145/3564284
19. *An empirical evaluation of thompson sampling | Proceedings of ...*. http://dl.acm.org/doi/10.5555/2986459.2986710
20. *A contextual-bandit approach to personalized news article ...*. http://ir.webis.de/anthology/2010.wwwconf_conference-2010.67
21. *Robust Federated Learning: Defence against Model Poisoning ...*. https://ieeexplore.ieee.org/abstract/document/10777143
22. *A Robust and Dynamic Aggregation Function Against Poisoning ...*. https://ieeexplore.ieee.org/document/10713851
23. *Privacy - Features*. https://www.apple.com/privacy/features
24. *Robust Federated Learning: Maximum Correntropy Aggregation ...*. https://ieeexplore.ieee.org/document/10506990
25. *Frontiers | A robust and verifiable federated learning ...*. https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2026.1762346/full
26. *Feedback Loop and Bias Amplification in Recommender Systems*. https://dl.acm.org/doi/10.1145/3340531.3412152
27. *Modeling Dynamic Missingness of Implicit Feedback for ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6453574
28. *Implicit Feedback Awareness for Session Based Recommendation ...*. https://link.springer.com/article/10.1007/s42979-023-01752-x
29. *Inverse Propensity scoring - Medium*. https://medium.com/%40anandut2001/inverse-propensity-scoring-964bcec0eb73
30. *Position Bias Estimation for Unbiased Learning to Rank in ...*. https://research.google.com/pubs/archive/3bace79f9bcead0b20dec31e2a0878346ad2fb0d.pdf
31. *An In-Situ Study of Mobile Phone Notifications*. https://pielot.org/pubs/Pielot2014-MobileHCI-Notifications.pdf
32. *An in-situ study of mobile phone notifications*. https://dl.acm.org/doi/10.1145/2628363.2628364
33. *a detailed exploration of how mobile phone users handle push notifications*. https://dl.acm.org/doi/10.1145/3229434.3229445
34. *The cost of interrupted work: more speed and stress*. https://dl.acm.org/doi/10.1145/1357054.1357072
35. *Self-determination theory: A quarter century of human ...*. https://www.apa.org/research-practice/conduct-research/self-determination-theory
36. *Machine Unlearning: A Comprehensive Survey*. https://arxiv.org/html/2405.07406v3
37. *Right to erasure | ICO - Information Commissioner's Office*. https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure
38. *A survey of security and privacy issues of machine unlearning - Chen - 2025 - AI Magazine - Wiley Online Library*. http://onlinelibrary.wiley.com/doi/full/10.1002/aaai.12209
39. *Machine Unlearning in Generative AI: A Survey - arXiv*. https://arxiv.org/html/2407.20516v1
40. *A Review on Machine Unlearning*. https://arxiv.org/html/2411.11315v1
41. *Adapting to User Preference Changes in Interactive Recommendation*. https://www.ijcai.org/Proceedings/15/Papers/607.pdf
42. *(PDF) Trust in recommender systems*. https://www.researchgate.net/publication/221608315_Trust_in_recommender_systems
43. *GitHub - blablahaha/concept-drift: Algorithms for detecting ...*. https://github.com/blablahaha/concept-drift
44. *Investigating the Effects of Different Levels of User Control ...*. https://dl.acm.org/doi/fullHtml/10.1145/3491101.3519802
45. *Concept drift monitoring and continual learning in production ...*. https://gereview.com/index.php/jger/article/view/35
46. *Android notifications*. https://m2.material.io/design/platform-guidance/android-notifications.html
47. *How Does Gmail’s Priority Inbox Work for You? (Evidence-Based ...*. https://lifetips.alibaba.com/tech-efficiency/how-does-gmails-priority-inbox-work-for-you
48. *Apple's Personalized Siri Experience with ...*. https://www.facebook.com/groups/iosbeta/posts/1471953330444877
49. *Turn Siri Suggestions on or off on iPhone*. https://support.apple.com/en-by/guide/iphone/iph6f94af287/ios
50. *Bayesian Belief Updating Made Easy: The Beta-Bernoulli Conjugate ...*. https://chenghanyang728.medium.com/bayesian-belief-updating-made-easy-the-beta-bernoulli-conjugate-pair-2c9800922f04
51. *Exponential Moving Average (EMA): Definition, Formula, and Usage*. https://www.investopedia.com/terms/e/ema.asp
52. *STAT 535: Chapter 3: The Beta-Binomial Bayesian Model*. https://people.stat.sc.edu/hitchcock/stat535slides3BRBhandout.pdf
53. *Bayesian Approaches to Shrinkage and Sparse Estimation*. https://arxiv.org/pdf/2112.11751
54. *Collaborative Filtering for Implicit Feedback Datasets ...*. https://dl.acm.org/doi/10.1109/ICDM.2008.22
55. *A Missing Information Loss for implicit feedback datasets*. https://arxiv.org/pdf/1805.00121
56. *Collaborative Filtering for Implicit Feedback Datasets*. https://ieeexplore.ieee.org/abstract/document/4781121
57. *Collaborative Filtering for Implicit Feedback Datasets*. https://ieeexplore.ieee.org/document/4781121
58. *Optimizing Adaptive Notifications in Mobile Health ...*. https://www.researchgate.net/publication/355393147_Optimizing_Adaptive_Notifications_in_Mobile_Health_Interventions_Systems_Reinforcement_Learning_from_a_Data-driven_Behavioral_Simulator
59. *Federated learning framework based on trimmed mean ...*. https://www.sciencedirect.com/science/article/pii/S0957417424032214
60. *Median-Krum: A Joint Distance-Statistical Based Byzantine-Robust ...*. https://dl.acm.org/doi/10.1145/3616390.3618283
61. *Federated learning framework based on trimmed mean ...*. https://dl.acm.org/doi/10.1016/j.eswa.2024.126354
62. *'Transparency is Meant for Control' and Vice Versa*. https://dl.acm.org/doi/10.1145/3555130
63. *Threats, Attacks, and Defenses in Machine Unlearning: A ...*. https://ieeexplore.ieee.org/document/10892039
64. *Machine Unlearning: Solutions and Challenges | IEEE Journals ...*. https://ieeexplore.ieee.org/document/10488864
65. *Case C‑312/24 - EUR-Lex*. https://eur-lex.europa.eu/legal-content/EN/TXT/HTML?uri=CELEX%3A62024CJ0312
66. *Consolidated TEXT: 32016R0679 — EN — 04.05.2016 - EUR-Lex*. https://eur-lex.europa.eu/legal-content/EN/TXT/HTML?uri=CELEX%3A02016R0679-20160504
67. *Federated Unlearning: Techniques, Trends, and Future ...*. https://ieeexplore.ieee.org/document/11141148
68. *Epsilon (ε): Privacy Budget in Differential Privacy*. https://inferensys.com/glossary/federated-edge-learning/federated-model-evaluation-metrics/epsilon
69. *Differentially Private Learning with Adaptive Clipping*. https://proceedings.neurips.cc/paper_files/paper/2021/file/91cff01af640a24e7f9f7a5ab407889f-Paper.pdf
70. *Differential Privacy for AI: Protecting Training Data (2026)*. https://aisecurityandsafety.org/it/guides/differential-privacy-ai
71. *Differentially Private Learning with Adaptive Clipping*. https://papers.neurips.cc/paper_files/paper/2021/file/91cff01af640a24e7f9f7a5ab407889f-Paper.pdf
72. *Guidelines for Evaluating Differential Privacy Guarantees | NIST*. http://nist.gov/publications/guidelines-evaluating-differential-privacy-guarantees
73. *(PDF) Bias-Corrected Adaptive Conformal Inference for ...*. https://www.researchgate.net/publication/403867110_Bias-Corrected_Adaptive_Conformal_Inference_for_Multi-Horizon_Time_Series_Forecasting
74. *Bias-Corrected Adaptive Conformal Inference for Multi ...*. https://arxiv.org/abs/2604.13253
75. *07. Interference and Network Effects – Causal Inference, AI ...*. https://p-shekhar.github.io/notebooks/lectures/01_core_causal_inference/02_experiments/07_interference_and_network_effects.html
76. *Interference and Recovery Experiments - Westgard QC*. https://westgard.com/lessons/basic-method-validation/lesson27.html
77. *Bias-Corrected Adaptive Conformal Inference for Multi ...*. https://lrc.perdanauniversity.edu.my/sdi/bias-corrected-adaptive-conformal-inference-for-multi-horizon-time-series-forecasting
78. *My Phone and Me: Understanding People's Receptivity to Mobile ...*. https://lrss.fri.uni-lj.si/Veljko/docs/Mehrotra16MyPhone.pdf
79. *My Phone and Me | Proceedings of the 2016 CHI Conference on ...*. https://dl.acm.org/doi/10.1145/2858036.2858566
80. *(PDF) The cost of interrupted work: more speed and stress*. https://www.academia.edu/22394457/The_cost_of_interrupted_work_more_speed_and_stress
81. *The Cost of Interrupted Work: More Speed and Stress*. https://ics.uci.edu/~gmark/chi08-mark.pdf
82. *Doubly Robust Policy Evaluation and Optimization*. https://projecteuclid.org/journals/statistical-science/volume-30/issue-3/What-Is-Bayesian-Statistics/10.1214/14-STS500.full
83. [[1503.02834] Doubly Robust Policy Evaluation and Optimization](https://arxiv.org/abs/1503.02834)
84. *Doubly Robust Policy Evaluation and Learning - arXiv.org*. https://arxiv.org/pdf/1103.4601
85. [[1103.4601] Doubly Robust Policy Evaluation and Learning](https://arxiv.org/abs/1103.4601)
86. *Self-Determination Theory and the Facilitation of Intrinsic ...*. https://selfdeterminationtheory.org/SDT/documents/2000_RyanDeci_SDT.pdf
87. *Personalized recommendations and consumer trust: The role of ...*. https://www.sciencedirect.com/science/article/pii/S0001691825012491
88. *User Trust in Recommendation Systems: A comparison of ...*. https://dl.acm.org/doi/10.1145/3491102.3501936
89. *Self-determination theory and the facilitation of intrinsic ...*. https://psycnet.apa.org/record/2000-13324-007
90. *Whom do Explanations Serve? A Systematic Literature Survey of ...*. https://dl.acm.org/doi/full/10.1145/3716394
91. *Certified Unlearning for Neural Networks*. http://arxiv.org/html/2506.06985v1
92. [[2310.20448] A Survey on Federated Unlearning: Challenges ...](https://arxiv.org/abs/2310.20448)
93. [[1912.03817] Machine Unlearning](http://arxiv.org/abs/1912.03817)
94. *Certified Unlearning for Neural Networks*. http://openreview.net/forum?id=3rWQlV3s1I&noteId=mOjQn7RSQI
95. [[PDF] THE DIGITAL PERSONAL DATA PROTECTION ACT, 2023 (NO. 22 ...](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf)
96. *India's Data Privacy Rules: What Your Business Needs to ...*. http://bassberry.com/news/indias-data-privacy-rules-what-your-business-needs-to-know
97. *DPDP Act 2023 and DPDP Rules 2025: Compliance Guide | EY - India*. https://www.ey.com/en_in/insights/cybersecurity/decoding-the-digital-personal-data-protection-act-2023
98. *DPDP rules decoded: Data protection rules every employer ...*. https://www.lexology.com/library/detail.aspx?g=01c19289-4cbf-4ec2-8704-20f9666fac0f
99. *Data protection laws in India*. https://www.dlapiperdataprotection.com/?c=IN&t=law
100. *Bandits: Thompson Sampling and Contextual Bandits*. https://lucasjanson.fas.harvard.edu/courses/10.pdf
101. [[1209.3352] Thompson Sampling for Contextual Bandits with ...](https://arxiv.org/abs/1209.3352)
102. *Micro-Randomized Trials (MRTs) - Harvard John A. Paulson ...*. https://people.seas.harvard.edu/~samurphy/JITAI_MRT/mrts4.html
103. *GitHub - klasnja/HeartStepsV1: Data from the HeartSteps V1 ...*. https://github.com/klasnja/HeartStepsV1
104. *Thompson Sampling for Bandit Problems - Princeton Dataspace*. https://dataspace.princeton.edu/handle/88435/dsp014j03d233b
105. *Federated Learning for Mobile Keyboard Prediction.pdf*. https://github.com/shreyansh26/Annotated-ML-Papers/blob/main/PPML/Federated%20Learning/Federated%20Learning%20for%20Mobile%20Keyboard%20Prediction.pdf
106. *Federated Learning for Emoji Prediction in a Mobile ...*. https://research.google/pubs/federated-learning-for-emoji-prediction-in-a-mobile-keyboard
107. *Federated Learning for Mobile Keyboard Prediction*. https://arxiv.org/abs/1811.03604
108. *Federated Learning for Mobile Keyboard Prediction*. https://www.semanticscholar.org/paper/Federated-Learning-for-Mobile-Keyboard-Prediction-Hard-Rao/b72b6fae30561a7e29392e04e82ed1ad7bce8e78
109. *Federated Learning of Gboard Language Models with ...*. http://arxiv.org/abs/2305.18465
110. *User control and transparency are key to trusting ... The Pennsylvania State University https://www.psu.edu › news › research › story › user-con...*. https://www.psu.edu/news/research/story/user-control-and-transparency-are-key-trusting-personalized-mobile-apps
111. *Designing and Evaluating an Educational Recommender ...*. https://arxiv.org/html/2501.12894v1
112. *User-controllable personalization: A case study with ...*. https://www.sciencedirect.com/science/article/abs/pii/S1071581915000208
113. *(PDF) User-controllable personalization: A case study with ...*. https://www.researchgate.net/publication/272029111_User-controllable_personalization_A_case_study_with_SetFusion
114. *Plan-Then-Execute: An Empirical Study of User Trust and ... ACM Digital Library https://dl.acm.org › doi*. https://dl.acm.org/doi/10.1145/3706598.3713218
115. *Machine Learning with Adversaries: Byzantine Tolerant ...*. https://papers.nips.cc/paper/6617-machine-learning-with-adversaries-byzantine-tolerant-gradient-descent
116. [[1703.02757] Byzantine-Tolerant Machine Learning](https://arxiv.org/abs/1703.02757)
117. *Byzantine-Robust Distributed Learning*. https://arxiv.org/pdf/1803.01498
118. *Byzantine-Robust Distributed Learning: Towards Optimal ...*. https://proceedings.mlr.press/v80/yin18a.html
119. *Bias Amplification in Recommender Systems - emergentmind.com*. https://www.emergentmind.com/topics/bias-amplification-in-recommender-systems
120. *Full article: Does Consumer Autonomy Matter? Consumer ...*. https://www.tandfonline.com/doi/full/10.1080/10447318.2025.2587927
121. *Autonomy in consumer choice - Marketing Letters - Springer*. https://link.springer.com/article/10.1007/s11002-020-09521-z
122. *A contextual-bandit approach to personalized news article ...*. https://www.semanticscholar.org/paper/A-contextual-bandit-approach-to-personalized-news-Li-Chu/ec0072bc37f83f1a81459df43289613e04cc61e1
123. *Superhuman: Docs, Mail, and AI That Work Everywhere*. https://superhuman.com/
124. *SaneBox | Email Management for Any Inbox*. https://www.sanebox.com/
125. *Split Inbox: how to speed up your email with Superhuman triage*. https://blog.superhuman.com/how-to-split-your-inbox-in-superhuman
126. *Custom Split Inbox – Superhuman Help Center*. https://help.superhuman.com/hc/en-us/articles/46005636204941-Custom-Split-Inbox
127. *Fetched web page*. http://platform.tracxn.com/a/d/company/531acf0fe4b0f7e16618b212/sanebox
