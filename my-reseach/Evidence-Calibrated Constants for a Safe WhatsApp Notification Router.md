# Evidence-Calibrated Constants for a Safe WhatsApp Notification Router

## Executive Summary

- **Prospect Parameters**: Tversky and Kahneman's 1992 median estimates were gain curvature alpha = 0.88, loss curvature beta = 0.88, and loss aversion lambda = 2.25; their probability-weighting exponents were separately gamma = 0.61 and delta = 0.69 [executive_summary[0]] [23]. -> Use 0.88 as a curvature anchor, but do not conflate the paper's value-function, probability-weighting, and loss-aversion parameters.
- **Router Equation Mismatch**: The proposed transform equals `sigmoid(gamma_u * logit(u) - log(lambda_u))`; inserting lambda = 2.25 moves the 0.5-output threshold from input 0.50 to approximately 0.715. -> Start production with `gamma_u = 0.88, lambda_u = 1.0`; test 2.25 only as an explicitly conservative sensitivity arm.
- **Deadline Pressure**: Young et al. found increased risk attractiveness for gains under time pressure, no significant change in outcome-utility curvature, and reduced probability discriminability in loss-framed bets [executive_summary[1]] [181]. -> Represent deadline pressure as a separate monotone log-odds feature, not as a claim that urgency literally has TK loss aversion.
- **No Canonical Hour Curve**: Field studies find strong effects from task complexity, sender, app type, relevance, and breakpoints, but they do not publish a transferable 24-hour interruption-cost curve [executive_summary[2]] [3] [executive_summary[3]] [4]. -> Adopt the auditable seed table below, then replace it with locally estimated user-hour effects.
- **DND Is a Constraint**: Explicit quiet windows convey a user's stated policy, while time of day is only a noisy proxy. Batching notifications three times daily improved reported attention, productivity, mood, control, and stress, while disabling all notifications increased anxiety and fear of missing out [executive_summary[4]] [174]. -> Treat DND as a gate, preserve exceptions narrowly, and prefer digest windows over universal muting.
- **Sparse-User Shrinkage**: A beta-binomial posterior has mean `(x_i + alpha0)/(n_i + alpha0 + beta0)`, shrinking small histories toward the population and allowing large histories to dominate [executive_summary[5]] [17]. -> Fit `alpha0,beta0` from the 40 users by beta-binomial marginal likelihood; use prior strength `kappa = 10` only as a fallback.
- **Benchmarks Are Sanity Checks**: Braze reported direct-open rates of 6.1% on Android and 2.0% on iOS across more than 500 apps and 6.5B pushes, but direct opens exclude later influenced opens [executive_summary[6]] [34]. -> Do not import vendor rates as the WhatsApp prior when local user data exist.
- **Hard Scam Guardrail**: A weighted safety penalty cannot guarantee that a forbidden action will never be selected. Preemptive shielding instead presents the learner with only safe actions [executive_summary[7]] [66]. -> When `scam_ask = true`, remove `mute` before softmax; retain a soft loss only to keep the unmasked model aligned.
- **Constraint-Driven Weights**: CPO, conservative bandits, and primal-dual CMDP methods formulate safety as constraints rather than relying only on reward shaping [executive_summary[8]] [69] [executive_summary[9]] [71]. -> Normalize each loss, use the starting weights below, and migrate interruption and calibration terms to projected dual updates.
- **Verification Needs Local Gates**: Guo et al. define ECE and use 15 equal-width bins, but do not define a universal value for "well calibrated" [executive_summary[10]] [86]. -> Pre-register router-specific gates such as ECE <= 0.03 overall, ECE <= 0.05 on priority slices, and user-block-bootstrap confidence intervals.
- **OPE Requires Exploration Support**: IPS is valid only where the logging policy assigns positive probability to actions considered by the target policy; clipping reduces variance but introduces bias [executive_summary[11]] [105]. -> Log action propensities, report IPS, SNIPS, and doubly robust estimates, and refuse comparisons with inadequate overlap.

Scope note: the local `MATH_FRAMEWORK.md` file was not accessible through the available research tools. The equations and flagged gaps in the prompt were therefore treated as the framework specification.

## 1. Prospect Theory: Preserve 0.88, Reinterpret 2.25

### What the 1992 estimates actually mean

Tversky and Kahneman estimated cumulative prospect theory from 25 Berkeley and Stanford graduate students participating in three one-hour sessions. Subjects made computer-administered choices between risky prospects and certain outcomes, covering 28 positive and 28 negative prospects. The authors fit each subject separately with nonlinear regression and reported medians across subjects [1_prospect_theory_preserve_0_88_reinterpret_2_25[0]] [23].

| Symbol in TK 1992 | Estimate | Meaning in the paper | Router implication |
|---|---:|---|---|
| `alpha` | 0.88 | Curvature for gains, `v(x)=x^alpha` | Defensible cold-start anchor for mild curvature |
| `beta` | 0.88 | Curvature for losses, `v(x)=-lambda*(-x)^beta` | Not a second urgency parameter |
| `lambda` | 2.25 | Relative slope for losses versus gains | Not automatically an urgency threshold |
| `gamma` | 0.61 | Probability weighting for gains | Do not confuse with the router's exponent |
| `delta` | 0.69 | Probability weighting for losses | Not used by the proposed router equation |

This resolves a notation trap in the question. The commonly repeated `0.88, 0.88, 2.25` triple is `alpha, beta, lambda` for the value function. It is not `alpha, gamma, lambda` in the notation of the original paper.

The authors also cautioned that decision weights depend on prospect formulation, outcome spacing, and the number and level of outcomes. A later multinational replication involved 4,098 participants in 19 countries and 13 languages; 94% of items and 12 of 13 theoretical contrasts replicated, but country and within-person heterogeneity remained substantial [1_prospect_theory_preserve_0_88_reinterpret_2_25[1]] [76]. That replication supports the qualitative patterns, not a universal numerical interval for every fitted parameter. There is therefore no single accepted "replication range" that can be transplanted into notification urgency.

### Recommended router mapping

The router transform can be rewritten exactly as:

```text
u_perceived = sigmoid(gamma_u * logit(u) - log(lambda_u))
```

Its behavior is therefore different from TK's piecewise value function. At `gamma_u=0.88, lambda_u=1`, inputs `0.10, 0.25, 0.50, 0.75, 0.90` map to approximately `0.126, 0.276, 0.500, 0.724, 0.874`. With `lambda_u=2.25`, the same inputs map to `0.060, 0.145, 0.308, 0.539, 0.754`. The latter is a strong global suppression of urgency.

**Recommended default:**

```text
gamma_u = 0.88
lambda_u = 1.00
sensitivity gamma_u in {0.70, 0.88, 1.00}
sensitivity lambda_u in {1.00, 1.50, 2.25}
```

Young et al.'s three experiments used certainty equivalents for binary bets. Time pressure increased risk attractiveness for gains without significantly changing outcome-utility curvature; in loss-framed bets it reduced probability discriminability, while behavior was strongly risk seeking in both pressure conditions [1_prospect_theory_preserve_0_88_reinterpret_2_25[2]] [118]. That supports a separate deadline-pressure input, not changing `gamma_u` and calling the result psychological estimation.

Use a monotone odds shift:

```text
u_deadline = sigmoid(logit(u_base) + b_deadline*d)
b_deadline_start = log(2) = 0.693
b_deadline_grid = {0, log(2), log(4)}
u_perceived = transform(u_deadline, gamma_u=0.88, lambda_u=1.0)
```

Here `d` is normalized deadline pressure in `[0,1]`. `log(2)` means maximal pressure initially doubles the odds of urgency. This coefficient is an engineering prior, not a published behavioral constant, and should be constrained nonnegative and selected by forward validation.

**Decision-ready insight:** retain 0.88 as a mild curvature anchor, but make lambda neutral unless product policy explicitly wants a 0.715 activation threshold. Treat the 2.25 result as a sensitivity case, not a scientific mandate.

## 2. Sensorless ECI: Metadata Can Seed Cost, Not Reveal Attention

### What field studies support

Mehrotra et al. studied 20 users, 10,372 in-the-wild notifications, and 474 questionnaires. Task complexity correlated with perceived disruption, communication notifications were treated as especially important, and sender relationship changed response behavior. Notifications from partners had a mean decision time of 3.315 seconds, compared with 11.93 seconds for extended family and 8.146 seconds for service providers. High-priority notifications were handled in 11.94 seconds versus 25.91 seconds for low-priority notifications [2_sensorless_eci_metadata_can_seed_cost_not_reveal_attention[0]] [3].

Iqbal and Bailey provide a useful office case study. Their system deferred notifications to task breakpoints rather than relying on clock time alone. Relevant notifications produced less frustration than general-interest ones, with means of 3.59 and 4.98 on a seven-point scale. For relevant notifications, breakpoint delivery reduced reaction time from 4.08 to 3.07 seconds, at the cost of an average 88.6-second deferral [2_sensorless_eci_metadata_can_seed_cost_not_reveal_attention[1]] [4]. The mechanism is task resumption cost, not simply "morning is bad."

A larger mobile study found that messenger alerts were clicked more quickly than news alerts and were rated as highly important; half of observed notification interactions occurred within 30 seconds, while later interaction became much less likely after five minutes [2_sensorless_eci_metadata_can_seed_cost_not_reveal_attention[2]] [107]. Pielot et al.'s one-week study of 15 users likewise found that message and email latency differed by workday/weekend context and that message volume dropped overnight [2_sensorless_eci_metadata_can_seed_cost_not_reveal_attention[3]] [112].

Together these studies justify hour, sender class, message class, and personal history as features. They do not justify claiming that a fixed hourly table estimates an actual latent attention state.

### Adoptable 24-hour seed profile

The following is a **router seed**, not a published canonical curve. It is normalized to `[0,1]`, uses the user's local time, raises expected cost during likely sleep and office focus blocks, and lowers it around lunch and personal evening periods. Its shape is consistent with the temporal patterns above and with breakpoint research, but every numeric entry is an engineering initialization.

| Local hour | Relative interruption cost | Initial interpretation |
|---:|---:|---|
| 00 | 0.95 | Likely sleep or late-night quiet |
| 01 | 1.00 | Likely sleep |
| 02 | 1.00 | Likely sleep |
| 03 | 1.00 | Likely sleep |
| 04 | 1.00 | Likely sleep |
| 05 | 0.95 | Likely sleep |
| 06 | 0.85 | Wake transition |
| 07 | 0.65 | Morning routine |
| 08 | 0.55 | Commute or pre-work transition |
| 09 | 0.72 | Work focus block |
| 10 | 0.78 | Work focus block |
| 11 | 0.70 | Work focus block |
| 12 | 0.48 | Lunch breakpoint |
| 13 | 0.66 | Return-to-work transition |
| 14 | 0.76 | Work focus block |
| 15 | 0.80 | Work focus block |
| 16 | 0.74 | Work focus block |
| 17 | 0.58 | Workday transition |
| 18 | 0.44 | Commute or personal transition |
| 19 | 0.38 | Personal availability |
| 20 | 0.40 | Personal availability |
| 21 | 0.52 | Evening wind-down |
| 22 | 0.72 | Quiet-window onset |
| 23 | 0.88 | Likely sleep onset |

There is no defensible universal "office versus personal" curve. Instead, use the table as a shared intercept and learn sender-specific residuals. Personal messages can be welcome in the evening while business alerts are costly; during office hours the ordering can reverse.

### ECI implementation without sensors

Use four coarse latent states: `sleep_or_DND`, `focused`, `transition`, and `available`. Estimate `p(A_j|E)` with a regularized multinomial model using only available features:

```text
sin(hour), cos(hour), weekday/weekend,
DND active, group/personal/business,
text/image/voice, urgency class, promo/scam class,
shrunk user engagement rate, user-by-hour residual
```

Initially, derive `p(A|E)` from the seed table. As outcomes accrue, fit it from engagement-within-5-minutes, engagement-within-30-minutes, and no-observed-engagement indicators. Train only on observable exposures or apply the censored-feedback/propensity correction; a muted message does not reveal whether the user was available.

Keep message value separate from cognitive interruption cost. A high-priority message's fast response does not prove that it is cognitively cheap. A practical net decision score is:

```text
net_value(action) = expected_engagement_benefit
                  + safety_or_urgency_benefit
                  - interruption_cost
```

Use these initial message-cost multipliers, again labeled as engineering values: urgent personal `0.60`, ordinary personal `0.85`, business `1.00`, group `1.10`, promotional `1.35`. Fit them later under nonnegative constraints. Relevant-content and priority findings justify the ordering, not the precise numbers [2_sensorless_eci_metadata_can_seed_cost_not_reveal_attention[0]] [3] [2_sensorless_eci_metadata_can_seed_cost_not_reveal_attention[1]] [4].

DND should not merely add 0.2 to cost. It should make `notify` infeasible or assign it effectively infinite cost, except for explicitly specified exception classes. For a scam ask, remove `mute`; whether `notify` must also override DND is a separate product-policy decision.

**Decision-ready insight:** seed ECI with an auditable hourly prior, but let DND and action feasibility dominate. Learn personal and sender-class residuals rather than pretending the clock reveals attention.

## 3. Forty-User Beta-Binomial Prior Beats Raw Sparse Rates

### Recommended hierarchical construction

For user `i`, let `x_i` be engagements among `n_i` eligible, observable notification exposures within a predeclared response horizon. The conjugate model is:

```text
p_i ~ Beta(alpha0, beta0)
x_i | p_i ~ Binomial(n_i, p_i)
p_i | x_i,n_i ~ Beta(alpha0+x_i, beta0+n_i-x_i)
E[p_i | data] = (x_i+alpha0)/(n_i+alpha0+beta0)
```

Write `mu = alpha0/(alpha0+beta0)` and `kappa = alpha0+beta0`. The posterior mean becomes:

```text
(n_i/(n_i+kappa))*(x_i/n_i)
+ (kappa/(n_i+kappa))*mu
```

This makes shrinkage transparent. With `kappa=10`, histories of 5, 10, and 15 observations receive data weights of 0.33, 0.50, and 0.60. With `kappa=20`, the same weights are 0.20, 0.33, and 0.43. Low-volume users therefore borrow more population strength, while established users retain personal behavior [3_forty_user_beta_binomial_prior_beats_raw_sparse_rates[0]] [17].

Fit `alpha0,beta0` by maximizing the beta-binomial marginal likelihood across the 40 users:

```text
sum_i [log B(x_i+alpha0, n_i-x_i+beta0)
       - log B(alpha0,beta0)]
```

For evaluation, estimate the hyperparameters inside each temporal training fold. For scoring a held-out user, use a leave-one-user-out hyperprior so that the user's test outcomes cannot influence its prior. Stratify only when the data support it, for example separate personal and business priors if each stratum has enough users; otherwise partial-pool the sender-class effect in a hierarchical logistic model.

If 40 users are too few for stable marginal-likelihood estimation, use this fallback:

```text
mu = total engagements / total observable exposures
kappa = 10
alpha0 = 10*mu
beta0 = 10*(1-mu)
```

Select `kappa` from `{5,10,20}` by forward-chaining user-level log loss. Do not select it by in-sample fit. For illustration only, if the local population mean is 0.30, the fallback is `Beta(3,7)`. A user with 2 engagements in 5 exposures gets posterior mean `5/15 = 0.333`; the raw 0.40 rate is appropriately pulled toward 0.30.

James-Stein is the conceptual precedent for pooling noisy group estimates, but direct James-Stein shrinkage is designed for approximately normal means and can leave the `[0,1]` domain. Beta-binomial or hierarchical logistic shrinkage is the natural implementation for binary engagement.

### External notification benchmarks

| Source | Reported measure | Value | Use in this router |
|---|---|---:|---|
| Braze, 2016 | Direct open after tapping push, Android | 6.1% | Broad sanity check only |
| Braze, 2016 | Direct open after tapping push, iOS | 2.0% | Broad sanity check only |
| Pushwoosh, Q4 2024-Q2 2025 | Media/entertainment recipient CTR, iOS | 0.83% | Category-specific lower benchmark |
| Pushwoosh, Q4 2024-Q2 2025 | Media/entertainment recipient CTR, Android | 1.69% | Category-specific lower benchmark |
| Large-scale mobile study | Messenger mean click latency | 0.25 minutes | Evidence of fast handling, not an open-rate prior |

Braze's analysis covered more than 500 apps and 6.5B push notifications, but it also distinguishes direct opens from influenced opens, where the user sees a notification and opens the app later [3_forty_user_beta_binomial_prior_beats_raw_sparse_rates[1]] [34]. Pushwoosh excludes silent and transactional pushes and weights CTR by recipients; its published categories do not include a directly comparable messaging-app class [3_forty_user_beta_binomial_prior_beats_raw_sparse_rates[2]] [31]. The large-scale mobile study establishes that messenger alerts are unusually important and fast, but does not provide a WhatsApp engagement probability [3_forty_user_beta_binomial_prior_beats_raw_sparse_rates[3]] [107].

**Decision-ready insight:** use the 40-user population as the prior. External rates are useful only for detecting a gross instrumentation error, such as an alleged 90% direct-tap rate, not for setting `alpha0,beta0`.

## 4. Hard Scam Masks Plus Constraint-Driven Training

### Why the mask must sit outside the MLP

Safe-RL literature distinguishes optimizing expected performance with penalties from enforcing admissible behavior. Garcia and Fernandez survey both modified objectives and methods that alter exploration or policy selection to respect constraints [4_hard_scam_masks_plus_constraint_driven_training[0]] [51]. Alshiekh et al.'s preemptive shield supplies only actions that satisfy the specification; a post-posed shield instead corrects an unsafe selected action [4_hard_scam_masks_plus_constraint_driven_training[1]] [66].

For this finite router, preemptive shielding is simple:

```python
allowed = [NOTIFY, DIGEST, MUTE]
if scam_ask:
    allowed.remove(MUTE)
masked_logits = logits.copy()
for action not in allowed:
    masked_logits[action] = -inf
prob = softmax(masked_logits)
```

This guarantees unmuteability only conditional on the scam detector and rule execution being correct. It does not protect against a false-negative detector. Choose the scam threshold under a Neyman-Pearson formulation: minimize false positives subject to a predeclared upper bound on false negatives. The NP framework explicitly treats one error class as constrained rather than folding both into one average [4_hard_scam_masks_plus_constraint_driven_training[2]] [26].

Keep a defense-in-depth loss on the **pre-mask** distribution:

```text
L_safety = mean_scam [max(0, p_pre_mask(MUTE)-epsilon)^2]
epsilon = 0.01
```

The hinge encourages the MLP to learn the rule instead of depending permanently on the mask. It is not the enforcement mechanism.

### Starting objective weights

Published constrained-learning methods do not supply universal coefficients for a WhatsApp router. CPO seeks near-constraint satisfaction during policy updates [4_hard_scam_masks_plus_constraint_driven_training[3]] [69]. Conservative Linear UCB permits exploration only when cumulative performance remains above a specified fraction of a baseline policy, with high-probability guarantees [4_hard_scam_masks_plus_constraint_driven_training[4]] [71]. Primal-dual CMDP methods update multipliers by subgradient ascent on observed constraint violations [4_hard_scam_masks_plus_constraint_driven_training[5]] [146].

First normalize every auxiliary loss by its training-set baseline or running scale so that one unit has comparable magnitude. Then use:

| Term | Start | Validation grid | Role |
|---|---:|---|---|
| `L_engage` | 1.00 | fixed | Mean binary or multiclass predictive loss |
| `lambda_s` | 1.00 | 0.3, 1, 3 | Auxiliary alignment; hard mask enforces safety |
| `lambda_i` | 0.25 | 0.1, 0.25, 0.5, 1 | Interruption-cost trade-off |
| `lambda_c` | 0.10 | 0.05, 0.1, 0.25 | Differentiable calibration penalty |
| `lambda_r` | 0.0001 | 0.00001, 0.0001, 0.001 | L2 weight decay after feature standardization |

These are recommended engineering starts, not literature constants. Do not optimize binned ECE directly because bins are discontinuous and sample-dependent. Use Brier loss or a differentiable soft-calibration loss during training, and reserve ECE for evaluation.

The preferred second-stage objective replaces fixed interruption and calibration weights with constraints:

```text
min L_engage + lambda_s*L_safety + lambda_r*R(w)
subject to C_interrupt <= budget_interrupt
           C_calibration <= budget_calibration

lambda_k <- max(0, lambda_k + eta_k*(C_k-budget_k))
```

Start dual multipliers at zero and `eta_k=0.01` after loss normalization, testing `{0.003,0.01,0.03}`. Cap multipliers to avoid numerical explosions in the NumPy implementation. A useful conservative deployment constraint is that the candidate's lower-confidence-bound utility must not fall below 95% of the current router; the 5% tolerance is a local product choice inspired by conservative baseline constraints, not a value published for notification systems.

No primary Meta source was found that substantiates the specific phrase "Meta's Thompson-sampling-with-safety." Do not cite that attribution. CLUCB, CPO, shielding, and Neyman-Pearson classification are stronger, verifiable foundations.

**Decision-ready insight:** a hard action mask resolves the categorical scam rule. Use penalties and multipliers for graded costs, not for actions that must be impossible.

## 5. Per-Relation Ablation and Weight-Selection Order

Ablation should answer two different questions: whether a relation improves engagement prediction and whether it improves policy utility after safety and interruption costs. Removing components only from the final model can hide interactions, while adding them only to a weak baseline can overstate standalone value. Run both add-one and leave-one-out comparisons on identical temporal folds [5_per_relation_ablation_and_weight_selection_order[0]] [170].

Use this staged order:

| Stage | Model change | Required comparison |
|---:|---|---|
| 0 | Global-rate and per-user beta-binomial baselines | Establish log-loss, Brier, ECE, utility floors |
| 1 | Standardized linear/logistic model plus hard mask | Test whether the MLP is necessary |
| 2 | Small NumPy MLP plus L2 | Compare discrimination and calibration to Stage 1 |
| 3 | Add censored-feedback gate and propensity features | Check bias reduction on observable outcomes |
| 4 | Add hour/DND/message-type ECI | Test interruption utility and engagement jointly |
| 5 | Add deadline odds shift and prospect transform | Test `gamma_u,lambda_u` sensitivity grid |
| 6 | Add each named relation separately | Trust-urgency, scam-urgency, promo tolerance, identity |
| 7 | Add calibration loss | Check ECE/Brier without harming utility |
| 8 | Add primal-dual interruption constraint | Check constraint satisfaction and baseline safety |

For every named relation, run:

1. Baseline plus relation.
2. Full model minus relation.
3. Full model with relation inputs permuted within user and time block.
4. At least five fixed initialization seeds.
5. Paired user-block bootstrap differences on the same events.

A relation passes only if its 95% confidence interval improves held-out log loss or decision utility, it causes no hard-safety violation, and its benefit survives both add-one and leave-one-out testing. If a relation changes rankings but not predictive loss, retain it only if off-policy utility improves with adequate support.

**Case study:** the prospect transform is especially vulnerable to decorative complexity. If `gamma_u=0.88,lambda_u=1` performs identically to raw urgency, the transform has contributed no empirical value even though its provenance sounds behavioral. Conversely, if the deadline odds shift improves only urgent personal messages but harms promotions, the correct implementation is an interaction or monotone subgroup effect, not a global coefficient.

**Decision-ready insight:** validate equations as falsifiable modules. Behavioral provenance does not exempt a relation from paired temporal ablation.

## 6. B5 Verification: Standard Methods and Local Acceptance Gates

| Method | Standard implementation | Literature-backed requirement | Recommended router gate |
|---|---|---|---|
| Temporal replay | Sort by creation time; train on past events and score the next block before updating; use expanding or rolling folds | Future events must never influence prior fitting, scaling, calibration, or feature construction [6_b5_verification_standard_methods_and_local_acceptance_gates[0]] [139] | Candidate improves user-block-bootstrap utility and log loss in at least 4 of 5 folds; no hard-safety violation |
| Calibration | Reliability diagram plus ECE; Guo et al. use 15 equal-width bins; also report Brier and log loss | ECE is `sum_m |B_m|/n * |accuracy_m-confidence_m|`; no universal pass threshold is defined [6_b5_verification_standard_methods_and_local_acceptance_gates[1]] [86] | ECE <= 0.03 overall, <= 0.05 for scam/urgent and sender slices, and upper bootstrap bound <= 0.05 overall |
| Per-relation ablation | Add-one, leave-one-out, within-block permutation, repeated seeds | Ablation tests component dependence but must preserve the rest of the evaluation setup [6_b5_verification_standard_methods_and_local_acceptance_gates[2]] [170] | Paired 95% CI excludes zero for log loss or utility; safety and calibration are noninferior |
| Poisoning | Inject feasible adversarial events or label flips at controlled contamination levels; retrain and score a clean holdout | Gradient-based poisoning explicitly optimizes test degradation; sanitization alone can fail [6_b5_verification_standard_methods_and_local_acceptance_gates[3]] [83] [6_b5_verification_standard_methods_and_local_acceptance_gates[4]] [108] | Test 1%, 3%, 5%, and 10%; zero masked-action violations; at 5%, clean log-loss degradation <5% and no priority-slice recall drop >5 points |
| IPS OPE | `w_i=pi(a_i|x_i)/mu(a_i|x_i)` and average `w_i*r_i`; also compute SNIPS and doubly robust estimates | Logging propensity must be known and positive wherever target policy has support; clipping trades variance for bias [6_b5_verification_standard_methods_and_local_acceptance_gates[5]] [105] [6_b5_verification_standard_methods_and_local_acceptance_gates[6]] [135] | 100% target-action support, effective sample size >=10% of N, and 95% lower confidence bound on utility lift >0 |

The numeric gates in the last column are proposed release criteria, not universal literature thresholds. The literature specifies estimators, assumptions, and failure modes; application owners must choose tolerances based on harm and sample size.

### Temporal replay details

At each event time, construct features only from earlier events. Refit the beta prior, scalers, calibration model, and MLP inside each fold. Group bootstrap by user rather than event because messages from one user are dependent. Preserve natural class prevalence and report separate results for users with `n<10`, `10<=n<30`, and `n>=30`.

### Poisoning case study

Steinhardt et al. showed that stronger poisoning attacks can break data-sanitization defenses, including with a 3% poisoning fraction in their comparisons [6_b5_verification_standard_methods_and_local_acceptance_gates[4]] [108]. For this router, use four attacks: random engagement-label flips, targeted flips on scam asks, repeated high-engagement promotional events from one user, and valid-range feature extremes designed to maximize an influence approximation.

Defenses should include per-user contribution caps, gradient-norm clipping, bounded features, duplicate/rate checks, and a clean frozen validation window. The hard action mask must remain outside the weight update, so poisoning cannot make `mute` feasible for a detected scam ask.

### IPS case study

Li et al.'s replay method accepts an event only when the evaluated policy chooses the same action as the randomized logging policy, yielding an unbiased but potentially data-inefficient estimate under appropriate randomization [6_b5_verification_standard_methods_and_local_acceptance_gates[0]] [139]. IPS generalizes this with probability weights; SNIPS normalizes the weights, and doubly robust evaluation combines a reward model with propensity correction [6_b5_verification_standard_methods_and_local_acceptance_gates[6]] [135].

If the historical router always muted a context, the data contain no evidence about engagement after notifying in that context. No estimator repairs absent support. The correct result is "not evaluable offline," followed by a small, shielded exploration experiment.

**Decision-ready insight:** acceptance criteria must include estimator validity. A favorable IPS number with no overlap, or a low ECE from a tiny slice, is not deployable evidence.

## 7. Deployment Blueprint and Constant Registry

| Constant or rule | Initial value | Search or fit range | Update policy |
|---|---:|---|---|
| Prospect curvature `gamma_u` | 0.88 | 0.70, 0.88, 1.00 | Select by temporal replay |
| Transform shift `lambda_u` | 1.00 | 1.00, 1.50, 2.25 | Keep 2.25 only if threshold behavior is intended |
| Deadline odds coefficient | `log(2)` | 0, `log(2)`, `log(4)` | Fit nonnegative, monitor urgent slices |
| Beta prior mean `mu` | Local pooled rate | Fitted | Refit inside each training window |
| Beta prior strength `kappa` | MML fit; fallback 10 | 5, 10, 20 | Select by user-level log loss |
| DND rule | Hard notify gate | Policy-defined exceptions | Never learn away from user setting |
| Scam action rule | Remove `mute` | None | Unit-test on every release |
| `lambda_s` | 1.0 | 0.3, 1, 3 | Auxiliary only |
| `lambda_i` | 0.25 | 0.1, 0.25, 0.5, 1 | Replace with dual when stable |
| `lambda_c` | 0.10 | 0.05, 0.1, 0.25 | Train on Brier/soft calibration |
| `lambda_r` | 0.0001 | 0.00001 to 0.001 | Select with feature-standardized replay |
| Dual step size | 0.01 | 0.003, 0.01, 0.03 | Clip dual variables and monitor oscillation |
| ECE release gate | 0.03 overall | Also 0.05 critical slices | Re-estimate with user-block bootstrap |
| IPS ESS gate | 10% of logged N | Report sensitivity | Reject OPE below gate |

Deploy in three phases. First run shadow inference with the hard mask and DND logic active, but preserve current delivery actions. Second, enable only policy changes whose temporal-replay and OPE confidence bounds pass. Third, introduce limited randomized exploration among allowed actions, with logged propensities, to close support gaps.

Version the complete constant registry alongside the model: timezone basis, response horizon, engagement definition, fitted prior, hour table, message multipliers, scam threshold, feasible-action rules, loss normalizers, dual budgets, and calibration method. A number without its semantic definition is not reproducible.

**Decision-ready insight:** the constants form a policy artifact, not just an MLP configuration. Versioning feasibility rules and outcome definitions is as important as versioning weights.

## Synthesis

The evidence supports four different kinds of implementation choice, and treating them as interchangeable is the central design risk.

| Strategy | Mechanism | Appropriate scope | Main trade-off | Evidence base | Time horizon |
|---|---|---|---|---|---|
| Borrowed behavioral anchor | Initializes curvature from elicited risky choices | Prospect-transform sensitivity | Interpretability versus domain mismatch | Small 1992 lottery experiment plus broad qualitative replication | Cold start only |
| Empirical-Bayes prior | Pools sparse user rates through a fitted population distribution | Engagement base rates | Stability versus over-shrinkage | Standard beta-binomial conjugacy and local 40-user data | Refit each window |
| Metadata ECI prior | Maps hour, DND, sender, and message class to expected interruption cost | Sensorless delivery timing | Auditability versus weak attention observability | Mobile field studies and breakpoint experiments | Seed, then personalize |
| Hard shield | Removes forbidden actions before model selection | Scam-ask unmuteability and explicit DND rules | Guarantee conditional on detector correctness | Formal safe-RL shielding | Permanent policy layer |
| Primal-dual constraint | Raises cost when measured constraint violations exceed a budget | Interruption and calibration trade-offs | Adaptive control versus optimization instability | CMDP and constrained-policy literature | Continuous training |
| Replay and OPE | Estimates future or counterfactual utility from chronological logs | Release decisions | Lower bias versus support and variance limits | Contextual-bandit evaluation literature | Every release |

The non-obvious tension is that the most famous constants are the least transferable. The TK numbers come from carefully controlled lotteries, while the beta prior and hour residuals can be estimated directly from this router. Conversely, the most consequential safety choice should not be estimated at all: if `mute` is forbidden for detected scam asks, action feasibility belongs to policy code.

A second tension separates perceived importance from interruption cost. Messenger alerts receive fast responses and high importance ratings, but fast response can coexist with cognitive disruption. The router should model benefit and cost separately, then allow safety and urgency to offset cost at decision time rather than redefining an urgent message as costless.

A third tension concerns sophistication versus evaluability. Adding prospect transformations, ECI interactions, and an MLP can improve fit while making causal attribution and off-policy support worse. The staged ablation plan resolves this by requiring each equation to beat a shrunk linear baseline on the same temporal events, while IPS/DR checks whether improved predictions translate into supported action value.

The resulting architecture is therefore hybrid:

1. **Hard code categorical invariants:** scam asks cannot be muted; DND follows an explicit exception policy.
2. **Borrow only weak initialization anchors:** `gamma_u=0.88`, but use neutral `lambda_u=1.0` in the router-specific transform.
3. **Fit population quantities locally:** beta-binomial prior, sender residuals, hour residuals, calibration parameters, and interruption budgets.
4. **Use constraints for graded harms:** interruption and calibration budgets receive adaptive dual multipliers.
5. **Demand evaluability:** no deployment from ECE alone, and no OPE claim without logged propensities and overlap.

That division gives the builder real starting numbers without falsely presenting engineering choices as universal psychological constants.

## References

1. *A framework for linking notification delivery to the perceptual structure ...*. http://interruptions.net/literature/Iqbal-TOCHI10.pdf
2. *Push Notification Best Practices: 7 UX Tips for Retention*. https://www.boundev.ai/blog/push-notification-best-practices-mobile-engagement
3. *My Phone and Me: Understanding People's Receptivity to Mobile ...*. http://jovermeulen.com/uploads/Research/MehrotraPejovicVermeulenHendleyMusolesi_chi2016.pdf
4. *Effects of Intelligent Notification Management on Users and ...*. http://interruptions.net/literature/Iqbal-CHI08.pdf
5. *Beyond the Buzz: Investigating the Effects of a Notification ...*. http://tandfonline.com/doi/full/10.1080/15213269.2024.2334025
6. *Prospect Theory in Psychology: Loss Aversion Bias*. https://www.simplypsychology.org/prospect-theory.html
7. *Prospect Theory: An Analysis of Decision under Risk - jstor*. https://www.jstor.org/stable/1914185
8. *Estimation of alpha and beta parameters for p ... - Epitools*. https://epitools.ausvet.com.au/betaparamsone
9. *Loss Aversion Explained: Why Losses Hurt 2x More*. https://decodethefuture.org/en/loss-aversion-explained
10. *Prospect theory - Wikipedia*. https://en.wikipedia.org/wiki/Prospect_theory
11. *Organizational Behavior and Human Decision Processes ...*. https://www.sciencedirect.com/journal/organizational-behavior-and-human-decision-processes
12. *Organizational Behavior and Human Decision Processes by Elsevier*. https://sciencedirectelsevier.com/journal/Organizational-Behavior-and-Human-Decision-Processes
13. *Insights - Organizational Behavior and Human Decision Processes*. https://www.sciencedirect.com/journal/organizational-behavior-and-human-decision-processes/about/insights
14. *Time Pressure Affects the Risk Preference and Outcome ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC9963851
15. *Experimental Evidence from Food Choices under Time Pressure*. https://link.springer.com/article/10.1007/s10640-025-01012-x
16. *Shrinkage and empirical Bayes*. https://www2.stat.duke.edu/~pdh10/Teaching/732/Notes/shrinkage.pdf
17. *Understanding beta binomial regression (using baseball ...*. http://varianceexplained.org/r/beta_binomial_baseball
18. *Shrinkage and Empirical Bayes to improve inference*. https://kiwidamien.github.io/shrinkage-and-empirical-bayes-to-improve-inference.html
19. *Beta-Binomial Distribution | Introduction to Statistics*. http://jmp.com/en/statistics-knowledge-portal/inferential-statistics/probability-distributions/beta-binomial-distribution
20. *Dealing with Conversion Metrics? Consider Beta-Binomial ...*. https://medium.com/data-science/dealing-with-conversion-metrics-consider-beta-binomial-model-29733906ff38
21. *Google Scholar*. https://scholar.google.com/
22. *Cumulative prospect theory - Wikipedia*. https://en.wikipedia.org/wiki/Cumulative_prospect_theory
23. *Advances in prospect theory: Cumulative representation of ... CEMI Ehess https://cemi.ehess.fr › tversjy_kahneman_advances*. https://cemi.ehess.fr/docannexe/file/2780/tversjy_kahneman_advances.pdf
24. *Estimating cumulative prospect theory parameters from an ...*. https://link.springer.com/article/10.1007/s11238-016-9582-8
25. *Kahneman & Tversky (1979).pdf - Google Drive*. https://drive.google.com/file/d/1F5hkN0NNgoWbuhhRBVbMgBlKgTlaSAmy/view?usp=sharing
26. *A Plug-in Approach to Neyman-Pearson Classification*. https://jmlr.org/papers/volume14/tong13a/tong13a.pdf
27. *Bandits: Thompson Sampling and Contextual Bandits*. https://lucasjanson.fas.harvard.edu/courses/10.pdf
28. *Thresholds and the confusion matrix | Machine Learning*. https://developers.google.com/machine-learning/crash-course/classification/thresholding
29. *Safety-Aware Algorithms for Adversarial Contextual Bandit*. https://proceedings.mlr.press/v70/sun17a.html
30. *False positives and false negatives*. https://en.wikipedia.org/wiki/False_positives_and_false_negatives
31. *Push notification benchmarks (from Pushwoosh 2025 study)*. https://www.pushwoosh.com/blog/push-notification-benchmarks
32. *Mobile App Push Notification Benchmarks 2026 | Airship*. https://www.airship.com/resources/mobile-app-push-notification-benchmarks-2026
33. *Push Notifications Statistics (2026) - Business of Apps*. https://www.businessofapps.com/marketplace/push-notifications/research/push-notifications-statistics
34. *Push Notification Direct Opens Don't Tell the Whole Story*. https://www.braze.com/resources/articles/digits-vol-1-mobile-marketing-benchmarks
35. *A Marketer's Guide to Push Notification Benchmarks*. https://www.airship.com/blog/a-marketers-guide-to-push-notification-benchmarks
36. [[PDF] Investigation of Notification Deferral Policies - Microsoft](http://microsoft.com/en-us/research/wp-content/uploads/2016/11/bdef_studies.pdf)
37. *The cost of interruption and context switching (2022)*. https://news.ycombinator.com/item?id=35459333
38. *Attention-Sensitive Alerting*. http://erichorvitz.com/attend.htm
39. *Reliability diagrams visualize whether a classifier model needs calibration*. https://github.com/hollance/reliability-diagrams
40. *Calibration Checks: Brier Score and Reliability Diagrams*. https://www.statstest.com/calibration-checks-brier-score-reliability-diagrams
41. *What Is Model Calibration? ECE, Brier Score Explained (2026)*. https://futureagi.com/glossary/model-calibration
42. *Ablation (artificial intelligence) - Wikipedia*. https://en.wikipedia.org/wiki/Ablation_%28artificial_intelligence%29
43. *Expected Calibration Error (ECE): A Step-by-Step Visual ...*. https://towardsdatascience.com/expected-calibration-error-ece-a-step-by-step-visual-explanation-with-python-code-c3e9aa12937d
44. *Counterfactual Evaluation for Recommendation Systems*. https://applyingml.com/resources/counterfactual
45. *Inverse Propensity Scoring & Matching Weights - Emergent Mind*. https://www.emergentmind.com/topics/inverse-propensity-scoring-ips
46. *Counterfactual Risk Minimization - ACM Digital Library*. https://dl.acm.org/doi/10.1145/2740908.2742564
47. *Counterfactual Model Selection in Contextual Bandits ...*. https://dl.acm.org/doi/10.1145/3726302.3730176
48. *Fraud Hidden In Bad Debt: How Data Poisoning Attacks Undermines ...*. http://ieeexplore.ieee.org/document/11277911
49. *Safe Reinforcement Learning 01: A Brief Introduction*. https://people.eecs.berkeley.edu/~shangding.gu/courses/safe_rl/Course__Safe_RL_lecture_01.pdf
50. *Adaptive Reward Penalty in Safe Reinforcement Learning*. https://iclr-blogposts.github.io/staging/blog/2023/Adaptive-Reward-Penalty-in-Safe-Reinforcement-Learning
51. *A Comprehensive Survey on Safe Reinforcement Learning*. http://jmlr.csail.mit.edu/papers/v16/garcia15a.html
52. *A Comprehensive Survey on Safe Reinforcement Learning*. http://jmlr.csail.mit.edu/beta/papers/v16/garcia15a.html
53. *A Comprehensive Survey on Safe Reinforcement Learning*. http://jmlr.org/papers/v16/garcia15a.html
54. *Predicting Human Interruptibility with Sensors: A Wizard of Oz ...*. https://www.cs.cmu.edu/~kiesler/publications/2003pdfs/2003_Predicting-human-Oz.pdf
55. *Predicting human interruptibility with sensors*. https://dl.acm.org/doi/10.1145/642611.642657
56. *Predicting Human Interruptibility with Sensors*. http://homes.cs.washington.edu/~jfogarty/publications/tochi2005.pdf
57. *(PDF) Towards attention-aware adaptive notification on smart phones*. http://researchgate.net/publication/284018527_Towards_attention-aware_adaptive_notification_on_smart_phones
58. *Research Decision making under time pressure: A model ...*. https://www.sciencedirect.com/science/article/abs/pii/0378720694900485
59. *Organizational Behavior and Human Decision Processes | Vol ...*. https://www.sciencedirect.com/journal/organizational-behavior-and-human-decision-processes/vol/184/suppl/C
60. *Frontiers | Time pressure effects on decision-making in ...*. https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2024.1451674/full
61. *Effective decision making in the age of urgency*. https://www.mckinsey.com/capabilities/people-and-organizational-performance/our-insights/decision-making-in-the-age-of-urgency
62. *Shields for Safe Reinforcement Learning | Communications of ...*. https://dl.acm.org/doi/full/10.1145/3715958
63. *Shields for Safe Reinforcement Learning – Communications of ...*. https://cacm.acm.org/research/shields-for-safe-reinforcement-learning
64. *Shielded Reinforcement Learning for Safe Agent Transition ...*. https://link.springer.com/chapter/10.1007/978-3-032-19929-4_9
65. *(PDF) Safe Reinforcement Learning via Shielding - ResearchGate*. https://www.researchgate.net/publication/319349967_Safe_Reinforcement_Learning_via_Shielding
66. [[1708.08611] Safe Reinforcement Learning via Shielding](http://arxiv.org/abs/1708.08611)
67. *An Empirical Bayes Approach to Shrinkage Estimation on the ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11000275
68. *bayes-binomial.pdf*. https://www.stat.unm.edu/~ghuerta/stat574/bayes-binomial.pdf
69. *Constrained Policy Optimization*. https://proceedings.mlr.press/v70/achiam17a.html
70. *Conservative Contextual Linear Bandits*. https://arxiv.org/pdf/1611.06426
71. *Conservative Contextual Linear Bandits - NeurIPS*. https://proceedings.neurips.cc/paper_files/paper/2017/file/bdc4626aa1d1df8e14d80d345b2a442d-Paper.pdf
72. *Constrained Policy Optimization*. http://proceedings.mlr.press/v70/achiam17a/achiam17a.pdf
73. *Search eLibrary :: SSRN*. https://papers.ssrn.com/
74. *Prospect Theory and Loss Aversion: A Cognitive Perspective on ...*. https://www.researchgate.net/profile/Efrosini-Loukopoulou/publication/393431240_Prospect_Theory_and_Loss_Aversion_A_Cognitive_Perspective_on_Economic_Behavior/links/6868e51e39c3583512072c28/Prospect-Theory-and-Loss-Aversion-A-Cognitive-Perspective-on-Economic-Behavior.pdf
75. *Replicating patterns of prospect theory for decision under risk.*. https://psycnet.apa.org/record/2020-46184-011
76. *Replicating patterns of prospect theory for decision under ...*. https://www.nature.com/articles/s41562-020-0886-x
77. *ACM Digital Library*. https://dl.acm.org/
78. *Using LLMs to Model Notification Timing from Context ...*. https://dl.acm.org/doi/10.1145/3795011.3795067
79. *machine learning - What is a temporal feature?*. https://ai.stackexchange.com/questions/12182/what-is-a-temporal-feature
80. *“Silence Your Phones”: Smartphone Notifications Increase ...*. https://interruptions.net/literature/Kushlev-CHI16.pdf
81. *Beyond the Buzz: Investigating the Effects of a Notification ...*. https://www.tandfonline.com/doi/full/10.1080/15213269.2024.2334025
82. *Poisoning attacks against support vector machines*. https://dl.acm.org/doi/10.5555/3042573.3042761
83. *Poisoning Attacks against Support Vector Machines*. https://arxiv.org/abs/1206.6389
84. *Stronger data poisoning attacks break data sanitization …*. https://scholar.google.com/scholar_url?ei=k71HaqOmI4XLieoPw_ixwQE&hl=en&oi=scholarr&sa=X&scisig=ANDmEU5SS0yWzp6QTX1eZaLSKKQF&url=https%3A%2F%2Flink.springer.com%2Farticle%2F10.1007%2Fs10994-021-06119-y
85. *Protecting machine learning from poisoning attacks: A risk ...*. https://www.sciencedirect.com/science/article/pii/S0167404825001579
86. *On Calibration of Modern Neural Networks*. https://proceedings.mlr.press/v70/guo17a/guo17a.pdf
87. *On Calibration of Modern Neural Networks - PMLR*. https://proceedings.mlr.press/v70/guo17a.html
88. *On calibration of modern neural networks | Proceedings of the ...*. https://dl.acm.org/doi/10.5555/3305381.3305518
89. [[1706.04599] On Calibration of Modern Neural Networks - arXiv.org](https://arxiv.org/abs/1706.04599)
90. *A Critical Study on Data Leakage in Recommender System Offline ...*. https://dl.acm.org/doi/10.1145/3569930
91. *A Critical Study on Data Leakage in Recommender System ...*. https://dl.acm.org/doi/fullHtml/10.1145/3569930
92. *Temporal Data Leakage in Machine Learning Evaluation ...*. https://figshare.com/articles/preprint/Temporal_Data_Leakage_in_Machine_Learning_Evaluation_Detection_Prevention_and_Consequences/32873459
93. *Time to Split: Exploring Data Splitting Strategies for ...*. https://dl.acm.org/doi/10.1145/3705328.3748164
94. *Experimenting with prequential variations for data stream ...*. https://onlinelibrary.wiley.com/doi/10.1111/coin.12208
95. *http://onesignal.com/*. http://onesignal.com/
96. *Boost email open rates for better engagement*. https://www.braze.com/resources/articles/email-open-rates
97. *(PDF) A Large-scale assessment of mobile notifications*. https://www.researchgate.net/publication/260567525_A_Large-scale_assessment_of_mobile_notifications
98. *Large-scale assessment of mobile notifications*. https://dl.acm.org/doi/10.1145/2556288.2557189
99. *Large-scale assessment of mobile notifications*. https://www.semanticscholar.org/paper/Large-scale-assessment-of-mobile-notifications-Shirazi-Henze/6c0353f7abbe654c0dacb5260655d29b8ab4dcd1
100. *Fetched web page*. http://weberdo.com/
101. *Alireza Sahami Shirazi*. https://scholar.google.com/citations?hl=en&user=CTHjWewAAAAJ
102. *Counterfactual Risk Minimization: Learning from Logged ... Cornell University https://www.cs.cornell.edu › people › publications*. https://www.cs.cornell.edu/people/tj/publications/swaminathan_joachims_15b.pdf
103. *Counterfactual Risk Minimization: Learning from Logged Bandit ...*. https://proceedings.mlr.press/v37/swaminathan15.pdf
104. [[1502.02362] Counterfactual Risk Minimization: Learning from ...](https://arxiv.org/abs/1502.02362)
105. [[PDF] Batch Learning from Logged Bandit Feedback through ...](http://jmlr.org/papers/volume16/swaminathan15a/swaminathan15a.pdf)
106. *Counterfactual Risk Minimization: Learning from Logged Bandit ...*. https://proceedings.mlr.press/v37/swaminathan15.html
107. *Large-Scale Assessment of Mobile Notifications*. https://weberdo.com/publications/2014-Large-Scale-Assessment-of-Mobile-Notifications.pdf
108. [[1811.00741] Stronger Data Poisoning Attacks Break Data Sanitization Defenses](https://arxiv.org/abs/1811.00741)
109. *Prospect Theory - an overview*. https://www.sciencedirect.com/topics/neuroscience/prospect-theory
110. *Loss aversion*. https://thedecisionlab.com/biases/loss-aversion
111. *Assessing Notification Timing Strategies for Improved Micro ...*. https://ieeexplore.ieee.org/abstract/document/10962234
112. *An In-Situ Study of Mobile Phone Notifications*. http://pielot.org/pubs/Pielot2014-MobileHCI-Notifications.pdf
113. *Text messaging app that lets you see what the other ...*. https://www.reddit.com/r/iosdev/comments/1pcdqcf/text_messaging_app_that_lets_you_see_what_the
114. *Temporal RAG: Handling Time-Sensitive Information in ...*. https://articles.chatnexus.io/knowledge-base/temporal-rag-handling-time-sensitive-information-i
115. *Predicting Poverty And Wealth From Mobile Phone Metadata*. https://escience.washington.edu/predicting-poverty-and-wealth-from-mobile-phone-metadata
116. *Metadata Layer for AI: What CDOs Must Know in 2026*. https://atlan.com/know/metadata-layer-for-ai
117. *Decision making under time pressure, modeled in a prospect ...*. https://pubmed.ncbi.nlm.nih.gov/22711977
118. *Decision making under time pressure, modeled in a ...*. https://www.sciencedirect.com/science/article/pii/S0749597812000404
119. *Prospect theory | Psychology, Decision Making & Risk Analysis ...*. https://www.britannica.com/topic/prospect-theory
120. *Prospect Theory — Cognitive Psychology Reference*. https://www.cognitivepsychology.com/Prospect_Theory
121. *Prospect theory and the decision to move or stay - PNAS*. https://www.pnas.org/doi/10.1073/pnas.1708505114
122. *Chapter 3 The Beta-Binomial Bayesian Model*. https://www.bayesrulesbook.com/chapter-3
123. *Perform a mixed predictive replication for hierarchical models when ...*. https://discourse.mc-stan.org/t/perform-a-mixed-predictive-replication-for-hierarchical-models-when-prior-is-improper/38341
124. *The Validation of a Beta-Binomial Model for Overdispersed ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC5736152
125. *Maximum likelihood estimation of p in a Binomial ...*. https://stats.stackexchange.com/questions/149202/maximum-likelihood-estimation-of-p-in-a-binomial-sample
126. *Beta-Binomial Distribution | Introduction to Statistics - JMP*. https://www.jmp.com/en/statistics-knowledge-portal/inferential-statistics/probability-distributions/beta-binomial-distribution
127. *Thompson sampling - Wikipedia*. https://en.wikipedia.org/wiki/Thompson_sampling
128. *Thompson Sampling for Bandit Problems - Princeton Dataspace*. https://dataspace.princeton.edu/handle/88435/dsp014j03d233b
129. *Thompson Sampling: A Powerful Algorithm for Multi-Armed ...*. https://medium.com/%40iqra.bismi/thompson-sampling-a-powerful-algorithm-for-multi-armed-bandit-problems-95c15f63a180
130. *ATutorialonThompsonSampling A T - Stanford University*. https://web.stanford.edu/~bvr/pubs/TS_Tutorial.pdf
131. *maxkasy/ThompsonHierarchicalApp: App for Thompson ...*. http://github.com/maxkasy/ThompsonHierarchicalApp
132. *Brier Score vs Log Loss vs Calibration | MetricGate*. http://metricgate.com/blogs/brier-score-vs-log-loss-vs-calibration
133. *Model Calibration, Explained: A Visual Guide with Code Examples ...*. https://towardsdatascience.com/model-calibration-explained-a-visual-guide-with-code-examples-for-beginners-55f368bafe72
134. *Probability for AI Devs: Calibrated Confidence | by Codastra - Medium*. http://medium.com/%402nick2patel2/probability-for-ai-devs-calibrated-confidence-a1c220740113
135. [[1103.4601] Doubly Robust Policy Evaluation and Learning](https://arxiv.org/abs/1103.4601)
136. *Doubly Robust Policy Evaluation and Optimization*. https://projecteuclid.org/journals/statistical-science/volume-30/issue-3/What-Is-Bayesian-Statistics/10.1214/14-STS500.full
137. *Doubly Robust Policy Evaluation and Learning*. https://icml.cc/2011/papers/554_icmlpaper.pdf
138. *Doubly Robust Policy Evaluation and Learning - arXiv.org*. https://arxiv.org/pdf/1103.4601
139. [[1003.5956] Unbiased Offline Evaluation of Contextual-bandit-based News Article Recommendation Algorithms](https://arxiv.org/abs/1003.5956)
140. *Batching smartphone notifications can improve well-being*. http://sciencedirect.com/science/article/pii/S0747563219302596
141. *Batching smartphone notifications can improve well-being*. https://www.zhangqiaokeyan.com/academic-journal-foreign_computers-human-behavior_thesis/0204113448075.html
142. *Batching smartphone notifications can improve well-being*. https://www.sciencedirect.com/science/article/abs/pii/S0747563219302596
143. *Batching smartphone notifications can improve well-being ...*. https://suny-wes.primo.exlibrisgroup.com/discovery/fulldisplay/cdi_proquest_journals_2307140236/01SUNY_WES%3A01SUNY_WES
144. *Productive, Anxious, Lonely -24 Hours Without Push Notifications*. https://libraryofrickandria.com/wp-content/uploads/2026/07/2017-Pielot_Rello-Notification-MobileHCI-1.pdf
145. *A Primal-Dual Approach to Constrained Markov Decision ...*. http://www.columbia.edu/~jd2736/publication/CMDP.pdf
146. *A Primal-Dual Approach to Constrained Markov Decision ...*. https://arxiv.org/abs/2101.10895
147. *A Primal-Dual Approach to Constrained Markov Decision ...*. https://pubsonline.informs.org/doi/10.1287/mnsc.2022.03736
148. *A Primal Dual Formulation For Deep Learning With ... NeurIPS 2026 http://papers.neurips.cc › paper › 9385-a-primal-dual-f...*. http://papers.neurips.cc/paper/9385-a-primal-dual-formulation-for-deep-learning-with-constraints
149. *Towards a Practical Understanding of Lagrangian Methods in ...*. https://arxiv.org/abs/2510.17564
150. *Loss aversion is not robust: A re-meta-analysis - ScienceDirect*. https://www.sciencedirect.com/science/article/abs/pii/S0167487025000133
151. *Meta-analysis of Empirical Estimates of Loss Aversion*. https://www.aeaweb.org/articles?id=10.1257%2Fjel.20221698
152. *Prospect Theory Visualizer: Loss Aversion & The Value Function*. https://homo-deus.com/lab/decision-theory/prospect-theory-gambles
153. *Prospect Theory: An Analysis of Decision under Risk*. https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf
154. *Prospect Theory: An Analysis of Decision under Risk*. https://msuweb.montclair.edu/~lebelp/KTverskyProspectTheorEc1979.pdf
155. *PROSPECT THEORY: AN ANALYSIS OF DECISION UNDER RISK DANIEL ...*. https://courses.washington.edu/pbafhall/514/514%20Readings/ProspectTheory.pdf
156. *Notification preferences users won’t hate: toggles and quiet ...*. https://appmaster.io/blog/notification-preferences-quiet-hours-digests-tracking
157. *QuietHours - Smart Notification Manager for Android*. http://quiethours.app/
158. *Mobile - DND 5th Edition - Wikidot*. https://dnd5e.wikidot.com/feat%3Amobile
159. *Notification Priority: A 2026 Framework for Engineers and PMs*. https://www.suprsend.com/post/notification-priority-framework
160. *Quiet Hours on Windows: Focus, DNS Blocks, and Router Pauses*. https://windowsforum.com/threads/quiet-hours-on-windows-focus-dns-blocks-and-router-pauses.388715
161. *An in-situ study of mobile phone notifications | Proceedings ...*. https://dl.acm.org/doi/10.1145/2628363.2628364
162. *An In-Situ Study of Mobile Phone Notifications - pielot.org*. https://pielot.org/pubs/Pielot2014-MobileHCI-Notifications.pdf?source=post_page---------------------------
163. *An In-Situ Study of Mobile Phone Notifications*. https://pielot.org/pubs/Pielot2014-MobileHCI-Notifications.pdf
164. *Understanding People's Receptivity to Mobile Notifications*. https://www.semanticscholar.org/paper/My-Phone-and-Me%3A-Understanding-People%E2%80%99s-Receptivity-Mehrotra-Hendley/89f7cc81c9fcf4a14fe1edf12b4b7d5fc3dbf7ff
165. *Research – Martin's Blog - pielot.org*. https://pielot.org/research
166. *Offline Evaluation of Multi-Armed Bandit Algorithms in Python ...*. https://jamesrledoux.com/algorithms/offline-bandit-evaluation
167. *OFFLINE POLICY EVALUATION IN A CONTEXTUAL BANDIT PROBLEM*. https://math.uchicago.edu/~may/REU2019/REUPapers/Kim%2CSangHoon.pdf
168. *Unbiased Offline Evaluation of Contextual-bandit-based ... Microsoft https://www.microsoft.com › 2016/02 › published-3*. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/published-3.pdf
169. *Offline Policy Evaluation Using the Command Line - Vowpal Wabbit*. https://vowpalwabbit.org/docs/vowpal_wabbit/python/latest/tutorials/off_policy_evaluation.html
170. [[1901.08644] Ablation Studies in Artificial Neural Networks](https://arxiv.org/abs/1901.08644)
171. *Ablation Studies in Artificial Neural Networks - ADS*. https://ui.adsabs.harvard.edu/abs/2019arXiv190108644M/abstract
172. *Ablation Studies in Artificial Neural Networks - ResearchGate*. https://www.researchgate.net/publication/330672937_Ablation_Studies_in_Artificial_Neural_Networks
173. *Ablation Study: Component Contribution Analysis - ResearchGate*. https://www.researchgate.net/figure/Ablation-Study-Component-Contribution-Analysis_tbl1_400198009
174. *Batching smartphone notifications can improve well-being - ScienceDirect*. https://www.sciencedirect.com/science/article/pii/S0747563219302596
175. [[1805.11074] Reward Constrained Policy Optimization](https://arxiv.org/abs/1805.11074)
176. *(PDF) Research on Loss Aversion and Its Formation in ... ResearchGate https://www.researchgate.net › 3...*. https://www.researchgate.net/publication/373896302_Research_on_Loss_Aversion_and_Its_Formation_in_Prospect_Theory
177. *PubMed*. https://pubmed.ncbi.nlm.nih.gov/
178. *A Multiagency Experiment on Internal Wave Energy, Mixing, and ...*. https://journals.ametsoc.org/view/journals/bams/107/1/BAMS-D-24-0174.1.xml
179. *CHEM 43A : Lab - University of California, San Diego*. https://www.coursehero.com/sitemap/schools/70-University-of-California-San-Diego/courses/7586072-CHEM43A/
180. *Experiment 2 - Postlab Report Template - Studocu*. https://www.studocu.com/en-us/document/university-of-california-merced/prin-of-organic-chem/experiment-2-postlab-report-template/60631625
181. *Decision making under time pressure, modeled in a prospect theory framework - PubMed*. https://pubmed.ncbi.nlm.nih.gov/22711977/
182. *Scholars@Duke publication: Batching smartphone notifications ...*. https://scholars.duke.edu/publication/1402953
183. *Batching smartphone notifications can improve well-being*. https://www.semanticscholar.org/paper/Batching-smartphone-notifications-can-improve-Fitz-Kushlev/ce19cf66bdc6ced56a2f16d2483d97f9dc59b21d
184. *Batching smartphone notifications can improve well-being.*. https://psycnet.apa.org/record/2019-56597-011
185. *EBPO: Empirical Bayes Shrinkage for Stabilizing Group-Relative ...*. https://arxiv.org/abs/2602.05165
186. *Empirical Bayes methods in high dimensions: a survey and ...*. https://link.springer.com/article/10.1007/s40300-025-00293-y
187. *Empirical Bayes methods in high dimensions: a survey and ...*. https://link.springer.com/content/pdf/10.1007/s40300-025-00293-y.pdf
188. *Calibration Meets Reality: Making Machine Learning Predictions Trustworthy*. http://arxiv.org/html/2509.23665v1
189. *Obtaining Well Calibrated Probabilities Using Bayesian Binning*. https://www.dbmi.pitt.edu/wp-content/uploads/2022/10/Obtaining-well-calibrated-probabilities-using-Bayesian-binning.pdf
190. *Calibration in Deep Learning: A Survey of the State-of-the-Art*. https://www.researchgate.net/publication/372858684_Calibration_in_Deep_Learning_A_Survey_of_the_State-of-the-Art
191. *Calibration in Machine Learning: Confidence, Accuracy & ECE - Interactive | Michael Brenndoerfer | Michael Brenndoerfer*. http://mbrenndoerfer.com/writing/calibration-machine-learning-confidence-accuracy-ece
192. *Obtaining Well Calibrated Probabilities Using Bayesian ...*. https://ojs.aaai.org/index.php/AAAI/article/view/9602
193. *Page Unavailable | Springer Nature Link*. https://link.springer.com/article/10.1007/s10683-009-9227-4
