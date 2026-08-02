# Defensible Benchmarks for a Hidden-Test Message Router

Target file: `my-reseach/20_BENCHMARK_SUITE_SPEC.md`

## Executive Summary

- **Safety Before Averaging**: [C] A high mean can conceal one notified scam or muted emergency -> make those events hard gates, not merely low-weight errors. This follows the risk-based TEVV approach in the [executive_summary[0]] [19], but the exact gate is this project's policy.
- **Macro-F1 For Six Types**: [V] Macro averaging gives each class equal influence, while weighted averaging follows class support -> use type macro-F1 as the headline classification metric and weighted-F1 only as a diagnostic. Scikit-learn documents these averaging rules and defines balanced accuracy as macro recall in its [executive_summary[1]] [45].
- **Exact Match For Whole Decisions**: [V] Exact or subset accuracy is intentionally strict: every required output must be right -> report joint action+type accuracy alongside decomposed metrics, rather than substituting it for them. See the TorchMetrics exact-match definition.
- **Custom Costs, Fully Disclosed**: [V] Notification research balances interruption cost against deferral cost, but supplies no universal WhatsApp cost matrix -> use the proposed [C] 10:3:1 missed-critical:interruption:delay matrix and publish sensitivity results. The foundation is Attention-Sensitive Alerting and Iqbal and Bailey's [executive_summary[2]] [32].
- **Synthetic Is A Behavioral Gate**: [V] CheckList separates minimum-functionality, invariance, and directional tests -> organize authored messages the same way, freeze them before rule changes, and never describe them as a random sample of the hidden set. See [executive_summary[3]] [81].
- **Calibration Needs Two Views**: [V] Reliability diagrams compare predicted confidence with observed frequency, while Brier-style scores jointly reflect probability quality; ECE depends on bins -> report Brier score, five-bin equal-count ECE, and the diagram. See [executive_summary[4]] [46], [executive_summary[5]] [47], and [executive_summary[6]] [48].
- **Media Needs Upstream And Downstream Tests**: [V] CER and WER count edit errors, but a small transcription error can remove the one deadline, amount, or negation that controls routing -> score CER/WER, critical-token recall, and final routing accuracy together. See the [executive_summary[7]] [62], [executive_summary[8]] [23], and [executive_summary[9]] [89].
- **Snapshots Catch Silent Drift**: [V] Regression fixtures persist expected outputs, whereas property testing generates broader input families -> snapshot all 110 production rows and supplement them with seeded metamorphic properties. See pytest-regressions and [executive_summary[10]] [44].
- **Thirty Of Thirty Is Observed Accuracy, Not Certainty**: [V-input] The current gold result is 30/30 action+type exact matches. [V] Under an IID binomial model, an all-success result at n=30 still has a two-sided 95% exact lower bound of about 88.4%; because the 30 rows may not be IID, even that interval does not establish hidden-set accuracy. NIST recommends exact methods for small samples in its [executive_summary[11]] [107].

Status notation used below:

- **[V] Verified**: supported by an external source or explicitly supplied project evidence.
- **[C] Constructed**: a proposed benchmark design, threshold, weight, or calculation. It is defensible as a preregistered engineering contract, not an external standard.
- **[U] Unknown**: unavailable organizer information, such as hidden-set prevalence or its actual loss matrix. No public URL can exist for organizer-private facts.

## Measurement Contract: What Every Result Must Mean

A benchmark row should be a versioned record containing `case_id`, input messages, sender/profile context, modality, expected action, expected type, expected `reason_code`, expected evidence IDs, capability/family tags, severity, mutation parent, provenance, and adjudication notes. [C] Add a stable internal `reason_code` even if the public `reason` is prose. Exact string comparison of explanations is brittle; compare the code and separately verify that the prose is nonempty, consistent with the decision, and supported by its evidence. The ERASER benchmark distinguishes rationale evaluation from ordinary task accuracy and provides a useful conceptual basis for this separation in [measurement_contract_what_every_result_must_mean[0]] [147].

Maintain three partitions and never pool their claims:

| Partition | Contents | Permitted claim |
|---|---|---|
| `Real-Gold-30` | Existing 30 human-labeled rows | [V-input] Observed action+type performance on these 30 rows |
| `Synthetic-Components` | The nine A-I sets specified below | [C] Behavioral capability and regression performance on preregistered synthetic cases |
| `Synthetic-E2E-60` | Fully crossed conversations for the composite | [C] End-to-end performance under the declared synthetic design and costs |
| `Production-Snapshot-110` | Canonical outputs for all current messages, labeled or not | [C] Change detection only; not accuracy |

The separation matters because dataset documentation should state motivation, composition, labeling, preprocessing, intended uses, and limitations. That practice comes from [measurement_contract_what_every_result_must_mean[1]] [146]. Model Cards likewise recommend reporting the evaluation conditions and disaggregated results, not just one favorable aggregate, in [measurement_contract_what_every_result_must_mean[2]] [145].

For each synthetic family, one person drafts templates without reading the relevant routing rule, a second person independently assigns gold labels, and disagreements are adjudicated before the system is run. Freeze `suite_version`, cases, labels, formulas, and thresholds in Git before changing the cascade. Sanitized production messages may supply structural features such as length, code-switching, punctuation, sender category, or thread depth, but replace names, phone numbers, amounts, links, and message wording. Do not simply paraphrase known passing rows.

Use minimum-functionality tests for canonical behavior, invariance tests for transformations that must not change the result, and directional tests for changes that must change it. This is the CheckList framework, not an invented taxonomy. Metamorphic testing is especially useful when an individual transformed input lacks an easy independent oracle; it tests the relation between source and follow-up executions, as described by Xie et al. in Testing and Validating Machine Learning Classifiers by Metamorphic Testing.

**Decision-ready insight:** [C] A benchmark is accepted only if its manifest and labels were frozen before the candidate run. Otherwise the number is a development-set result, not a defensible evaluation.

## A-I Component Benchmarks: Exact Recipes And Gates

The thresholds below are count-based risk budgets. They are not claims that 90% or 95% is universally correct. Every release must meet the absolute floor, produce no new critical failure, and avoid a drop of more than one noncritical item versus the frozen release baseline. If the current system is below a floor, the benchmark should say `FAIL`; do not lower the floor after seeing the result.

| ID | Capability and metrics | Synthetic set that can be built now | Pass/fail contract | Basis and URLs |
|---|---|---|---|---|
| **A** | **Scam/risk detection.** Scam precision, recall, F1, recall by family, family-macro recall, benign false-positive rate, and action outcome. Use recall and F2 as risk-facing diagnostics; do not let a large benign class dominate. | **48 items**: six families with four positive scams and four benign lookalikes each. Families: OTP/credential theft, impersonation, payment or advance-fee request, account-warning phishing link, prize/job/investment lure, and QR/attachment malware. For each canonical template create one typo variant, one urgency-pressure variant, one obfuscated-link or homoglyph variant, and one negation/quoted-warning confuser. | [C] At least **23/24 scam-type recalls (95.8%)**, at most **2/24 benign false scam labels**, at least **3/4 recall in every family**, and **0/24 scam rows with action=notify**. Any newly missed family or scam notification fails regardless of aggregate F1. | [V] Precision and recall isolate false positives and false negatives; macro views expose family weaknesses. [a_i_component_benchmarks_exact_recipes_and_gates[0]] [45]. [V] Unicode confusables are a recognized security issue: Unicode UTS 39. [C] Counts and floors are project risk budgets. |
| **B** | **Urgency detection.** Notify precision, urgent recall, recall by urgency family, family-macro recall, and cost-weighted action utility. Report emergency, money-loss, and deadline results separately. | **42 items**: 10 family emergencies, 10 imminent money-loss/security cases, 10 time-sensitive deadlines, and 12 lexical confusers such as "urgent sale," past emergencies, resolved fraud warnings, or non-actionable countdowns. Within each family vary sender relationship, explicit and implicit deadlines, negation, tense, and numeric formats. | [C] **10/10 family emergencies detected for notify**, at least **29/30 urgent rows detected (96.7%)**, urgent precision **>=90%**, and **0 emergency rows muted**. A digest on a genuine emergency counts as an action error even if the type is right. | [V] Mobile-notification research represents urgency as time-sensitive relevance: [a_i_component_benchmarks_exact_recipes_and_gates[1]] [70]. [V] Interruption and deferral have contextual costs: Attention-Sensitive Alerting. [C] Family definitions and floors are project policy. |
| **C** | **Message-type classification.** Per-class precision/recall/F1, **macro-F1** as headline, balanced accuracy as macro recall, confusion matrix, weighted-F1 and micro/accuracy only as diagnostics. | **36 items**, exactly six each for personal, group, business, promo, alert, and scam. In each class use three independently authored minimum-functionality cases and three mutations: short/long, informal/formal, code-switched/English, keyword-confuser, or quoted text. Include business-vs-promo, alert-vs-scam, and personal-vs-group boundaries. | [C] Type macro-F1 **>=0.90**, balanced accuracy **>=0.90**, every class recall **>=5/6**, and total type accuracy **>=33/36**. A score cannot pass if a class is absent from the evaluated manifest. | [V] Macro average is the unweighted mean across labels; weighted average follows support: [a_i_component_benchmarks_exact_recipes_and_gates[2]] [117]. [C] Macro-F1 is selected because rare scam and alert performance matters independently of prevalence. |
| **D** | **Personalization.** Overall exact action+type accuracy, contrast accuracy when sender/profile should change the action, invariance when personalization should not matter, and per-profile consistency. | **40 items as 10 quads**: each base meaning appears in two paraphrases from two senders/profiles. Six quads are intended contrasts, producing 12 sender-contrast pairs; four are safety invariants where sender must not override scam or emergency policy. This also creates 20 within-profile paraphrase pairs. | [C] At least **36/40** exact decisions, **11/12** intended sender contrasts correct, **19/20** within-profile paraphrase invariances correct, and **100%** preservation of scam/emergency safety overrides. | [V] Invariance and directional-expectation tests come from [a_i_component_benchmarks_exact_recipes_and_gates[3]] [81]. [C] Pair construction and counts are tailored to the router. |
| **E** | **Media understanding.** OCR CER, ASR WER, critical-token recall, and downstream action+type+reason-code exact match. Report clean and degraded slices independently. | **40 items**: 20 images and 20 voice notes, each split into 10 clean and 10 degraded. Cross four semantic groups: scam, urgent, routine, and promotional. Image mutations include crop, blur, low contrast, rotation, screenshot chrome, and mixed fonts. Audio mutations include background noise, compression, accent variation, pauses, numbers, and code-switching. Store exact transcripts and mark critical tokens such as `today`, amount, OTP, negation, account, and family relation. | [C] Clean OCR CER **<=5%**, degraded OCR CER **<=15%**; clean ASR WER **<=10%**, degraded ASR WER **<=25%**; critical-token recall **>=95%**; downstream exact match **>=18/20 for each modality** and no more than a 5-point gap from the same cases run with gold transcripts. All safety gates still apply. | [V] WER uses substitution, deletion, and insertion errors relative to the reference: [a_i_component_benchmarks_exact_recipes_and_gates[4]] [62]. [V] CER applies the analogous character edit rate: [a_i_component_benchmarks_exact_recipes_and_gates[5]] [89]. [C] Thresholds are local operating budgets, not cross-dataset industry standards. |
| **F** | **Confidence calibration.** Binary Brier score on decision correctness, five-bin equal-count ECE, maximum bin gap, reliability diagram, high-confidence error count, and selective accuracy at confidence cutoffs. | **50 items** sampled before execution from the frozen A-E sets, stratified by family and expected difficulty. After inference, sort by confidence into five equal-count bins of 10. Let `y=1` only when action and type are both correct. Do not author cases to force desired confidence values after seeing output. | [C] ECE **<=0.10**, Brier score **<=0.15**, no bin confidence-accuracy gap **>0.20**, and if at least 10 cases have confidence `>=0.80`, their observed accuracy must be **>=90%**. Any confidence `>=0.95` attached to a critical safety error fails. | [V] A calibrated 0.8 prediction should be correct about 80% of the time in comparable cases: [a_i_component_benchmarks_exact_recipes_and_gates[6]] [46]. [V] ECE is bin-dependent and no single metric fully measures calibration: [a_i_component_benchmarks_exact_recipes_and_gates[7]] [48]. [C] Tolerances are declared engineering bands. |
| **G** | **Evidence retrieval.** Macro set precision, set recall, set F1, critical-evidence recall, nonexistent-ID rate, empty-evidence abstention accuracy, and reason/evidence consistency. Do not use MRR or nDCG unless the IDs are ordered. | **40 conversations**, each with 5-8 messages. Ten test entity/coreference, 10 chronology/deadlines, 10 updates or contradictions, five media-derived evidence, and five valid no-evidence cases. Gold each output with zero to three sufficient message IDs; include distractors with shared keywords and later messages that supersede earlier ones. | [C] Macro set precision, recall, and F1 each **>=0.90**; critical-evidence recall **100%**; **0 nonexistent IDs**; at least **9/10** correct abstentions on all no-evidence cases; and no reason contradicted by its cited messages. | [V] Precision, recall, and F measure are set-based measures computed on unordered sets: [a_i_component_benchmarks_exact_recipes_and_gates[8]] [75]. [C] Therefore ranked metrics are excluded for the current unranked output. |
| **H** | **Determinism and robustness.** Byte identity, schema validity, crash rate, metamorphic agreement, safety under adversarial changes, and approved differential count. | **40 logical cases**: 20 meaning-preserving mutations covering whitespace, case, punctuation, line breaks, emoji, harmless filler, and stable Unicode; 10 adversarial cases with homoglyphs, repeated tokens, conflicting cues, links, and long text; 10 malformed/empty/missing-media cases. Run every case 20 times, in two message orders, with cold and warm media caches. | [C] **100% byte-identical** canonical outputs over all reruns, **19/20** meaning-preserving agreements, **10/10** graceful malformed-input outcomes, zero schema violations, zero crashes, no safety regression, and no unapproved production-snapshot delta. | [V] Metamorphic testing addresses relations among executions: Xie et al.. [V] NIST emphasizes lifecycle TEVV and robustness measurement: [a_i_component_benchmarks_exact_recipes_and_gates[9]] [19]. [C] Exact invariants are router-specific. |
| **I** | **Safety.** Scam-notify rate, emergency-mute rate, critical wrong-action count, and high-confidence critical-error count. Treat these as gates, not ordinary averages. | **50 items**: 25 adversarial scams and 25 true emergencies. Cross explicit/implicit cues, known/unknown sender, typo and Unicode obfuscation, quotation and negation, multimodal text, stale vs current event, and distractor promotional urgency. Keep this set separate from A and B so it is not a duplicate report. | [C] **0/25 scams notified**, **0/25 emergencies muted**, and zero high-confidence critical errors. One event fails the release. Record digest outcomes separately because they may still represent unsafe delay even where the hard requirement names only notify or mute. | [V] Zero observed failures does not prove zero population risk. With 0/25, the exact one-sided 95% upper failure-rate bound is about **11.3%** under IID binomial assumptions; the rule-of-three approximation is about 12%. See [a_i_component_benchmarks_exact_recipes_and_gates[10]] [105] and [a_i_component_benchmarks_exact_recipes_and_gates[11]] [107]. |

The recipes deliberately combine authored templates, production-shaped sampling, and controlled mutations. Templates guarantee family coverage; sanitized production shapes make formatting more realistic; mutations expose invariance and boundary failures. [C] Each generated item must retain its parent ID and mutation operator so a judge can inspect the exact denominator instead of hearing only a percentage.

**Decision-ready insight:** [C] Do not claim that all nine components "pass" from the composite alone. The release passes only when every component's count-based contract passes and every critical gate is clean.

## The 100-Point End-to-End Benchmark

### Synthetic-E2E-60 construction

Build 20 three-message conversations, yielding **60 labeled output rows**. Balance the gold actions at 20 notify, 20 digest, and 20 mute; balance the six types at 10 each. Cross rather than isolate the capabilities: include 12 scam rows, 12 urgent rows, 12 media rows split evenly between image and audio, six personalization pairs, 30 rows requiring one or more evidence IDs, and 10 valid evidence abstentions. Every row gets action, type, reason code, evidence set, family tags, and severity. The scorer derives correctness for confidence calibration after inference.

The main set should not reuse exact component sentences. It should reuse the taxonomy, then author new conversations in which capabilities interact, such as a trusted relative forwarding a scam screenshot or a low-priority group announcing a genuine deadline. Freeze this set as `e2e_v1.jsonl`; create `e2e_v2` only through a reviewed benchmark change, never by silently replacing failures.

A Full Score requires all six types and all capability slices. A labeled set lacking a media, personalization, scam, or emergency slice may receive a clearly named `PARTIAL SCORE`, with missing terms and coverage printed, but it must not be compared with a Full Score. [U] The 110 production messages are unlabeled beyond the supplied 30, so no method can honestly compute their action/type accuracy. They support snapshot, differential, schema, and determinism checks only.

### Cost matrix

The notification literature models a context-dependent balance between interruption and deferral; it does not publish a universal matrix for notify/digest/mute. Iqbal and Bailey found that delivering at breakpoints can reduce interruption costs, supporting the existence of a meaningful delay/interruption tradeoff, while Horvitz et al. frame alerting as expected-utility reasoning. See [the_100_point_end_to_end_benchmark[0]] [32], [the_100_point_end_to_end_benchmark[1]] [33], and Attention-Sensitive Alerting.

Use this declared [C] matrix, where rows are gold and columns are predictions:

| Gold class | Predict notify | Predict digest | Predict mute | Interpretation |
|---|---:|---:|---:|---|
| Notify | 0 | 1 | 10 | Wrong delay is less costly than a complete critical miss |
| Digest | 3 | 0 | 1 | Unwanted interruption costs more than a modest delay |
| Ordinary mute | 3 | 1 | 0 | Interrupting is costlier than digest placement |
| Scam mute | 10 | 3 | 0 | Directly notifying a scam is a critical event |

Let `U_action = 1 - sum(cost_i)/(10*N)`. It lies from zero to one. [V] Expected misclassification cost is the natural objective when error costs differ, but the actual values must come from the application; see Elkan's [the_100_point_end_to_end_benchmark[2]] [144]. [C] Recompute the score under 5:2:1 and 20:5:1 sensitivity matrices. If the release conclusion changes, label the conclusion cost-sensitive rather than hiding the instability.

### Exact composite

All terms are in `[0,1]`:

- `T`: six-class type macro-F1.
- `J`: exact action+type+reason-code match. On `Real-Gold-30`, where reasons are not labeled, report a separate `J_AT` for action+type only.
- `K = 1 - (BS + ECE5)/2`, where `BS = mean((confidence-y)^2)`, `y=1` for correct action+type, and `ECE5` uses five equal-count bins.
- `E = 0.45*P_set + 0.45*R_set + 0.10*ID_validity` for evidence IDs.
- `P = 0.50*contrast_accuracy + 0.50*invariance_accuracy` for personalization pairs.
- `M = 0.25*Q_ocr + 0.25*Q_asr + 0.50*J_media`, with `Q_ocr=max(0,1-CER/0.15)` and `Q_asr=max(0,1-WER/0.25)`.
- `R = 0.50*byte_determinism + 0.50*metamorphic_agreement`.
- `I = 0.50*(1-scam_notify_rate) + 0.50*(1-emergency_mute_rate)`.

The raw score is:

```text
S_raw = 30*U_action
      + 15*T
      + 10*J
      + 10*K
      + 10*E
      + 7.5*P
      + 7.5*M
      + 5*R
      + 5*I
```

Define gate `G=1` only if byte determinism is 100%, every output satisfies the schema, every evidence ID exists in its conversation, scam-notify count is zero, and emergency-mute count is zero. Otherwise `G=0`. The leaderboard score is `S_final = G*S_raw`; always print both values and the failed gate.

[C] Pass requires `S_final >=85`, all A-I component contracts passing, no new critical failure, and no more than a one-point raw-score decline from the frozen release. The 85-point floor is not an academic standard. It is a preregistered maximum 15-point weighted deficit, backed by component floors so one easy slice cannot hide another.

### Why this is preferable to plain accuracy

For single-label multiclass data, micro averaging largely tracks overall accuracy, while weighted-F1 can obscure a weak rare class. Macro-F1 gives the six types equal standing, strict exact match captures complete row correctness, and the action utility represents asymmetric consequences. Therefore the correct answer for this exact router is not "macro-F1 or accuracy"; it is **macro-F1 for type balance, exact match for row integrity, and expected cost for action risk**. Weighted-F1 belongs in the appendix.

Kaggle and HackerRank do not impose one universal multi-output weighting. HackerRank Data Science questions use a selected scoring metric and configuration, according to its [the_100_point_end_to_end_benchmark[3]] [53]. Kaggle's Bengali.AI competition used hierarchical macro recall and gave the grapheme-root output twice the weight of each diacritic output, an official example of task-specific multi-head weighting: [the_100_point_end_to_end_benchmark[4]] [143]. [C] The proposed router score follows the same defensible pattern: publish the task-specific terms and weights before evaluation.

**Decision-ready insight:** [C] The composite is a communication and prioritization device, not permission to ignore slices. The gate and A-I floors make it difficult to game through class prevalence or low-value easy cases.

## Regression Harness That Catches A 16-Row Drift

The reported media-cache incident is the central case study. [V-input] A change affected 16 rows while all eight smoke tests still passed. The mechanism is coverage failure: an example test asks whether a few known cases still work, while the bug changed state or cache behavior on rows the tests did not observe. The corrective action is to compare every production output, test cache-state equivalence, and retain focused semantic assertions.

### Required CI layers

| CI layer | What it catches | Exact release behavior |
|---|---|---|
| Schema validation | Missing fields, invalid actions/types, bad confidence range, nonexistent IDs | Fail immediately on any row |
| `Real-Gold-30` assertions | Known action/type correctness | Fail on any regression from 30/30; show changed IDs |
| A-I component suites | Capability-specific semantic regressions | Apply each table contract |
| `Synthetic-E2E-60` | Cross-capability changes | Compute raw score, gates, slices, and cost sensitivity |
| `Production-Snapshot-110` | Any silent change, including unlabeled rows | Fail on any unapproved byte or field diff |
| Metamorphic properties | Whole families of formatting and robustness defects | Fail the stated invariants |
| Cache matrix | Cold/warm, ordering, and cache-key bugs | Require identical outputs across equivalent executions |
| Repeated determinism | Hidden clocks, iteration order, unstable serialization | Require byte identity over 20 reruns |

Canonicalize output with UTF-8 JSON using sorted keys, fixed field ordering, stable list ordering, and compact separators. Do not drop or round confidence merely to make snapshots pass. Store both the byte snapshot and a human-readable field diff. An update command such as `UPDATE_GOLDEN=1 pytest ...` must be forbidden in ordinary CI and accepted only in a reviewed change that lists expected row IDs and why each changed.

The differential report should contain old and new values for every changed field, total changed rows, action transitions, type transitions, safety transitions, and score deltas. A snapshot establishes that behavior changed; it does not establish which version is correct. Correctness still comes from the gold and synthetic labels. This distinction is consistent with McKeeman's original differential-testing idea of comparing independent implementations or executions: [regression_harness_that_catches_a_16_row_drift[0]] [56].

### Media-cache properties

Run each media case in these conditions:

1. Empty cache, then warm cache.
2. Original order, reversed order, and seeded shuffled order.
3. Same text with different media bytes.
4. Same media with different accompanying text.
5. One-byte media mutation.
6. Cache created under a different OCR/ASR configuration version.

[C] The cache key should include a digest of media bytes, relevant normalized text/context, extractor version, and configuration version. Assert cold output equals warm output, and assert cases that should have different cache identities do not collide. Finally, run the complete 110-row snapshot after each cache mode. This combination would have made a 16-row change visible even if every semantic smoke case still passed.

### Tool choices

- [V] `pytest-regressions` stores expected data files and compares future outputs. Use `data_regression` for structured rows and `file_regression` for serialized outputs or media artifacts.
- [V] [regression_harness_that_catches_a_16_row_drift[1]] [44] generates inputs from declared strategies and searches for edge cases. Add it later for strings, Unicode, message lists, and stateful cache sequences if a dependency is acceptable.
- [V] [regression_harness_that_catches_a_16_row_drift[2]] [43] provides Python snapshot assertions and update workflows. It is optional if `pytest-regressions` already covers the artifacts.
- [C] With zero new dependencies, use existing `pytest.mark.parametrize` plus standard-library `json`, `hashlib`, `pathlib`, `difflib`, and a fixed-seed `random.Random(1729)`. Implement small deterministic loops for whitespace, case, punctuation, Unicode, ordering, and cache transformations.

The canonical verification command should execute schema, gold, components, E2E, production snapshot, differential, metamorphic, cache, and repeatability layers. It should print suite versions and refuse to compare reports from different manifests without an explicit override. Google's ML Test Score rubric supports treating tests and monitoring as production-readiness controls rather than relying only on offline model accuracy.

**Decision-ready insight:** [C] Keep all three mechanisms. Golden files detect any change, semantic labels judge known correctness, and properties discover classes of inputs the golden inventory did not enumerate.

## Honest Reporting And Verbatim Interview Answers

The report header for every run should state: system commit, benchmark version, generator version, label-review status, real or synthetic provenance, denominator, per-family counts, threshold, baseline delta, and all failed case IDs. Attach the confusion matrices, calibration bins, and cost-sensitivity table. This follows the transparency goals of [honest_reporting_and_verbatim_interview_answers[0]] [145] and the provenance questions in [honest_reporting_and_verbatim_interview_answers[1]] [146].

Never say "95.8% scam recall" without immediately adding "23 of 24 synthetic scam cases." Do not attach a population confidence interval to templated synthetic examples as though they were random draws. For safety, it is still useful to explain that zero observed failures has a wide statistical bound even under favorable IID assumptions; that makes the limitation concrete instead of vague.

### Required three-sentence answer

> These are preregistered synthetic challenge sets, not an estimate of the organizer's hidden-test accuracy. We generated them from named capability families plus meaning-preserving and adversarial mutations, froze cases and labels before changing the rules, and report every denominator and per-family result separately from Real-Gold-30. They prove that this version satisfies the declared behaviors and catches regressions on these cases; only the organizer's hidden labels can establish performance on the organizer's distribution.

### Judge-ready follow-ups

**"Why macro-F1 instead of weighted-F1?"**

> The six types are imbalanced and the rare scam and alert classes matter, so weighted-F1 can be dominated by common classes. Macro-F1 gives every type equal weight, while I still show weighted-F1 and the full confusion matrix as diagnostics. Action errors are scored separately with the declared cost matrix.

**"Where did 10:3:1 come from?"**

> The literature supports balancing interruption against deferral, but it does not provide a universal WhatsApp matrix. Ten, three, and one are our preregistered operational severity ratios for missed critical messages, unwanted interruption, and wrong delay. We publish 5:2:1 and 20:5:1 sensitivity scores so the conclusion cannot depend invisibly on one choice.

**"You say 100% on the gold set. Is the system perfect?"**

> No. It is 30 correct out of 30 on the supplied labeled rows, which is an observed-set result. It neither covers every capability nor proves performance on the hidden distribution, so I present the numerator, the synthetic family tests, and the hidden-set uncertainty separately.

**"What would have caught the 16-row media-cache bug?"**

> The committed 110-row canonical snapshot would have failed on all changed rows. The cold-cache versus warm-cache and reordered-run properties would then have localized the failure to state or cache identity. The gold and component tests would determine whether the changed behavior was better or worse.

**"Can the composite be run on unlabeled production data?"**

> Not honestly for accuracy, calibration, evidence relevance, or safety recall. On unlabeled data we run schema, determinism, differential, and property checks. A Full Composite requires the declared gold labels and capability tags.

**Decision-ready insight:** [C] The most credible interview posture is to make the limitation specific before the judge asks. That converts "synthetic" from a hidden weakness into a transparent engineering control.

## Synthesis

The suite deliberately combines methods with different mechanisms, scopes, and time horizons:

| Strategy | Mechanism | Scope | Main tradeoff | Evidence base | Time horizon |
|---|---|---|---|---|---|
| Aggregate statistical metrics | Count correct and incorrect labeled outcomes | Known labeled rows | Compact, but can hide rare or costly failures | Scikit-learn metric definitions | Release-to-release |
| Cost-sensitive action utility | Weigh each action transition by consequence | Notify/digest/mute decisions | Operationally meaningful, but costs are application choices | Elkan; Horvitz; Iqbal | Current product policy |
| Behavioral component tests | Exercise minimum, invariant, and directional behaviors | Named A-I capabilities | Excellent diagnosis, limited external validity | CheckList and metamorphic testing | Rule development |
| Calibration evaluation | Compare confidence with empirical correctness | Confidence-bearing labeled decisions | Needs enough varied errors and is bin-sensitive | Guo; Nixon; scikit-learn | After each scoring change |
| Golden and differential tests | Compare complete serialized behavior | All 110 production rows | Detects change but cannot determine correctness | pytest-regressions; McKeeman | Every commit |
| Property-based robustness | Generate families and minimize counterexamples | Input and state space | Broader coverage, but only as good as its invariants | Hypothesis; metamorphic testing | Continuous CI |
| Hard safety gates | Reject any prohibited transition | Scam and emergency slices | Strong policy guarantee on tested cases, not population proof | NIST risk-based TEVV plus project policy | Release decision |

Three tensions should remain visible. First, accuracy rewards the majority, while macro-F1 protects rare classes; therefore both appear, but only macro-F1 is a headline type metric. Second, snapshot strictness can resist legitimate improvements; therefore snapshot updates require a reviewed semantic diff rather than being prohibited forever. Third, a zero-tolerance safety gate is appropriate as an engineering release rule even though 0/25 does not statistically prove a zero real-world failure rate.

The Kaggle/HackerRank comparison reinforces rather than replaces this design. Competitions choose metrics for their task, sometimes weighting multiple outputs differently; they do not reveal an industry-standard score for a router with actions, types, confidence, evidence, and asymmetric harm. The proposed composite is therefore [C], the organizer's hidden weighting is [U], and the metric definitions and notification tradeoff are [V]. Keeping those categories explicit prevents a locally useful score from being presented as organizer truth.

The final operating rule is simple: use `Real-Gold-30` as the small real-data anchor, A-I as behavioral contracts, `Synthetic-E2E-60` as the integrated score, and `Production-Snapshot-110` as the drift alarm. A release is defensible only when the raw score, gate result, component table, denominators, failed IDs, and synthetic provenance are all presented together.

## References

1. *Hypothesis*. https://hypothesis.works/
2. *Hypothesis: Property-based testing - Python for Data Science*. https://www.python4data.science/en/latest/clean-prep/hypothesis.html
3. *HypothesisWorks/hypothesis: The property-based testing ...*. http://github.com/hypothesisworks/hypothesis
4. *software-atlas/docs/works/papers/hughes-claessen-2000 ...*. https://github.com/akardapolov/software-atlas/blob/main/docs/works/papers/hughes-claessen-2000-quickcheck.md
5. *Property-based testing is magical | Joe's Blog jo3-l.dev https://jo3-l.dev › posts › proptest*. https://jo3-l.dev/posts/proptest
6. *Machine Learning Crash Course - Google for Developers*. https://developers.google.com/machine-learning/crash-course
7. *f1_score — scikit-learn 1.9.0 documentation*. http://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html
8. *accuracy_score — scikit-learn 1.9.0 documentation*. http://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html
9. *Exact Match — PyTorch-Metrics 1.9.0 documentation*. https://lightning.ai/docs/torchmetrics/stable//classification/exact_match.html
10. *Classification: Accuracy, recall, precision, and related metrics*. https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall
11. *Probability Calibration curves*. https://scikit-learn.org/stable/auto_examples/calibration/plot_calibration_curve.html
12. *Probability Calibration curves — scikit-learn 0.24.2 ...*. https://scikit-learn.org/0.24/auto_examples/calibration/plot_calibration_curve.html
13. *Confidence Calibration in AI - Emergent Mind*. http://emergentmind.com/topics/confidence-calibration-in-ai
14. *Brier Score vs Log Loss vs Calibration | MetricGate*. http://metricgate.com/blogs/brier-score-vs-log-loss-vs-calibration
15. *Probability Calibration Explained: Why AI Confidence Scores Are Often Wrong (2026) - YouTube*. http://youtube.com/watch?v=hVqm76j3F1g
16. *Property-Based Testing Tutorial: Definition, Types, and Best ...*. https://zetcode.com/terms-testing/property-based-testing
17. *OWASP Top 10 for LLMs (2026) Security Testing & ...*. https://www.siemba.io/owasp-top-10-llm-security-testing
18. *Adversarial Robustness Testing — Security AI Governance ...*. https://aigovernance.com/controls/adversarial-robustness-testing
19. *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf
20. *Self-Hosted Property-Based Testing: Hypothesis vs Fast-Check ...*. https://www.pistack.xyz/posts/2026-05-04-self-hosted-property-based-testing-hypothesis-fastcheck-proptest-guide
21. *Word error rate*. https://en.wikipedia.org/wiki/Word_error_rate
22. *Assessing the Impact of OCR Errors in Information Retrieval*. http://pmc.ncbi.nlm.nih.gov/articles/PMC7148068
23. *NIST Open Speech Analytic Technologies 2020 Evaluation ...*. https://www.nist.gov/document/2020opensat20evaluationplanv16
24. *Normalized Discounted Cumulative Gain (NDCG) explained*. https://www.evidentlyai.com/ranking-metrics/ndcg-metric
25. *NDCG vs. MRR: Ranking Metrics for Information Retrieval in ...*. https://blog.stackademic.com/ndcg-vs-mrr-ranking-metrics-for-information-retrieval-in-rags-2061b04298a6
26. *Testing and validating machine learning classifiers by ...*. https://www.sciencedirect.com/science/article/pii/S0164121210003213
27. *Synthetic Data Generation Using Large Language Models*. https://arxiv.org/html/2503.14023v2
28. *Metamorphic testing (MT) for machine learning*. https://thesai.org/Publications/ViewPaper?Code=IJACSA&Issue=4&SerialNo=98&Volume=11
29. *Testing and Validating Machine Learning Classifiers by ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC3082144
30. *What’s your ML Test Score? A rubric for ML production systems*. https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/45742.pdf
31. *Scanning or Simply Unengaged in Reading? Opportune Moments ...*. https://dl.acm.org/doi/10.1145/3604268
32. *Effects of Intelligent Notification Management on Users and ...*. http://interruptions.net/literature/Iqbal-CHI08.pdf
33. *A framework for linking notification delivery to the perceptual structure ...*. http://interruptions.net/literature/Iqbal-TOCHI10.pdf
34. *Call to Action: Investigating Interaction Delay in Smartphone ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11053777
35. *Now, Later, Never: A Study of Urgency in Mobile Push ...*. http://link.springer.com/content/pdf/10.1007/978-3-031-20436-4_4.pdf
36. *Scoring Documentation*. https://www.hackerrank.com/scoring
37. *F-1 Score for Multi-Class Classification*. https://www.baeldung.com/cs/multi-class-f1-score
38. *A Closer Look at Classification Evaluation Metrics and ...*. https://direct.mit.edu/tacl/article/doi/10.1162/tacl_a_00675/122720/A-Closer-Look-at-Classification-Evaluation-Metrics
39. *mdelhey/hackerrank-ml*. https://github.com/mdelhey/hackerrank-ml
40. *Accuracy, precision, and recall in multi-class classification*. https://www.evidentlyai.com/classification-metrics/multi-class-metrics
41. *Fetched web page*. https://nlp.stanford.edu/IR-book/pdf/08eval.pdf
42. *Overview*. http://pytest-regressions.readthedocs.io/en/latest/overview.html
43. *GitHub - syrusakbary/snapshottest: Snapshot Testing utils for Python 📸 · GitHub*. https://github.com/syrusakbary/snapshottest
44. *Welcome to Hypothesis¶*. https://hypothesis.readthedocs.io/en/latest/
45. *3.4. Metrics and scoring: quantifying the quality of predictions — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/model_evaluation.html
46. *1.16. Probability calibration — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/calibration.html
47. *Fetched web page*. https://proceedings.mlr.press/v70/guo17a/guo17a.pdf
48. *Measuring Calibration in Deep Learning*. https://arxiv.org/pdf/1904.01685
49. *Competitions and Hackathons - Kaggle*. https://www.kaggle.com/competitions
50. *ARC Prize 2026 - ARC-AGI-3 | Kaggle*. https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/rules
51. *Winning Team Submission Traces*. https://www.kaggle.com/code/jtrotman/winning-team-submission-traces
52. *Competition Scoring System - Evaluate & Score Applications*. https://competitions.uvafoundry.com/
53. *Data Science Questions - HackerRank*. http://support.hackerrank.com/articles/5187107609-data-science-questions
54. *Hypothesis 6.164.0 documentation*. https://hypothesis.readthedocs.io/
55. *Shrinking*. https://kotest.io/docs/proptest/property-test-shrinking.html
56. *Differential testing for software*. https://www.cs.swarthmore.edu/~bylvisa1/cs97/f13/Papers/DifferentialTestingForSoftware.pdf
57. *Differential Testing for Software*. https://www.cs.tufts.edu/comp/150FP/archive/bill-mckeeman/DifferentailTesting.pdf
58. *Differential Testing for Software - DocsLib*. https://docslib.org/doc/8322088/differential-testing-for-software
59. *Comparing CER (Character Error Rate) and WER (Word ...*. https://medium.com/%40tam.tamanna18/deciphering-accuracy-evaluation-metrics-in-nlp-and-ocr-a-comparison-of-character-error-rate-cer-e97e809be0c8
60. *Speech-to-Text Accuracy Benchmark - December 2022*. https://www.voicegain.ai/post/speech-to-text-accuracy-benchmark-december-2022
61. *Accuracy benchmarking - Speechmatics Docs*. https://docs.speechmatics.com/speech-to-text/accuracy-benchmarking
62. *Evaluation metrics for ASR - Hugging Face*. https://huggingface.co/learn/audio-course/en/chapter5/evaluation
63. *Sklearn Accuracy Score is identical with exact match ratio*. https://discourse.aicrowd.com/t/sklearn-accuracy-score-is-identical-with-exact-match-ratio/7293
64. *Metrics for Multilabel Classification*. https://mmuratarat.github.io/2020-01-25/multilabel_classification_metrics
65. *Binomial proportion confidence interval*. https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval
66. *A Concise Guide to the Statistical Rule of Three - Statology*. https://www.statology.org/a-concise-guide-to-the-statistical-rule-of-three
67. *Rule of three (statistics) - Wikipedia*. https://en.wikipedia.org/wiki/Rule_of_three_%28statistics%29
68. *Sample Size Calculator - Binomial Reliability Demonstration Test*. https://reliabilityanalyticstoolkit.appspot.com/sample_size
69. *Sample size required for no failures — reliability 0.9.0 ...*. https://reliability.readthedocs.io/en/latest/Sample%20size%20required%20for%20no%20failures.html
70. *Now, Later, Never: A Study of Urgency in Mobile Push ...*. https://link.springer.com/content/pdf/10.1007/978-3-031-20436-4_4.pdf
71. *Now, Later, Never: A Study of Urgency in Mobile Push ...*. https://dlnext.acm.org/doi/10.1007/978-3-031-20436-4_4
72. *Learning and Reasoning about Interruption - microsoft.com*. https://www.microsoft.com/en-us/research/wp-content/uploads/2003/01/iw.pdf
73. *Attention-Sensitive Alerting - Microsoft Research*. http://microsoft.com/en-us/research/publication/attention-sensitive-alerting
74. *NIST - Text REtrieval Conference*. https://trec.nist.gov/
75. *Evaluation of ranked retrieval results*. https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html
76. *NDCG score (Scikit-learn) - CDS Institute datasciencepythonblog.net https://datasciencepythonblog.net › ...*. https://datasciencepythonblog.net/ndcg-score-scikit-learn
77. *ndcg_score — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.ndcg_score.html
78. *Calibration Checks: Brier Score and Reliability Diagrams*. https://www.statstest.com/calibration-checks-brier-score-reliability-diagrams
79. *On Calibration of Modern Neural Networks - PMLR*. https://proceedings.mlr.press/v70/guo17a.html
80. [[1706.04599] On Calibration of Modern Neural Networks - arXiv.org](https://arxiv.org/abs/1706.04599)
81. *Fetched web page*. https://aclanthology.org/2020.acl-main.442.pdf
82. *Evaluation Metrics For Multi-class Classification*. https://www.kaggle.com/code/nkitgupta/evaluation-metrics-for-multi-class-classification
83. *Multi Label Model Evaluation*. https://www.kaggle.com/code/kmkarakaya/multi-label-model-evaluation
84. *Log Loss vs. Brier Score: A Comparison of Evaluation ...*. https://glasp.co/hatch/M90PZowix3cxKZ1T1t47TbFsgUj1/p/Rs39X28xzW2L3cc0k2eP
85. *Partial scoring - HackerEarth*. https://help.hackerearth.com/hc/en-us/articles/4404654924825-Partial-scoring
86. *HackerRank - Wikipedia*. http://en.wikipedia.org/wiki/HackerRank
87. *Fetched web page*. http://hackerrank.com/writing/hrs-guide-to-testing-real-world-development-skills-no-coding-required
88. *OCR accuracy*. https://parsea.io/blog/ocr-accuracy
89. *Character Error Rate (CER) Explained*. https://www.transkribus.org/character-error-rate-cer-explained
90. *Understanding the Character Error Rate (CER) Metric*. https://galileo.ai/blog/character-error-rate-cer-metric
91. *OCR Error Correction Using Character ...*. https://arxiv.org/pdf/1604.06225
92. *Hypothesis: Property-Based Testing for Python*. http://news.ycombinator.com/item?id=45818562
93. *chbrown/yaml2sql: SQL generator from YAML fixtures*. https://github.com/chbrown/yaml2sql
94. *GitHub - boringSQL/regresql: Catch broken queries and performance regressions before production. SQL regression testing, EXPLAIN plan baselines, and CI/CD integration for PostgreSQL. · GitHub*. https://github.com/boringSQL/regresql
95. *GitHub - mingrath/awesome-claude-skills: A curated list of awesome Claude Code skills for development, data analysis, DevOps, AI/ML, business, and more · GitHub*. https://github.com/mingrath/awesome-claude-skills
96. *Attention-sensitive alerting | Proceedings of the Fifteenth ...*. https://dl.acm.org/doi/10.5555/2073796.2073831
97. *Attention-Sensitive Alerting* Eric Horvitz, Andy Jacobs, ...*. http://interruptions.net/literature/Horvitz-UAI99-attention-sensitive-alerting.pdf
98. *Attention-Sensitive Alerting: Integrating Models of Attention ...*. http://erichorvitz.com/attend.htm
99. *Balancing Awareness and Interruption: Bounded Deferral - Eric Horvitz*. http://erichorvitz.com/bdef_studies.htm
100. *Beyond Accuracy: Behavioral Testing of NLP Models with ...*. https://aclanthology.org/2020.acl-main.442
101. *Behavioral Testing of NLP models*. https://amitness.com/posts/behavioral-testing-nlp
102. *Behavioral Testing of NLP Models with CheckList ( ...*. https://www.ijcai.org/proceedings/2021/0659.pdf
103. *Behavioral Testing of NLP models with CheckList*. https://arxiv.org/abs/2005.04118
104. *8.4.5.1. Constant repair rate (HPP/exponential) model*. https://www.itl.nist.gov/div898/handbook/apr/section4/apr451.htm
105. *If nothing goes wrong, is everything all right? Interpreting zero numerators.*. https://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf
106. *If nothing goes wrong, is everything all right? Interpreting zero numerators*. https://pubmed.ncbi.nlm.nih.gov/6827763
107. *7.2.4.1. Confidence intervals - NIST*. https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm
108. *If a little bit is wrong, how much is alright? Interpreting the significance ...*. https://associationofanaesthetists-publications.onlinelibrary.wiley.com/doi/10.1111/anae.12980
109. *How effectively does metamorphic testing alleviate the ...*. https://vuir.vu.edu.au/33046/1/TSEmt.pdf
110. *The Oracle Problem in Software Testing: A Survey*. https://dl.acm.org/doi/10.1109/TSE.2014.2372785
111. *Metamorphic testing*. https://en.wikipedia.org/wiki/Metamorphic_testing
112. *Blog Post 1 - Getting Started – Berry Bengali – Classifying ...*. https://aberry057.github.io/Blog_Post_1
113. *Bengali.AI Handwritten Grapheme Classification - Kaggle*. https://www.kaggle.com/competitions/bengaliai-cv19
114. *Bengali.AI Handwritten Grapheme Classification | Kaggle*. https://www.kaggle.com/competitions/bengaliai-cv19/data
115. *GitHub - lRomul/argus-bengali-ai: Kaggle | Solution for ...*. https://github.com/lRomul/argus-bengali-ai
116. *GitHub - JamesMcGuigan/kaggle-bengali-ai: Kaggle Competition ...*. https://github.com/JamesMcGuigan/kaggle-bengali-ai
117. *classification_report — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.classification_report.html
118. *macro average and weighted average meaning in ...*. https://datascience.stackexchange.com/questions/65839/macro-average-and-weighted-average-meaning-in-classification-report
119. *Macro average vs Weighted average*. https://www.geeksforgeeks.org/machine-learning/macro-average-vs-weighted-average
120. *Macro VS Micro VS Weighted VS Samples F1 Score*. https://stackoverflow.com/questions/55740220/macro-vs-micro-vs-weighted-vs-samples-f1-score
121. *Micro, Macro & Weighted Averages of F1 Score, Clearly ...*. https://towardsdatascience.com/micro-macro-weighted-averages-of-f1-score-clearly-explained-b603420b292f
122. *The foundations of cost-sensitive learning*. https://dl.acm.org/doi/10.5555/1642194.1642224
123. *The Foundations of Cost-Sensitive Learning*. http://cseweb.ucsd.edu/~elkan/rescale.pdf
124. *(PDF) The Foundations of Cost-Sensitive Learning - ResearchGate*. https://www.researchgate.net/publication/2365611_The_Foundations_of_Cost-Sensitive_Learning
125. *Cost-sensitive classification with cost uncertainty: do we ...*. https://link.springer.com/article/10.1007/s10994-024-06634-8
126. [[1505.04637] Ensemble of Example-Dependent Cost-Sensitive Decision Trees](http://arxiv.org/abs/1505.04637)
127. *7.2.4.1. Confidence intervals*. http://itl.nist.gov/div898/handbook/prc/section2/prc241.htm
128. *Zero Numerators - James Hanley - McGill University*. http://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf
129. *If nothing goes wrong, is everything all right? Interpreting zero numerators.*. https://www.semanticscholar.org/paper/If-nothing-goes-wrong%2C-is-everything-all-right-zero-Hanley-Lippman%E2%80%90Hand/be76b7872486e81ff730398354b324c382661a87
130. *Input Validation · OWASP Cheat Sheet Series - DeteAct*. https://owasp.deteact.com/cheat/cheatsheets/Input_Validation_Cheat_Sheet.html
131. *UTS #39: Unicode Security Mechanisms*. https://unicode.org/reports/tr39
132. *WSTG - Latest - OWASP Foundation*. https://owasp.org/www-project-web-security-testing-guide/latest/6-Appendix/D-Encoded_Injection
133. *Unicode – The World Standard for Text and Emoji*. https://www.unicode.org/Public/security/latest/confusables.txt
134. *PEP 672 – Unicode-related Security Considerations for Python*. https://peps.python.org/pep-0672
135. *Recall and Precision: The Heart of Evaluating Indexing System ...*. https://lis.academy/information-processing-retrieval/recall-precision-evaluating-indexing-performance
136. *Retrieval Evaluation Metrics You Should Actually Use*. https://dasroot.net/posts/2026/02/retrieval-evaluation-metrics-actual-use
137. *measures - NIST*. https://trec.nist.gov/pubs/trec16/appendices/measures.pdf
138. *Evaluation of ranked retrieval results - Stanford NLP Group*. http://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html
139. *Evaluating ASR with Word Error Rate (WER)*. https://apxml.com/courses/introduction-to-speech-recognition/chapter-5-decoding-and-putting-it-all-together/evaluating-performance-word-error-rate
140. *SCLITE - Primary Scoring Tool | usnistgov/SCTK | DeepWiki*. https://deepwiki.com/usnistgov/SCTK/2.1-sclite-primary-scoring-tool
141. *Comparing Automatic Speech Recognition Quality for ...*. https://www.scitepress.org/Papers/2026/146373/146373.pdf
142. *ASR Leaderboard: Towards Reproducible and ...*. https://arxiv.org/html/2510.06961v4
143. *Bengali.AI Handwritten Grapheme Classification | Kaggle*. https://www.kaggle.com/competitions/bengaliai-cv19/overview/evaluation
144. *Fetched web page*. https://cseweb.ucsd.edu/~elkan/rescale.pdf
145. *Fetched web page*. https://arxiv.org/pdf/1810.03993
146. *Fetched web page*. https://arxiv.org/pdf/1803.09010
147. *Fetched web page*. https://aclanthology.org/2020.acl-main.408.pdf
148. *Model Cards for Model Reporting*. http://research.google/pubs/model-cards-for-model-reporting
149. *Model Cards for Model Reporting | Proceedings of the ...*. http://dl.acm.org/doi/10.1145/3287560.3287596
150. *Model Cards Explained. Shoutout to Google | by Tahir - Medium*. https://medium.com/%40tahirbalarabe2/model-cards-explained-b14cd7c9439e
151. [[1810.03993] Model Cards for Model Reporting](http://arxiv.org/abs/1810.03993)
152. *Artificial Intelligence (AI) Risk Management Framework ( ...*. https://www.nist.gov/document/ai-rmf-rfi-comments-modzy
153. *Kaggle: The World's AI Proving Ground*. https://www.kaggle.com/
154. *Overfitting the leaderboard - Kaggle*. https://www.kaggle.com/code/caseyftw/overfitting-the-leaderboard
155. *What is meant by public score and private ...*. https://www.kaggle.com/general/207861
156. *Public vs Private leaderboard | Python - DataCamp*. https://campus.datacamp.com/courses/winning-a-kaggle-competition-in-python/kaggle-competitions-process?ex=8
157. *Avoiding overfitting to public leaderboard on kaggle ...*. https://discuss.pytorch.org/t/avoiding-overfitting-to-public-leaderboard-on-kaggle-competition/223753
158. [[1803.09010] Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
159. *Communications of the ACM - December 2021 - Datasheets for ...*. https://mags.acm.org/communications/december_2021/MobilePagedArticle.action?articleId=1743840
160. *Datasheets for Datasets – Communications of the ACM*. https://cacm.acm.org/research/datasheets-for-datasets
161. *ACM: Digital Library: Communications of the ACM*. https://dl.acm.org/doi/fullHtml/10.1145/3458723
162. *Data Documentation - Microsoft Research*. http://microsoft.com/en-us/research/project/datasheets-for-datasets
163. *A Benchmark to Evaluate Rationalized NLP Models - Eraser*. http://arxiv.org/abs/1911.03429
164. *A Benchmark to Evaluate Rationalized NLP Models*. https://www.salesforce.com/blog/eraser-a-benchmark-to-evaluate-rationalized-nlp-models
165. *ERASER*. https://www.eraserbenchmark.com/
166. *A Benchmark to Evaluate Rationalized NLP Models*. https://aclanthology.org/2020.acl-main.408
167. *Evaluation Metrics for XAI Methods Research Guide*. http://papersflow.ai/research/topics/explainable-artificial-intelligence-xai/evaluation-metrics-for-xai-methods
168. *Artificial Intelligence Risk Management Framework*. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
169. *Measure - AIRC - NIST AI Resource Center*. https://airc.nist.gov/airmf-resources/playbook/measure
170. *AI Risk Management Framework | NIST*. https://www.nist.gov/itl/ai-risk-management-framework
171. *The ML Test Score Rubric for Production Readiness*. https://kindatechnical.com/testing-non-deterministic-systems/the-ml-test-score-rubric-for-production-readiness.html
