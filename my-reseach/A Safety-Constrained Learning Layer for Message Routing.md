# A Safety-Constrained Learning Layer for Message Routing

## Executive Summary

Label key: **VERIFIED** means directly supported by a cited primary or first-party source; **CORROBORATED** means supported by at least two independent sources; **INFERRED** means the proposed WhatsApp-router design is a reasoned application of the evidence, not a published result.

- **Eligibility Before Optimization**: [VERIFIED] Amazon's K-Boot study separates contextual reward learning from arm-level eligibility because claimed agent qualifications can be noisy and change over time. -> [INFERRED] Keep the existing safety cascade as a hard action mask that the learner cannot override, rather than merely adding its outputs as model features. [executive_summary[0]] [1]
- **Context Beats Global Popularity**: [VERIFIED] Yahoo's LinUCB evaluation reported a **12.5% click lift** over a context-free bandit, while Microsoft's customer-support bandits reported over **12% relative improvement in problem resolution** and over **4% fewer human escalations**. -> [INFERRED] Learn personalized notify/digest utility from message and user context, but never equate engagement with safety. [executive_summary[1]] [10] [executive_summary[2]] [4]
- **Production Evidence Is Uneven**: [VERIFIED] Amazon published simulations for a real routing formulation, Meta disclosed a production notification ranker but not a contextual-bandit algorithm, and Apple disclosed notification-prioritization behavior without model equations or performance results. -> [INFERRED] Treat these as design precedents, not as proof that a three-action bandit is already production-validated. [executive_summary[0]] [1] [executive_summary[3]] [70] [executive_summary[4]] [94]
- **Interruption Is A Cost, Not A Missing Click**: [VERIFIED] Horvitz models expected interruption cost from uncertain user-attention states, while later breakpoint experiments show that short deferral can reduce disruption without suppressing a message. -> [INFERRED] Optimize message value minus interruption, delay, fatigue, and safety costs, not raw opens. [executive_summary[5]] [89] [executive_summary[6]] [67]
- **Missed Emergencies Need A Constraint**: [VERIFIED] Neyman-Pearson classification controls one conditional error with high probability rather than collapsing unequal harms into average loss. -> [INFERRED] Set the notify threshold using held-out emergency cases and a finite-sample false-negative bound; use cost weights only as a secondary optimization. [executive_summary[7]] [41] Tong et al. 2018
- **Digest Is The Safe Reject Action**: [VERIFIED] Selective prediction and learning-to-defer frameworks allow a model to decline uncertain decisions and expose a risk-coverage trade-off. -> [INFERRED] Map uncertainty to digest, a reversible queue reviewed by the user, while reserving learned mute for unusually strong evidence or explicit user rules. [executive_summary[8]] [81] [executive_summary[9]] [76]
- **Behavior Is Useful But Confounded**: [VERIFIED] Gmail Priority Inbox learns a per-user probability of action from opens and other behavioral events, but off-policy theory requires action propensities because behavior is observed under the delivery policy that caused the exposure. -> [INFERRED] Log the probability of every chosen action and do not label every non-open as a negative. [executive_summary[10]] [17] [executive_summary[11]] [37]
- **Timing Needs Its Own Constrained Decision**: [VERIFIED] OneSignal and Braze use historical engagement to choose individualized send times; Braze also enforces quiet hours and documented cold-start fallbacks. -> [INFERRED] Learn timing only after routing, and only among urgency-safe times allowed by user quiet-hour policy. [executive_summary[12]] [57] [executive_summary[13]] [54]
- **Offline Evaluation Needs Overlap**: [VERIFIED] Replay, inverse propensity scoring, and doubly robust evaluation cannot identify actions that the logging policy never took. -> [INFERRED] A deterministic heuristic log is insufficient for evaluating alternative routes; introduce small, opt-in randomization only between equally safe actions. [executive_summary[14]] [47] [executive_summary[15]] [111]
- **Cold Start And Privacy Favor Hierarchical Local Learning**: [CORROBORATED] Gmail combines global and personal parameters, while Braze falls back to a population-popular or configured send time when user history is absent. -> [INFERRED] Initialize compact on-device user posteriors from a consented population prior and the current `adapt.py` weights, then keep raw content and behavioral history local and wipe all sufficient statistics on request. [executive_summary[10]] [17] [executive_summary[13]] [54]

## 1. Contextual Bandits: Route Only Among Eligible Actions

[VERIFIED] In a contextual bandit, the router observes context `x_t`, selects one action `a_t`, and later observes reward only for that action. [INFERRED] For this product, the nominal arms are `notify_now`, `digest_slot`, and `mute`, but the eligible set `E(x_t)` must come from safety rules, user settings, quiet hours, modality availability, and calibrated urgency/scam gates.

[VERIFIED] LinUCB estimates a linear reward for each arm and adds an uncertainty bonus: `score_a = x^T theta_hat_a + beta sqrt(x^T A_a^-1 x)`; it chooses the highest-scoring eligible arm. [VERIFIED] Linear Thompson sampling instead samples plausible parameters from a posterior and selects the arm optimal under that sample, producing probability-matched exploration. [VERIFIED] Yahoo's article-selection study used user/article context and click reward, reporting a **12.5% lift** over a context-free bandit in its evaluation. [1_contextual_bandits_route_only_among_eligible_actions[0]] [10] [1_contextual_bandits_route_only_among_eligible_actions[1]] [127]

| Case | Published formulation | Safety or eligibility | Cold start | Published result and evidence limit |
|---|---|---|---|---|
| Amazon customer-service routing | [VERIFIED] Arms are subject-matter experts; context represents the contact/domain; K-Boot predicts reward nonparametrically from k-nearest historical cases and uses bootstrap Thompson sampling. | [VERIFIED] Eligibility Control filters claimed-qualified experts and learns whether those claims remain reliable. | [VERIFIED] Not publicly disclosed. | [VERIFIED] Simulation performance was reported as comparable to state-of-the-art models, with gains from EC under stochastic eligibility; no live A/B number was disclosed. [1_contextual_bandits_route_only_among_eligible_actions[2]] [1] |
| Microsoft support bot | [VERIFIED] Neural-linear bandits resolve ambiguous intents; collections of MABs choose contextual recommendations; clicks, surveys, and support outcomes provide partial feedback. | [VERIFIED] The public paper does not disclose an Amazon-style action mask. | [VERIFIED] Not publicly disclosed. | [VERIFIED] Over **12% relative improvement** in problem resolution and over **4% fewer escalations** were reported from real-world implementations. Source |
| Google Gmail Priority Inbox | [VERIFIED] A global-plus-personal logistic model predicts `P(action)` from social, content, thread, and label features; this is online classification/ranking, not a disclosed bandit. | [VERIFIED] User thresholds and direct corrections affect ranking. | [VERIFIED] Global parameters regularize the personal model. | [VERIFIED] The paper reports about **80% +/- 5% accuracy** and error falling from **45% for a global model to 31% with user models and thresholds**. [1_contextual_bandits_route_only_among_eligible_actions[3]] [17] |
| Meta Instagram notifications | [VERIFIED] A production ranking layer combines predicted engagement with diversity penalties across author, product surface, and content similarity; Meta does not identify it as a contextual bandit. | [VERIFIED] Candidates must pass ranking and diversity quality bars. | [VERIFIED] Not publicly disclosed. | [VERIFIED] Meta reports fewer daily notifications with higher engagement and CTR, but publishes no sample size or numerical lift. [1_contextual_bandits_route_only_among_eligible_actions[4]] [70] |
| OneSignal and Braze timing | [VERIFIED] Both use prior engagement to select send time; neither public description establishes an online contextual-bandit algorithm. | [VERIFIED] Braze enforces quiet hours and rechecks eligibility before delivery. | [VERIFIED] Braze falls back to workspace-popular or configured time. | [VERIFIED] OneSignal reports up to **23% higher open rates** from a first-party analysis of **42B notifications**; it is not presented as a randomized bandit trial. Braze discloses no lift. [1_contextual_bandits_route_only_among_eligible_actions[5]] [57] [1_contextual_bandits_route_only_among_eligible_actions[6]] [54] |

[INFERRED] These cases support a hierarchical policy: a shared prior handles sparse users, a local posterior personalizes quickly, and hard eligibility removes unsafe arms before LinUCB or Thompson sampling scores them. [INFERRED] K-Boot is attractive if reward is highly nonlinear and nearest-neighbor retrieval is affordable, but a linear posterior is easier to update, inspect, and erase on device.

**Decision-ready insight.** [INFERRED] Start with linear Thompson sampling or LinUCB over only `notify` and `digest`; retain K-Boot as an offline challenger and keep `mute` outside exploratory action sets.

## 2. Interruption-Cost Decisions: From Horvitz To Notify-Digest-Mute

[VERIFIED] Horvitz, Jacobs, and Hovel model uncertain attention with a Bayesian network and define expected interruption cost as:

`ECI(E) = sum_j P(C_j | E) c(C_j)`

[VERIFIED] Here `E` is evidence such as desktop activity, acoustical signals, calendar state, or location; `C_j` is an interruption-cost state; and `c(C_j)` is its assigned cost. [VERIFIED] Their utility-directed alerting framework compares interruption cost with the value lost by delaying review, although the public source does not supply universal numeric cost weights. [2_interruption_cost_decisions_from_horvitz_to_notify_digest_mute[0]] [89] [2_interruption_cost_decisions_from_horvitz_to_notify_digest_mute[1]] [22]

[VERIFIED] Iqbal and Bailey's OASIS successor operationalized the same trade-off using immediate delivery or deferral to fine, medium, coarse, or any task breakpoint. [VERIFIED] Applications could set a maximum wait, after which delivery became mandatory. [VERIFIED] In a **16-user, 143-notification** study, mean deferral was **88.6 seconds**, breakpoint precision was **64%**, and reaction time for relevant notifications was **3.07 seconds at breakpoints versus 4.08 seconds for immediate delivery**. [VERIFIED] The study also exposed a failure: breakpoint-type accuracy was only **2% to 42%**, so context inference itself can be the weak link. [2_interruption_cost_decisions_from_horvitz_to_notify_digest_mute[2]] [67]

[VERIFIED] A later randomized field experiment with **237 participants** compared normal delivery, hourly batches, three daily batches, and no notifications. [VERIFIED] Three daily batches improved several self-reported attention and well-being outcomes, while removing notifications entirely created missed-information costs. [INFERRED] This argues for digest batching as an intermediate action, not universal suppression. [2_interruption_cost_decisions_from_horvitz_to_notify_digest_mute[3]] [83]

[INFERRED] A one-step routing reward can be written as:

`r_t = V(message, user) - I[a=notify] C_interrupt(x_t) - C_delay(a, delta) - lambda_fatigue F_t - lambda_emergency I[emergency and a!=notify] - lambda_correction I[user reverses action]`

[INFERRED] `V` can combine appropriately censored reply, open, save, or explicit-important events; `C_interrupt` should depend on local activity, quiet hours, recent notification load, and user settings; and `lambda_emergency` should be a guardrail-backed penalty, not the only emergency protection.

[INFERRED] Use a contextual bandit when a route's effects mostly end within a short attribution window. [INFERRED] Use an MDP when current actions affect future state: `s_t` includes fatigue, unread digest size, recent interruptions, quiet-hour state, sender relationship, and user corrections; `a_t` includes route and permitted delivery time; the objective is `E[sum_t gamma^t r_t]`. [INFERRED] Mute creates missing feedback and potentially long-lived harm, so it should be modeled as a safety-gated terminal or semi-terminal action rather than an ordinary exploratory arm.

**Decision-ready insight.** [INFERRED] Estimate interruption and delay separately, enforce a maximum urgency-dependent delay, and optimize their difference only after emergency and user-policy eligibility has been applied.

## 3. Asymmetric Error Control: Certify The Emergency Threshold

[VERIFIED] Standard cost-sensitive Bayes classification predicts emergency when its posterior exceeds a cost-derived threshold. [VERIFIED] With zero cost for correct decisions, false-positive cost `C_FP`, and false-negative cost `C_FN`, the threshold is `t_cost = C_FP / (C_FP + C_FN)`; a larger missed-emergency cost lowers the notify threshold. [VERIFIED] This rule minimizes expected specified cost but does not guarantee a maximum missed-emergency rate. [3_asymmetric_error_control_certify_the_emergency_threshold[0]] [146]

[VERIFIED] The Neyman-Pearson framework instead minimizes one conditional error subject to a high-probability bound on the other. [VERIFIED] Tong's standard notation minimizes Type II error subject to `Type I <= alpha`. [INFERRED] To constrain missed emergencies, swap class/decision coding so that an emergency routed to digest or mute is the constrained Type I event. [3_asymmetric_error_control_certify_the_emergency_threshold[1]] [41] NP Umbrella Algorithm

### Concrete digest-vs-notify recipe

1. [INFERRED] Train an emergency score on a training split; keep calibration and final test users or time periods untouched.
2. [CORROBORATED] Calibrate probabilities with temperature scaling or isotonic regression if costs will be interpreted probabilistically; NP threshold control itself primarily needs a stable score ordering. Calibration of Modern Neural Networks NP Umbrella Algorithm
3. [INFERRED] On `n` independent calibration emergencies, sort scores ascending as `s_(1),...,s_(n)`.
4. [INFERRED] For target missed-emergency rate `alpha` and failure probability `delta`, choose the largest `k` satisfying `sum_(j=0)^(k-1) choose(n,j) alpha^j (1-alpha)^(n-j) <= delta`, and set `t_notify = s_(k)`; notify when `score >= t_notify`, otherwise continue to digest/mute gating.
5. [INFERRED] With **alpha=1%**, **delta=5%**, and no allowed calibration misses (`k=1`), at least **299 emergency examples** are needed because `0.99^299 < 0.05`; if the sample is smaller, do not claim a 1% bound.
6. [INFERRED] Evaluate once on the untouched temporal test set, publish the one-sided false-negative bound, and fall back to notify or digest whenever drift, low sample size, or score ties invalidate calibration.

[VERIFIED] Conformal risk-control methods offer a related finite-sample route to selecting a parameter while bounding expected loss under exchangeability. [VERIFIED] Neither NP nor conformal guarantees survive arbitrary distribution shift, mislabeled emergencies, feedback censoring, or an unrepresentative calibration set. [3_asymmetric_error_control_certify_the_emergency_threshold[2]] [97]

[INFERRED] Use two thresholds, not one: `score >= t_notify` forces notify; an intermediate region routes to digest; only very strong evidence of benign irrelevance, plus mute eligibility, can enter mute. [INFERRED] Re-estimate thresholds per major locale or cohort only when each has enough emergency examples; otherwise use the conservative pooled bound.

**Decision-ready insight.** [INFERRED] Make emergency recall a release-blocking constraint with a finite-sample certificate, then minimize interruption inside the feasible set.

## 4. Calibrated Abstention: Digest Is A Reversible Reject Option

[VERIFIED] Chow's reject-option rule assigns a cost `c < 1/2` to abstention under binary 0-1 loss. [VERIFIED] For calibrated `p=P(Y=1|x)`, predict class 0 when `p <= c`, predict class 1 when `p >= 1-c`, and reject in the uncertain interval. [4_calibrated_abstention_digest_is_a_reversible_reject_option[0]] [31]

[VERIFIED] Modern selective prediction represents acceptance with `g(x) in {0,1}`, coverage as `E[g(X)]`, and selective risk as `E[loss(f(X),Y)g(X)] / E[g(X)]`. [VERIFIED] Geifman and El-Yaniv show how to trade coverage for lower risk and provide high-probability risk control on accepted examples under the sampling assumptions. [4_calibrated_abstention_digest_is_a_reversible_reject_option[1]] [81] [VERIFIED] Selective prediction-set work additionally targets conditional coverage and rejects out-of-distribution inputs, but notes that finite samples and non-convex training can miss nominal coverage. [4_calibrated_abstention_digest_is_a_reversible_reject_option[2]] [32]

[VERIFIED] Learning to defer differs from plain rejection because it jointly learns when a downstream expert is likely to outperform the model. [VERIFIED] A simple system loss is `I[not defer] I[model wrong] + I[defer] I[expert wrong]`, optionally with a deferral cost; consistent surrogate losses can recover the optimal model/expert decision under their assumptions. [4_calibrated_abstention_digest_is_a_reversible_reject_option[3]] [72] [4_calibrated_abstention_digest_is_a_reversible_reject_option[4]] [76]

[INFERRED] In this product, digest is not a human-expert labeler at decision time, but it is a reversible defer-to-user queue: the system delays interruption while preserving the message for later review. [INFERRED] Mute is different because it reduces both recoverability and feedback, so confidence alone should not make it eligible.

| Confidence or condition | Router action | Rationale |
|---|---|---|
| [INFERRED] Emergency threshold crossed or hard safety rule fires | Notify, subject only to an explicit higher-priority platform policy | [INFERRED] Safety constraint dominates learned interruption utility. |
| [INFERRED] High confidence that immediate attention has positive net value | Notify now or at the nearest allowed breakpoint | [INFERRED] Accepted prediction with positive cost-aware utility. |
| [INFERRED] Uncertain, out-of-distribution, new sender, new modality, or conflicting signals | Digest | [INFERRED] Selective reject action preserves reversibility and gathers later feedback. |
| [INFERRED] High-confidence low value plus explicit mute eligibility | Mute, with an inspectable audit trail and undo | [INFERRED] Irreversible action requires a higher evidentiary bar than digest. |

[VERIFIED] Calibration quality can deteriorate under class imbalance and shift even when ranking accuracy remains high. [INFERRED] Track expected calibration error, Brier score, emergency reliability diagrams, selective risk versus coverage, digest-review rate, and user reversal rate; trigger fallback when any safety slice loses calibration.

**Decision-ready insight.** [INFERRED] Treat digest as the default uncertainty action and make mute a separately eligible, high-confidence decision rather than the low end of a single three-way softmax.

## 5. Logged Behavior And Timing: Learn Without Reward Hacking

[VERIFIED] Gmail Priority Inbox provides the clearest published per-user action-probability precedent. [VERIFIED] Its score combines global and personalized weights, `s = sum_i f_i g_i + sum_i f_i w_i`, and maps that score through `P(action)=1/(1+exp(-s))`. [VERIFIED] Features include sender-recipient interaction, message content/header signals, thread state, and labels; actions within a defined time window become implicit training events. [5_logged_behavior_and_timing_learn_without_reward_hacking[0]] [17]

[INFERRED] Build a multi-task local model rather than one undifferentiated engagement label: estimate `P(open within W_o)`, `P(reply within W_r)`, `P(dismiss)`, `P(manual mute)`, `P(report scam)`, and `P(user reverses route)` conditional on context and chosen action. [INFERRED] A reply or explicit "important" correction is a strong positive-value signal; dismiss, mute, report, or rapid reversal are strong negative signals; no event is censored evidence, not automatically a negative label.

| Logged event | [INFERRED] Training interpretation | [INFERRED] Credit rule |
|---|---|---|
| Reply or call-back soon after delivery | Strong value signal | Attribute within an urgency-specific window; separate reply from mere open. |
| Open from notification | Moderate notify/timing signal | Correct for the probability that notify was selected and exposed. |
| Open from digest | Positive digest signal | Credit digest without pretending immediate interruption was needed. |
| Dismiss | Interruption-cost signal | Weight by whether the message was later opened or answered. |
| Manual mute or notification disable | Strong fatigue/false-positive signal | Apply to sender/thread and recent policy exposures, not blindly to one message. |
| Scam report | Strong safety label | Feed the scam model and rules; do not treat it as ordinary engagement reward. |
| No event | Censored/ambiguous | Model observation window and device availability; use low or zero supervised weight. |

[VERIFIED] Logged behavior is policy-dependent: a muted message cannot produce a notification open, and a notification shown at 03:00 is not comparable with one shown at 18:00. [VERIFIED] IPS and doubly robust evaluation address this only when chosen-action propensities are logged and every target action had non-zero logging probability. [5_logged_behavior_and_timing_learn_without_reward_hacking[1]] [37]

[INFERRED] Train `theta_u = theta_global + delta_u`, regularizing the local component toward the global prior; update `delta_u` on device with online logistic or Bayesian updates. [INFERRED] Store event timestamps, action, action probability, eligibility mask, model version, and delayed outcomes locally; upload only opt-in clipped aggregates, never raw text, images, voice, contacts, or message-level logs.

[VERIFIED] For timing, OneSignal reports that its individualized scheduling analysis covered **42B notifications** and produced up to **23% higher open rates**, but the public report is first-party and observational rather than a disclosed bandit trial. [5_logged_behavior_and_timing_learn_without_reward_hacking[2]] [57] [VERIFIED] Braze bases timing on sessions, push opens, email opens/clicks, and SMS clicks; quiet hours remove impermissible times, and missing-history users fall back to workspace-popular or configured times. [5_logged_behavior_and_timing_learn_without_reward_hacking[3]] [54] [VERIFIED] IntelligentPooling supplies an academic contextual-Thompson-sampling analogue with mixed global and user effects for mobile interventions, but it is not evidence of a production WhatsApp notification router. [5_logged_behavior_and_timing_learn_without_reward_hacking[4]] [155]

[INFERRED] Implement timing as a second bandit whose arms are urgency-permitted time buckets or digest slots, not as extra route arms. [INFERRED] Quiet hours, maximum urgency delay, time zone, and digest capacity define eligibility; reward is reply/open value minus delay and interruption costs; new users use configured times until enough local events exist.

**Decision-ready insight.** [INFERRED] Learn behavior-specific probabilities and timing locally, but never optimize raw opens without propensity correction, delayed-outcome windows, fatigue penalties, and explicit safety outcomes.

## 6. Evaluation: Replay And Doubly Robust OPE Before A/B Tests

[VERIFIED] For logged tuples `(x_i,a_i,r_i,p_i)`, where `p_i=mu(a_i|x_i)` is the logging propensity, the IPS estimate of target-policy value is:

`V_IPS = (1/n) sum_i [pi(a_i|x_i) r_i / p_i]`

[VERIFIED] Self-normalized IPS divides `sum_i w_i r_i` by `sum_i w_i`, where `w_i=pi(a_i|x_i)/p_i`; this often lowers variance but is not exactly unbiased. [6_evaluation_replay_and_doubly_robust_ope_before_a_b_tests[0]] [111]

[VERIFIED] The doubly robust estimator combines a reward model `r_hat(x,a)` with propensity correction:

`V_DR = (1/n) sum_i [sum_a pi(a|x_i) r_hat(x_i,a) + w_i (r_i-r_hat(x_i,a_i))]`

[VERIFIED] It remains consistent when either the propensity model or reward model is correctly specified under the paper's conditions, but not when overlap is absent. [6_evaluation_replay_and_doubly_robust_ope_before_a_b_tests[1]] [37]

| Method | [VERIFIED] Valid use | [VERIFIED] Main failure | [INFERRED] Router gate |
|---|---|---|---|
| Replay/rejection sampling | Uniformly randomized logs; retain events where logged and target actions match. | Discards most data and assumes stationary, representative logging. [6_evaluation_replay_and_doubly_robust_ope_before_a_b_tests[2]] [47] | Require enough accepted events in every safety-critical slice. |
| IPS | Known propensities and support wherever target policy acts. | Tiny propensities create extreme weights and variance. | Report weight distribution, clipping sensitivity, and effective sample size. |
| SNIPS | Same support assumptions as IPS. | Normalization introduces finite-sample bias. | Use as sensitivity analysis, not the only launch statistic. |
| Doubly robust | Logged propensities plus a reward model. | Fails if both components are poor; still cannot recover zero-support actions. | Require agreement among DR, IPS/SNIPS, and direct-model estimates. |
| CRM | Optimizes propensity-weighted empirical risk plus a variance penalty. | Clipping trades variance for bias and can hide rare safety losses. [6_evaluation_replay_and_doubly_robust_ope_before_a_b_tests[0]] [111] | Optimize utility only after hard safety constraints pass. |

[INFERRED] Offline evaluation should report emergency FNR and its upper confidence bound, scam misses, quiet-hour violations, notify rate, digest-review rate, mute reversals, interruption cost, reply/open hazards, long-term notification disablement, subgroup calibration, OPE value with confidence intervals, maximum importance weight, and effective sample size. [INFERRED] Ground truth is not one behavior: user corrections and reports are closer to preference labels than opens, while long-term fatigue and missed emergencies are delayed counter-metrics.

[VERIFIED] Bandit regret measures cumulative reward lost against an oracle or comparator policy, not safety. [INFERRED] Report cumulative regret against the frozen heuristic baseline, but separately count emergency misses, ineligible actions, and privacy violations as zero-tolerance guardrails.

[INFERRED] The online protocol should randomize by user, retain a frozen-rule control, and ramp from shadow mode to a small opt-in cohort before broader exposure. [INFERRED] Use conservative exploration only between equally safe actions, pre-register stop conditions, preserve delayed outcomes across model updates, and maintain a permanent holdout to detect feedback loops. [VERIFIED] Conservative contextual-bandit work formalizes a related requirement: cumulative performance should not fall below a specified fraction of a baseline policy. [6_evaluation_replay_and_doubly_robust_ope_before_a_b_tests[3]] [96]

**Decision-ready insight.** [INFERRED] Do not replace the heuristic policy on the strength of supervised accuracy; require overlap-aware OPE, safety-slice confidence bounds, and a guarded user-randomized experiment.

## Recommended Architecture And Migration

### Target decision pipeline

1. **Local feature and policy layer.** [INFERRED] Extract on-device features for sender relationship, thread recency, recent interaction, time, notification load, modality, locally derived urgency/scam scores, and user settings; do not expose raw content to the learning service.
2. **Immutable eligibility controller.** [INFERRED] Convert the current rule cascade into `eligible_actions(context)` and a reason-coded audit record. [INFERRED] Emergency or policy-critical states remove mute; quiet hours remove impermissible notify-time arms unless a rule explicitly permits breakthrough; explicit user mutes may remove notify.
3. **Calibrated safety scorers.** [INFERRED] Maintain separate urgency/emergency, scam, and out-of-distribution scores with temporal calibration sets. [INFERRED] Apply the NP-certified notify threshold before the bandit.
4. **Selective routing gate.** [INFERRED] High-risk cases notify, uncertain cases digest, and only high-confidence low-value cases satisfying mute eligibility proceed to learned mute consideration.
5. **Hierarchical contextual bandit.** [INFERRED] Use linear Thompson sampling with a shared prior and per-user posterior over expected cost-aware reward. [INFERRED] LinUCB should be the deterministic offline benchmark; K-Boot should be an offline nonlinear challenger when local data volume and latency permit.
6. **Timing bandit.** [INFERRED] Conditional on `notify` or `digest`, choose among allowed time buckets using a separate posterior so timing uncertainty cannot change the safety route.
7. **Delayed credit and OPE service.** [INFERRED] Join local behavioral events to decisions by attribution windows; preserve action probability, eligibility set, model version, and censoring; compute replay, IPS/SNIPS, and DR estimates before promotion.

### Reward and constraints

[INFERRED] Use a vector of outcomes internally rather than hiding all objectives in one number: immediate value, interruption cost, delay cost, fatigue, user correction, emergency miss, scam miss, and privacy/system violations. [INFERRED] The bandit may optimize a scalarized utility only after the following lexicographic constraints pass: no ineligible action, certified emergency FNR, no quiet-hour violation, no exploratory mute, and no data outside consent scope.

[INFERRED] A practical scalar for eligible actions is `reply_value + open_value + explicit_positive - interruption_cost - delay_cost - fatigue_cost - reversal_cost`. [INFERRED] Emergency misses and privacy violations should remain release constraints rather than merely receiving large finite penalties, because reward optimization can trade any finite penalty against enough engagement.

### Migration from `adapt.py`

| Phase | Change | Exit criterion |
|---|---|---|
| 0. Decision contract | [INFERRED] Freeze the current cascade as baseline; define action semantics, reason codes, eligibility masks, attribution windows, and local event schema. | [INFERRED] Every decision can be replayed from versioned inputs without storing raw content. |
| 1. Shadow logging | [INFERRED] Log heuristic action, eligible set, counterfactual model scores, outcomes, and censoring; assign propensity 1 only to the chosen deterministic action. | [INFERRED] Event joins, wipe behavior, and safety dashboards pass; do not perform unsupported OPE yet. |
| 2. Behavioral model | [INFERRED] Fit global-plus-local `P(action event | context, route)` heads; initialize the local coefficient mean from `adapt.py` and give it high uncertainty rather than pretending heuristic weights are observations. | [INFERRED] Temporal calibration and subgroup reliability pass. |
| 3. Threshold and abstention | [INFERRED] Deploy NP-certified emergency notify threshold and digest reject region while leaving final routing under the cascade. | [INFERRED] Emergency FNR upper bound and selective-risk targets pass on untouched data. |
| 4. Safe notify/digest exploration | [INFERRED] For opt-in users and contexts where both actions are rule-safe, randomize a small probability and log the exact propensity; mute remains unavailable. | [INFERRED] Adequate overlap/effective sample size and DR lower confidence bound no worse than baseline. |
| 5. Contextual-bandit rollout | [INFERRED] Promote linear Thompson sampling for notify/digest with a conservative baseline constraint; ramp by user cohort. | [INFERRED] Online safety guardrails pass and cost-aware utility improves. |
| 6. Timing optimization | [INFERRED] Add allowed time buckets and digest batching after route selection. | [INFERRED] No urgency-delay or quiet-hour regression; interruption cost decreases. |
| 7. Restricted mute | [INFERRED] Permit learned mute only for explicit user-approved categories or exceptionally high-confidence benign cases, with audit, undo, and no random exploration. | [INFERRED] Very low reversal rate, no emergency leakage, and user-specific approval. |
| 8. Continuous monitoring | [INFERRED] Recalibrate on drift, retain a baseline holdout, expire stale posteriors, and roll back automatically on guardrail breach. | [INFERRED] Sustained utility and calibration across modality, locale, and sparse-user slices. |

### Cold start and privacy

[CORROBORATED] Population-to-person transfer is supported by Gmail's global-plus-personal model and IntelligentPooling's mixed-effects Thompson sampling. [recommended_architecture_and_migration[0]] [17] [recommended_architecture_and_migration[1]] [155] [INFERRED] Initialize each user from a consented global posterior, blend in `adapt.py` as a weak prior, default uncertain messages to digest, use configured quiet hours, and prohibit exploratory mute until enough local evidence exists.

[INFERRED] Store each user's posterior sufficient statistics, calibration state, and event log locally; encrypt at rest; make learning opt-in; expose pause/reset controls; and implement wipe-right by deleting raw local events, attribution joins, posteriors, calibration buffers, and any queued aggregate update. [INFERRED] If cross-user learning is permitted, transmit only clipped, aggregated updates with explicit consent and revocation semantics; privacy-preserving aggregation does not replace eligibility or consent.

## Top 10 Papers

1. [VERIFIED] [top_10_papers[0]] [89] - Introduces the expected-cost-of-interruption framework that should anchor the router's utility model.
2. [VERIFIED] [top_10_papers[1]] [10] - Establishes LinUCB, contextual personalization, and replay evaluation on real traffic.
3. [VERIFIED] [top_10_papers[2]] [127] - Supplies a principled uncertainty-driven exploration rule suitable for compact local posteriors.
4. [VERIFIED] [top_10_papers[3]] [1] - Directly motivates separating eligibility from reward learning in routing.
5. [VERIFIED] [top_10_papers[4]] [17] - Shows how global and per-user action-probability models can learn from implicit behavior.
6. [VERIFIED] [top_10_papers[5]] [41] - Provides theory for optimizing one error while constraining the more serious error.
7. [VERIFIED] [top_10_papers[6]] [81] - Formalizes risk versus coverage when a model may abstain.
8. [VERIFIED] [top_10_papers[7]] [76] - Gives consistent losses for choosing between model prediction and deferral.
9. [VERIFIED] [top_10_papers[8]] [37] - Provides the central estimator for evaluating new policies from logged partial feedback.
10. [VERIFIED] [top_10_papers[9]] [111] - Turns propensity-weighted evaluation into a variance-aware offline learning objective.

## Three Interview-Grade One-Liners

1. [INFERRED] "Our learning layer is a safety-constrained contextual bandit because it explores only among rule-eligible actions, per Amazon's K-Boot plus Eligibility Control."
2. [INFERRED] "Our notify threshold is Neyman-Pearson calibrated because missed emergencies are a constraint, not an average-loss term, per Tong's NP classification framework."
3. [INFERRED] "Our digest is a selective-prediction reject action because uncertainty should trigger a reversible handoff, not irreversible mute, per Geifman-El-Yaniv and Mozannar-Sontag."

## Synthesis

| Approach | Mechanism | Scope and time horizon | Main trade-off | Evidence base |
|---|---|---|---|---|
| Contextual bandit | [VERIFIED] Learns immediate action reward under partial feedback and exploration. | [INFERRED] Per-message notify/digest and later per-delivery timing. | [VERIFIED] Exploration improves learning but can harm users without eligibility and baseline constraints. | [CORROBORATED] Yahoo and Microsoft provide quantitative evidence; Amazon provides routing simulations. |
| Interruption-cost model | [VERIFIED] Compares message/delay value with context-dependent interruption cost. | [INFERRED] Immediate and short-delay decisions; MDP extension covers fatigue and queue state. | [VERIFIED] Attention inference and cost elicitation can be inaccurate. | [CORROBORATED] Horvitz theory, OASIS experiments, and batching field evidence. |
| NP threshold | [VERIFIED] Constrains a selected conditional error with high probability. | [INFERRED] Safety gate before every learned route. | [VERIFIED] Strong guarantees require enough representative emergencies and fail under drift. | [CORROBORATED] Plug-in and umbrella NP methods plus conformal risk-control work. |
| Selective prediction | [VERIFIED] Trades accepted coverage for lower risk and rejects uncertainty. | [INFERRED] Digest region and out-of-distribution fallback. | [VERIFIED] Lower risk is purchased with more deferral; calibration can degrade. | [CORROBORATED] Chow, Geifman-El-Yaniv, Feng et al., and learning-to-defer theory. |
| OPE and online testing | [VERIFIED] Uses propensities and reward models to estimate counterfactual policy value. | [INFERRED] Offline promotion gates followed by guarded longitudinal experiments. | [VERIFIED] No estimator repairs zero support, hidden confounding, or a bad behavioral proxy. | [CORROBORATED] Replay, DR, and CRM primary papers. |

[CORROBORATED] The central tension is that engagement systems learn fastest by exposing users to alternatives, while interruption management exists to avoid unnecessary exposure. [INFERRED] Eligibility control resolves part of that conflict by allowing exploration only where multiple actions are already safe; conservative rollout resolves the remainder by keeping cumulative performance near the heuristic baseline.

[CORROBORATED] A second tension is between personalization and causal identification: local adaptation makes actions more deterministic just as OPE needs overlap. [INFERRED] The solution is not broad randomization; it is small, opt-in randomization between equally safe notify/digest or timing options, with exact propensities and permanent baseline traffic.

[CORROBORATED] A third tension is reversibility versus observability: mute both risks losing important messages and destroys the feedback needed to learn whether mute was correct. [INFERRED] Digest is therefore not a compromise metric bucket; it is the system's formal reject action, safety valve, and data-collection path.

[CORROBORATED] Finally, privacy and cold start pull in opposite directions because shared data improves initial predictions while local-first design limits pooling. [INFERRED] A global consented prior plus local sufficient statistics is the appropriate compromise: the user gets useful defaults, personalization remains erasable, and the safety cascade remains effective even when no learning data exists.

[INFERRED] The recommended endpoint is consequently not "RL replacing rules." [INFERRED] It is a layered controller in which rules determine feasibility, NP calibration protects emergencies, selective prediction routes uncertainty to digest, a contextual bandit optimizes among safe reversible choices, and OPE plus guarded experiments determine whether the learner earns more authority.

## References

1. *A nonparametric contextual bandit with arm-level eligibility ...*. https://www.amazon.science/publications/a-nonparametric-contextual-bandit-with-arm-level-eligibility-control-for-customer-service-routing
2. *Contextual Bandit for LLM Routing Problems*. https://yaosiqi2003.github.io/notes/Contexual_bandits_for_LLM_routing_problems.pdf
3. *http://capitalone.science/blog/capital-one-at-acl-2026*. http://capitalone.science/blog/capital-one-at-acl-2026
4. *Contextual Bandit Applications in a Customer Support Bot*. https://www.microsoft.com/en-us/research/publication/contextual-bandit-applications-in-a-customer-support-bot
5. *Ashmit Shrivastava*. http://linkedin.com/in/ashmit-shrivastava
6. *Contextual bandits: The next step in personalization*. https://www.optimizely.com/field-notes/articles/contextual-bandits-in-personalization
7. *maxkasy/ThompsonHierarchicalApp: App for Thompson ...*. http://github.com/maxkasy/ThompsonHierarchicalApp
8. *Contextual-Bandit Based Personalized Recommendation ...*. https://ojs.aaai.org/index.php/AAAI/article/view/6125
9. *A contextual-bandit approach to personalized news article ...*. http://ir.webis.de/anthology/2010.wwwconf_conference-2010.67
10. *A Contextual-Bandit Approach to Personalized News Article ...*. https://arxiv.org/abs/1003.0146
11. *Senior Data Scientist, Growth Alliance*. http://careers.hellofresh.com/global/en/job/8026035?gh_jid=8026035&gh_src=bz79aznz1us
12. *Ad-papers/Exploration and Exploitation/A Fast and Simple ...*. https://github.com/wzhe06/Ad-papers/blob/master/Exploration%20and%20Exploitation/A%20Fast%20and%20Simple%20Algorithm%20for%20Contextual%20Bandits.pdf
13. *Multi-armed bandits*. https://www.amazon.science/tag/multi-armed-bandits
14. *Workflow Builder - Courier*. http://courier.com/platform/workflow-automations
15. *A contextual-bandit approach to personalized news article ...*. https://www.semanticscholar.org/paper/A-contextual-bandit-approach-to-personalized-news-Li-Chu/ec0072bc37f83f1a81459df43289613e04cc61e1
16. *Publications – Google Research*. https://research.google/pubs/
17. *The Learning Behind Gmail Priority Inbox - Google Search*. https://research.google.com/pubs/archive/36955.pdf
18. *Machine learning | Apple Developer Documentation*. https://developer.apple.com/design/human-interface-guidelines/machine-learning
19. *Priority Inbox - Gmail - Google*. https://mail.google.com/mail/help/intl/en/priority-inbox.html
20. *The Learning Behind Gmail Priority Inbox - Google Research*. https://research.google/pubs/the-learning-behind-gmail-priority-inbox
21. *Attention-Sensitive Alerting: Integrating Models of Attention ...*. http://erichorvitz.com/attend.htm
22. *Attention-Sensitive Alerting - Microsoft Research*. https://www.microsoft.com/en-us/research/publication/attention-sensitive-alerting
23. [[1301.6707] Attention-Sensitive Alerting - arXiv](https://arxiv.org/abs/1301.6707)
24. *Horwitz Equation as Quality Benchmark In ISO/IEC 17025 ... - Bii*. https://bii.mx/documentos/horwitzCf11.pdf
25. *Paying Attention to Interruption: A Human-Centered Approach ...*. https://www.microsoft.com/en-us/research/video/paying-attention-to-interruption-a-human-centered-approach-to-intelligent-interruption-management
26. *Engineering at Meta - Engineering at Meta Blog*. https://engineering.fb.com/
27. *Feature - Intelligent Delivery*. http://onesignal.com/intelligent-delivery
28. *OneSignal*. http://platform.tracxn.com/a/d/company/5526d75de4b08a540e1c29f3/onesignal#a:about
29. *Machine Learning (ML)*. https://onesignal.com/glossary/machine-learning-ml
30. *Multi-armed Bandit Problem in Reinforcement Learning*. https://www.geeksforgeeks.org/machine-learning/multi-armed-bandit-problem-in-reinforcement-learning
31. *Classification with Reject Option - jstor*. https://www.jstor.org/stable/20445230
32. *Selective prediction-set models with coverage rate guarantees*. https://arxiv.org/pdf/1906.05473
33. *learning to defer · NeurIPS 2025 | paperlist.ai*. https://paperlist.ai/en/conferences/neurips/2025/topics/learning-to-defer
34. *Selective prediction-set models with coverage guarantees - arXiv*. https://arxiv.org/abs/1906.05473
35. *Learning to Defer with an Uncertain Rejector via Conformal ...*. http://openreview.net/pdf?id=SZQJ8K2DUe
36. [[1103.4601] Doubly Robust Policy Evaluation and Learning](https://arxiv.org/abs/1103.4601)
37. *Doubly Robust Policy Evaluation and Learning*. https://icml.cc/2011/papers/554_icmlpaper.pdf
38. *Unbiased offline evaluation of contextual-bandit-based news article ...*. https://dl.acm.org/doi/10.1145/1935826.1935878
39. *Doubly robust off-policy evaluation with shrinkage*. https://arxiv.org/abs/1907.09623
40. *Doubly robust off-policy evaluation with shrinkage*. https://dl.acm.org/doi/abs/10.5555/3524938.3525788
41. *A Plug-in Approach to Neyman-Pearson Classification*. https://jmlr.org/papers/volume14/tong13a/tong13a.pdf
42. *Neyman-Pearson classification algorithms and NP receiver ...*. https://stat.arizona.edu/sites/default/files/2023-09/Journal%20Paper%20091823.pdf
43. [[PDF] Neyman-Pearson classification: parametrics and sample size ...](https://repository.hkust.edu.hk/ir/bitstream/1783.1-101399/1/038287_1.pdf)
44. *Neyman-Pearson classification algorithms and NP receiver ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC5804623
45. *Cost-Sensitive Learning for Imbalanced Classification*. https://machinelearningmastery.com/cost-sensitive-learning-for-imbalanced-classification
46. [[1502.02362] Counterfactual Risk Minimization: Learning from Logged Bandit Feedback](https://arxiv.org/abs/1502.02362)
47. [[1003.5956] Unbiased Offline Evaluation of Contextual-bandit-based News Article Recommendation Algorithms](https://arxiv.org/abs/1003.5956)
48. *ACM Digital Library*. https://dl.acm.org/
49. *Constrained Policy Optimization for Controlled Contextual Bandit ...*. https://ceur-ws.org/Vol-3215/2.pdf
50. *Contextual Bandits with Budgeted Information Reveal - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11503011
51. *Nonparametric Kernel Clustering with Bandit Feedback arXiv https://arxiv.org › stat*. https://arxiv.org/abs/2601.07535
52. *Contextual Bandits For Route Planning*. https://www.meegle.com/en_us/topics/contextual-bandits/contextual-bandits-for-route-planning
53. *Feature - Intelligent Delivery*. https://onesignal.com/intelligent-delivery
54. *Intelligent Timing*. https://www.braze.com/docs/user_guide/brazeai/intelligence_suite/intelligent_timing
55. *Working at Braze*. http://greatplacetowork.com/certified-company/7010448
56. *Customer Case Studies*. https://onesignal.com/case-studies
57. *Increase Your Push Notification CTR with Intelligent Delivery*. https://onesignal.com/blog/increase-open-rates-by-up-to-23-percent-with-intelligent-delivery
58. *Schedule*. https://foresightbandit.cps.golf/onlineresweb/search-teetime?CourseId=1&source=cat
59. *Multi-Armed Bandits at Swiggy: Part 1 | by Shreyas Mangalgi Swiggy Bytes — Tech Blog https://bytes.swiggy.com › multi-armed-bandits-at-swig...*. https://bytes.swiggy.com/multi-armed-bandits-at-swiggy-5b1a4b1c2724
60. *Schedule*. https://bandits.com/schedule
61. *Multi-Armed Bandits with Metric Movement Costs*. https://research.google/pubs/multi-armed-bandits-with-metric-movement-costs
62. *Contextual Multi-Armed Bandits*. https://research.google.com/pubs/archive/37042.pdf
63. *Notification Load Calculator - Interruption Cost and Focus ...*. https://www.calculator-cloud.com/everydaylife/notification-load-calculator
64. *Notification Distraction Cost Calculator | Estimate Annual ...*. https://agentcalc.com/notification-distraction-cost-calculator
65. *Interruption Cost Design – Measuring What Notifications ...*. https://www.lifeblogs.org/tech/interruption-cost-design-measuring-what-notifications-actually-take-from-the-brain.html
66. *Evaluating the Impact of Interruptive Alerts within a Health System*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6881214
67. *Effects of Intelligent Notification Management on Users and ...*. http://interruptions.net/literature/Iqbal-CHI08.pdf
68. *Overview - Apple Machine Learning Research*. https://machinelearning.apple.com/
69. *Apple Developer*. https://developer.apple.com/
70. *A New Ranking Framework for Better Notification Quality on ...*. https://engineering.fb.com/2025/09/02/ml-applications/a-new-ranking-framework-for-better-notification-quality-on-instagram
71. *Machine Learning Manager, Notifications Relevance - Greenhouse*. http://job-boards.greenhouse.io/reddit/jobs/7846885
72. *Improving Fairness and Accuracy by Learning to Defer*. https://proceedings.neurips.cc/paper_files/paper/7853-predict-responsibly-improving-fairness-and-accuracy-by-learning-to-defer.pdf
73. *Consistent Estimators for Learning to Defer to an Expert*. https://proceedings.mlr.press/v119/mozannar20b/mozannar20b.pdf
74. *Improving Fairness and Accuracy by Learning to Defer*. https://arxiv.org/abs/1711.06664
75. *Improving Fairness and Accuracy by Learning to Defer*. https://proceedings.neurips.cc/paper/2018/hash/09d37c08f7b129e96277388757530c72-Abstract.html
76. *Consistent Estimators for Learning to Defer to an Expert*. https://arxiv.org/abs/2006.01862
77. *Meta Research*. https://research.facebook.com/
78. *- Engineering at Meta*. https://engineering.fb.com/2025/09/02/ml-applications/a-new-ranking-framework-for-better-notification-quality-on-instagram/attachment/a-new-ranking-framework-for-better-notification-quality-on-instagram
79. *Machine Learning at Meta - Meta Careers*. https://www.metacareers.com/blog/machine-learning-at-facebook
80. [[2112.03210v1] Contextual Bandit Applications in Customer Support Bot](https://arxiv.org/abs/2112.03210v1)
81. [[1705.08500] Selective Classification for Deep Neural Networks](https://arxiv.org/abs/1705.08500)
82. *Verifying your browser | OpenReview*. https://openreview.net/pdf?id=SZQJ8K2DUe
83. *Batching smartphone notifications can improve well-being*. https://www.sciencedirect.com/science/article/pii/S0747563219302596
84. *Multi Armed Bandit Marketing Optimization*. https://www.braze.com/resources/articles/multi-armed-bandit
85. *Batching smartphone notifications can improve well-being*. https://scholars.duke.edu/display/pub1402953
86. *Batching smartphone notifications can improve well-being*. https://www.sciencedirect.com/science/article/abs/pii/S0747563219302596
87. *Batching Notifications Can Improve Attention, Well-Being, and ...*. https://communities.springernature.com/posts/batching-notifications-can-improve-attention-well-being-and-productivity
88. *Batching smartphone notifications can improve well-being*. https://www.researchgate.net/publication/334490090_Batching_smartphone_notifications_can_improve_well-being
89. *Attention-Sensitive Alerting* Eric Horvitz, Andy Jacobs, ...*. https://interruptions.net/literature/Horvitz-UAI99-attention-sensitive-alerting.pdf
90. *ECI*. https://www.nuvei.com/platforms/eci
91. *Current Issues, Press Releases etc. Search*. https://www.eci.gov.in/issue-details-page/press-releases
92. *Newsroom - Apple*. https://www.apple.com/newsroom
93. *User Notifications | Apple Developer Documentation*. https://developer.apple.com/documentation/usernotifications
94. *Introducing Apple Intelligence for iPhone, iPad, and Mac*. https://www.apple.com/newsroom/2024/06/introducing-apple-intelligence-for-iphone-ipad-and-mac
95. *Apple Intelligence gets even more powerful with new capabilities ...*. https://www.apple.com/newsroom/2025/06/apple-intelligence-gets-even-more-powerful-with-new-capabilities-across-apple-devices
96. [[1611.06426] Conservative Contextual Linear Bandits](https://arxiv.org/abs/1611.06426)
97. [[2208.02814] Conformal Risk Control](https://arxiv.org/abs/2208.02814)
98. *relevanceScore | Apple Developer Documentation*. https://developer.apple.com/documentation/usernotifications/unnotificationcontent/relevancescore
99. *LinkedIn Engineering*. https://engineering.linkedin.com/
100. *7 Brilliant Push Notification Case Studies You Must Read*. https://www.moengage.com/learn/push-notification-case-studies
101. *Bandit*. https://github.com/pycqa/bandit
102. *Send Your Emails at the Perfect Time with Send Time ...*. https://www.mailgun.com/blog/product/send-time-optimization-announcement
103. *Push notification psychology: How timing and messaging ...*. https://customer.io/learn/mobile-marketing/push-notification-psychology
104. *Safe Exploration for Optimizing Contextual Bandits*. https://dlnext.acm.org/doi/fullHtml/10.1145/3385670
105. *Safe Exploration for Optimizing Contextual Bandits*. https://arxiv.org/abs/2002.00467v1
106. *Contextual Bandits with Linear Payoff Functions - PMLR*. https://proceedings.mlr.press/v15/chu11a.html
107. *Safe Policy Improvement with Baseline Bootstrapping - arXiv.org*. https://arxiv.org/pdf/1712.06924v3
108. *Safe Policy Improvement with Soft Baseline Bootstrapping*. https://www.microsoft.com/en-us/research/wp-content/uploads/2019/07/ECML2019___Soft_SPIBB-8.pdf
109. *Bandit Learning with Implicit Feedback*. https://keg.cs.tsinghua.edu.cn/persons/jietang/publications/NIPS18-Qi-et-al-Bandit-Learning-with-Implicit-Feedback.pdf
110. *Bandit Learning with Implicit Feedback*. https://papers.nips.cc/paper/7958-bandit-learning-with-implicit-feedback
111. [[PDF] Batch Learning from Logged Bandit Feedback through ...](https://jmlr.org/papers/volume16/swaminathan15a/swaminathan15a.pdf)
112. *Effective Evaluation Using Logged Bandit Feedback from ...*. https://arxiv.org/pdf/1703.06180.pdf
113. *Thompson sampling - Wikipedia*. https://en.wikipedia.org/wiki/Thompson_sampling
114. *Analysis of Thompson Sampling for the Multi-armed Bandit Problem*. https://proceedings.mlr.press/v23/agrawal12.html
115. *Trackly SMS - SMS Marketing Platform for Performance Marketers*. http://tracklysms.com/
116. [[PDF] A Tutorial on Thompson Sampling - Stanford University](https://web.stanford.edu/~bvr/pubs/TS_Tutorial.pdf)
117. *A Label-Noise-Adjusted Neyman–Pearson Umbrella Algorithm*. https://www.tandfonline.com/doi/abs/10.1080/01621459.2021.2016423
118. *Bounding the average sensitivity and noise ...*. https://dl.acm.org/doi/10.1145/1806689.1806763
119. *Neyman-Pearson classification: parametrics and sample size ...*. https://www.jmlr.org/papers/v21/18-577.html
120. *Neyman-Pearson classification algorithms and NP receiver ...*. https://www.science.org/doi/10.1126/sciadv.aao1659
121. *Marginal Density Ratio for Off-Policy Evaluation in Contextual Bandits*. https://openreview.net/forum?id=noyleECBam
122. *OFFLINE POLICY EVALUATION IN A CONTEXTUAL BANDIT PROBLEM*. https://math.uchicago.edu/~may/REU2019/REUPapers/Kim%2CSangHoon.pdf
123. *Offline Evaluation of Multi-Armed Bandit Algorithms in Python ...*. https://jamesrledoux.com/algorithms/offline-bandit-evaluation
124. *Doubly Robust Estimator for Off-Policy Evaluation with Large ...*. https://ieeexplore.ieee.org/document/10372057
125. *Effective Off-Policy Evaluation and Learning in Contextual ...*. https://arxiv.org/abs/2408.11202
126. *Thompson Sampling for Contextual Bandits with Linear Payoffs*. https://proceedings.mlr.press/v28/agrawal13.html
127. *Thompson Sampling for Contextual Bandits with Linear Payoffs*. https://arxiv.org/abs/1209.3352
128. *Bandits: Thompson Sampling and Contextual Bandits*. https://lucasjanson.fas.harvard.edu/courses/10.pdf
129. [[1506.03378] On the Prior Sensitivity of Thompson Sampling](https://arxiv.org/abs/1506.03378)
130. *Contextual Bandits in Recommender Systems: A Simple Experiment*. https://januverma.substack.com/p/contextual-bandits-in-recommender
131. *Risk Alerts – Transaction*. https://docs.nuvei.com/documentation/control-panel-docs/risk/risk-alerts-transaction
132. *Customer reviews for Equate Omeprazole Delayed-Release ...*. https://www.walmart.com/reviews/product/14706053?page=197
133. *eCDR – Electronic Court Disposition Reporting NJ Courts (.gov) https://www.njcourts.gov › Attorneys*. https://www.njcourts.gov/attorneys/ecdr
134. *Customer reviews for Equate Omeprazole Delayed ...*. https://www.walmart.com/reviews/product/49058078?page=3
135. *Customer reviews for Equate Omeprazole Delayed ...*. https://www.walmart.com/reviews/product/14706053
136. *A New Ranking Framework for Better Notification Quality on ...*. http://engineering.fb.com/2025/09/02/ml-applications/a-new-ranking-framework-for-better-notification-quality-on-instagram
137. *Notification Settings*. https://help.instagram.com/105448789880240
138. *Notification of Results and Scoring - Inteleos*. https://www.inteleos.org/resource/notification-of-results-and-scoring
139. *Understanding Post Notifications On Instagram*. https://blog.momswithapps.com/2016/03/28/understanding-post-notifications-instagram
140. *Checking your browser - reCAPTCHA*. https://pmc.ncbi.nlm.nih.gov/articles/PMC8431448/
141. *Can Less be More?: Contrasting Limited, Unlimited, and Automatic Picture Capture for Augmenting Memory Recall: Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies: Vol 1, No 2*. https://dl.acm.org/doi/10.1145/3090086
142. [[1706.04008] Recurrent Inference Machines for Solving Inverse Problems](https://arxiv.org/abs/1706.04008)
143. [[2103.02197] Decoding Event-related Potential from Ear-EEG Signals based on Ensemble Convolutional Neural Networks in Ambulatory Environment](https://arxiv.org/abs/2103.02197)
144. *Threshold Optimization for Classification Calculator*. https://metricgate.com/docs/threshold-optimization-classification
145. *The foundations of cost-sensitive learning*. https://dl.acm.org/doi/10.5555/1642194.1642224
146. *The Foundations of Cost-Sensitive Learning*. https://cseweb.ucsd.edu/~elkan/rescale.pdf
147. *Cost-sensitive thresholding over a two-dimensional decision region for fraud detection - ScienceDirect*. http://sciencedirect.com/science/article/pii/S0020025523015414
148. *(PDF) The Foundations of Cost-Sensitive Learning - ResearchGate*. https://www.researchgate.net/publication/2365611_The_Foundations_of_Cost-Sensitive_Learning
149. *Temperature Scaling Calibration Calculator | MetricGate*. http://metricgate.com/docs/temperature-scaling-calibration
150. *On Calibration of Modern Neural Networks*. http://proceedings.mlr.press/v70/guo17a.html
151. *Confidence Calibration of Classifiers with Many Classes - arXiv*. http://arxiv.org/html/2411.02988v2
152. *On Calibration of Modern Neural Networks*. http://arxiv.org/pdf/1706.04599
153. *Probability Calibration Explained: Why AI Confidence Scores Are Often Wrong (2026) - YouTube*. http://youtube.com/watch?v=hVqm76j3F1g
154. [[1909.03539] Personalized HeartSteps: A Reinforcement ...](https://ar5iv.labs.arxiv.org/html/1909.03539)
155. *IntelligentPooling: practical Thompson sampling for mHealth*. https://link.springer.com/article/10.1007/s10994-021-05995-8
156. [[1909.03539] Personalized HeartSteps: A Reinforcement ...](https://arxiv.org/abs/1909.03539)
157. *IntelligentPooling: Practical Thompson Sampling for mHealth*. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8494236
158. *Personalized HeartSteps: A Reinforcement Learning Algorithm ...*. https://arxiv.org/pdf/1909.03539
159. *Delayed Feedback in Generalised Linear Bandits Revisited*. https://arxiv.org/pdf/2207.10786v2
160. *Switchback experiments: Overview and considerations*. https://www.statsig.com/blog/switchback-experiments
161. *Guardrail metrics: The complete guide to balanced product growth*. https://mixpanel.com/blog/guardrail-metrics
162. *What are guardrail metrics in A/B tests? - Statsig*. https://www.statsig.com/blog/what-are-guardrail-metrics-in-ab-tests
163. *Switchback Tests and Randomized Experimentation Under ...*. https://careersatdoordash.com/blog/switchback-tests-and-randomized-experimentation-under-network-effects-at-doordash
