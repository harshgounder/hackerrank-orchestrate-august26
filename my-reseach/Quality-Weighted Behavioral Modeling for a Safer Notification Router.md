# Quality-Weighted Behavioral Modeling for a Safer Notification Router

## Executive Summary

- **Data Integrity Before Complexity**: [V] TFX Data Validation, Deequ, Great Expectations, whylogs, and Evidently expose separate validators, statistics, drift tests, or expectation results; none of the reviewed documentation establishes a universal four-factor data-quality score or a standard 0.70 cutoff ([executive_summary[0]] [61], [executive_summary[1]] [99], [executive_summary[2]] [203], [executive_summary[3]] [76], [executive_summary[4]] [17]) -> retain the proposed geometric DQS as a router-specific policy, calibrate its thresholds in shadow mode, and keep hard data-contract failures separate from soft quality degradation.

- **Completeness Is Not Reliability**: [V] ISO/IEC 25012 distinguishes completeness from accuracy, credibility, consistency, and currentness, while Dawid-Skene estimates a source-specific confusion matrix rather than treating every observed label as correct ([executive_summary[5]] [15], [executive_summary[6]] [263]) -> represent a feature as `(x, o, r)`, where `o` says whether it was observed and `r` estimates conditional trustworthiness.

- **No Standard 0.70 Boundary**: [V] Great Expectations uses configurable `mostly` fractions, TFDV accepts per-comparator thresholds, and Evidently's defaults include statistical-test significance or distance thresholds such as 0.1; these numbers have different meanings and are not interchangeable ([executive_summary[2]] [203], [executive_summary[0]] [61], [executive_summary[4]] [17]) -> treat 0.70 only as an initial internal action boundary, not an industry standard.

- **Quality Weighting Has Strong Analogues, Not a Direct CTR Precedent**: [V] Snorkel learns accuracies and dependencies among noisy labeling functions, Dawid-Skene learns annotator error rates, and truth-discovery systems jointly infer source reliability and latent truth ([executive_summary[7]] [274], [executive_summary[8]] [261], [executive_summary[9]] [74]); [U] no reviewed public source documented a production CTR or fraud model that directly multiplies every input by one composite DQS -> use reliability in evidence aggregation and uncertainty/fallback routing before experimenting with raw feature multiplication.

- **Detect Tactics, Not Personalities**: [V] the Short Dark Triad is a 27-item self-report instrument with nine items per trait, not a validated single-message classifier ([executive_summary[10]] [160]); [C] inferring Machiavellianism, narcissism, or psychopathy from one WhatsApp message would therefore exceed the evidence -> output multi-label manipulation tactics such as urgency, authority, credential requests, threat, reward, scarcity, and social proof, never a psychiatric or personality label.

- **Persuasion Signals Are Quantifiable but Context-Dependent**: [V] Cialdini's official seven are reciprocity, liking, social proof, authority, scarcity, consistency, and unity, while a 2026 content analysis reports large differences in the occurrence and apparent effectiveness of these tactics across phishing corpora ([executive_summary[11]] [146], [executive_summary[12]] [143]) -> score each tactic independently and calibrate it by message category, language, and sender relationship.

- **Partial Pooling Solves Cold Start**: [V] a beta-binomial posterior combines a category prior with each user's successes and trials, while James-Stein results show that joint shrinkage can dominate separate normal-means estimates under squared error when at least three parameters are estimated ([executive_summary[13]] [103], [executive_summary[14]] [107]) -> initialize users from category and cohort priors, then let their weight rise automatically with exposure count.

- **IRT Is Plausible but Not Yet a Notification Standard**: [V] 1PL and 2PL IRT separate person position, item difficulty, and item discrimination, and analogous models have been used for patient-reported outcomes and political roll-call votes ([executive_summary[15]] [92], [executive_summary[16]] [140], [executive_summary[17]] [265]); [C] the mapping to user responsiveness, message burden, and sender discrimination is defensible but requires identification constraints and repeated observations -> begin with a 1PL-like mixed logistic model and add discrimination only after an offline identifiability test.

- **Published Push Rates Are Weak WhatsApp Priors**: [V] Pushwoosh reports 2025 push CTRs ranging from 0.46% for iOS action games to 3.78% for Android e-commerce in its sample of more than 600 apps ([executive_summary[18]] [21]); [U] these are not WhatsApp notify/digest/mute rates -> use broad vendor rates only in sensitivity analysis and estimate production priors from point-in-time router logs.

- **Context Belongs in a Partially Pooled Model**: [V] mobile-attention studies find receptivity varies with sender relationship, alert modality, task complexity, and user state, while IntelligentPooling shares information across users in a mixed-effects contextual bandit ([executive_summary[19]] [183], [executive_summary[20]] [120]) -> enforce DND and safety constraints as hard policy, model time and relationship as regularized fixed/random effects, and reserve online bandit optimization for a monitored micro-randomized trial.

## Evidence Labels and Decision Rule

[V] means the linked source directly supports the factual statement or equation. [C] means the statement is a bounded synthesis or engineering conclusion supported by the linked evidence but not directly tested in this router. [U] means the idea is proposed, not validated for this use case, or the requested public evidence was not found. These labels describe evidence strength, not whether an idea is useful.

[C] The implementation sequence should follow an evidence hierarchy: enforce data contracts first, estimate uncertainty second, perform prediction third, and apply routing policy last ([evidence_labels_and_decision_rule[0]] [65], [evidence_labels_and_decision_rule[1]] [1]). This prevents one scalar DQS from concealing a critical schema violation or converting an unknown value into an apparently weak but usable signal.

**Decision-ready insight:** [C] Preserve the old project's quantification instinct, but do not force heterogeneous failures into one number until each raw metric, validation result, and fallback action remains observable ([evidence_labels_and_decision_rule[2]] [62]).

## Five Production Data-Quality Stacks Use Different Mathematics

| System | What it actually computes | Threshold and action behavior | What it does not establish | Evidence |
|---|---|---|---|---|
| TFX Data Validation | [V] Descriptive statistics and schema anomalies; training-serving skew; inter-day drift; L-infinity distance for categorical comparisons and Jensen-Shannon divergence for supported drift comparisons | [V] Comparator thresholds are configured per feature; the guide illustrates an infinity-norm threshold of 0.01 | [V] No documented universal composite DQS | [five_production_data_quality_stacks_use_different_mathematics[0]] [61], [five_production_data_quality_stacks_use_different_mathematics[1]] [63] |
| Deequ | [V] Completeness, compliance, uniqueness, distributions, and constraint results over Spark data | [V] User-defined constraints and historical anomaly strategies can fail or flag a check | [V] No universal 0.70 feature boundary | [five_production_data_quality_stacks_use_different_mathematics[2]] [99], [five_production_data_quality_stacks_use_different_mathematics[3]] [4] |
| Great Expectations | [V] Unexpected counts and percentages, including a nonmissing denominator; `mostly` permits a configurable valid fraction from 0 to 1 | [V] Checkpoints can run actions, publish validation results, notify, or support quarantine workflows | [V] `mostly` is an expectation pass condition, not a cross-dimension reliability score | [five_production_data_quality_stacks_use_different_mathematics[4]] [69], checkpoint API, [five_production_data_quality_stacks_use_different_mathematics[5]] [172] |
| whylogs | [V] Mergeable statistical profiles including counts, missing values, distributions, cardinality, schema, and extensible metrics | [V] Profiles support constraints and monitoring workflows | [U] The reviewed documentation did not reveal a native four-factor DQS, standard cutoff, or documented cross-source-consensus formula | [five_production_data_quality_stacks_use_different_mathematics[6]] [76], [five_production_data_quality_stacks_use_different_mathematics[7]] [251], [five_production_data_quality_stacks_use_different_mathematics[8]] [252] |
| Evidently | [V] Statistical drift tests and distances selected by data type and sample size; dataset drift can be derived from the share of drifting columns | [V] The documented defaults use p-value logic for smaller samples and normalized distances for larger samples; 0.1 is a default distance threshold in specified cases | [V] A drift distance of 0.1 is not a DQS cutoff | [five_production_data_quality_stacks_use_different_mathematics[9]] [17], [five_production_data_quality_stacks_use_different_mathematics[10]] [18], [five_production_data_quality_stacks_use_different_mathematics[11]] [20] |

[V] Deequ defines completeness for column `c` as:

```text
Completeness(c) = count(rows where c is not null) / N
```

[V] It defines predicate compliance as:

```text
Compliance(P) = count(rows satisfying predicate P) / N
```

[V] Its published uniqueness analyzer measures the fraction of observed values whose frequency is one; exact analyzer semantics and denominator should be taken from the versioned implementation before reproducing it ([five_production_data_quality_stacks_use_different_mathematics[2]] [99], [five_production_data_quality_stacks_use_different_mathematics[12]] [101]).

**Case study - Amazon Deequ.** [V] The Deequ paper describes checks over an Amazon product catalog containing approximately 120M records and about 50 GB, plus monitoring use cases for large video-stream logs ([five_production_data_quality_stacks_use_different_mathematics[2]] [99]). The system computes analyzers once and evaluates many constraints against reusable states, illustrating why raw quality components should be retained rather than recomputed inside each model.

[C] For the router, this case supports a two-layer design: inexpensive per-event checks for schema, age, and missingness, plus batch/window analyzers for drift and cross-source conflict. It does not support copying Amazon thresholds because the loss from an expired OTP, an old social message, and a stale fraud warning differs materially ([five_production_data_quality_stacks_use_different_mathematics[13]] [2]).

**Decision-ready insight:** [C] Implement DQS as a transparent policy over versioned raw validators, not as a replacement for TFDV-, Deequ-, or GX-style contracts ([five_production_data_quality_stacks_use_different_mathematics[14]] [62]).

## Reliability Must Model Trust, Not Merely Observation

[V] ISO/IEC 25012 lists completeness separately from accuracy, credibility, consistency, and currentness ([reliability_must_model_trust_not_merely_observation[0]] [15]). This provides the cleanest answer to the `(x,o,r)` question: missingness concerns whether a value is present, while reliability concerns whether a present value merits belief.

[C] A useful event representation is:

```text
x = recorded or imputed value
o = 1 if directly observed, 0 otherwise
r = P(value is trustworthy | provenance, age, conflicts, validators)
```

[C] The model should ingest separate terms such as `[x_imputed, o, r]`, plus selected interactions, because replacing `x` with `x*r` changes units and can make a low-confidence large number resemble a high-confidence small number ([reliability_must_model_trust_not_merely_observation[0]] [15], [reliability_must_model_trust_not_merely_observation[1]] [9]). [V] Missingness itself can be predictive in real datasets, so an observation mask should not be discarded ([reliability_must_model_trust_not_merely_observation[1]] [9]).

[V] Dawid-Skene supplies a concrete reliability model. For source `s`, true class `k`, and emitted label `l`, define:

```text
pi_s[k,l] = P(L_s = l | Y = k)
P(Y = k | observed labels) propto P(Y = k) * product_s pi_s[k,L_s]
```

[V] Expectation-maximization alternates between posterior probabilities for latent truths and updated source confusion matrices ([reliability_must_model_trust_not_merely_observation[2]] [261], [reliability_must_model_trust_not_merely_observation[3]] [263]). This is materially richer than completeness: a source may emit every time and still be systematically wrong.

**Case study - Snorkel's weak supervision.** [V] Snorkel's LabelModel estimates labeling-function accuracies and, in supported formulations, dependencies without requiring a fully labeled training set, then combines noisy outputs into probabilistic labels ([reliability_must_model_trust_not_merely_observation[4]] [274], [reliability_must_model_trust_not_merely_observation[5]] [108]). A heuristic that fires frequently is therefore not automatically trusted; estimated agreement structure determines its contribution.

[C] For the router, each extraction or safety signal can be treated like a labeling function: OCR text, ASR text, URL reputation, sender-history prior, and content classifier. Reliability then belongs in evidence fusion, while `o` records whether each modality or validator was available. This is a closer production analogue than multiplying all feature values by a single DQS ([reliability_must_model_trust_not_merely_observation[6]] [275]).

**Decision-ready insight:** [C] Use `(x,o,r)` throughout the feature store and estimate source- or modality-specific reliability; reserve a composite DQS for routing and observability ([reliability_must_model_trust_not_merely_observation[7]] [74]).

## No Universal DQS Threshold or Verified CTR Weighting Rule Exists

[V] The reviewed production frameworks expose configurable thresholds with metric-specific meanings: GX's `mostly` is a valid-row fraction, TFDV comparators operate on selected distances, and Evidently uses test- or distance-specific defaults ([no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[0]] [203], [no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[1]] [61], [no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[2]] [17]). [C] Consequently, `DQS < 0.70` can be a local policy but cannot be described as a standard degraded-feature cutoff.

[U] If the team wants one monotone summary, the old project's geometric mean can be retained as a proposed formula:

```text
DQS = exp( sum_j w_j * log(max(q_j, eps)) / sum_j w_j )
q = {C: completeness, S: freshness, K: consistency, A: agreement}
```

[U] A category-specific freshness component can be:

```text
S(age) = exp(-log(2) * age / half_life_category)
```

[U] A weighted categorical agreement component can be:

```text
A = sum_s r_s * I(value_s = consensus) / sum_s r_s
```

[C] The geometric mean makes one near-zero component strongly reduce the score, which fits a weakest-link policy but can over-penalize redundant evidence. The weights and half-lives therefore require calibration against routing loss, not aesthetic symmetry ([no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[3]] [15]).

| Failure type | Recommended router action | Status and rationale |
|---|---|---|
| Schema, timestamp-order, privacy, or impossible-value violation | Reject, quarantine, or use a separately audited fallback | [C] Hard contracts should not be averaged away; GX and Deequ expose pass/fail constraints ([no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[4]] [196], [no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[5]] [1]) |
| Missing but imputable value | Impute within a bounded policy and retain `o=0` plus imputation age | [C] Missingness may be informative ([no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[6]] [9]) |
| Stale or conflicting soft feature | Retain raw value, lower `r`, widen uncertainty, and prefer a robust fallback | [C] Source-reliability models aggregate uncertain evidence rather than deleting all low-confidence observations ([no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[7]] [260]) |
| Distribution drift | Flag and monitor; retrain or recalibrate only after impact analysis | [V] Evidently and TFDV detect drift but do not establish that every drift requires feature deletion ([no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[8]] [18], [no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[1]] [61]) |

[U] No reviewed source provided a public production CTR or fraud implementation in which a single feature DQS is multiplied directly into every low-quality input. [V] The closest defensible analogues are Snorkel's learned source weights, Dawid-Skene confusion matrices, truth discovery, quality-aware selective multimodal fusion, and confidence-based accept/review workflows ([no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[9]] [277], [no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[10]] [187], [no_universal_dqs_threshold_or_verified_ctr_weighting_rule_exists[11]] [210]).

**Decision-ready insight:** [C] Calibrate action thresholds by expected notification loss: false notify, delayed digest, and false mute should have separate costs. Shadow-test 0.70, but deploy hard contract gates, an uncertainty-aware fallback region, and category-specific thresholds before any direct feature downweighting.

## Manipulation Tactics Are Measurable; Dark-Triad Identity Is Not

[V] The Short Dark Triad contains 27 self-report items, nine for each of Machiavellianism, narcissism, and psychopathy ([manipulation_tactics_are_measurable_dark_triad_identity_is_not[0]] [160]). [V] A later critical review reports limitations in short Dark Triad instruments, including reported narcissism reliability coefficients around 0.64 to 0.68 in discussed studies ([manipulation_tactics_are_measurable_dark_triad_identity_is_not[1]] [162]). [C] These instruments do not validate a leap from one scam-like message to a sender's stable personality.

[U] The sender profile should therefore avoid labels such as "Machiavellian sender." [C] It can maintain a decaying posterior over observed tactics, for example `P(authority pressure | sender history)` or `P(credential request | sender, category)`, because these are message behaviors that annotators can inspect. A public code repository claiming Dark-Triad text prediction exists, but it is not a substitute for peer-reviewed validation ([manipulation_tactics_are_measurable_dark_triad_identity_is_not[2]] [131], [manipulation_tactics_are_measurable_dark_triad_identity_is_not[3]] [133]).

[V] Cialdini's official seven persuasion principles are reciprocity, liking, social proof, authority, scarcity, consistency, and unity ([manipulation_tactics_are_measurable_dark_triad_identity_is_not[4]] [146]). [C] Urgency is best encoded separately or as an operational manifestation of scarcity and distraction; calling urgency an eighth official Cialdini principle would be inaccurate.

| Tactic | Quantitative evidence reported in a 2026 content analysis | Router interpretation |
|---|---|---|
| Authority | [V] The review reports prevalence as high as 96.1% in one corpus and cites a 21.5% organizational compromise result in one exercise | [C] Detect titles, institutions, impersonation, and command language, but condition on verified sender relationship |
| Scarcity | [V] The review reports 72.1% prevalence and median intensity 5/5 in one analyzed corpus, with `p=.081` in the cited effectiveness analysis | [C] Treat deadline and limited-availability language as a risk feature, not proof of fraud |
| Liking | [V] The review reports 34% prevalence and a strongest-predictor coefficient of `beta=.6030`, `p<.001`, in one cited analysis | [C] Model familiarity and praise separately from true relationship |
| Social proof | [V] The review reports 76.1% prevalence for a man-in-the-middle category in one corpus | [C] Detect claims that peers, colleagues, or an organization already complied |
| Reciprocity | [V] The review reports 11.3%-16.4% prevalence in discussed corpora and `beta=-.0263`, `p=.0234`, in one cited model | [C] Do not assume every canonical principle raises response in every phishing context |
| Consistency or commitment | [V] The review reports corpus prevalence ranging from roughly 1%-2% to 58% | [C] Calibrate by dataset and attack type rather than importing one global weight |

All figures in this table are reports synthesized by the same content-analysis source and should not be treated as one homogeneous experiment ([manipulation_tactics_are_measurable_dark_triad_identity_is_not[5]] [143]). [V] A separate 2025 study analyzed 300 phishing samples across 10 attack types and used 0-5 persuasion-intensity ratings, demonstrating that multi-label tactic annotation is operationally possible ([manipulation_tactics_are_measurable_dark_triad_identity_is_not[6]] [228]).

**Case study - phishing persuasion under pressure.** [V] The 2026 review reports 537 distraction references in a 200-email sample, including 191 strong-affect and 180 overloading references; it also describes an experiment in which seven seconds rather than 15 seconds reduced phishing discrimination ([manipulation_tactics_are_measurable_dark_triad_identity_is_not[5]] [143]). This connects linguistic pressure to the receiver's decision environment rather than to a fixed sender personality.

[C] For a notification router, the mechanism matters: urgent wording can consume attention and shorten deliberation, while a trusted relationship can make identical wording legitimate. The safe response is a tactic score plus context and sender verification, not automatic muting based on dark-triad language.

**Decision-ready insight:** [C] Replace archetype identity inference with an auditable sender-state vector: tactic frequencies, recent anomalies, relationship verification, source reliability, and uncertainty. Use archetype names only as internal qualitative design prompts, not model outputs.

## Scam Detection Should Combine Grammar, Semantics, Affect, and Provenance

[V] PNC's anti-phishing guidance lists grammar or spelling problems, prize claims, urgency, requests for personal information or passwords, threats, and demands among warning signs ([scam_detection_should_combine_grammar_semantics_affect_and_provenance[0]] [124]). [V] LIWC operationalizes language dimensions such as analytical thinking, clout, authenticity, and emotional tone, while its foundational research ties dictionary-based categories to psycholinguistic measurement ([scam_detection_should_combine_grammar_semantics_affect_and_provenance[1]] [127], [scam_detection_should_combine_grammar_semantics_affect_and_provenance[2]] [254]). These features extend detection beyond URLs without proving malicious intent individually.

| Feature family | Concrete representation | Evidence status |
|---|---|---|
| Request grammar | Imperative mood, modal obligation, second-person target, requested action | [C] NLP phishing literature supports textual feature extraction, but no reviewed source validated one universal request-grammar formula ([scam_detection_should_combine_grammar_semantics_affect_and_provenance[3]] [154]) |
| Sensitive object | Credential, OTP, password, payment, transfer, identity, or PII noun phrase | [V] Credential and personal-information requests are recognized warning signs ([scam_detection_should_combine_grammar_semantics_affect_and_provenance[0]] [124]) |
| Pressure | Deadline, urgency, threat, loss, account closure, scarcity, repeated punctuation | [V] Urgency and threats appear in official guidance and persuasion research ([scam_detection_should_combine_grammar_semantics_affect_and_provenance[0]] [124], [scam_detection_should_combine_grammar_semantics_affect_and_provenance[4]] [143]) |
| Authority and social proof | Organization/title entities, impersonation, claims that peers already acted | [V] These are operationalized persuasion categories in phishing content studies ([scam_detection_should_combine_grammar_semantics_affect_and_provenance[5]] [228]) |
| Affect and distraction | Fear, reward, positive/negative emotion, arousal proxies, cognitive overload | [V] Psycholinguistic and phishing research supports affect-related language categories ([scam_detection_should_combine_grammar_semantics_affect_and_provenance[1]] [127], [scam_detection_should_combine_grammar_semantics_affect_and_provenance[6]] [165]) |
| Provenance mismatch | New sender, display-name conflict, unusual category, relationship-code conflict | [C] This combines content with context; it should be learned from router history rather than claimed as a universal textual marker ([scam_detection_should_combine_grammar_semantics_affect_and_provenance[7]] [185]) |

[U] A deliberately simple engineered interaction is:

```text
request_pressure = I(imperative_or_obligation) * I(credential_payment_or_PII_object)
```

[U] This exact formula was not validated in the reviewed literature. It should enter as one transparent feature, be annotated for precision and recall, and compete against a regularized text model. [V] The UCI SMS Spam Collection offers 5,574 labeled messages for a reproducible starting benchmark, while the Nazario email corpus is also publicly mirrored; neither represents current multilingual WhatsApp traffic ([scam_detection_should_combine_grammar_semantics_affect_and_provenance[8]] [157], [scam_detection_should_combine_grammar_semantics_affect_and_provenance[9]] [158]).

**Case study - interpretable multi-label triage.** [C] A message saying "Payroll requires your OTP in 10 minutes" contains an authority entity, obligation grammar, a credential object, and a deadline. The router can explain each feature and increase scam risk while still allowing verified payroll workflows to override through authenticated provenance; this design follows the documented cue families but is a proposed router implementation ([scam_detection_should_combine_grammar_semantics_affect_and_provenance[0]] [124], [scam_detection_should_combine_grammar_semantics_affect_and_provenance[5]] [228]).

[C] A black-box personality score cannot provide the same counterfactual: changing the sender verification or removing the credential request should predictably change the risk. Explainable tactic features therefore support both model debugging and user-facing warnings.

**Decision-ready insight:** [C] Train a multi-label tactic layer and a separate scam-risk layer. Preserve tactic logits, provenance signals, and counterfactual explanations so the final notify/digest/mute policy never treats one lexical cue as dispositive.

## Beta-Binomial Partial Pooling Beats Sparse Per-User MLE

[V] For user `u` in category `c`, a conjugate beta-binomial model is:

```text
p_u ~ Beta(alpha_c, beta_c)
y_u | p_u ~ Binomial(n_u, p_u)
p_u | data ~ Beta(alpha_c + y_u, beta_c + n_u - y_u)
```

[V] Its posterior mean can be written as explicit shrinkage:

```text
mu_c = alpha_c / (alpha_c + beta_c)
lambda_u = n_u / (n_u + alpha_c + beta_c)
E[p_u | data] = lambda_u * (y_u / n_u) + (1 - lambda_u) * mu_c
```

The equations follow standard beta-binomial conjugacy ([beta_binomial_partial_pooling_beats_sparse_per_user_mle[0]] [103], [beta_binomial_partial_pooling_beats_sparse_per_user_mle[1]] [35]). [V] When `n_u` is small, the population mean receives more weight; as `n_u` grows, the user's empirical rate dominates.

[V] In the normal-means setting with at least three jointly estimated means and common known variance, the James-Stein estimator can dominate the vector of separate MLEs under total squared-error loss ([beta_binomial_partial_pooling_beats_sparse_per_user_mle[2]] [107], [beta_binomial_partial_pooling_beats_sparse_per_user_mle[3]] [106]). In standardized unit-variance form:

```text
delta_JS(X) = (1 - (p - 2) / ||X||^2) * X
```

[V] The positive-part version clips a negative shrinkage multiplier at zero ([beta_binomial_partial_pooling_beats_sparse_per_user_mle[2]] [107]). [C] This theorem is not a direct proof for Bernoulli notification engagement, but it explains why estimating many sparse users jointly can reduce aggregate error.

**Case study - early-season baseball.** [V] Efron and Morris analyzed 18 Major League Baseball players using their first 45 at-bats and compared shrinkage estimates with later-season performance ([beta_binomial_partial_pooling_beats_sparse_per_user_mle[4]] [270], [beta_binomial_partial_pooling_beats_sparse_per_user_mle[5]] [33]). The example became canonical because separate early averages are noisy, while the group provides information about plausible ability.

[C] A new WhatsApp user with one opened message and one ignored message has the same problem. A category prior prevents estimates of 0% or 100%, while a high-volume user's history eventually dominates. The failure mode is over-shrinking an atypical user toward an inappropriate cohort; category, locale, accessibility mode, and relationship mix should therefore define or predict the prior rather than using one global population ([beta_binomial_partial_pooling_beats_sparse_per_user_mle[6]] [272]).

[U] A proposed decay toward the current category mean is:

```text
theta_u(t) = mu_c + (theta_u(t0) - mu_c) * exp(-Delta_t / tau_c)
```

[U] The half-life or time constant `tau_c` must be learned from temporal validation; it is not supplied by the shrinkage literature.

**Decision-ready insight:** [C] Ship beta-binomial category priors before a neural per-user model. Estimate hyperparameters empirically with time-safe training data, monitor cohort misspecification, and expose posterior uncertainty to the routing layer.

## IRT Can Separate User Responsiveness From Message Burden

[V] The one-parameter logistic or Rasch formulation is:

```text
P(y_ui = 1) = logistic(theta_u - b_i)
```

[V] The two-parameter formulation is:

```text
P(y_ui = 1) = logistic(a_i * (theta_u - b_i)), with a_i > 0
```

Here `theta_u` is person position, `b_i` item difficulty, and `a_i` item discrimination ([irt_can_separate_user_responsiveness_from_message_burden[0]] [92]). [V] IRT is not confined to educational tests: PROMIS uses IRT for patient-reported health outcomes, and Bayesian ideal-point models apply related item-response structure to legislative roll-call votes ([irt_can_separate_user_responsiveness_from_message_burden[1]] [140], [irt_can_separate_user_responsiveness_from_message_burden[2]] [141], [irt_can_separate_user_responsiveness_from_message_burden[3]] [266]).

**Case study - political roll calls.** [V] Bayesian ideal-point estimation maps a legislator's latent position to a person parameter and bill characteristics to item parameters, using repeated binary votes to infer both sides jointly ([irt_can_separate_user_responsiveness_from_message_burden[4]] [265]). The model requires location, scale, and sign identification because an equivalent transformation of person and item parameters can leave probabilities unchanged.

[C] The notification mapping is: `theta_u` as latent propensity or ability to engage, `b_m` as the burden of a message, and `a_s` or `a_m` as how sharply a sender or message differentiates high- from low-engagement users. This is a conceptual transfer, not a published WhatsApp result. Sparse senders, changing content, and policy-driven exposure can make `a_s` weakly identified.

| Model | Benefit | Risk | Recommended stage |
|---|---|---|---|
| Beta-binomial | [V] Closed-form category shrinkage and calibrated cold start under its assumptions | [C] Ignores message difficulty and context unless stratified | First baseline |
| 1PL-like model | [C] Separates user responsiveness from message/category burden with fewer parameters | [C] Assumes common discrimination | First latent model |
| 2PL sender/message model | [C] Allows heterogeneous discrimination | [C] Identification and variance problems under sparse exposure | Only after repeated-exposure diagnostics |
| Hierarchical logistic mixed model | [C] Adds context, user, sender, and partial pooling directly | [C] Less psychologically interpretable than IRT labels | Preferred production workhorse |

[C] A practical identification scheme fixes the population mean and variance of `theta` and constrains discrimination positive. Selection bias also matters: engagement is observed only for messages the policy delivered, so logged propensities or randomized exploration are needed before interpreting latent parameters causally ([irt_can_separate_user_responsiveness_from_message_burden[5]] [117]).

**Decision-ready insight:** [C] Prototype 1PL against a hierarchical logistic baseline. Promote to 2PL only if held-out likelihood, calibration, parameter stability, and repeated sender exposure all improve; do not rename engagement as a stable human "ability" in user-facing output.

## Published Notification Rates Are Platform-Specific Priors

[V] Pushwoosh's 2025 benchmark covers more than 600 apps and calculates CTR weighted by recipients over Q4 2024 through Q2 2025 ([published_notification_rates_are_platform_specific_priors[0]] [21]). The source reports the following category/platform values:

| Category | Android CTR | iOS CTR | Status |
|---|---:|---:|---|
| E-commerce | 3.78% | 3.05% | [V] [published_notification_rates_are_platform_specific_priors[0]] [21] |
| Fintech | 2.84% | 2.09% | [V] [published_notification_rates_are_platform_specific_priors[0]] [21] |
| Action games | 0.82% | 0.46% | [V] [published_notification_rates_are_platform_specific_priors[0]] [21] |

[V] A secondary industry aggregation reports Airship-derived average reaction rates of 4.6% on Android and 3.4% on iOS, plus medium opt-in rates of 81% and 51%, respectively ([published_notification_rates_are_platform_specific_priors[1]] [24]). [C] Because definitions, app mix, delivery denominator, and platform permissions differ, these figures should not be pooled as if they estimate the same outcome. Airship's 2026 benchmark resource spans more than 15 industries, but its public landing material should be consulted with metric definitions before importing any value ([published_notification_rates_are_platform_specific_priors[2]] [147]).

[U] No transferable public base rates were found for this router's exact outcomes by WhatsApp message category: immediate notify, digest, mute, open, click, dismiss, or delayed response. Vendor push CTR is therefore not an empirical prior for a WhatsApp conversation event.

**Case study - notification exposure versus response.** [V] Pielot and colleagues observed 15 participants for one week, collecting 6,854 notifications, including 3,340 messenger and 2,210 email notifications; participants received an average of 63.5 notifications per day, and messages were often viewed within minutes ([published_notification_rates_are_platform_specific_priors[3]] [88], [published_notification_rates_are_platform_specific_priors[4]] [86]). This study measures real attention behavior, but its small sample and older device ecosystem limit direct transport.

[C] The router should initialize broad priors conservatively, then update category-specific priors from its own point-in-time logs. Outcomes should be defined independently: delivery, surface, open, reply, dismiss, mute reversal, and downstream regret. Otherwise a high open rate can reward intrusive notifications rather than useful routing.

**Decision-ready insight:** [C] Treat public benchmarks as sanity bounds only. Build an internal prior table by category, locale, platform, and relationship code, with beta-binomial uncertainty and explicit outcome definitions.

## Context Entanglement Needs Mixed Effects and Hard Policy Gates

[V] Mehrotra and colleagues studied 20 users, collected 10,372 notifications, and obtained 474 experience-sampling responses; their analysis identifies sender relationship, alert modality, and task complexity among factors associated with receptivity ([context_entanglement_needs_mixed_effects_and_hard_policy_gates[0]] [183], [context_entanglement_needs_mixed_effects_and_hard_policy_gates[1]] [185]). [V] Pielot's work also demonstrates substantial variation in notification load and response timing across users and communication channels ([context_entanglement_needs_mixed_effects_and_hard_policy_gates[2]] [88]). These findings support context-aware modeling but not unrestricted high-order interactions.

[C] A suitable production model is:

```text
logit P(y_ut = 1) = alpha_category
                     + u_user
                     + v_sender
                     + beta' * context_ut
                     + b_user' * context_ut
```

[C] Use Gaussian population priors for `u_user`, `v_sender`, and selected user-specific slopes `b_user`. Candidate fixed effects include cyclical time, day type, DND state, recent interruption load, modality, group versus direct chat, relationship code, message category, and reliability. Random slopes should be limited to effects with enough repeated within-user variation.

| Context component | Model treatment | Overfitting control |
|---|---|---|
| DND, emergency policy, privacy constraints | [C] Hard gate outside the engagement model | Audited rules and explicit exceptions |
| Time and recent load | [C] Regularized fixed effects plus selected random slopes | Cyclical basis, shrinkage, and time-split validation |
| Sender relationship | [C] Fixed relationship code plus partially pooled sender/user effects | Minimum support and unknown-sender level |
| Group dynamics | [U] Group size, mention status, direct reply, role, and recent group activity | No broad claim is validated here; add only after router-specific ablation |
| Response latency | [C] Survival or hazard model with censoring instead of arbitrary open windows | Predefined horizon and calibration checks |
| Policy learning | [V/C] Contextual bandit or micro-randomized trial after safety gates | Logged propensity, bounded exploration, and regret monitoring ([context_entanglement_needs_mixed_effects_and_hard_policy_gates[3]] [119]) |

**Case study - IntelligentPooling.** [V] IntelligentPooling is a Thompson-sampling approach that uses mixed-effects structure to share information across users while retaining personalization in mobile-health intervention selection ([context_entanglement_needs_mixed_effects_and_hard_policy_gates[4]] [120]). Its mechanism addresses the same sparse-user tension as NEXUS: global information stabilizes new-user estimates, while random effects permit individual departure.

[C] The notification router differs because a mistaken intervention may expose private content or create interruption harm. DND, safety, and privacy rules must therefore remain non-negotiable gates; only eligible actions should enter bandit selection. A micro-randomized trial can then estimate proximal effects of time and context under controlled exploration ([context_entanglement_needs_mixed_effects_and_hard_policy_gates[5]] [117]).

**Decision-ready insight:** [C] Use partial pooling for context, not an unconstrained per-user interaction matrix. Predeclare a small interaction set, apply time-split validation, and require randomized or propensity-aware evidence before claiming that a context feature causes engagement.

## Directly Applicable to the Router

| Rank | Finding | Integration value | Implementation sketch | Evidence |
|---:|---|---:|---|---|
| 1 | Contract-first quality gates | 10/10 | [C] Reject or quarantine schema, PIT-order, privacy, and impossible-value violations before scoring; persist validator IDs | [directly_applicable_to_the_router[0]] [61], [directly_applicable_to_the_router[1]] [196] |
| 2 | Separate `(x,o,r)` | 10/10 | [C] Store imputed/raw value, observation mask, reliability, provenance, and age as distinct fields | [directly_applicable_to_the_router[2]] [15], [directly_applicable_to_the_router[3]] [263] |
| 3 | Beta-binomial user/category priors | 10/10 | [C] Fit `alpha_c,beta_c` on time-safe history; update posterior after each eligible outcome; expose posterior variance | [directly_applicable_to_the_router[4]] [103] |
| 4 | Multi-label manipulation tactics | 9/10 | [C] Predict urgency, authority, scarcity, social proof, credential request, threat, reward, and unity independently | [directly_applicable_to_the_router[5]] [146], [directly_applicable_to_the_router[6]] [228] |
| 5 | Reliability-aware evidence fusion | 9/10 | [C] Learn confusion or accuracy parameters for OCR, ASR, reputation, and heuristic sources; aggregate probabilistically | [directly_applicable_to_the_router[7]] [274], [directly_applicable_to_the_router[8]] [74] |
| 6 | Contextual mixed-effects model | 9/10 | [C] Add user and sender random intercepts; regularize selected time, load, relationship, and modality slopes | [directly_applicable_to_the_router[9]] [183], [directly_applicable_to_the_router[10]] [120] |
| 7 | Hard DND and safety gates | 9/10 | [C] Produce the eligible action set before optimization; log overrides separately from predicted engagement | [directly_applicable_to_the_router[11]] [117] |
| 8 | Transparent geometric DQS | 8/10 | [U] Compute weighted geometric summary for observability and fallback policy; retain all components; shadow-test 0.70 | [directly_applicable_to_the_router[12]] [99], [directly_applicable_to_the_router[13]] [17] |
| 9 | Category-specific freshness decay | 8/10 | [U] Learn half-life by category and routing loss; never use one expiry curve for OTPs and social content | [directly_applicable_to_the_router[2]] [15] |
| 10 | Interpretable request-pressure feature | 8/10 | [U] Parse imperative/obligation plus credential, payment, or PII object; annotate false positives by category | [directly_applicable_to_the_router[14]] [124], [directly_applicable_to_the_router[15]] [154] |
| 11 | 1PL engagement decomposition | 7/10 | [C] Compare user responsiveness plus message burden against hierarchical logistic regression under fixed identification | [directly_applicable_to_the_router[16]] [92] |
| 12 | Decay to population prior | 7/10 | [U] Estimate category-specific temporal decay and test against a no-decay baseline | [directly_applicable_to_the_router[17]] [33] |
| 13 | Micro-randomized policy learning | 7/10 | [C] Randomize only safe, near-indifferent actions; record propensities and proximal outcomes | [directly_applicable_to_the_router[18]] [119] |
| 14 | 2PL sender discrimination | 5/10 | [U] Add only for senders or message templates with substantial repeated exposure and stable parameter estimates | [directly_applicable_to_the_router[19]] [265] |
| 15 | Dark-Triad sender archetype | 2/10 | [U] Do not deploy as a person label; if retained, use only as a private hypothesis-generation vocabulary | [directly_applicable_to_the_router[20]] [160], [directly_applicable_to_the_router[21]] [162] |

[C] The first release should implement ranks 1-7 and log enough counterfactual information to evaluate ranks 8-14. This ordering captures the strongest qualities of the old projects - quantified quality, partial pooling, context entanglement, and behavioral features - without importing unsupported personality claims or arbitrary thresholds.

**Decision-ready insight:** [C] The minimum viable architecture is `contracts -> (x,o,r) evidence -> hierarchical prediction -> hard policy gates -> notify/digest/mute`, with every intermediate score versioned and observable. DQS should influence fallback and uncertainty first; it should influence learned predictions only after ablation shows incremental calibration and routing-value gains.

## Synthesis

| Approach | Mechanism | Scope and time horizon | Main trade-off | Evidence base |
|---|---|---|---|---|
| TFDV, Deequ, GX, whylogs, Evidently | [V] Rules, statistics, profiles, or drift tests | Batch/window and pipeline integrity | Strong observability but no common scalar semantics | Production/open-source documentation and papers |
| Geometric DQS | [U] Multiplicative aggregation of completeness, freshness, consistency, and agreement | Per event plus monitoring window | Simple policy signal but can hide failure identity and depends on arbitrary calibration | Router proposal informed by separate quality dimensions |
| Dawid-Skene, truth discovery, Snorkel | [V] Learn source error or accuracy structure and combine noisy evidence | Repeated labels or sources | Principled reliability but needs overlap, assumptions, and stable source identity | Statistical and weak-supervision literature |
| Tactic-based scam detection | [V/C] Multi-label lexical, grammatical, semantic, affective, and provenance features | Message plus sender history | Auditable behavior scores but context-sensitive false positives | Phishing studies, official warning cues, psycholinguistics |
| Dark-Triad inference | [U] Infer stable personality from language | Long-run person profile | High ethical and validity risk; single-message evidence is inadequate | Self-report instruments do not validate this transfer |
| Beta-binomial or empirical Bayes | [V/C] Shrink sparse user rates toward category/cohort priors | Cold start through medium history | Lower variance but possible over-shrinkage of atypical users | Conjugate Bayes and shrinkage literature |
| IRT | [V/C] Jointly estimate user position and item difficulty/discrimination | Repeated binary engagement | Interpretable decomposition but identification and exposure bias | Education, health, and political applications; notification mapping is proposed |
| Mixed effects plus contextual bandits | [V/C] Partial pooling of context, then constrained adaptive action selection | Online, nonstationary behavior | Personalization with better cold start, but exploration and causal logging are required | Mobile-attention, MRT, and IntelligentPooling research |

[C] Three tensions determine the architecture. First, the crypto project's "quantize everything" instinct is useful only if measurement semantics remain distinct: completeness, currentness, consistency, and source credibility are not interchangeable ([synthesis[0]] [15]). The synthesis is not fewer numbers but layered numbers: raw metrics, source reliabilities, predictive uncertainty, and action utility.

[C] Second, even-wrong-information-is-signal is defensible only when wrongness is modeled rather than trusted. Missingness, contradiction, and failed validation can predict risk, but the original value should not silently enter as ordinary evidence. Dawid-Skene and Snorkel show the mechanism: retain the observation, estimate the source's conditional error, and aggregate with uncertainty ([synthesis[1]] [261], [synthesis[2]] [274]).

[C] Third, the human-character projects and NEXUS diverge in their strongest transferable qualities. Archetype labels invite over-interpretation, whereas NEXUS-style population borrowing and environmental entanglement map directly onto hierarchical statistics. The appropriate fusion is therefore behavioral rather than essentialist: estimate sender tactics, user response distributions, message burden, relationship, and context without claiming an underlying moral or personality type.

[C] The recommended horizon is staged. Near term, deploy contracts, `(x,o,r)`, beta-binomial priors, interpretable tactic features, and mixed-effects context. Medium term, calibrate geometric DQS thresholds and modality reliability. Longer term, test 1PL/2PL decomposition and constrained contextual bandits using randomized or propensity-aware evaluation. This sequence aligns model complexity with identifiable evidence rather than with conceptual elegance.

**Decision-ready insight:** [C] The best integrated router is not a single grand behavioral score. It is a chain of separately testable components in which integrity gates prevent invalid evidence, reliability models quantify uncertain evidence, hierarchical models stabilize sparse users, behavioral features identify manipulation tactics, and policy gates convert predictions into safe actions.

## References

1. *Deequ is a library built on top of Apache Spark for defining "unit tests ...*. https://github.com/awslabs/deequ
2. *Test data quality at scale with Deequ | AWS Big Data Blog*. https://aws.amazon.com/blogs/big-data/test-data-quality-at-scale-with-deequ
3. *Tensorflow Data Validation does not identify anomalies in ...*. https://stackoverflow.com/questions/61957293/tensorflow-data-validation-does-not-identify-anomalies-in-numerical-features
4. *deequ/src/main/scala/com/amazon/deequ/examples/anomaly ...*. https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/examples/anomaly_detection_example.md
5. *AnalysisBasedConstraint.scala*. https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/constraints/AnalysisBasedConstraint.scala
6. *Failure Thresholds and How to Change Them • DataQualityDashboard*. https://ohdsi.github.io/DataQualityDashboard/articles/Thresholds.html
7. *downweight*. https://www.wordwebonline.com/en/DOWNWEIGHT
8. *downweight*. https://en.wiktionary.org/wiki/downweight
9. *On Missingness Features in Machine Learning Models for ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC8701717
10. *Meaning of DOWNWEIGHT and related words*. https://onelook.com/?loc=olthes1&w=downweight
11. *Data quality: What it is, why it matters, and how to measure it*. https://www.interlakemecalux.com/blog/data-quality
12. *Label Noise | OpenTrain Glossary*. https://www.opentrain.ai/glossary/label-noise
13. *ISO 25012 Data Quality Model Overview | PDF*. https://www.scribd.com/presentation/497814999/ISO
14. [[PDF] A Comprehensive Introduction to Label Noise](https://www.esann.org/sites/default/files/proceedings/legacy/es2014-10.pdf)
15. *ISO 25012*. https://www.iso25000.com/index.php/en/iso-25000-standards/iso-25012
16. *Complete Guide to Effortless ML Monitoring with Evidently.ai*. https://www.analyticsvidhya.com/blog/2024/03/complete-guide-to-effortless-ml-monitoring-with-evidently-ai
17. *Data drift*. https://docs.evidentlyai.com/metrics/explainer_drift
18. *Data Drift - Documentation*. https://docs.evidentlyai.com/metrics/preset_data_drift
19. *Great Expectations*. http://platform.tracxn.com/a/d/company/5de18bf2f0e6f64d781f3cd8/great%20expectations#a:about
20. *All Metrics - Documentation*. https://docs.evidentlyai.com/metrics/all_metrics
21. *Push notification benchmarks 2025 - pushwoosh.com*. https://www.pushwoosh.com/blog/push-notification-benchmarks
22. *Push Notification Statistics for 2026: Open Rates, Click ...*. https://www.shno.co/marketing-statistics/push-notification-statistics
23. *eCommerce Email Benchmarks 2026: Klaviyo & Mailchimp Open Rate ...*. http://threadpoint.agency/blogs/learn-e-mail-marketing/whats-a-good-email-open-rate-for-ecommerce-2026-benchmarks
24. *Push Notifications Statistics (2026)*. https://www.businessofapps.com/marketplace/push-notifications/research/push-notifications-statistics
25. *Open Benchmarking for Click-Through Rate Prediction*. http://arxiv.org/pdf/2009.05794
26. *Item Response Theory (IRT) HealthMeasures https://www.healthmeasures.net › i...*. https://www.healthmeasures.net/resource-center/measurement-science/item-response-theory
27. *The IRT Item Difficulty Parameter | Assessment Systems*. https://assess.com/irt-item-difficulty-parameter
28. *Two-Parameter Logistic Model (2PL) — the IRT Formula ...*. https://www.cogn-iq.org/learn/theory/two-parameter-logistic-model
29. *Home - Scientific Software International*. http://ssicentral.com/
30. *Item Response Theory for trait assessment in randomized item ...*. https://www.sciencedirect.com/science/article/pii/S2468227626000505
31. *The James-Stein Estimator and Shrinkage Review*. https://www.quantcalc.net/paper/The_James_Stein_Estimator_and_Shrinkage.pdf
32. *quant-bench/tasks/empirical_bayes_ctr_shrinkage at main ...*. https://github.com/eggpeat/quant-bench/tree/main/tasks/empirical_bayes_ctr_shrinkage
33. *An empirical Bayes estimation problem - PNAS*. https://www.pnas.org/doi/10.1073/pnas.77.12.6988
34. *Jason P. Estes*. http://nestat.org/about/bio/jason-bio
35. *Understanding beta binomial regression (using baseball ...*. http://varianceexplained.org/r/beta_binomial_baseball
36. *Cialdini's Principles of Persuasion Explained with Examples*. https://www.psychologynoteshq.com/cialdini-persuasion-principles
37. *Cialdini's 7 principles of persuasion: each one explained*. https://www.suebehaviouraldesign.com/en/blog/cialdini-principles-of-persuasion
38. *Cialdini's 7 Principles of Persuasion: Research & Practice*. https://www.cognitigence.com/blog/cialdini-7-principles-of-persuasion
39. *Cialdini’s 6 Principles of Persuasion – Rhetoric and Persuasion*. https://ecampusontario.pressbooks.pub/persuasion/chapter/cialdini
40. *Cialdini's Six Principles of Influence*. http://www.changingminds.org/techniques/general/cialdini/cialdini.htm
41. *Uncertainty-Aware Robust Learning on Noisy Graphs*. https://arxiv.org/html/2306.08210v1
42. *Reliable water quality prediction and parametric analysis ...*. https://www.nature.com/articles/s41598-024-56775-y
43. *(PDF) The Detection of Earnings Manipulation*. https://www.researchgate.net/publication/252059255_The_Detection_of_Earnings_Manipulation
44. *Fraud Detection to Safeguard Financial Services and Consumers*. https://www.fico.com/blogs/understanding-fraud-detection-safeguard-financial-services-ever-changing-threat-landscape
45. *Analyze the Quality of Signals | TrendSpider Learning Center*. https://trendspider.com/learning-center/analyze-the-quality-of-signals
46. *Dark Triad Personality: Understanding Narcissism*. https://www.earlyyears.tv/dark-triad-personality-narcissism-machiavellianism-psychopathy
47. *The Psychology of Scarcity & Urgency: A B2B Secret to Driving Decisions | Marketing Direction | Digital Marketing Agency | Tampa - St Pete FL*. http://marketingdirection.com/marketing-psychology-of-scarcity
48. *The Psychology of Scarcity and Urgency in Content | by Fizza Batool | Marketing Strategy Guide | Medium*. http://medium.com/marketing-strategy-guide/the-psychology-of-scarcity-and-urgency-in-content-aa8020c0bd11
49. *The Power of Scarcity and Urgency: Behavioral Economics in Marketing - MarketingCourse.org*. http://marketingcourse.org/the-power-of-scarcity-and-urgency-behavioral-economics-in-marketing
50. *Narcissism*. https://en.wikipedia.org/wiki/Dark_triad
51. *Investigating The Role of Task Engagement in Mobile ...*. https://www.semanticscholar.org/paper/Investigating-The-Role-of-Task-Engagement-in-Mobile-Pejovi%C4%87-Musolesi/2caf32f0e01b80b30a26ca06bbafa1d5ca8c783d
52. *Using LLMs to Model Notification Timing from Context ...*. https://dl.acm.org/doi/abs/10.1145/3795011.3795067
53. *(PDF) Towards attention-aware adaptive notification on smart phones*. http://researchgate.net/publication/284018527_Towards_attention-aware_adaptive_notification_on_smart_phones
54. *Understanding smartphone notifications’ user interactions and ...*. https://www.sciencedirect.com/science/article/pii/S1071581919300205
55. *Context-aware notification management systems for just-in ...*. https://www.researchgate.net/publication/344743513_Context-aware_notification_management_systems_for_just-in-time_adaptive_interventions
56. *Emotion Analysis for Scam Detection in Social Media and ...*. https://www.researchgate.net/publication/394390178_Emotion_Analysis_for_Scam_Detection_in_Social_Media_and_Communication_Platforms_Using_Machine_Learning
57. *Phishing 2.0: AI's New Trick for Fooling the Best of Us | University Information Technology Services*. http://it.arizona.edu/news/phishing-20-ais-new-trick-fooling-best-us
58. *Credential Phishing in 2026: Examples and Prevention*. https://www.adaptivesecurity.com/blog/credential-phishing
59. *How to Spot Phishing, Vishing and Smishing Scams - Nationwide *. http://nationwide.com/business/solutions-center/cybersecurity/phishing-vishing-smishing
60. *DeepBlocker Light - Chrome Web Store*. http://chromewebstore.google.com/detail/deepblocker-light/ocgadajigdndmhdgaldnblcakmgdafne
61. *Get started with TensorFlow Data Validation | TFX*. https://www.tensorflow.org/tfx/data_validation/get_started
62. *TensorFlow Data Validation: Data Analysis and Validation in ...*. https://research.google/pubs/tensorflow-data-validation-data-analysis-and-validation-in-continuous-ml-pipelines
63. *Data Validation for Machine Learning - MLSys*. https://proceedings.mlsys.org/paper_files/paper/2019/hash/928f1160e52192e3e0017fb63ab65391-Abstract.html
64. *TensorFlow Data Validation | TFX TensorFlow https://www.tensorflow.org › tfx › tfdv_basic*. https://www.tensorflow.org/tfx/tutorials/data_validation/tfdv_basic
65. *Data Validation for Machine Learning - Google Research*. https://research.google/pubs/data-validation-for-machine-learning
66. *Checkpoint | Great Expectations*. https://docs.greatexpectations.io/docs/0.18/reference/learn/terms/checkpoint
67. *Data Validation workflow | Great Expectations*. http://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview
68. *Checkpoint - Great Expectations*. http://docs.greatexpectations.io/docs/reference/api/checkpoint_class
69. *Result format | Great Expectations*. https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/result_format
70. *Expectation Gallery - Great Expectations*. https://greatexpectations.io/expectations
71. *Reliable Truth Discovery for Dynamic and Dependent ...*. https://www.computer.org/csdl/journal/tk/2026/01/11239509/2byR6exvSV2
72. *Truth discovery - Wikipedia*. https://en.wikipedia.org/wiki/Truth_discovery
73. *A Survey on Truth Discovery: Concepts, Methods, ...*. http://computer.org/csdl/journal/bd/2025/02/10587116/1YkwRXXfMli
74. *A Survey on Truth Discovery*. http://kdd.org/exploration_files/Article1_17_2.pdf
75. *Truth discovery in practice — aggregating conflicting ...*. http://medium.com/fairhairai/data-integration-in-practice-fusing-conflicting-datasources-5ea470ac66e2
76. *whylogs v1.6.4 - Read the Docs Read the Docs https://whylogs.readthedocs.io*. https://whylogs.readthedocs.io/
77. *Data Logging With whylogs. tl - WhyLabs Medium · WhyLabs Team Mais de 200 gostos · há 4 anos*. https://medium.com/whylabs/data-logging-with-whylogs-9acfc6f5b82e
78. *Drift Detection: Monitoring Schema, Logic, and Metric ...*. https://medium.com/%40manik.ruet08/drift-detection-monitoring-schema-logic-and-metric-changes-in-real-time-a2398428ccc1
79. *Introduction | WhyLabs Documentation*. http://docs.whylabs.ai/docs
80. *INFLUENCE AT WORK | Dr. Robert Cialdini Influence Training ...*. https://www.influenceatwork.com/
81. *Social Proof*. https://thedecisionlab.com/reference-guide/psychology/social-proof
82. *An In-Situ Study of Mobile Phone Notifications*. http://pielot.org/pubs/Pielot2014-MobileHCI-Notifications.pdf
83. *Predicting Opportune Moments to Engage Mobile Phone ...*. https://pielot.org/pubs/Pielot2017-UbiComp-Engagement.pdf
84. *Interruptibility Is the Real Safety Feature | AI Signals ...*. https://insights.wisdomchain.com/interruptibility
85. *Proceedings of the 23rd ACM International Conference on ...*. https://dlnext.acm.org/doi/epdf/10.1145/3570945.3607357
86. *An in-situ study of mobile phone notifications*. https://dl.acm.org/doi/10.1145/2628363.2628364
87. *Understanding People's Receptivity to Mobile Notifications*. https://www.semanticscholar.org/paper/My-Phone-and-Me%3A-Understanding-People%E2%80%99s-Receptivity-Mehrotra-Hendley/89f7cc81c9fcf4a14fe1edf12b4b7d5fc3dbf7ff
88. *An In-Situ Study of Mobile Phone Notifications*. https://pielot.org/pubs/Pielot2014-MobileHCI-Notifications.pdf
89. *Details and Format*. http://interaction-dataset.com/details-and-format
90. *Interaction Dataset*. http://interaction-dataset.com/
91. *Item Response Theory and Rasch Models - web.pdx.edu*. https://web.pdx.edu/~newsomj/pmclass/item%20response%20theory%20and%20rasch%20models.pdf
92. *Item Response Theory*. https://www.publichealth.columbia.edu/research/population-health-methods/item-response-theory
93. *Einführung in die Item-Response-Theorie (IRT) Springer Nature Link https://link.springer.com › chapter*. https://link.springer.com/chapter/10.1007/978-3-662-61532-4_16
94. *Collaborative filtering | Machine Learning*. https://developers.google.com/machine-learning/recommendation/collaborative/basics
95. *GitHub - evidentlyai/evidently: Evidently is an open-source ML and LLM observability framework. Evaluate, test, and monitor any AI-powered system or data pipeline. From tabular data to Gen AI. 100+ metrics. · GitHub*. http://github.com/evidentlyai/evidently
96. *Evidently AI - Machine Learning Monitoring and Observability*. http://evidentlyai.com/ml-monitoring
97. *What is Evidently?*. http://docs.evidentlyai.com/introduction
98. *Implementing Pass/Fail in Imatest*. https://www.imatest.com/docs/passfail
99. *Automating Large-Scale Data Quality Veriﬁcati - VLDB*. https://www.vldb.org/pvldb/vol11/p1781-schelter.pdf
100. *Automating Large-Scale Data Quality Verification*. https://www.semanticscholar.org/paper/Automating-Large-Scale-Data-Quality-Verification-Schelter-Lange/3606af912be399c789c40c1a1a5f16bd9bb84b6e/figure/1
101. *deequ/src/main/scala/com/amazon/deequ/checks ...*. https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/checks/Check.scala
102. *Data Quality with Deequ: Automated Profiling and ... Medium · Filippo Ferrari 1年前*. https://medium.com/data-reply-it-datatech/data-quality-with-deequ-automated-profiling-and-constraints-generation-for-tabular-data-307b4447c8d9
103. *STAT 535: Chapter 3: The Beta-Binomial Bayesian Model*. http://people.stat.sc.edu/hitchcock/stat535slides3BRBhandout.pdf
104. *Introduction to James and Stein (1961) Estimation with ...*. http://link.springer.com/chapter/10.1007/978-1-4612-0919-5_29
105. *Data Analysis Using Stein's Estimator and its Generalizations*. https://faculty.ucmerced.edu/jvevea/classes/290_21/readings/week%204/Efron%20and%20Morris.pdf
106. *Data Analysis Using Stein's Estimator and Its Generalizations*. http://raysolomonoff.com/raysnotes/ray99tmsteinstockarticles.pdf
107. *Shrinkage and empirical Bayes*. https://www2.stat.duke.edu/~pdh10/Teaching/732/Notes/shrinkage.pdf
108. *snorkel.labeling.LabelModel — Snorkel 0.9.3 documentation*. https://snorkel.readthedocs.io/en/v0.9.3/packages/_autosummary/labeling/snorkel.labeling.LabelModel.html
109. *Label Model | snorkel-team/snorkel | DeepWiki*. https://deepwiki.com/snorkel-team/snorkel/2.2-label-model
110. *Data engineering for fraud detection - ScienceDirect*. https://www.sciencedirect.com/science/article/pii/S0167923621000026
111. *FAQ | Snorkel AI*. http://snorkel.ai/blog/faq
112. *Fraud Detection - Towards Data Science*. https://towardsdatascience.com/tag/fraud-detection
113. *Principles of Persuasion in Social Engineering and Their ...*. https://orbilu.uni.lu/bitstream/10993/20301/1/FerreiraAna-CameraReady.pdf
114. *Cialdini’s 6 Principles of Persuasion: A Simple Summary*. https://people-shift.com/articles/cialdinis-6-principles-of-persuasion
115. *Cialdini Institute - Harness the Power of Ethical Persuasion*. https://cialdini.com/
116. *Optimizing Push‑Notification Timing for E‑Commerce ...*. https://freederia.com/optimizing-push-notification-timing-for-e-commerce-applications-using-contextual-bandit-based-reinforcement-learning
117. *Micro-Randomized Trials: An Experimental Design for ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC4732571
118. *Outcomes of a pilot microrandomized trial of just-in-time adaptive ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC12235231
119. *Micro-Randomized Trial Design for Evaluating Just-In-Time-Adaptive ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC8887814
120. *IntelligentPooling: practical Thompson sampling for mHealth*. http://link.springer.com/article/10.1007/s10994-021-05995-8
121. *Machiavellianism*. https://www.psychologytoday.com/us/basics/dark-triad
122. *Dark Triad Personality Test*. https://openpsychometrics.org/tests/SD3
123. *Motivation & Strategy:*. https://www.thebrink.me/dark-triad-explained-narcissism-machiavellianism-psychopathy
124. *http://pnc.com/en/security-privacy/spot-and-report-a-phish.html*. http://pnc.com/en/security-privacy/spot-and-report-a-phish.html
125. *Phishing Email Examples: 15 Real Patterns (2026) - Keepnet*. https://keepnetlabs.com/blog/most-common-phishing-email-examples-keepnet
126. *LIWC Dictionary - University of Michigan*. https://lit.eecs.umich.edu/geoliwc/liwc_dictionary.html
127. *LIWC — LIWC Analysis*. https://www.liwc.app/help/liwc
128. *Welcome to LIWC-22*. https://www.liwc.app/
129. *Identifying Human Dark Triad from Text Data Through Machine ...*. https://rsisinternational.org/journals/ijrias/articles/identifying-human-dark-triad-from-text-data-through-machine-learning-models
130. *The Dark Triad Traits and the Prediction of Eudaimonic ...*. https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2021.693778/full
131. *MrSommC/dark-triad-text-prediction - GitHub*. https://github.com/MrSommC/dark-triad-text-prediction
132. *Daily Papers - Hugging Face*. https://huggingface.co/papers?q=dark%20traits
133. *Full article: A primer on the Dark Triad traits*. https://www.tandfonline.com/doi/full/10.1111/ajpy.12198
134. *WhatsApp Auto Mute for Large Groups on Android to Cut ...*. https://amp.indiaherald.com/Technology/Read/994884631
135. *WhatsApp Information Overload Is a Real Problem - Medium*. https://medium.com/%40gistgem/whatsapp-information-overload-is-a-real-problem-and-ai-is-finally-solving-it-a159801975a0
136. *Notification Overload Statistics 2026: Push Alerts, Badge ...*. https://speakwiseapp.com/blog/notification-overload-statistics
137. *WhatsApp Mute Feature User Behavior Study*. https://www.scribd.com/document/731263210/BRM-REPORT-GROUP-12
138. *Linear's notification system treats attention as Abundant. It isn't.*. https://medium.com/%40arjundesigns/linears-notification-system-treats-attention-as-abundant-it-isn-t-646f5f44b8ae
139. *Item response theory - Wikipedia*. https://en.wikipedia.org/wiki/Item_response_theory
140. *using item response theory to improve assessment of patient ...*. https://pubmed.ncbi.nlm.nih.gov/16273785
141. *PROMIS*. https://www.healthmeasures.net/explore-measurement-systems/promis
142. *Using item response theory to improve assessment of ...*. https://www.clinexprheumatol.org/article.asp?a=2686
143. *a content analysis of principles of persuasion in emails and ...*. https://www.emerald.com/ics/article-pdf/doi/10.1108/ICS-12-2024-0321/10079554/ics-12-2024-0321en.pdf
144. *Cialdini Principles: 7 Principles of Influence (+ Examples)*. https://gustdebacker.com/cialdini-principles
145. *Cialdini's Six Principles of Influence*. https://www.usgbc.org/sites/default/files/2020-05/Cialdini%20article.pdf
146. *Dr. Robert Cialdini's Seven Principles of Persuasion | IAW*. https://www.influenceatwork.com/7-principles-of-persuasion
147. *Mobile App Push Notification Benchmarks 2026 | Airship*. https://www.airship.com/resources/mobile-app-push-notification-benchmarks-2026
148. *Mobile App Push Notification Benchmarks for 2025*. https://growth.airship.com/rs/313-QPJ-195/images/Airship-2025-Push-Notification-Benchmarks-EN.pdf?version=0
149. *Push Notification Direct Opens Don't Tell the Whole Story*. https://www.braze.com/resources/articles/digits-vol-1-mobile-marketing-benchmarks
150. *ACM Digital Library*. https://dl.acm.org/
151. *Using Psycholinguistic Inquiry and Content Analysis to ...*. https://journals.sagepub.com/doi/abs/10.1177/1029864920939603
152. [[PDF] Phishing Email Detection Using Natural Language Processing ...](https://www.semanticscholar.org/paper/Phishing-Email-Detection-Using-Natural-Language-A-Salloum-Gaber/7bb11ccbef0498eb470bb1786e4fa0fdf302305b)
153. *The Development and Psychometric Properties of LIWC-22*. https://www.researchgate.net/publication/358725479_The_Development_and_Psychometric_Properties_of_LIWC-22
154. *Phishing Email Detection Using Natural Language Processing ...*. https://www.researchgate.net/publication/353246848_Phishing_Email_Detection_Using_Natural_Language_Processing_Techniques_A_Literature_Survey
155. *SMS Spam Collection - UCI Machine Learning Repository*. https://archive-beta.ics.uci.edu/dataset/228/sms%2Bspam%2Bcollection
156. *SMS Spam Collection Dataset - Kaggle*. https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset
157. *SMS Spam Collection - UCI Machine Learning Repository*. https://archive.ics.uci.edu/ml/datasets/SMS%2BSpam%2BCollection
158. *Phishing-Email-Dataset/Nazario.csv at main · rokibulroni ...*. https://github.com/rokibulroni/Phishing-Email-Dataset/blob/main/Nazario.csv
159. *Enron Email Dataset - The WAC Clearinghouse*. https://wacclearinghouse.org/jwa/corpora/enron
160. *Introducing the Short Dark Triad (SD3): A Brief Measure of ...*. https://www2.psych.ubc.ca/~dpaulhus/research/DARK_TRAITS/ARTICLES/ASSESST.2014.with.Jones.pdf
161. *Introducing the Short Dark Triad (SD3): A brief measure of ...*. https://psycnet.apa.org/record/2014-10974-004
162. *A Critical Review of the Short Dark Triad (SD3)*. https://journals.sagepub.com/doi/10.1177/27000710251388327
163. *Short Dark Triad, SD3*. https://psytests.org/darktriad/sd3en.html
164. *Psychometric properties of Lithuanian translation of the self ...*. https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1787195/full
165. *Persuasion and Phishing*. https://arxiv.org/pdf/2412.18485
166. *A-Survey-on-the-Principles-of-Persuasion-as-a-Social- ...*. https://www.researchgate.net/profile/Kalam-Khadka/publication/380986136_A_Survey_on_the_Principles_of_Persuasion_as_a_Social_Engineering_Strategy_in_Phishing/links/671f5252edbc012ea1443002/A-Survey-on-the-Principles-of-Persuasion-as-a-Social-Engineering-Strategy-in-Phishing.pdf?origin=scientificContributions
167. *Unlocking the Potential of Simulated Phishing Campaigns*. https://ceur-ws.org/Vol-3713/paper_4.pdf
168. *Phishing-Email-Dataset/PhishingEmailData.csv at main ... - GitHub*. https://github.com/rokibulroni/Phishing-Email-Dataset/blob/main/PhishingEmailData.csv
169. *Rasch model*. https://en.wikipedia.org/wiki/Rasch_model
170. *(PDF) Item-based Collaborative Filtering Recommendation ...*. https://www.researchgate.net/publication/2369002_Item-based_Collaborative_Filtering_Recommendation_Algorithms
171. *Item response theory may account for unequal item weighting and ...*. https://www.sciencedirect.com/science/article/pii/S0895435623000562
172. *GX in your data pipeline - Great Expectations*. https://docs.greatexpectations.io/docs/reference/learn/gx_in_your_data_pipeline/gx_in_your_data_pipeline_lp
173. *Great Expectations: have confidence in your data, no matter ...*. http://greatexpectations.io/
174. *Automated Data Validation with Great Expectations - ML Journey*. http://mljourney.com/automated-data-validation-with-great-expectations
175. *Fail Fast or Quarantine? Two Data Quality Patterns Every Spark ...*. https://medium.com/towards-data-engineering/fail-fast-or-quarantine-two-data-quality-patterns-every-spark-engineer-should-know-111598f31ada
176. *Manage data quality with pipeline expectations | Databricks on AWS*. http://docs.databricks.com/aws/en/ldp/expectations
177. *Missing Values - Dropping columns vs. rows*. https://www.kaggle.com/questions-and-answers/466027
178. *Comprehensive study of feature selection methods to solve ...*. https://www.sciencedirect.com/science/article/pii/S0957417417300635
179. *Handling missing values in machine learning to predict patient ...*. https://pubmed.ncbi.nlm.nih.gov/35381453
180. *What's the correct nonnulls % threshold to “save ...*. https://www.reddit.com/r/datascience/comments/1gx9hdc/whats_the_correct_nonnulls_threshold_to_save_the
181. *Methods for Handling Missing Variables in Risk Prediction ...*. https://academic.oup.com/aje/article/184/7/545/2594506
182. *An In-Situ Study of Mobile Phone Notifications - pielot.org*. https://pielot.org/pubs/Pielot2014-MobileHCI-Notifications.pdf?source=post_page---------------------------
183. *My Phone and Me: Understanding People's Receptivity to Mobile ...*. https://lrss.fri.uni-lj.si/Veljko/docs/Mehrotra16MyPhone.pdf
184. *My Phone and Me: Understanding People’s Receptivity to Mobile ...*. https://jovermeulen.com/uploads/Research/MehrotraPejovicVermeulenHendleyMusolesi_chi2016.pdf
185. *My Phone and Me | Proceedings of the 2016 CHI Conference on ...*. https://dl.acm.org/doi/10.1145/2858036.2858566
186. *Weight Uncertainty in Neural Network Proceedings of Machine Learning Research https://proceedings.mlr.press › blundell15*. https://proceedings.mlr.press/v37/blundell15.html
187. *Quality-Aware Selective Fusion Network for V-D-T Salient ...*. https://ieeexplore.ieee.org/document/10516304
188. *Quality-Aware Selective Fusion Network for V-D-T Salient ...*. https://dl.acm.org/doi/abs/10.1109/TIP.2024.3393365
189. [[1505.05424] Weight Uncertainty in Neural Networks](https://arxiv.org/abs/1505.05424)
190. *On weight and variance uncertainty in neural networks for ... arXiv https://arxiv.org › stat*. https://arxiv.org/abs/2501.04272
191. *My Phone and Me: Understanding People's Receptivity to Mobile ...*. http://jovermeulen.com/uploads/Research/MehrotraPejovicVermeulenHendleyMusolesi_chi2016.pdf
192. *Investigating the Effects of Mood & Usage Behaviour on ...*. https://arxiv.org/pdf/2207.03405v1
193. *Alert Fatigue and Smartphone Notifications: A Mixed-methods Study ...*. https://journalajess.com/index.php/AJESS/article/view/2743
194. *New psychology research reveals the cognitive cost of ...*. https://www.psypost.org/new-psychology-research-reveals-the-cognitive-cost-of-smartphone-notifications
195. *Hierarchical Bayesian Continuous Time Dynamic Modeling*. https://www.researchgate.net/publication/324093594_Hierarchical_Bayesian_Continuous_Time_Dynamic_Modeling
196. *Data Validation workflow | Great Expectations*. https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/validate_data_overview
197. *docs.timescale.com-content/tutorials/analyze-cryptocurrency-data.md at master · timescale/docs.timescale.com-content · GitHub*. https://github.com/timescale/docs.timescale.com-content/blob/master/tutorials/analyze-cryptocurrency-data.md
198. *ticket-analyzer/SUST_CSE_Carnival_2026_Workshop_Task_Instructions copy.md at main · Ishtiak2/ticket-analyzer · GitHub*. https://github.com/Ishtiak2/ticket-analyzer/blob/main/SUST_CSE_Carnival_2026_Workshop_Task_Instructions%20copy.md
199. *GitHub - glyphx/alb-log-analyzer: Pull down ELB/ALB AWS logs from gzip, colorize and parse them · GitHub*. https://github.com/glyphx/alb-log-analyzer
200. *GitHub - apifyforge/actor-plan-advisor: Plan Advisor analyzes your real Apify account usage and recommends the cheapest subscription plan that covers your workload. · GitHub*. https://github.com/apifyforge/actor-plan-advisor
201. *GitHub - irockel/tda: TDA - Thread Dump Analyzer (for Java). Analyze your Thread Dumps with a GUI or use it as MCP Server. · GitHub*. https://github.com/irockel/tda
202. *How to ensure data quality with Great Expectations - Medium*. https://medium.com/snowflake/how-to-ensure-data-quality-with-great-expectations-271e3ca8b4b9
203. *Standard arguments for Expectations | Great Expectations*. https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/standard_arguments/
204. *Home | Great Expectations*. https://docs.greatexpectations.io/docs/home/
205. *Standard arguments for Expectations | Great Expectations*. https://legacy.017.docs.greatexpectations.io/docs/0.15.50/reference/expectations/standard_arguments/
206. *WhyLabs · GitHub*. http://github.com/whylabs
207. *Count - Datadog Docs*. https://docs.datadoghq.com/dashboards/functions/count
208. *http://linkedin.com/company/whylabsai*. http://linkedin.com/company/whylabsai
209. *WhyLabs*. http://docs.datadoghq.com/integrations/crest-data-systems-whylabs
210. *Interpret and improve model accuracy and confidence scores - Foundry Tools | Microsoft Learn*. http://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept/accuracy-confidence?view=doc-intel-4.0.0
211. *A Weight-Reconciliation Algorithm for Fraud Detection in ...*. https://www.researchgate.net/publication/405314956_A_Weight-Reconciliation_Algorithm_for_Fraud_Detection_in_Smart_Shopping_Carts
212. *A Unified Framework for Multi-Domain CTR Prediction via ... arXiv https://arxiv.org › html*. https://arxiv.org/html/2312.10743v4
213. *Uncertainty-Aware Confidence Calibration for Reliable Object ...*. https://ieeexplore.ieee.org/iel8/11541290/11541294/11541954.pdf
214. *Towards a Feed-Forward Neural Network for Financial Fraud Detection*. http://preprints.org/manuscript/202505.0286
215. *An interdisciplinary view of social engineering: A call to ...*. https://www.sciencedirect.com/science/article/pii/S2451958821000749
216. *Top 32 Journal of Educational Measurement papers ...*. http://scispace.com/journals/journal-of-educational-measurement-3d47n0zk/1983
217. *Item-based collaborative filtering recommendation algorithms*. https://dl.acm.org/doi/10.1145/371920.372071
218. *RULE SPACE: AN APPROACH FOR DEALING WITH MISCONCEPTIONS BASED ON ITEM RESPONSE THEORY - TATSUOKA - 1983 - Journal of Educational Measurement - Wiley Online Library*. http://onlinelibrary.wiley.com/doi/10.1111/j.1745-3984.1983.tb00212.x
219. *Item-item collaborative filtering*. https://en.wikipedia.org/wiki/Item-item_collaborative_filtering
220. *Sender Email Marketing Platform https://www.sender.net What is an Email Notification? Definition, Templates & Best Practices*. https://www.sender.net/blog/email-notification
221. *Martin Pielot*. https://scholar.google.com/citations?hl=en&user=KKLUF8kAAAAJ
222. *Messenger notification issues and delayed responses Facebook · Balbriggan Community Info 1 month ago*. https://www.facebook.com/groups/988150685472574/posts/2030330911254541
223. *NLP and Semantic Matching Algorithms with Blockchain ...*. https://www.researchgate.net/publication/392724175_NLP_and_Semantic_Matching_Algorithms_with_Blockchain_Advancing_AI-Powered_Resume_Classification_for_Enhanced_Job_Candidate_Matching
224. *Phishing Detection Techniques - Check Point Software*. https://www.checkpoint.com/cyber-hub/threat-prevention/what-is-phishing/phishing-detection-techniques
225. *http://receptiviti.com/*. http://receptiviti.com/
226. *Persuasion under pressure: the influence of persuasion ...*. https://www.sciencedirect.com/org/science/article/pii/S2056496125000145
227. *A Survey on the Principles of Persuasion as a Social ...*. https://arxiv.org/pdf/2412.18488
228. *Quantifying Persuasion – A Comparative Analysis of Cialdini’s ...*. https://www.thinkmind.org/articles/securware_2025_1_180_30071.pdf
229. *description: Your one-stop shop for customer messaging and engagement tips, developer how-to guides, industry news, OneSignal product updates, and more. title: Customer engagement blog image: https://onesignal.com/blog/content/images/2022/07/image_processing20220715-23860-1wsoqwe.jpeg*. http://onesignal.com/blog
230. *A Marketer's Guide to Push Notification Benchmarks*. https://www.airship.com/blog/a-marketers-guide-to-push-notification-benchmarks
231. *Push Notifications Archives | MoEngage Blog*. https://www.moengage.com/blog/push-notifications
232. *Imperative Chemical Partners - LinkedIn*. https://www.linkedin.com/company/imperativechemicals
233. *ABA Foundation and FBI Release New Infographic to Help ...*. https://www.aba.com/about-us/press-room/press-releases/aba-foundation-and-fbi-joint-infographic-on-deepfake-scams
234. *Deepfake Fraud: Defense Strategies for Banks & Financial Institutions*. https://cpl.thalesgroup.com/blog/access-management/deepfake-fraud-defense-strategies
235. *Are successful deepfake scams more common than we realize? - IBM*. https://www.ibm.com/think/insights/are-successful-deepfake-scams-more-common-than-we-realize
236. *Phishing Trends Report (Updated for 2026) - Hoxhunt*. https://hoxhunt.com/guide/phishing-trends-report
237. *Is It Still the Economy? Economic Voting in Polarized Politics*. https://www.cambridge.org/core/journals/british-journal-of-political-science/article/is-it-still-the-economy-economic-voting-in-polarized-politics/AE19D6CFDF3D41C605204989B9B90D5C
238. *Ideology Checker*. https://www.polarizationlab.com/ideologyquiz
239. [[2108.08604] Item Response Theory -- A Statistical ...](https://arxiv.org/abs/2108.08604)
240. *2026 Political Quiz*. https://www.isidewith.com/political-quiz
241. *The Role of Moisturizers in Addressing Various Kinds ... - PMC National Institutes of Health (.gov) https://pmc.ncbi.nlm.nih.gov › articles › PMC5849435*. https://pmc.ncbi.nlm.nih.gov/articles/PMC5849435
242. *A Randomized Controlled Clinical Study to Evaluate the ... Journal of Drugs in Dermatology https://jddonline.com › Articles*. https://jddonline.com/articles/a-randomized-controlled-clinical-study-to-evaluate-the-effectiveness-of-an-active-moisturizing-lotion-with-colloidal-oatmeal-skin-protectant-versus-its-vehicle-for-the-relief-S1545961614P1265X
243. *Is it better to mix all lotions and serums together or layer each item ... Facebook  ·  MECCA Chit Chat  ·  10+ comments  ·  2 years ago*. https://www.facebook.com/groups/MECCAchitchat/posts/1893600434396464
244. *Is it recommended to blend different body lotions for application? Quora  ·  3 answers  ·  9 years ago*. https://www.quora.com/Is-it-recommended-to-blend-different-body-lotions-for-application
245. *Random Effects Model - an overview ScienceDirect.com https://www.sciencedirect.com › r...*. https://www.sciencedirect.com/topics/mathematics/random-effects-model
246. *Beyond The Message: Navigating Mobile's New Era in 2026 - Attentive*. https://www.attentive.com/blog/beyond-the-message-navigating-mobiles-new-era-in-2026
247. *The Attentive Marketer Pulse: A Blueprint for High- ...*. https://www.attentive.com/blog/attentive-marketer-pulse-march-2026
248. *Attentive | AI-Powered SMS and Email Marketing Platform*. https://www.attentive.com/
249. *Attentive Company News & Press*. https://www.attentive.com/press
250. *Attentive SMS & Email Platform Attentive https://www.attentive.com*. https://www.attentive.com/book-demo
251. *GitHub - whylabs/whylogs: An open-source data logging library for machine learning models and data pipelines. 📚 Provides visibility into data quality & model performance over time. 🛡️ Supports privacy-preserving data collection, ensuring safety & robustness. 📈 · GitHub*. https://github.com/whylabs/whylogs
252. *Introduction | WhyLabs Documentation*. https://docs.whylabs.ai/docs
253. *Emotional Manipulation in Phishing Emails: Experimental Study ...*. https://imotions.com/blog/publications/emotional-manipulation-in-phishing-emails-experimental-study-of-affective-responses-and-human-classification-errors-in-a-simulated-email-environment
254. *The Psychological Meaning of Words: LIWC and Computerized Text Analysis Methods - Yla R. Tausczik, James W. Pennebaker, 2010 *. http://journals.sagepub.com/doi/10.1177/0261927X09351676
255. *Classifying spam emails using agglomerative hierarchical ...*. https://www.sciencedirect.com/science/article/pii/S1568494623002442
256. *Classifier (linguistics)*. https://en.wikipedia.org/wiki/Classifier_%28linguistics%29
257. *Publications – Google Research*. https://research.google/pubs/
258. *Attentive Introduces Smarter, Simpler Features for Brands to Engage ...*. https://www.attentive.com/press-releases/attentive-introduces-smarter-simpler-features-for-brands-to-engage-customers
259. *AI Pro: Enhance Message Performance and Increase ...*. https://www.attentive.com/ai-pro
260. *Maximum Likelihood Estimation of Observer Error‐Rates ...*. https://rss.onlinelibrary.wiley.com/doi/abs/10.2307/2346806
261. *Maximum Likelihood Estimation of Observer Error-Rates ...*. https://crowdsourcing-class.org/readings/downloads/ml/EM.pdf
262. *Maximum Likelihood Estimation of Observer Error-rates using ...*. https://www.jstor.org/stable/2346806
263. *Maximum Likelihood Estimation of Observer Error-Rates Using ...*. https://academic.oup.com/jrsssc/article/28/1/20/6953573
264. *Maximum Likelihood Estimation of Observer Error‐Rates ...*. https://ideas.repec.org/a/bla/jorssc/v28y1979i1p20-28.html
265. *The Statistical Analysis of Roll Call Data*. https://www.jstor.org/stable/pdf/4145317.pdf
266. *The Statistical Analysis of Roll Call Data*. https://ideas.repec.org/a/cup/apsrev/v98y2004i02p355-370_00.html
267. *Roll Call Data and Ideal Points1*. https://www.wallis.rochester.edu/assets/pdf/conference13/tasos.pdf
268. *Legislators' roll-call voting behavior increasingly corresponds ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC7566643
269. *EfronMorris: Batting Averages for 18 major league baseball ...*. https://rdrr.io/github/atahk/pscl/man/EfronMorris.html
270. *R: Batting Averages for 18 major league baseball players, 1970*. https://search.r-project.org/CRAN/refmans/pscl/html/EfronMorris.html
271. *Batting Averages for 18 major league baseball players, 1970*. https://vincentarelbundock.github.io/Rdatasets/doc/pscl/EfronMorris.html
272. *Data Analysis Using Stein's Estimator and Its Generalizations*. http://rand.org/pubs/reports/R1394.html
273. *Snorkel AI: Expert data development for frontier AI*. https://snorkel.ai/
274. *Snorkel: Rapid Training Data Creation with Weak Supervision*. https://arxiv.org/abs/1711.10160
275. *Snorkel: Rapid Training Data Creation with Weak Supervision*. https://dm-gatech.github.io/CS8803-Fall2018-DML-Papers/snorkel.pdf
276. *Henry R. Ehrenberg's research works | Stanford University and other places*. http://researchgate.net/scientific-contributions/Henry-R-Ehrenberg-2111141019
277. *Rapid Training Data Creation With Weak Supervision*. https://snorkel.ai/research-paper/snorkel-rapid-training-data-creation-with-weak-supervision-2
