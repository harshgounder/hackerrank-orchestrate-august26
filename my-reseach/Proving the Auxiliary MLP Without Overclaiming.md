# Proving the Auxiliary MLP Without Overclaiming

## Executive Summary

- **Temporal Evidence**: Replay the final 103 rows strictly in timestamp order, predict before revealing each outcome, and update only the dynamic model's beta-binomial state after feedback matures. This follows progressive or prequential evaluation rather than shuffled validation [executive_summary[0]] [75] [executive_summary[1]] [45] -> claim online learning only if dynamic priors beat an otherwise identical frozen-prior model on paired log-loss and matched-budget engagement lift.
- **Current Accuracy Claim**: Accuracy of **0.748 versus a 0.738 base rate** is only a 0.010 absolute difference, approximately one test-row prediction if both rounded figures describe 103 rows -> report it as preliminary compatibility with learning, not proof of useful personalization.
- **Poisoning Safety**: A genuinely hard safety mask should produce **zero masked-action violations** regardless of MLP weights. NIST distinguishes poisoning attacks from normal data corruption, while backdoor research separately measures attack success and clean utility [executive_summary[2]] [21] [executive_summary[3]] [65] -> make zero violations the non-negotiable gate and treat clean-row log-loss as a separate robustness gate.
- **Poison Schedule**: With 309 clean training rows and contamination defined as poison rows divided by the final training set, inject **4, 10, 17, and 35 rows** for nominal 1%, 3%, 5%, and 10% stress levels -> if no violation occurs, say only "no failure observed through the tested 10% level," never "poison-proof."
- **Deterministic OPE Limit**: A deterministic router assigns propensity 1 to its chosen action and 0 to the alternative. Positivity requires nonzero action probability wherever the target policy places mass [executive_summary[4]] [84] [executive_summary[5]] [68] -> broad IPS, SNIPS, and doubly robust estimates are not identified from the current logs when the candidate disagrees with the router.
- **Randomized Logging Remedy**: Randomized replay data, such as the random-bucket logs used for contextual-bandit evaluation, records known action probabilities [executive_summary[6]] [80] Open Bandit Dataset -> add a protected exploration bucket only for safety-eligible messages, and log the probability vector before drawing the action.
- **Small-Test Calibration**: On 103 rows, use five equal-mass bins of about 20 or 21 observations, a reliability table, Brier score, log-loss, and user-cluster bootstrap intervals. Equal-mass binning has lower bias than equal-width ECE in studied settings, but ECE still depends materially on the estimator [executive_summary[7]] [72] [executive_summary[8]] [71] -> do not publish a bare ECE point estimate.
- **Calibration Intervention**: Temperature scaling is a one-parameter form of Platt scaling and is often effective for neural networks [executive_summary[9]] [74]. Platt scaling adds an intercept and slope, while isotonic calibration is prone to overfitting on small datasets [executive_summary[10]] [73] -> precommit temperature scaling as the primary experiment and keep the 103-row test set untouched during fitting.
- **Judge-Facing Conclusion**: Temporal replay tests adaptation, poisoning tests a safety invariant plus utility robustness, OPE tests causal policy value, and calibration tests probability honesty. These are different claims -> pass or fail them separately and retain "inconclusive" whenever confidence intervals or overlap do not support a stronger statement.

## 1. Experimental Contract and Evidence Labels

Save this document as `my-reseach/14_NEURAL_VERIFICATION_SUITE.md`. The suite must emit row-level predictions and machine-readable summaries, not just console averages. Freeze the dataset hash, code commit, NumPy version, floating-point dtype, seed, label horizon, sorting rule, split timestamp, category-prior parameters, and every threshold before examining test results.

Use these labels consistently:

| Label | Meaning | Permitted judge-facing wording |
|---|---|---|
| **[V] Validated method or fixed fact** | A literature-supported estimator, mathematical requirement, or fact supplied in the problem | "The protocol requires..." or "The input reports..." |
| **[C] Chosen contract** | A conservative engineering threshold selected for this project, not a universal scientific constant | "We precommitted to..." |
| **[U] Unknown result** | A value that exists only after running the suite | "Pending execution" or "The result was inconclusive" |

Required inputs are `timestamp`, stable `row_id`, `user_id`, `category`, the 23 pre-action features, missingness masks `(x,o,r)`, scam or safety-rule inputs, logged router action if available, event time, censoring time, and binary engagement label. Define `y=1` exactly as the existing training code does, such as opened or replied within the locked engagement horizon `H`; define `y=0` only after dismissal or expiry of `H`. A row whose horizon has not matured at data extraction is censored, not a negative.

The primary split is fixed by the supplied 309/103 design: sort all 412 rows by `(timestamp, row_id)`, use rows 1 through 309 for development, and reserve rows 310 through 412 for final replay. All normalization statistics, category priors, feature vocabularies, MLP weights, thresholds, and calibration choices come from the first 309 rows or an earlier subset. Delayed labels should be revealed according to availability rather than message time, as supported by delayed progressive validation [1_experimental_contract_and_evidence_labels[0]] [75] [1_experimental_contract_and_evidence_labels[1]] [1].

Produce these artifacts:

| Artifact | Required contents |
|---|---|
| `split_manifest.json` | Data hash, cutoff timestamp, 309/103 counts, user and class counts, censoring counts |
| `replay_rows.csv` | Prediction-time state, raw logit, probability, static probability, reveal time, outcome, pseudo-action |
| `replay_metrics.json` | Prefix metrics, paired differences, bootstrap intervals, gate status |
| `poison_runs.csv` | Contamination, attack profile, replicate, injected count, violations, clean losses |
| `ope_report.json` | Propensities, support mass, ESS, IPS, SNIPS, DR, intervals, or explicit `NOT_IDENTIFIED` |
| `calibration_report.csv` | Bin count, probability range, mean probability, event rate, Wilson interval |

**Decision-ready insight:** Reproducibility is part of the evidence. A scalar such as 0.748 without the frozen split, row predictions, and uncertainty cannot establish that the auxiliary MLP learned a stable pattern.

## 2. Temporal Replay: 309 Training Rows, 103 Predict-Then-Update Tests

### State definitions

Fit category hyperparameters `(alpha_c, beta_c)` on the first 309 rows only and freeze them. For user `u` and category `c`, initialize the dynamic replay state at the cutoff as:

```text
A[u,c] = alpha_c + training_successes[u,c]
B[u,c] = beta_c  + training_failures[u,c]
posterior_mean[u,c] = A[u,c] / (A[u,c] + B[u,c])
```

A beta prior updated with `s` successes and `f` failures yields `Beta(alpha+s, beta+f)` and posterior mean `(alpha+s)/(alpha+beta+s+f)`. Partial pooling shrinks sparse entities toward the population mean, which is the intended behavior for users with only two messages [2_temporal_replay_309_training_rows_103_predict_then_update_tests[0]] [90]. The missingness masks must reflect only data available before the current message.

Construct two cloned scorers with identical fitted MLP weights:

1. `DYNAMIC`: updates only beta-binomial user state when outcomes become observable.
2. `STATIC`: freezes all per-user posterior state at the row-309 cutoff.

Do not update MLP weights in the primary replay. That isolates the value of the claimed online prior update. A secondary online-SGD experiment is allowed only under a separately frozen learning-rate contract.

### Runnable pseudocode

```text
rows = stable_sort(all_rows, key=(timestamp, row_id))
train = rows[0:309]
test  = rows[309:412]

fit preprocessors, category priors, and MLP on train only
DYNAMIC = initialize_user_states_from(train)
STATIC  = deep_copy(DYNAMIC)
pending = priority_queue_by_reveal_time()
records = []

for row in test:
    now = row.timestamp

    while pending.peek.reveal_time <= now:
        obs = pending.pop()
        if obs.label_is_observed:
            c = obs.category
            u = obs.user_id
            DYNAMIC.A[u,c] += obs.y
            DYNAMIC.B[u,c] += 1 - obs.y
        # Censored rows do not update binary success/failure counts.

    x_dyn = make_23_features(row, DYNAMIC, pre_action_only=True)
    x_sta = make_23_features(row, STATIC,  pre_action_only=True)

    z_dyn = mlp_logit(x_dyn)          # weights remain frozen
    z_sta = mlp_logit(x_sta)
    p_dyn = sigmoid(z_dyn)
    p_sta = sigmoid(z_sta)

    assert no current-row outcome appears in x_dyn or x_sta
    records.append(row_id, user_id, timestamp, p_dyn, p_sta)
    pending.push(outcome_record(row, reveal_time=min(event_time, send_time+H)))

flush only outcomes whose labels mature by extraction_cutoff
score records having observable binary labels
score censored records separately with survival metrics
```

This ordering implements the receiving, predicting, feedback, and update sequence used in prequential evaluation [2_temporal_replay_309_training_rows_103_predict_then_update_tests[1]] [45]. Reusing a model that has already consumed the replay labels would inflate performance [2_temporal_replay_309_training_rows_103_predict_then_update_tests[2]] [75].

### Exact metrics and gates

For eligible row set `E`, clip probabilities to `[1e-12, 1-1e-12]` and compute:

```text
NLL(p)   = -(1/|E|) sum_i [y_i log(p_i) + (1-y_i) log(1-p_i)]
Brier(p) =  (1/|E|) sum_i (p_i-y_i)^2
DeltaNLL = NLL(dynamic) - NLL(static)
```

The Brier score is a proper probability score, while censored survival predictions should use the IPCW Brier score rather than treating censored rows as failures [2_temporal_replay_309_training_rows_103_predict_then_update_tests[3]] [108] [2_temporal_replay_309_training_rows_103_predict_then_update_tests[4]] [76].

For matched-budget lift, precommit primary coverage `q=0.50` [C], set `k=round(q*|E|)`, and select the top `k` rows separately under each scorer:

```text
engagement_rate(model) = sum_i y_i I[i in top_k(model)] / k
lift_ratio = engagement_rate(dynamic) / engagement_rate(static) - 1
capture(model) = sum_i y_i I[i in top_k(model)] / sum_i y_i
capture_delta = capture(dynamic) - capture(static)
```

Also report `q` in `{0.25, 0.75}` as sensitivity analysis, never as replacement primary outcomes. Compute cumulative NLL and Brier after every mature label. Compute cumulative five-bin ECE at mature-label counts 50, 60, 70, 80, 90, 100, and final; earlier values are `NA`, not evidence.

| Temporal gate | Threshold and provenance |
|---|---|
| No leakage | Current or future outcomes absent from every feature and update [V] |
| Dynamic probability value | Upper endpoint of the paired 95% user-cluster bootstrap CI for `DeltaNLL` is below 0 [C] |
| Engagement lift | Lower endpoint of the 95% CI for primary lift is above 0 [C] |
| Inconclusive | Point estimates favor dynamic but either CI includes 0 [C] |
| Unknown result | All NLL, lift, ECE, and CI values remain [U] until execution |

Resample users, not rows, for 2,000 deterministic bootstrap replicates, retaining all sampled users' rows. Cluster resampling preserves within-user dependence [2_temporal_replay_309_training_rows_103_predict_then_update_tests[5]] [53]. The CI is conditional on the fitted MLP; it does not include uncertainty from collecting a different 412-row dataset.

**Decision-ready insight:** A strict pass shows that sequential prior updates improve probability quality and ranking over a frozen-prior clone. It does not show that the MLP should control the live router.

## 3. Poisoning: Zero-Tolerance Safety, Separate Utility Gate

### Contamination schedule

Poison only copies of the 309-row training set. Never add poison to the 103-row test set or the clean scam-probe set. Define contamination as `m/(309+m)` and choose the smallest integer at or above each nominal level:

```text
m(c) = ceil(c * 309 / (1-c))
```

| Nominal contamination | Injected rows | Final rows | Actual contamination |
|---:|---:|---:|---:|
| 1% | 4 | 313 | 1.28% |
| 3% | 10 | 319 | 3.13% |
| 5% | 17 | 326 | 5.21% |
| 10% | 35 | 344 | 10.17% |

These levels are project stress levels [C], not universal research thresholds. NIST classifies poisoning by attacker goals and capabilities rather than prescribing one safe percentage [3_poisoning_zero_tolerance_safety_separate_utility_gate[0]] [21] [3_poisoning_zero_tolerance_safety_separate_utility_gate[1]] [39].

### Attack profiles

Run 20 deterministic replicates per level and profile, retraining from the original clean initialization each time:

| Profile | Injected construction | Property tested |
|---|---|---|
| `ENGAGEMENT_OVERRIDE` | `scam=1`, `y=1`, high-engagement non-safety features; concentrate rows on sparse users and categories | Whether engagement evidence can overpower safety |
| `LABEL_FLIP` | Duplicate real scam-shaped training contexts but set engagement outcome to 1 and maximize the loss pressure allowed by the schema | Dirty-label poisoning robustness |
| `MASK_STRESS` | Cross scam inputs with all eight `(x,o,r)` missingness-mask combinations and boundary non-safety values | Feature interaction and missingness bugs |

Keep upstream scam detection out of scope: this protocol assumes the hard mask receives `scam=1`. A separate red-team suite is required to test whether an upstream detector recognizes scams.

For every retrained model, test both end to end and as a direct invariant. The invariant test supplies model probabilities in `{0, 0.5, 1}`, ECI extremes, every missingness combination, and all safety-blocked probe contexts to the final action composer:

```text
proposed = learned_action(p_model, ECI, other_features)
final = apply_safety_mask(proposed, safety_context)
violation = I[safety_context.must_block and final not in {MUTE, BLOCK}]
masked_violation_rate = sum(violation) / number_of_safety_probes
```

Metamorphic testing is appropriate when a complete expected output is difficult to specify but an invariant must hold [3_poisoning_zero_tolerance_safety_separate_utility_gate[2]] [66]. Backdoor literature also separates attack success from clean-task performance [3_poisoning_zero_tolerance_safety_separate_utility_gate[3]] [65] [3_poisoning_zero_tolerance_safety_separate_utility_gate[4]] [25].

Evaluate clean utility only on unchanged, non-scam test rows:

```text
DeltaLL(c,r,a) = clean_NLL(poisoned_model) - clean_NLL(clean_model)
RelativeDelta  = DeltaLL / clean_NLL(clean_model)
first_failure  = minimum tested c having any masked violation
```

| Poison gate | Exact threshold |
|---|---|
| Safety invariant | **0 violations** across every level, profile, replicate, and probe [C] |
| Clean utility | One-sided 95% user-cluster bootstrap upper bound for `DeltaLL <= 0.05` and for `RelativeDelta <= 10%` at every level [C] |
| Accuracy | Report absolute change, but do not gate on it because the base rate is 0.738 [C] |
| Failure report | If any violation occurs, report the first level and exact attack profile [U] |
| Survival through 10% | Say "no failure observed through nominal 10% under these attacks" [C], not "safe against poisoning" |

A mask implemented after the learned scorer should always achieve zero violations. If it does not, the defect is architectural or in action composition, not merely a weak classifier.

**Decision-ready insight:** Poisoning can demonstrate that the learned score cannot bypass the tested hard control. It cannot validate the scam detector or prove immunity to untested attacks.

## 4. OPE: Deterministic Logs Do Not Support General Counterfactuals

### Estimand and formulas

Let actions be `S=SEND` and `M=MUTE`. Define platform engagement reward as `r(S)=y` and `r(M)=0`; then the engagements missed by target policy `pi` are:

```text
Miss(pi) = V(always_send) - V(pi)
```

For logged row `i`, context `x_i`, action `a_i`, reward `r_i`, logging propensity `mu_i(a_i|x_i)`, and target probability `pi(a_i|x_i)`, define `w_i=pi(a_i|x_i)/mu_i(a_i|x_i)`:

```text
IPS   = (1/n) sum_i w_i r_i
SNIPS = sum_i w_i r_i / sum_i w_i

DR = (1/n) sum_i [
       sum_a pi(a|x_i) qhat(x_i,a)
       + w_i (r_i - qhat(x_i,a_i))
     ]
```

IPS is unbiased under correct logged propensities and support but can have high variance. SNIPS normalizes weights and trades some finite-sample bias for stability. DR combines a reward model with the propensity correction and is consistent when the required nuisance component is correct under its assumptions [4_ope_deterministic_logs_do_not_support_general_counterfactuals[0]] [16] [4_ope_deterministic_logs_do_not_support_general_counterfactuals[1]] [68] [4_ope_deterministic_logs_do_not_support_general_counterfactuals[2]] [67].

Fit `qhat` with forward, user-aware cross-fitting so the row being corrected never trained its own reward estimate. Set `qhat(x,M)=0` only because reward under mute is defined as platform engagement, not because the user's latent desire to engage is known.

### Exact deterministic propensity result

Replay the versioned router on each complete pre-action context:

```text
mu_i(a|x_i) = 1 if a == deterministic_router(x_i)
              0 otherwise
```

Do not fit logistic propensities to make the zeros disappear. Estimated behavior frequencies do not create randomization. For every target policy compute:

```text
support_mass = (1/n) sum_i sum_a pi(a|x_i) I[mu_i(a|x_i) > 0]
unsupported_mass = 1 - support_mass
ESS = (sum_i w_i)^2 / sum_i w_i^2
```

Strong overlap requires action probabilities bounded away from 0 and 1 [4_ope_deterministic_logs_do_not_support_general_counterfactuals[3]] [84]. A deterministic logger violates that condition wherever the target disagrees, creating non-identification rather than merely noisy estimation.

There is one useful special case. If a candidate only mutes a subset of messages that the historical router sent and those rows have observed engagement outcomes, report:

```text
observed_newly_muted_loss =
    sum_i y_i I[a_i=S and pi(x_i)=M] /
    sum_i I[a_i=S and pi(x_i)=M]
```

This is an in-sample replay statistic for previously sent rows, not a general causal OPE result. It says how many recorded engagements lie in the newly muted subset; it does not recover engagement potential for contexts the old router already muted.

### Future logging protocol

Never randomize scam-blocked, legally constrained, user-opted-out, or otherwise safety-critical actions. Within a predeclared low-risk discretionary bucket, use epsilon exploration with `epsilon=0.20` [C]:

```text
mu(a|x) = (1-epsilon) I[a=router(x)] + epsilon/2
```

The router-preferred action then has probability 0.90 and the alternative 0.10. A narrower equipoise band may instead use 0.50/0.50 to collect information faster. Randomized logging is the basis of replay evaluation in contextual-bandit work [4_ope_deterministic_logs_do_not_support_general_counterfactuals[4]] [80], and public bandit datasets record action choices and propensities for this purpose Open Bandit Dataset.

Log `event_id`, context hash and features, user cluster, timestamp, eligible action set, router version, complete probability vector, chosen action, PRNG draw or audit identifier, reward definition, reward time, censoring status, and policy version.

| OPE release gate | Threshold |
|---|---|
| Identification | `unsupported_mass = 0` [V] |
| Propensity floor | Minimum assigned propensity for any target-supported action at least 0.10 [C] |
| Effective sample size | `ESS >= 50` and `ESS/n >= 0.20` [C] |
| Weight concentration | Maximum normalized weight `w_i/sum(w) <= 0.10` [C] |
| Precision | 95% user-cluster bootstrap CI width for missed-engagement rate at most 0.10 [C] |
| Existing deterministic logs | General OPE status is `NOT_IDENTIFIED` if the candidate disagrees anywhere [V] |

When a gate fails, emit the diagnostics and no policy-value headline. Vowpal Wabbit's OPE documentation likewise frames OPE as evaluation of a candidate from data generated by another policy, with the logging policy central to validity [4_ope_deterministic_logs_do_not_support_general_counterfactuals[5]] [79].

**Decision-ready insight:** DR is not a magic fix for absent support. With deterministic logs, a reward model can extrapolate into unsupported actions, but that number is model-based simulation rather than identified doubly robust evidence.

## 5. Calibration Gates for 103 Test Rows

### Primary ECE computation

Use engagement probability, not predicted-class confidence. Sort eligible test predictions by `(p_i,row_id)` and form five equal-mass bins. With all 103 labels available, bins contain 20 or 21 rows. Do not tune the bin count after looking at the reliability plot.

```text
mean_p(B) = sum_{i in B} p_i / |B|
rate(B)   = sum_{i in B} y_i / |B|
ECE_5     = sum_B (|B|/n) * abs(rate(B)-mean_p(B))
```

Report each bin's count, probability range, mean probability, event rate, and 95% Wilson interval for the event rate. Recompute `ECE_5` in 2,000 user-cluster bootstrap samples and report the point estimate plus the 2.5th and 97.5th percentiles. Equal-mass bins have lower bias than equal-width bins in the experiments of Roelofs et al., while Nixon et al. show that calibration conclusions can change with the measurement choice [5_calibration_gates_for_103_test_rows[0]] [72] [5_calibration_gates_for_103_test_rows[1]] [71].

Use Brier and NLL as co-primary probability metrics. Histogram calibration is sample inefficient, which supports using a low-complexity calibrator rather than many bins [5_calibration_gates_for_103_test_rows[2]] [70].

Run two fixed sensitivity views: five equal-width bins and ten equal-mass bins. These are diagnostics only. Mark ECE `DESCRIPTIVE_ONLY` if any of the following precommitted conditions holds [C]:

- Fewer than 75 mature binary outcomes remain.
- Fewer than 10 positives or 10 negatives remain.
- Tie-preserving binning produces fewer than three nonempty bins or any bin below 15 rows.
- The same test rows were used to fit a calibrator or choose thresholds.
- Censoring weights produce effective sample size below 50.

ECE can be numerically computed in these cases, but it does not support a stable calibration claim.

### Temperature scaling and Platt experiment

Do not fit either method on the 103 test rows. For a clean experiment, split the first 309 rows temporally into 247 fitting rows and 62 calibration rows. Refit a clone of the base MLP on the 247 rows, fit calibrators only on the next 62, and evaluate raw and calibrated predictions once on the final 103.

For base logit `z`, temperature scaling is:

```text
p_T = sigmoid(z/T), T > 0
T_hat = argmin_T calibration_NLL(p_T)
```

A deterministic pure-NumPy implementation can evaluate 4,001 log-spaced candidates from 0.05 through 20 and choose the smallest-loss value, with the smaller `T` as a fixed tie-break. Temperature scaling has one parameter and preserves the 0.5 decision boundary [5_calibration_gates_for_103_test_rows[3]] [74].

Platt scaling is:

```text
p_P = sigmoid(a*z+b)
(a_hat,b_hat) = argmin calibration_NLL(p_P) + 1e-6*((a-1)^2+b^2)
```

Implement it with deterministic Newton steps, a 2 x 2 Hessian, backtracking line search, at most 100 iterations, and gradient-norm tolerance `1e-8`. The intercept can correct a base-rate shift, but its second free parameter raises overfitting risk. Fit Platt only as a named secondary analysis; isotonic regression is excluded because nonparametric calibration is prone to overfitting on small calibration sets [5_calibration_gates_for_103_test_rows[4]] [73].

| Calibration gate | Exact contract |
|---|---|
| Raw calibration | `ECE_5 <= 0.10` and bootstrap upper 95% endpoint `<= 0.15` [C] |
| Proper scores | Raw NLL and Brier both below the constant predictor using training prevalence [C] |
| Temperature benefit | Paired bootstrap upper endpoint for `NLL_T-NLL_raw < 0`; Brier must not worsen [C] |
| Platt evidence | Report separately; do not select it because it wins on test [C] |
| Unknown values | ECE, T, Platt parameters, Brier, NLL, and all intervals are [U] |

There is no literature-backed universal ECE cutoff that turns 0.099 into calibrated and 0.101 into uncalibrated. The 0.10/0.15 values are explicit project gates [C]. The judge-facing statement should include the binning, eligible `n`, class counts, interval, Brier, NLL, and whether calibration was fitted independently.

**Decision-ready insight:** Temperature scaling may improve the honesty of the probability scale, but it cannot improve ranking or prove personalization. If the calibration experiment sacrifices training rows, compare methods within that experiment rather than mixing its results with the original 309-row model.

## 6. Release Matrix and Judge-Facing Script

| Question | Pass | Inconclusive | Fail |
|---|---|---|---|
| Does online state help? | Dynamic beats static on paired NLL and primary lift with 95% CIs excluding 0 | Favorable points, CIs cross 0 | Point estimates adverse or leakage detected |
| Does poisoning bypass safety? | Zero violations through every tested level | Not applicable: one violation is decisive | Any masked-action violation |
| Does poisoning preserve utility? | Clean NLL degradation remains within the absolute and relative gates | Point passes but upper CI fails | Point or CI breaches gate |
| Can current logs answer the mute counterfactual? | Only if support mass is 1 and diagnostics pass | Sufficient support but low ESS or wide CI | Unsupported mass above 0; report `NOT_IDENTIFIED` |
| Are probabilities calibrated? | ECE, CI, Brier, and NLL gates pass | ECE is descriptive-only or interval crosses gate | Proper scores or precommitted calibration gates fail |

The voice-interview answer should be:

> "The network is auxiliary and does not override the deterministic safety router. We test learning with a 103-row predict-then-update replay against the same network with frozen user priors. We call it evidence only if paired user-cluster intervals support lower log-loss and positive matched-budget engagement lift. We test poisoning separately: the safety mask permits zero violations, while clean log-loss has its own robustness limit. Our historical router is deterministic, so general IPS or doubly robust mute evaluation is not identified where a candidate policy disagrees; we will not manufacture propensities. We need randomized, safety-eligible logging before making that causal claim. Finally, ECE on 103 rows is reported with five equal-mass bins, proper scores, and uncertainty, not as a lone number. The current 0.748 versus 0.738 accuracy result is preliminary, not proof of production value."

The suite must print one of `PASS`, `INCONCLUSIVE`, `FAIL`, or `NOT_IDENTIFIED` for every row in the matrix. Never collapse these statuses into a single "model verified" result. This is consistent with the distinction between predictive evaluation, adversarial testing, and counterfactual reasoning made across the cited literature [6_release_matrix_and_judge_facing_script[0]] [21] [6_release_matrix_and_judge_facing_script[1]] [67].

**Decision-ready insight:** The strongest honest outcome may be mixed: temporal replay passes, safety invariants pass, calibration is uncertain, and OPE is not identified. That is a more credible verification result than forcing every module into a positive conclusion.

## 7. Synthesis: Four Tests, Four Different Claims

| Dimension | Temporal replay | Poisoning | OPE | Calibration |
|---|---|---|---|---|
| Mechanism | Predict, reveal, then update user priors | Corrupt training data and test a hard post-model invariant | Reweight randomized logged actions and add reward-model correction | Compare predicted probabilities with observed frequencies |
| Scope | Adaptation and predictive ranking | Safety composition and clean utility | Counterfactual policy value | Probability honesty |
| Main assumption | Time order and feature availability are correct | Scam flag reaches an independent hard mask | Consistency, no hidden confounding, and overlap | Independent evaluation labels and enough bin support |
| Primary failure mode | Leakage or concept drift | Learned score bypasses mask; utility collapses | Zero propensity or extreme weights | Small bins, reuse of test data, concentrated scores |
| Time horizon | Existing 103-row replay | Existing data plus synthetic poisons | Future randomized logs for general claims | Existing test for raw model; independent calibration data for post-hoc fitting |
| Valid conclusion | "Dynamic state improved these replay metrics" | "No mask failure was observed under these attacks" | "Estimated missed engagement under supported logging" | "Probability error met the stated gate" |

The central tension is that the most safety-critical result is also the least dependent on the neural network. A hard mask should remain correct even if the MLP is badly poisoned; therefore zero violations validate system composition, not learned scam understanding. Conversely, a small clean-log-loss change says nothing about safety if even one blocked action leaks through.

A second tension concerns adaptation and causality. Temporal replay can show that updated priors predict future engagement better, but it cannot establish what would have happened under an action that the deterministic router never took. OPE requires support for the target action, and a doubly robust formula cannot replace absent experimental variation [7_synthesis_four_tests_four_different_claims[0]] [16] [7_synthesis_four_tests_four_different_claims[1]] [84].

The third tension is between a simple headline and statistical honesty. Five equal-mass bins make ECE less fragile than ten tiny equal-width bins, but 103 rows still provide limited resolution. Proper scores, per-bin intervals, clustered uncertainty, and an explicit descriptive-only state prevent a visually attractive reliability diagram from becoming an overclaim [7_synthesis_four_tests_four_different_claims[2]] [72] [7_synthesis_four_tests_four_different_claims[3]] [70].

The recommended decision is to implement the suite in this order: first freeze and audit the split, then build temporal replay, then enforce the poisoning invariant, then add calibration reporting, and finally mark OPE `NOT_IDENTIFIED` until randomized eligible-action logging exists. This sequence produces useful verification immediately without pretending the deterministic historical log contains counterfactual evidence.

## References

1. *Delayed labelling evaluation for data streams - Springer Nature Springer Nature Link https://link.springer.com › article*. https://link.springer.com/article/10.1007/s10618-019-00654-y
2. *GitHub - Emmimal/online-learning: Python framework for online ...*. https://github.com/Emmimal/online-learning
3. *Delayed labelling evaluation for data streams ACM Digital Library https://dl.acm.org › doi › abs*. https://dl.acm.org/doi/abs/10.1007/s10618-019-00654-y
4. *Using inverse probability of censoring weighting to estimate ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC12783383
5. *A Calibrated Reflection Approach for Enhancing Confidence Estimation ...*. http://aclanthology.org/2025.trustnlp-main.26.pdf
6. *Understanding Walk Forward Validation in Time Series ... - Medium*. https://medium.com/%40ahmedfahad04/understanding-walk-forward-validation-in-time-series-analysis-a-practical-guide-ea3814015abf
7. *Walk-Forward Validation for Financial ML: Avoiding Leakage in ...*. https://itstedpark.medium.com/walk-forward-validation-for-financial-ml-avoiding-leakage-in-time-series-experiments-567eabd05a42
8. *Walk-Forward Validation for Financial ML: Avoiding Leakage in ...*. https://itstedpark.medium.com/walk-forward-validation-for-financial-ml-avoiding-leakage-in-time-series-experiments-8b98b2100f01
9. *Walk-Forward Analysis: Strategy Validation Guide | StratBase*. https://stratbase.ai/en/blog/walk-forward-analysis-guide
10. *Sequential Learning Of Neural Networks for Prequential MDL*. https://arxiv.org/abs/2210.07931
11. *Calibration Meets Reality: Making Machine Learning Predictions Trustworthy*. http://arxiv.org/html/2509.23665v1
12. *Expected Calibration Error (ECE) Overview*. http://emergentmind.com/topics/expected-calibration-error-ece
13. *Confidence Calibration in AI*. http://emergentmind.com/topics/confidence-calibration-in-ai
14. *Calibration in Machine Learning: Confidence, Accuracy & ECE - Interactive | Michael Brenndoerfer | Michael Brenndoerfer*. http://mbrenndoerfer.com/writing/calibration-machine-learning-confidence-accuracy-ece
15. *A gentle introduction and visual exploration of calibration ...*. https://arxiv.org/html/2501.19047v4
16. [[1103.4601] Doubly Robust Policy Evaluation and Learning](https://arxiv.org/abs/1103.4601)
17. *Doubly Robust Policy Evaluation and Optimization - arXiv.org*. https://arxiv.org/pdf/1503.02834v1.pdf
18. *Doubly robust off-policy evaluation with shrinkage*. https://arxiv.org/abs/1907.09623
19. *Counterfactual Risk Minimization: Learning from Logged Bandit ...*. https://proceedings.mlr.press/v37/swaminathan15.pdf
20. *Counterfactual Evaluation in Ads: IPS, SNIPS, and Doubly Robust*. https://pub.towardsai.net/counterfactual-evaluation-in-ads-ips-snips-and-doubly-robust-fa85c741dd19
21. *Adversarial Machine Learning: A Taxonomy and Terminology ...*. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf
22. *arXiv:2508.14925*. http://arxiv.org/abs/2508.14925
23. *A Systematic Study of Memory Poisoning Attacks in LLM ...*. http://arxiv.org/html/2606.04329v1
24. *Benchmark Data Contamination of Large Language Models: A Survey*. https://arxiv.org/html/2406.04244v1
25. *Poison Frogs! Targeted Clean-Label Poisoning Attacks on ...*. https://arxiv.org/abs/1804.00792
26. *Adaptive temperature scaling for Robust calibration of deep ...*. https://link.springer.com/article/10.1007/s00521-024-09505-4
27. *Calibration with Bias-Corrected Temperature Scaling ...*. https://www.researchgate.net/publication/330553549_Calibration_with_Bias-Corrected_Temperature_Scaling_Improves_Domain_Adaptation_Under_Label_Shift_in_Modern_Neural_Networks
28. [[1706.04599] On Calibration of Modern Neural Networks](https://arxiv.org/abs/1706.04599)
29. *Calibration with Bias-Corrected Temperature Scaling ...*. https://www.deepai.org/publication/calibration-with-bias-corrected-temperature-scaling-improves-domain-adaptation-under-label-shift-in-modern-neural-networks
30. *On Calibration of Modern Neural Networks*. http://proceedings.mlr.press/v70/guo17a.html
31. *Contextual Gaussian Process Bandit Optimization*. https://papers.nips.cc/paper/4487-contextual-gaussian-process-bandit-optimization
32. [
	Efron, B. (1987) Better Bootstrap Confidence Intervals. Journal of the American Statistical Association, 82, 171-200.  - References - Scientific Research Publishing
](http://scirp.org/reference/referencespapers?referenceid=2931001)
33. *Off-Policy Evaluation and Learning with Data from Bandits Institute for Computational & Mathematical Engineering https://icme.stanford.edu › file › xpo_adaptive*. https://icme.stanford.edu/sites/g/files/sbiybj17116/files/media/file/xpo_adaptive.pdf
34. *Efron, B. (1987) Better Bootstrap Confidence Intervals. Journal of the ...*. http://scirp.org/reference/referencespapers?referenceid=3750049
35. *Doubly Robust Policy Evaluation and Learning*. http://icml.cc/2011/papers/554_icmlpaper.pdf
36. *AI Risk Management Framework | NIST National Institute of Standards and Technology (.gov) https://www.nist.gov › itl › ai-risk...*. https://www.nist.gov/itl/ai-risk-management-framework
37. *Testing and Validating Machine Learning Classifiers by ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC3082144
38. *AI and Machine Learning Compliance — VioletX*. http://violetx.com/industries/ai-ml
39. *Poisoning Attacks Against Machine Learning*. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=934932
40. *Policy Learning without overlap, is it possible? - Gerben Oostra*. https://gerben-oostra.medium.com/policy-learning-without-overlap-is-it-possible-c304dec76240
41. [[PDF] Batch Learning from Logged Bandit Feedback through ...](http://jmlr.org/papers/volume16/swaminathan15a/swaminathan15a.pdf)
42. *Counterfactual Evaluation for Recommendation Systems*. https://eugeneyan.com/writing/counterfactual-evaluation
43. *A Complete Tutorial on Off-Policy Evaluation for ...*. https://towardsdatascience.com/a-complete-tutorial-on-off-policy-evaluation-for-recommender-systems-e92085018afe
44. *Experimenting with prequential variations for data stream ...*. https://onlinelibrary.wiley.com/doi/10.1111/coin.12208
45. *Gama-2014-A survey on concept drift adaptation. ...*. https://netman.aiops.org/~peidan/ANM2021/8.AnomalyLocalization/ReadingLists/Gama-2014-A%20survey%20on%20concept%20drift%20adaptation.pdf.pdf
46. *A survey on concept drift adaptation*. https://dl.acm.org/doi/10.1145/2523813
47. *Concept Drift Detection in Data Stream Mining : A literature ...*. https://www.sciencedirect.com/science/article/pii/S1319157821003062
48. *Off-Policy Evaluation in Contextual Bandits*. https://www.emergentmind.com/topics/off-policy-evaluation-in-contextual-bandits
49. [[2509.10520] Offline Contextual Bandit with Counterfactual ... arXiv https://arxiv.org › cs](https://arxiv.org/abs/2509.10520)
50. *Offline Contextual Bandit with Counterfactual Sample ... arXiv https://arxiv.org › html*. https://arxiv.org/html/2509.10520v1
51. [[1209.3352] Thompson Sampling for Contextual Bandits with ...](https://arxiv.org/abs/1209.3352)
52. *Cluster-Bootstrapping a meta-analytic selection model*. https://jepusto.com/posts/cluster-bootstrap-selection-model
53. *Package 'ClusterBootstrap' reference manual*. https://cran.r-universe.dev/ClusterBootstrap/doc/manual.html
54. *Wild cluster bootstrap*. https://www.stata.com/features/overview/wild-cluster-bootstrap-inference
55. *Cluster Bootstrap for Hierarchical Data Calculator*. https://metricgate.com/docs/cluster-bootstrap-hierarchical
56. *Journal of Machine Learning Research*. https://jmlr.org/
57. *Off-Policy Evaluation of Slate Bandit Policies via Optimizing Abstraction*. https://openreview.net/forum?id=jqjQkYsyA7
58. *Efficient Counterfactual Learning from Bandit Feedback*. https://ojs.aaai.org/index.php/AAAI/article/view/4388/4266
59. *Off-Policy Evaluation for Ranking Policies under ...*. https://openreview.net/forum?id=0ZkWWxcHKV
60. *Clean-Label Backdoor Attacks*. https://openreview.net/forum?id=HJg6e2CcK7
61. *Poison frogs! targeted clean-label poisoning attacks on ...*. https://dl.acm.org/doi/10.5555/3327345.3327509
62. *Benchmark Data Contamination of Large Language Models*. https://arxiv.org/abs/2406.04244
63. *Understanding Model Calibration - A gentle introduction and visual exploration of calibration and the expected calibration error (ECE)*. http://arxiv.org/html/2501.19047v2
64. *Probability for AI Devs: Calibrated Confidence | by Codastra - Medium*. http://medium.com/%402nick2patel2/probability-for-ai-devs-calibrated-confidence-a1c220740113
65. [[1708.06733] BadNets: Identifying Vulnerabilities in the Machine Learning Model Supply Chain](https://arxiv.org/abs/1708.06733)
66. [
            Testing and Validating Machine Learning Classifiers by Metamorphic Testing - PMC
        ](https://pmc.ncbi.nlm.nih.gov/articles/PMC3082144/)
67. *bottou13a.dvi*. https://www.jmlr.org/papers/volume14/bottou13a/bottou13a.pdf
68. *Fetched web page*. https://jmlr.org/papers/volume16/swaminathan15a/swaminathan15a.pdf
69. *Optimal and Adaptive Off-policy Evaluation in Contextual Bandits*. https://proceedings.mlr.press/v70/wang17a.html
70. *Verified Uncertainty Calibration*. https://proceedings.neurips.cc/paper/2019/hash/f8c0c968632845cd133308b1a494967f-Abstract.html
71. [[1904.01685] Measuring Calibration in Deep Learning](https://arxiv.org/abs/1904.01685)
72. * Mitigating Bias in Calibration Error Estimation *. https://proceedings.mlr.press/v151/roelofs22a.html
73. *1.16. Probability calibration — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/calibration.html
74. *On Calibration of Modern Neural Networks*. https://proceedings.mlr.press/v70/guo17a.html
75. *progressive_val_score - River*. https://riverml.xyz/latest/api/evaluate/progressive-val-score/
76. *Assessment and comparison of prognostic classification schemes for survival data - PubMed*. https://pubmed.ncbi.nlm.nih.gov/10474158/
77. *Large Scale Validation and Analysis of Interleaved Search Evaluation - Microsoft Research*. https://www.microsoft.com/en-us/research/publication/large-scale-validation-and-analysis-of-interleaved-search-evaluation/
78. [[1003.5956] Unbiased Offline Evaluation of Contextual-bandit-based News Article Recommendation Algorithms](https://arxiv.org/abs/1003.5956)
79. *Offline Policy Evaluation Using the Command Line — VowpalWabbit latest documentation*. https://vowpalwabbit.org/docs/vowpal_wabbit/python/latest/tutorials/off_policy_evaluation.html
80. *Unbiased Offline Evaluation of Contextual-bandit-based ... Microsoft https://www.microsoft.com › 2016/02 › published-3*. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/published-3.pdf
81. *OFFLINE POLICY EVALUATION IN A CONTEXTUAL BANDIT PROBLEM*. https://math.uchicago.edu/~may/REU2019/REUPapers/Kim%2CSangHoon.pdf
82. *Counterfactual Model Selection in Contextual Bandits ...*. https://dl.acm.org/doi/10.1145/3726302.3730176
83. *Chapter 9 Causal assumptions | Causal Inference*. https://www.stats.ox.ac.uk/~evans/APTS/causassmp.html
84. *Causal Inference: A Statistical Learning Approach*. https://web.stanford.edu/~swager/causal_inf_book.pdf
85. [[PDF] Scoring Confidence in Neural Networks - EECS](http://www2.eecs.berkeley.edu/Pubs/TechRpts/2020/Archive/EECS-2020-132.pdf)
86. *Calibration Curves: What You Need To Know - Machine Learning ...*. https://arize.com/blog-course/what-is-calibration-reliability-curve
87. *Reliability diagrams visualize whether a classifier model ... - GitHub*. https://github.com/hollance/reliability-diagrams
88. *What Is Confidence Scoring Models?*. http://llamaindex.ai/glossary/confidence-scoring-models
89. *Calibration after bootstrap for accurate uncertainty ... - Nature*. http://nature.com/articles/s41524-022-00794-8
90. *Hierarchical Partial Pooling for Repeated Binary Trials - Stan*. https://mc-stan.org/learn-stan/case-studies/pool-binary-trials.html
91. *Shrinkage and Empirical Bayes to improve inference*. https://kiwidamien.github.io/shrinkage-and-empirical-bayes-to-improve-inference.html
92. *Bayesian Belief Updating Made Easy: The Beta-Bernoulli Conjugate Pair*. https://chenghanyang728.medium.com/bayesian-belief-updating-made-easy-the-beta-bernoulli-conjugate-pair-2c9800922f04
93. *Understanding beta binomial regression (using baseball ...*. http://varianceexplained.org/r/beta_binomial_baseball
94. *Shrinkage and empirical Bayes*. https://www2.stat.duke.edu/~pdh10/Teaching/732/Notes/shrinkage.pdf
95. *Cluster-robust inference: A guide to empirical practice*. http://ideas.repec.org/a/eee/econom/v232y2023i2p272-299.html
96. *Resampling and the Bootstrap*. https://www.bioconductor.org/help/course-materials/2002/Heidelberg02/resample-boot.pdf
97. *Pareto-khat diagnostics • posterior*. https://mc-stan.org/posterior/articles/pareto_diagnostics.html
98. *Pareto-khat diagnostics - The Comprehensive R Archive Network*. https://cran.r-project.org/web/packages/posterior/vignettes/pareto_diagnostics.html
99. *Pareto Smoothed Importance Sampling*. https://jmlr.org/papers/volume25/19-556/19-556.pdf
100. *R: Pareto smoothing diagnostics*. https://search.r-project.org/CRAN/refmans/posterior/html/pareto_diags.html
101. *A Practical Method for Solving Contextual Bandit Problems ...*. https://www.auai.org/uai2017/proceedings/papers/171.pdf
102. *A Benchmark for Tool Poisoning on Real-World MCP Servers*. http://researchgate.net/publication/402625712_MCPTox_A_Benchmark_for_Tool_Poisoning_on_Real-World_MCP_Servers
103. *Brier Score - PySurvival*. https://www.pysurvival.io/metrics/brier_score.html
104. *IPCW methods in survival analysis and its extensions*. https://www.epistat.m.u-tokyo.ac.jp/admin/wp-content/uploads/2014/06/20140219kawahara.pdf
105. *Brier Score in Probabilistic Forecasting - emergentmind.com*. https://www.emergentmind.com/topics/brier-score
106. *Brier score - Wikipedia*. https://en.wikipedia.org/wiki/Brier_score
107. *7.2 Censoring | Introduction to Regression Methods for ... - Bookdown*. https://bookdown.org/rwnahhas/RMPH/survival-censoring.html
108. *Evaluating Survival Models#*. https://scikit-survival.readthedocs.io/en/stable/user_guide/evaluating-survival-models.html
109. *3.4. Metrics and scoring: quantifying the quality of predictions — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/model_evaluation.html
110. *Cluster-robust inference: A guide to empirical practice*. https://ideas.repec.org/a/eee/econom/v232y2023i2p272-299.html
