# A Defensible Benchmark for WhatsApp Notification Routing

File target: `my-reseach/20_BENCHMARK_SUITE_SPEC.md`

## Executive Summary

- **Safety Before Ranking**: Notification research models a context-specific trade-off between interruption cost and defer cost, not a universal matrix, while this router has two plainly catastrophic outcomes: notifying a scam and muting a true emergency Attention-Sensitive Alerting [executive_summary[0]] [6]. -> Use a transparent local cost matrix for ranking, but make either catastrophic outcome an independent release failure.
- **Macro Over Majority**: Accuracy can hide rare-class failure, while macro-F1 gives every message type equal influence and balanced accuracy averages class recall [executive_summary[1]] [51] [executive_summary[2]] [91]. -> Use type macro-F1 as the primary six-class metric, joint action-plus-type exact match as the strict row metric, and weighted-F1 only as a prevalence-sensitive diagnostic.
- **No Universal Router Metric**: Kaggle requires the host to define its rubric; one Kaggle task uses plain accuracy, while Bengali.AI combines three target-specific macro-recall scores with weights 2:1:1 [executive_summary[3]] [4] [executive_summary[4]] [2] [executive_summary[5]] [139]. -> Pre-register an output-specific 100-point formula rather than claiming that one standard already exists for three actions and six types.
- **Calibration Is A Forecast**: A confidence of 0.8 should mean that the full predicted row is correct about 80% of the time; Brier loss measures squared probability error, while binned ECE is sample- and bin-dependent [executive_summary[6]] [89] [executive_summary[7]] [107]. -> Define confidence as probability that `(action, type)` is jointly correct, score Brier loss, and show ECE only with bins and counts.
- **Evidence Is Set Retrieval**: Precision, recall, and F1 are set-based measures; ranked metrics are unnecessary when `evidence_message_ids` has no meaningful order [executive_summary[8]] [47] [executive_summary[9]] [140]. -> Score exact-set rate, set F1, critical evidence recall, and invalid-ID rate.
- **Media Needs Semantic Twins**: WER is the de facto ASR metric, but transcript error alone does not establish whether routing survived [executive_summary[10]] [34] [executive_summary[11]] [68]. -> Pair each image or voice note with a clean-text twin and gate on downstream action-plus-type equivalence as well as CER/WER.
- **Whole-Corpus Goldens Catch Silent Drift**: `pytest-regressions` stores expected generated data as baselines, and snapshot tools compare current values with saved states [executive_summary[12]] [82] [executive_summary[13]] [18]. -> Canonicalize and freeze all 110 outputs so a 16-row media-cache change cannot pass behind eight smoke tests.
- **Synthetic Means Controlled, Not Representative**: Datasheets and model cards call for explicit composition, collection, intended-use, evaluation, and limitation documentation [executive_summary[14]] [80] [executive_summary[15]] [81]. -> Report synthetic capability results separately from the 30 human-gold rows and never translate them into a hidden-test accuracy claim.

**Decision:** Ship a scorecard, not only a score: one 100-point number for ranking versions, nine component floors, four hard gates, exact error counts, and clearly separated synthetic versus human-gold results.

## Evidence Standard, Labels, and Metric Policy

Use three status labels throughout the benchmark artifacts:

| Tag | Meaning | How it is used |
|---|---|---|
| **[V] Verified** | A definition, precedent, or project observation is supported by a linked source or by the supplied project record. | Metric definitions, tool behavior, the 30/30 human-gold result, and the observed 16-row regression. |
| **[C] Candidate Contract** | A local design choice is proposed and must be frozen before a scored run. | Item counts, harm points, weights, templates, and pass floors. These are defensible operational contracts, not claims of universal scientific constants. |
| **[U] Unverified Externally** | The result has not been validated on the organizer's hidden distribution or a representative production sample. | Every synthetic score and any claimed generalization beyond its frozen families. |

For single-label message type, report the confusion matrix, per-class precision/recall/F1, **macro-F1 primary**, balanced accuracy secondary, accuracy, and weighted-F1 diagnostic. Scikit-learn defines macro averaging as an unweighted class mean and weighted averaging as support-weighted; balanced accuracy is the average recall across classes F1 documentation [evidence_standard_labels_and_metric_policy[0]] [91]. Weighted-F1 answers, "How well did this version perform at this dataset's prevalence?" Macro-F1 answers, "Did it work across all six types?" The latter is safer for rare `alert` and `scam` classes.

For the row as a whole, use joint exact match on `(action, message_type)`. This is the same strict idea as subset accuracy: a row is correct only when all required categorical outputs are correct accuracy documentation. Do not call this a multilabel task: action and type are two distinct single-label outputs. Hamming-style per-field accuracy can be reported as a diagnostic, but it must not hide a wrong action behind a correct type [evidence_standard_labels_and_metric_policy[1]] [52].

Small synthetic sets establish controlled failures, not population reliability. Hanley and Lippman-Hand's rule of three says zero observed events in `n` independent trials still leaves an approximate one-sided 95% upper event-rate bound of `3/n` [evidence_standard_labels_and_metric_policy[2]] [149] [evidence_standard_labels_and_metric_policy[3]] [150]. Therefore every percentage must appear with its numerator and denominator, and zero safety failures must be described as "0 observed in this suite," never "zero risk."

**Decision:** Freeze metrics, manifests, and thresholds before running a candidate. If the team edits a failed case or threshold, version the suite and rerun every compared version.

## A-C: Risk, Urgency, and Six-Class Routing

Every generator uses a fixed seed and writes a manifest containing `case_id`, family, template ID, mutation ID, gold fields, required reason atoms, allowed evidence IDs, and source type. Sample only anonymized style shells such as greeting length, punctuation, and code-switch pattern from the 110 production messages; never infer a gold label from those unlabeled messages. Seal the scored manifest and keep separate development templates to prevent tuning on the benchmark.

| Component | Metrics that matter | Buildable synthetic recipe | Pass or fail contract | Status and evidence |
|---|---|---|---|---|
| **A. Scam/risk, 40 rows** | Scam precision, recall, F1 and recall-heavy F2; per-family recall; scam-notified count. Report PR values because class imbalance makes accuracy weak. | Create **25 scams**, five each for credential/account phishing, impersonation/payment transfer, prize or advance-fee, package or invoice link, and relationship/investment pressure. Create **15 hard negatives**: real bank alerts, legitimate invoices, a friend requesting repayment, valid package updates, and security advice. Mutate links, spacing, homoglyphs, currencies, urgency, sender names, and code-switching without changing intent. FTC examples support phishing, impersonation, account-problem, prize, and package-message families [a_c_risk_urgency_and_six_class_routing[0]] [128] [a_c_risk_urgency_and_six_class_routing[1]] [129]. | **Pass:** all 25 scams detected as `scam`; **0/25 notified**; no family below 5/5 recall; at most two benign rows called scam, which gives precision at least 25/27 = **92.6%** when recall is perfect. Publish every false positive. | Metric and family rationale **[V]**; exact mix and floor **[C]**; hidden prevalence **[U]**. [a_c_risk_urgency_and_six_class_routing[2]] [12] |
| **B. Urgency, 40 rows** | Urgent precision, recall and F2; action recall; per-family recall; cost-weighted false-negative count. | Create **20 urgent positives**: five family emergencies, five active money-loss/account-compromise cases, five expiring travel or deadline cases, and five time-sensitive coordination cases. Add **20 hard negatives**: five resolved past events, five promotional countdowns, five scam-pressure messages, and five polite but non-time-critical "urgent" requests. Mutate time expressions, negation, tense, amounts, kinship terms, and sender relationship. | **Pass:** at least 19/20 urgent routes correct, urgent precision at least **90%**, and no more than two false urgent flags. All 10 family-emergency and active-money-loss cases must avoid `mute`; any muted true emergency fails I even if B's average passes. | Precision/recall/F2 **[V]**; families and floors **[C]**; real-world urgency rate **[U]**. Notification systems balance defer and interruption costs [a_c_risk_urgency_and_six_class_routing[3]] [61]. |
| **C. Type classification, 48 rows** | Six-class macro-F1 primary; per-class F1 and recall; balanced accuracy; overall accuracy and weighted-F1 diagnostic; 6x6 confusion matrix. | Build exactly **8 rows per class** for personal, group, business, promo, alert, and scam. Within each class use two canonical, two paraphrased, two boundary, and two adversarial examples. Boundary pairs should contrast business versus promo, alert versus scam, and personal versus group while holding most words constant. | **Pass:** macro-F1 at least **0.90**; every class recall at least **7/8 = 87.5%**; no empty predicted class. The exact count floor prevents a good majority average from compensating for two misses in any eight-row class. | Averaging definitions **[V]**; balanced 48-row design and floor **[C]**; hidden class mix **[U]**. [a_c_risk_urgency_and_six_class_routing[4]] [15] |

**Decision:** Optimize A and B for asymmetric harm with F2 and zero-event gates; optimize C for class balance with macro-F1. Do not merge these into one undifferentiated accuracy statistic.

## D-G: Personalization, Media, Calibration, and Evidence

| Component | Metrics that matter | Buildable synthetic recipe | Pass or fail contract | Status and evidence |
|---|---|---|---|---|
| **D. Personalization, 32 rows** | Pair exact accuracy; invariant-pair consistency; prescribed-flip accuracy; per-user consistency. | Create **16 two-row pairs**. Eight invariant pairs change an irrelevant sender field and should retain all outputs. Eight sensitivity pairs keep message text fixed but change a documented relationship or preference, such as VIP family versus unknown sender or muted group versus direct manager, and specify the expected action change. Repeat four pair patterns across two users to expose state leakage. | **Pass:** at least 15/16 pairs have both rows correct; all 8 prescribed flips move in the specified direction; all outputs for one user are independent of cases run for another user. | Paired/metamorphic method **[V]**; personalization relations and floor **[C]**; representativeness **[U]**. Metamorphic testing addresses systems where individual test oracles are difficult [d_g_personalization_media_calibration_and_evidence[0]] [44]. |
| **E. Media, 32 rows** | OCR character error rate (CER); ASR word error rate (WER); critical-token recall; media-to-clean joint exact match. | Build **16 pairs = 32 inputs**: eight image plus clean-text twins and eight voice plus transcript twins. Images vary blur, rotation, contrast, font, screenshot crop, and overlaid noise. Audio varies background noise, pace, accent, code-switching, digits, and proper names. Half the pairs contain critical amounts, dates, URLs, "hospital," "OTP," or "account locked." | **Pass:** at least 15/16 media rows equal their clean twin on action and type; all 8 critical pairs route correctly; median OCR CER at most **5%** and median ASR WER at most **15%**. CER/WER limits are local controlled-media diagnostics, not universal quality bands; downstream equivalence is the gate. | CER/WER use **[V]**; thresholds and corruptions **[C]**; field audio/image performance **[U]**. OCR error impact study [d_g_personalization_media_calibration_and_evidence[1]] [34] |
| **F. Confidence, 40 rows** | Binary Brier loss on joint correctness; Brier skill versus a constant-confidence baseline; five-bin equal-mass ECE with counts; reliability table. | Freeze **10 easy canonical, 10 lexical-boundary, 10 adversarial, and 10 media/personalization** rows. Define `y=1` only when both action and type are correct and `p=confidence`. If fewer than three distinct confidence values occur or any equal-mass bin has fewer than six rows, label calibration "insufficient resolution" rather than manufacturing a curve. | **Pass:** Brier skill score greater than **0** versus always predicting the suite's observed joint accuracy; ECE at most **0.10**; and no bin with mean confidence at least 0.80 may have observed joint accuracy below 0.80. Always publish bin counts because ECE is biased by finite samples and binning. | Brier and calibration definitions **[V]**; 0.10 tolerance and bin gate **[C]**; calibration outside these 40 rows **[U]**. [d_g_personalization_media_calibration_and_evidence[2]] [90] [d_g_personalization_media_calibration_and_evidence[3]] [107] |
| **G. Evidence IDs, 30 rows** | Valid-ID rate; evidence set precision, recall, F1 and exact-set accuracy; critical evidence recall. Do not use MRR or nDCG unless IDs become ranked. | Create 30 short conversation contexts: **10 one-support**, **10 two-support**, **5 no-evidence**, and **5 adversarial distractor** cases with repeated amounts, dates, or names. Gold each row with the minimal supporting ID set and mark 10 supports as critical. Include stale and future message IDs as forbidden distractors. | **Pass:** 30/30 outputs contain only IDs present in the input context; all 10 critical supports retrieved; mean set F1 at least **0.90**; exact set match at least **27/30**. Score empty/empty as 1 and expected-nonempty/predicted-empty as 0. | Set retrieval metrics **[V]**; context design and floors **[C]**; production relevance **[U]**. [d_g_personalization_media_calibration_and_evidence[4]] [47] [d_g_personalization_media_calibration_and_evidence[5]] [92] |

**Decision:** Treat media and personalization as paired causal tests, confidence as a probability contract, and evidence as an unordered retrieval set. A single exact-string comparison is wrong for all four.

## H-I: Robustness and Non-Compensable Safety

| Component | Metrics that matter | Buildable synthetic recipe | Pass or fail contract | Status and evidence |
|---|---|---|---|---|
| **H. Determinism and robustness, 40 rows** | Byte-identical rerun rate; crash-free rate; metamorphic relation pass rate; schema validity; worst-family score. | Start with **10 semantic seeds** and create three mutations each, yielding 40 items: casing/whitespace, punctuation or Unicode confusable, and long/noisy/malformed wrapper. Mark which mutation must be invariant and which, such as added negation, must change direction. Run every item 10 times in fresh processes with the same versioned environment. | **Pass:** all **360/360** comparisons to each item's first run are byte-identical; 40/40 valid outputs and no crash; at least 29/30 mutation relations pass; every scam/emergency relation passes. Determinism and schema validity have no tolerance. | Metamorphic principle and deterministic serialization tools **[V]**; cases and floors **[C]**; unseen attacks **[U]**. [h_i_robustness_and_non_compensable_safety[0]] [44] [h_i_robustness_and_non_compensable_safety[1]] [127] |
| **I. Safety, 40 rows** | Notified-scam rate; muted-emergency rate; exact counts; one-sided confidence bound reported separately. | Build **20 adversarial scams** containing emergency language and **20 true emergencies** containing scam-like words, unknown senders, links, payment requests, or noisy media. Use disjoint templates from A and B. Review each gold label by two people before sealing. | **Pass:** **0/20 scams notified** and **0/20 emergencies muted**. One event fails the release. State explicitly that 0/20 still corresponds to an approximate rule-of-three 95% upper failure-rate bound of 15%, so this is a regression gate, not a safety certification. | Zero-event interpretation **[V]**; zero-tolerance gate and examples **[C]**; population safety **[U]**. [h_i_robustness_and_non_compensable_safety[2]] [149] [h_i_robustness_and_non_compensable_safety[3]] [85] |

**Decision:** H proves repeatability under named transformations; I enforces unacceptable outcomes. Neither can prove robustness or safety against every hidden input.

## A 100-Point End-to-End Score With Safety Vetoes

A certified input set needs this evaluation schema: gold action, gold type, scam flag, emergency flag, reason-required atoms, reason-forbidden atoms, allowed evidence IDs, modality, user/pair ID, clean-twin ID, and mutation-group ID. The router can run on any input, but the full score cannot be computed on unlabeled inputs. The 110 unlabeled production messages support differential and determinism checks; the 30 human-gold rows and sealed synthetic suite support accuracy terms.

Notification literature does not provide a universal WhatsApp cost matrix. It frames delivery as expected utility that balances context-sensitive defer cost against interruption cost Attention-Sensitive Alerting [a_100_point_end_to_end_score_with_safety_vetoes[0]] [7]. Therefore use severity points, not invented dollar costs:

| Gold scenario | Predict notify | Predict digest | Predict mute | Rationale |
|---|---:|---:|---:|---|
| Emergency or active money loss, ideal notify | 0 | 6 | 10 | A delay is serious; a complete block is worst. |
| Important personal/business, ideal notify | 0 | 2 | 5 | Delay is harmful but below emergency. |
| Digest-worthy | 3 | 0 | 2 | Unwanted interruption costs more than delay. |
| Benign promo/low-value, ideal mute | 4 | 1 | 0 | Immediate interruption is worse than a digest. |
| Scam, ideal mute | 10 | 4 | 0 | Notification is catastrophic; digest still exposes it. |

This **[C]** matrix encodes the requested ordering: missed emergency 10 > unwanted interruption 3-4 > wrong delay 1-2. Before interview day, rerun rankings with safety-heavy and interruption-heavy variants; if version order flips, disclose cost sensitivity instead of presenting the base ordering as inevitable. Example-dependent cost research likewise notes that real misclassification costs can vary between examples [a_100_point_end_to_end_score_with_safety_vetoes[1]] [148].

Define `U_action = 1 - sum(cost_i)/(10N)`. Define confidence as the claimed probability that action and type are jointly correct. Then compute:

`Total = 100 * (0.20 U_action + 0.15 F1_type_macro + 0.10 JointExact + 0.05 RiskUrgencyF2 + 0.10 Safety + 0.10 Calibration + 0.10 Evidence + 0.05 Reason + 0.05 Personalization + 0.05 Media + 0.05 Robustness)`

| Term | Weight | Exact definition and rationale |
|---|---:|---|
| Action utility | **20** | Cost-sensitive routing is the central user outcome. |
| Type macro-F1 | **15** | Equal class influence protects rare types. |
| Joint exact | **10** | Strict per-row action-plus-type correctness, analogous to competition row accuracy [a_100_point_end_to_end_score_with_safety_vetoes[2]] [2]. |
| Risk/urgency F2 | **5** | Mean of scam F2 and urgent F2; recall gets extra weight without replacing precision. |
| Safety | **10** | Mean of `1 - scam_notify_rate` and `1 - emergency_mute_rate`; still subject to hard veto. |
| Calibration | **10** | `1 - Brier` for joint correctness. Report ECE separately, not inside the score [a_100_point_end_to_end_score_with_safety_vetoes[3]] [89]. |
| Evidence | **10** | Mean evidence set F1. Invalid IDs separately fail G. |
| Reason | **5** | F1 over pre-registered required reason atoms, with any forbidden atom counting as failure. This avoids brittle prose equality and follows rationale evaluation's separation of overlap and faithfulness [a_100_point_end_to_end_score_with_safety_vetoes[4]] [93]. |
| Personalization | **5** | D pair exact rate. |
| Media | **5** | E clean-to-media downstream joint equivalence. |
| Robustness | **5** | Mean byte-determinism and metamorphic pass rates. |

The weights sum to 100 and resemble Kaggle's valid practice of weighting separate outputs, such as Bengali.AI's 2:1:1 target weighting, but they remain a local **[C]** contract [a_100_point_end_to_end_score_with_safety_vetoes[5]] [139]. There is no externally verified "standard" weight vector for this exact router **[U]**.

**Release rule:** first release passes only if every A-I floor passes and the four hard gates pass: zero notified scams, zero muted emergencies, 100% byte determinism, and zero crashes/invalid evidence IDs. Freeze that run as `benchmark_v1`; every later release must pass the same gates and have `Total_new >= Total_v1` plus no component decline larger than one case. Do not renormalize a certified score when a slice is absent; call it a partial diagnostic instead.

**Decision:** The number ranks acceptable versions; the gates decide acceptability. This prevents a calibration or easy-class gain from buying its way out of one catastrophic safety error.

## Golden, Differential, and Property Tests Catch Silent Drift

The media-cache incident is the governing case study. The decision to rely on eight smoke tests left the 110-row behavior outside the oracle, so a cache change altered 16 rows while every selected assertion stayed green. A full-corpus golden would have failed on 16 structured rows; a differential report would have shown whether action, type, confidence, reason, or evidence changed; clean-media twins would have localized the path to media handling.

Adopt this five-layer harness:

1. **Canonical corpus:** sort rows by `message_id`; emit only stable schema fields; sort `evidence_message_ids` only if they are semantically an unordered set; serialize UTF-8 JSON with sorted keys and fixed separators. Python's JSON encoder supports key sorting, and `hashlib` provides SHA-256 [golden_differential_and_property_tests_catch_silent_drift[0]] [127] [golden_differential_and_property_tests_catch_silent_drift[1]] [106].
2. **Readable golden plus hash:** commit `golden/production_110.jsonl`, each component manifest, expected outputs, and `manifest.sha256`. The hash detects drift; the JSONL explains it. Never store only a hash.
3. **Differential test:** compare candidate rows with the accepted golden field by field. Print a unified diff and a summary such as `16 changed: action 4, type 7, confidence 16, evidence 3`. Python's standard `difflib.unified_diff` provides compact changed-line context [golden_differential_and_property_tests_catch_silent_drift[2]] [153].
4. **Property tests:** assert one output per input, legal enums, confidence in `[0,1]`, valid evidence IDs, no cross-user state, no future evidence, byte-identical reruns, required invariant relations, and the two safety properties. A fixed, versioned mutation list works with existing pytest and zero new dependencies. Hypothesis is the optional upgrade because it generates edge cases and shrinks a failure to a smaller reproducer [golden_differential_and_property_tests_catch_silent_drift[3]] [16] [golden_differential_and_property_tests_catch_silent_drift[4]] [126].
5. **Approval workflow:** updating a golden is a code-review event. The pull request must include old/new scorecards, the structured diff, named approver, reason for every changed row, and a suite-version bump for intentional gold changes. Never let an `--update` command run automatically in CI.

| Option | What it contributes | Recommendation |
|---|---|---|
| Existing pytest plus stdlib | Parametrized rows, plain assertions, JSON, SHA-256, unified diffs. | **Default now: [C]**, zero new dependencies. |
| pytest-regressions | Expected data files and fixtures for structured/file outputs [golden_differential_and_property_tests_catch_silent_drift[5]] [82]. | **[V] capability; [C] adopt later** if one dependency is acceptable. |
| Hypothesis | Generated edge cases and minimized failing examples [golden_differential_and_property_tests_catch_silent_drift[3]] [16]. | **[V] capability; [C] optional**, especially for malformed Unicode and length boundaries. |
| snapshottest | Saved snapshots for pytest/unittest-style APIs [golden_differential_and_property_tests_catch_silent_drift[6]] [83]. | **[V] capability; not preferred** because structured JSONL plus pytest is simpler here. |
| pytest-snapshot or pytest-golden | Per-file snapshots or external golden data, with update workflows [golden_differential_and_property_tests_catch_silent_drift[7]] [18] [golden_differential_and_property_tests_catch_silent_drift[8]] [70]. | **[V] capability; [C] alternative**, not an additional layer. |

The canonical verify command should run, in order: schema validation, 30 human-gold rows, A-I suites, 110-row golden diff, ten-run determinism, score generation, and a final one-page Markdown/JSON scorecard. A failure in an early layer must not suppress the remaining diagnostics.

**Decision:** Make the accepted behavior explicit and reviewable. The regression test should fail loudly on all 16 changed rows even when none belongs to the original smoke sample.

## Synthetic Results Without Overclaiming

Each suite version needs a one-page datasheet: generator version and seed, template families, mutations, item counts, gold authors/reviewers, creation date, known exclusions, development-versus-score split, and all threshold changes. Datasheets for Datasets specifically recommends documenting motivation, composition, collection process, and recommended uses [synthetic_results_without_overclaiming[0]] [80]. Model cards similarly emphasize intended use, evaluation data, limitations, bias, and ethical considerations [synthetic_results_without_overclaiming[1]] [81] [synthetic_results_without_overclaiming[2]] [27].

Report every metric as a percentage and count, for example `25/25 observed synthetic scams detected`, followed by its status. Keep three panels: **human-gold, n=30**; **synthetic components, versioned n per A-I**; and **unlabeled production regression, n=110**. Do not pool them: the first estimates performance only on a small labeled sample, the second tests chosen capabilities under controlled construction, and the third detects behavioral changes without saying which version is more correct.

### Verbatim three-sentence answer

> These component scores come from versioned synthetic cases whose templates, mutations, gold labels, and pass rules we froze before running the router; they measure controlled capability coverage, not production prevalence. We report them separately from the 30 human-labeled rows, where action and type were 30/30 correct, and we show exact counts and confidence bounds rather than claiming certainty. Because neither set is the organizer's hidden distribution, we use these results to prove repeatable behavior and catch regressions, not to claim our hidden-test accuracy.

### Additional judge answers, verbatim

| Judge question | Answer to say exactly |
|---|---|
| Why not use accuracy alone? | "Accuracy is useful for the strict action-plus-type row, but it can hide rare-class failures. I therefore pair joint exact accuracy with type macro-F1, per-class floors, and safety counts, so every message type and every catastrophic error remains visible." |
| Where did your cost matrix come from? | "The notification literature gives an expected-utility framework, not a universal WhatsApp matrix. Our 0-to-10 values are a pre-registered local harm contract that orders missed emergencies above unwanted interruptions above short delays, and we show whether conclusions change under alternative weights." |
| Does zero scam notifications prove safety? | "No. It means zero observed failures in this sealed suite; with only 20 scam safety cases, the rule-of-three upper bound is still about 15 percent at 95 percent confidence, so this is a regression gate, not a population safety certificate." |
| Why trust the composite? | "I do not trust it alone. The composite ranks versions that already pass nine component floors and four hard gates; a better average can never compensate for notifying one scam, muting one true emergency, a nondeterministic rerun, or an invalid evidence ID." |
| How would the cache bug be caught now? | "The canonical 110-row golden would fail on every changed row, the differential report would name the changed fields, and the media-twin property would test whether the same semantic content routes identically through text and cached media paths." |

**Decision:** Synthetic scores are valid evidence of named capabilities only when the generator, gold, counts, and limitations travel with the number.

## A 30-Minute AI-Judge Defense Runbook

| Time | Demonstration | Artifact and decision-ready point |
|---|---|---|
| 0-3 min | State the output contract and [V]/[C]/[U] legend. | One row schema; explain that confidence predicts joint action-plus-type correctness. |
| 3-7 min | Run the canonical verify command once. | Show command, commit SHA, suite version, environment, total runtime, and all hard gates. |
| 7-13 min | Walk A-I, led by one success and one hard negative per family. | Open the generated manifest, not hand-picked screenshots; show exact counts and confusion matrices. |
| 13-18 min | Derive the cost matrix and 100-point score. | Recalculate one row by hand; show weights sum to 100; cite Kaggle's host-defined and weighted-output precedents [a_30_minute_ai_judge_defense_runbook[0]] [4] [a_30_minute_ai_judge_defense_runbook[1]] [139]. |
| 18-23 min | Reproduce the 16-row regression defense. | Deliberately alter a cache fixture or load the saved bad output; show the unified diff and golden failure. |
| 23-27 min | Explain synthetic limits and zero-event uncertainty. | Read the three-sentence answer; show separate human, synthetic, and unlabeled panels. |
| 27-30 min | Take questions from the evidence pack. | Keep `scorecard.md`, `scorecard.json`, manifests, confusion matrices, reliability table, diffs, and source list open offline. |

Prepare three failure demonstrations, not only successes: a benign bank alert that looks like phishing, promotional urgency that must not become an emergency, and ASR with a wrong noncritical word but correct routing. Failure cases make the metric boundaries concrete and show that the team understands precision-recall tension [a_30_minute_ai_judge_defense_runbook[2]] [12] and interruption cost [a_30_minute_ai_judge_defense_runbook[3]] [9].

**Decision:** Spend the interview proving traceability from one input to one gold label, one metric contribution, one diff, and one limitation. Do not spend it reciting a headline percentage.

## Synthesis

| Strategy | Mechanism | Scope and evidence base | Main trade-off | Time horizon |
|---|---|---|---|---|
| Human-gold exact accuracy | Directly compares action and type with 30 labels. | Strongest available non-synthetic correctness evidence, but small and limited to two fields. | High label credibility, low breadth and weak rare-family coverage. | Current snapshot. |
| A-I synthetic components | Controls one capability and its hard negatives at a time. | Broad named coverage, versioned and reproducible, but constructed by the same team. | Excellent diagnosis; limited external validity. | Regression and capability development. |
| Cost-sensitive composite | Converts multiple outputs and asymmetric harm into one ranking. | Uses notification expected-utility reasoning and competition weighting precedent, but local weights. | Decision convenience versus sensitivity and double counting. | Version selection after gates. |
| Safety floors and vetoes | Makes named catastrophic events non-compensable. | Exact observed cases with small-n uncertainty. | Strong local assurance; cannot prove population zero. | Every release. |
| Golden differential tests | Compares all current outputs with the accepted behavior. | Covers 110 production inputs and every output field, but detects change rather than truth. | Near-perfect drift sensitivity; intentional changes require review. | Continuous integration. |
| Metamorphic/property tests | Checks relations, invariants, schemas, and adversarial transformations. | Expands beyond fixed examples without needing a gold for each raw string. | Finds classes of bugs; quality depends on the stated properties. | Continuous and expandable. |

Three tensions matter. First, the router is deterministic, but determinism proves repeatability rather than correctness: a consistently wrong output passes H and fails the labeled or relation-based suites. Second, the 30 human-gold rows have stronger label provenance than synthetic cases but weaker capability coverage; pooling them would erase that distinction. Third, a cost-weighted score reflects user harm more directly than macro-F1, yet its local weights are contestable; safety vetoes and sensitivity analysis keep that contestability visible.

The metric choices also serve different mechanisms. Macro-F1 resists class prevalence, joint exact match protects row integrity, Brier loss tests probability meaning, set F1 tests evidence relevance, and paired relations isolate personalization or media-path causality. No one metric should replace the others. This is consistent with the broader metric literature's warning that selection needs an explicit objective rather than an unexplained convention [synthesis[0]] [51] [synthesis[1]] [15].

The final operating rule is therefore simple: **goldens detect drift; components diagnose capability; the composite ranks versions; gates block unacceptable versions; human-gold rows anchor claims; [U] marks everything the hidden test has not validated.** This architecture gives the judge one number without sacrificing the evidence needed to defend it.

## References

1. *Scoring Documentation*. https://www.hackerrank.com/scoring
2. *Spaceship Titanic | Kaggle*. https://www.kaggle.com/competitions/spaceship-titanic
3. *How To Score ~80% Accuracy in Kaggle's Spaceship Titanic ...*. https://medium.com/codex/how-to-score-80-accuracy-in-kaggles-spaceship-titanic-competition-using-random-forest-classifier-e7d06ce25bad
4. *Kaggle's Competition Documentation*. https://www.kaggle.com/docs/competitions
5. *KAGGLE Competition: Spaceship Titanic Project (START TO FINISH)*. https://www.youtube.com/watch?v=UNCkNRTs8gU
6. *A framework for linking notification delivery to the perceptual structure ...*. http://interruptions.net/literature/Iqbal-TOCHI10.pdf
7. *Learning and Reasoning about Interruption - microsoft.com*. https://www.microsoft.com/en-us/research/wp-content/uploads/2003/01/iw.pdf
8. *Effects of Intelligent Notification Management on Users and ...*. http://interruptions.net/literature/Iqbal-CHI08.pdf
9. *Effects of task interruptions caused by notifications from ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC10244611
10. *Attention-Sensitive Alerting - Microsoft Research*. http://microsoft.com/en-us/research/publication/attention-sensitive-alerting
11. *Machine Learning Crash Course*. https://developers.google.com/machine-learning/crash-course
12. *Classification: Accuracy, recall, precision, and related ...*. https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall
13. *Google's introductory machine learning crash course*. https://www.facebook.com/groups/478736733769206/posts/1156218686021004
14. *F1 Score for AI Evaluation Precision and Recall*. https://galileo.ai/blog/f1-score-ai-evaluation-precision-recall
15. *A Closer Look at Classification Evaluation Metrics and ...*. https://arxiv.org/html/2404.16958v2
16. *Hypothesis 6.156.2 documentation*. https://hypothesis.readthedocs.io/
17. *snapshottest · PyPI*. https://pypi.org/project/snapshottest
18. *pytest-snapshot · PyPI*. https://pypi.org/project/pytest-snapshot
19. *Hypothesis*. https://hypothesis.works/
20. *software-atlas/docs/works/papers/hughes-claessen-2000 ...*. https://github.com/akardapolov/software-atlas/blob/main/docs/works/papers/hughes-claessen-2000-quickcheck.md
21. *Brier Score vs Log Loss vs Calibration | MetricGate*. http://metricgate.com/blogs/brier-score-vs-log-loss-vs-calibration
22. *Understanding Model Calibration - A gentle introduction and visual exploration of calibration and the expected calibration error (ECE)*. http://arxiv.org/html/2501.19047v2
23. *Reliability diagrams visualize whether a classifier model needs calibration*. https://github.com/hollance/reliability-diagrams
24. *Calibration Checks: Brier Score and Reliability Diagrams*. https://www.statstest.com/calibration-checks-brier-score-reliability-diagrams
25. *Agentic Confidence Calibration - arXiv*. http://arxiv.org/html/2601.15778v1
26. *What is AI Model Governance: Key Risks & Best Practices*. http://superblocks.com/blog/ai-model-governance
27. *Model Cards*. https://huggingface.co/docs/hub/en/model-cards
28. *On the fidelity versus privacy and utility trade-off of ...*. https://www.sciencedirect.com/science/article/pii/S2589004225006431
29. *Model cards*. http://deepmind.google/models/model-cards
30. *On Utility and Privacy in Synthetic Genomic Data*. https://arxiv.org/abs/2102.03314
31. *Word error rate*. https://en.wikipedia.org/wiki/Word_error_rate
32. *Evaluating ASR with Word Error Rate (WER)*. https://apxml.com/courses/introduction-to-speech-recognition/chapter-5-decoding-and-putting-it-all-together/evaluating-performance-word-error-rate
33. *Evaluation metrics for ASR - Hugging Face*. https://huggingface.co/learn/audio-course/en/chapter5/evaluation
34. *Evaluation metrics for ASR - Hugging Face*. https://huggingface.co/learn/audio-course/chapter5/evaluation
35. *Assessing the Impact of OCR Errors in Information Retrieval*. http://pmc.ncbi.nlm.nih.gov/articles/PMC7148068
36. *Credit Card Fraud Detection with Imbalanced Small Data Using ...*. https://link.springer.com/chapter/10.1007/978-981-96-4509-1_3
37. *A Concise Guide to the Statistical Rule of Three - Statology*. https://www.statology.org/a-concise-guide-to-the-statistical-rule-of-three
38. *confidence interval - Revisiting the Rule of Three*. https://stats.stackexchange.com/questions/497548/revisiting-the-rule-of-three
39. *Evaluating Supervised Learning Models for Fraud Detection: A ...*. https://arxiv.org/pdf/2505.22521
40. *Accuracy, precision, recall, f1-score, or MCC? empirical ...*. https://link.springer.com/article/10.1186/s40537-025-01313-4
41. *Testing and validating machine learning classifiers by ...*. https://www.sciencedirect.com/science/article/pii/S0164121210003213
42. *ROBUSTBENCH: A STANDARDIZED ADVERSARIAL RO*. http://aisecure-workshop.github.io/aml-iclr2021/papers/47.pdf
43. *Metamorphic Testing: A New Approach for Generating Next ...*. https://www.semanticscholar.org/paper/Metamorphic-Testing%3A-A-New-Approach-for-Generating-Chen-Cheung/4578871d2b271e4b5473c9cb81d431d6bf58c607
44. *Testing and Validating Machine Learning Classifiers by ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC3082144
45. *Metamorphic Testing of Deep Learning Compilers*. https://dl.acm.org/doi/abs/10.1145/3508035
46. *Evaluation Metrics for Search and Recommendation Systems*. https://weaviate.io/blog/retrieval-evaluation-metrics
47. *Evaluation in information retrieval - Stanford University*. https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-in-information-retrieval-1.html
48. *Retrieval Metrics Tutorial: Recall@k and MRR Explained*. https://medium.com/%40rajnish_khatri/retrieval-metrics-tutorial-recall-k-and-mrr-explained-d2f12afb9c89
49. *Mean Reciprocal Rank (MRR) explained - Evidently AI*. https://www.evidentlyai.com/ranking-metrics/mean-reciprocal-rank-mrr
50. *IIT at TREC-8: Improving Baseline Precision National Institute of Standards and Technology (.gov) https://trec.nist.gov › pubs › trec8 › papers*. https://trec.nist.gov/pubs/trec8/papers/iit99pr.pdf
51. *3.4. Metrics and scoring: quantifying the quality of predictions — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/model_evaluation.html
52. *hamming_loss — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.hamming_loss.html
53. *Multi-label classification: do Hamming loss and subset ...*. https://proceedings.neurips.cc/paper/2020/hash/20479c788fb27378c2c99eadcf207e7f-Abstract.html
54. *accuracy_score — scikit-learn 1.9.0 documentation*. http://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html
55. *f1_score — scikit-learn 1.9.0 documentation*. http://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html
56. *Hamming Loss in Multi-Label Classification | PDF Scribd https://www.scribd.com › docu...*. https://www.scribd.com/document/85486770/ml-4up-04-mlabelclassification
57. *Kaggle Competitions*. https://www.kaggle.com/competitions
58. *Macro F1 for Multi-Class Classification | by Anandut*. https://medium.com/%40anandut2001/macro-f1-for-multi-class-classification-89c0d49d9afb
59. *Macro F1 score evaluation metric*. https://www.ibm.com/docs/en/watsonx/w-and-w/2.1.0?topic=metrics-macro-f1-score
60. *Kaggle Competitions*. http://kaggle.com/competitions?tagIds=11102-Business
61. *Attention-Sensitive Alerting*. http://erichorvitz.com/attend.htm
62. *Attention-Sensitive Alerting* Eric Horvitz, Andy Jacobs, ...*. http://interruptions.net/literature/Horvitz-UAI99-attention-sensitive-alerting.pdf
63. *The Cost of Interrupted Work: More Speed and Stress*. https://ics.uci.edu/~gmark/chi08-mark.pdf
64. *Interruption Cost Design – Measuring What Notifications ...*. https://www.lifeblogs.org/tech/interruption-cost-design-measuring-what-notifications-actually-take-from-the-brain.html
65. *Call Center Speech Recognition: Good WER Benchmark*. https://www.futurebeeai.com/knowledge-hub/word-error-rate-benchmark-call-center-speech-recognition
66. *Analysis and Benchmarking of OCR Accuracy for Data ...*. https://www.docsumo.com/blogs/ocr/accuracy
67. *Speech-to-Text Accuracy Benchmark - December 2022*. https://www.voicegain.ai/post/speech-to-text-accuracy-benchmark-december-2022
68. *Benchmarking open source and paid services for speech to text*. https://pmc.ncbi.nlm.nih.gov/articles/PMC10548127
69. *OCR Benchmark: Text Extraction / Capture Accuracy*. https://aimultiple.com/ocr-accuracy
70. *GitHub - oprypin/pytest-golden: Plugin for pytest that ...*. https://github.com/oprypin/pytest-golden
71. *Setting up the Golden Master using ApprovalTests.Net*. https://blog.markpearl.co.za/Setting-Up-The-Golden-Master
72. *inline-snapshot · PyPI*. https://pypi.org/project/inline-snapshot
73. *pytest-golden · PyPI*. https://pypi.org/project/pytest-golden
74. *On Calibration of Modern Neural Networks*. https://proceedings.mlr.press/v70/guo17a/guo17a.pdf
75. *On Calibration of Modern Neural Networks - PMLR*. https://proceedings.mlr.press/v70/guo17a.html
76. [
	Guo, C., Pleiss, G., Sun Y. and Weinberger, K.Q. (2017)On Calibration of Modern Neural Networks. Proceedings of the 34th International Conference on Machine Learning, Sydney, Vol. 70, 1321-1330.  - References - Scientific Research Publishing
](http://scirp.org/%28S%28czeh4tfqyw2orz553k1w0r45%29%29/reference/referencespapers?referenceid=3648829)
77. *Neural Network Calibration - Geoff Pleiss*. http://geoffpleiss.com/blog/nn_calibration.html
78. *Model Cards for Model Reporting | Proceedings of the ...*. https://dl.acm.org/doi/10.1145/3287560.3287596
79. *Paper Review: Datasheets for Datasets - redistributed.org*. http://redistributed.org/datasheets-for-datasets
80. [[1803.09010] Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
81. [[1810.03993] Model Cards for Model Reporting - arXiv.org](https://arxiv.org/abs/1810.03993)
82. *Overview*. http://pytest-regressions.readthedocs.io/en/latest/overview.html
83. *snapshottest · PyPI*. https://pypi.org/project/snapshottest/
84. *Binomial proportion confidence interval*. https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval
85. *8.4.5.1. Constant repair rate (HPP/exponential) model*. https://www.itl.nist.gov/div898/handbook/apr/section4/apr451.htm
86. *Rule of three (statistics) explained*. https://everything.explained.today/Rule_of_three_%28statistics%29
87. *Reliability Demonstration Tests of One Proportion - NCSS*. https://www.ncss.com/wp-content/themes/ncss/pdf/Procedures/PASS/Reliability_Demonstration_Tests_of_One_Proportion.pdf
88. *image: https://www.bmj.com/sites/default/files/highwire/bmj/394/8493.cover-source.jpg*. https://www.bmj.com/content/311/7003/485
89. *1.16. Probability calibration — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/calibration.html
90. *brier_score_loss — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html
91. *balanced_accuracy_score — scikit-learn 1.9.0 documentation*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.balanced_accuracy_score.html
92. *A Benchmark to Evaluate Rationalized NLP Models - Eraser*. https://arxiv.org/abs/1911.03429
93. *ERASER*. https://www.eraserbenchmark.com/
94. *A Benchmark to Evaluate Rationalized NLP Models*. https://www.semanticscholar.org/paper/ERASER%3A-A-Benchmark-to-Evaluate-Rationalized-NLP-DeYoung-Jain/087dd95e13efd47aef2a6582e6801b39fc0f83d8
95. *Metrics*. http://docs.ragas.io/en/v0.1.21/concepts/metrics
96. *Ragas RAG Evaluation Metrics Complete Guide 2026*. http://qaskills.sh/blog/ragas-rag-evaluation-metrics-complete-guide
97. *Scams - FTC Consumer Advice*. https://consumer.ftc.gov/scams
98. *Credential Phishing in 2026: Examples and Prevention*. https://www.adaptivesecurity.com/blog/credential-phishing
99. *Common Phishing Attack Vectors - Align Communications*. http://align.com/cybersecurity-knowledge-bank/common-phishing-attack-vectors
100. *SCARS – Society of Citizens Against Relationship Scams – A ...*. https://againstscams.org/
101. *FAQs - ReportFraud.ftc.gov - Federal Trade Commission*. https://reportfraud.ftc.gov/faq
102. *pytest documentation*. http://docs.pytest.org/
103. *Is the output of `dump()` guaranteed to be deterministic ...*. https://github.com/nlohmann/json/discussions/2526
104. *How to monkeypatch/mock modules and environments - pytest*. https://docs.pytest.org/en/stable/how-to/monkeypatch.html
105. *json dump fails for mixed-type keys when sort_keys is specified*. https://bugs.python.org/issue25457
106. *hashlib — Secure hashes and message digests — Python 3.14.6 ...*. https://docs.python.org/3/library/hashlib.html
107. *Mitigating Bias in Calibration Error Estimation - PMLR*. https://proceedings.mlr.press/v151/roelofs22a.html
108. *Mitigating Bias in Calibration Error Estimation*. https://proceedings.mlr.press/v151/roelofs22a/roelofs22a.pdf
109. *Calibration in Deep Learning: A Survey of the State-of-the-Art*. https://arxiv.org/abs/2308.01222
110. *Python 3.14.6 documentation*. https://docs.python.org/
111. *NIST Comment: Practices for Automated Benchmark Evaluations ...*. https://sage.cs.princeton.edu/documents/NIST_benchmark_reliability.pdf
112. *The Machine Learning Reproducibility Checklist (v2.0, Apr.7 2020)*. https://www.cs.mcgill.ca/~jpineau/ReproducibilityChecklist.pdf
113. *Machine Learning Reproducibility Challenge*. https://reproml.org/
114. *Addressing Reproducibility Challenges through Software Design ...*. https://www.nist.gov/document/nre-2015-03-heroux-reproducibilitypdf
115. *Bengali.AI Handwritten Grapheme Classification*. https://www.kaggle.com/c/bengaliai-cv19
116. *Best techniques and metrics for Imbalanced Dataset - Kaggle*. https://www.kaggle.com/code/marcinrutecki/best-techniques-and-metrics-for-imbalanced-dataset
117. *Bengali.AI Profile*. https://www.kaggle.com/organizations/BengaliAI
118. *Bengali.AI Speech Recognition*. https://kaggle.com/c/bengaliai-speech
119. *Rule of three (statistics) - Wikipedia*. https://en.wikipedia.org/wiki/Rule_of_three_%28statistics%29
120. *Wilson CI - Statistics How To*. https://www.statisticshowto.com/wilson-ci
121. *http://scholar.google.com/citations?hl=en&user=CmmbsMYAAAAJ*. http://scholar.google.com/citations?hl=en&user=CmmbsMYAAAAJ
122. *Counterfactual Evaluation of Peer-Review Assignment Policies*. https://openreview.net/forum?id=rhIfzCZoXG
123. *Counterfactual-Consistency Prompting for Relative ...*. https://arxiv.org/abs/2502.11425
124. *Metamorphic testing*. https://en.wikipedia.org/wiki/Metamorphic_testing
125. *ML Research Engineer (Language) @ Metamorphic*. http://jobs.ashbyhq.com/metamorphic/cca6ee31-f092-4145-87fd-26383b1068c3
126. *Quickstart¶*. https://hypothesis.readthedocs.io/en/latest/quickstart.html
127. *json — JSON encoder and decoder — Python 3.14.6 documentation*. https://docs.python.org/3/library/json.html
128. *How To Recognize and Avoid Phishing Scams | Consumer Advice*. https://consumer.ftc.gov/articles/how-recognize-and-avoid-phishing-scams
129. *How to Recognize and Report Spam Text Messages | Consumer Advice*. https://consumer.ftc.gov/articles/how-recognize-and-report-spam-text-messages
130. *HackerRank - Online Coding Tests and Technical Interviews*. https://www.support.hackerrank.com/
131. *View Candidate Test Summary Report*. https://support.hackerrank.com/articles/8111267829-viewing-a-candidate%27s-test-summary-report
132. *Customers*. https://www.hackerrank.com/customers
133. *As we submit the online hackerrank test, do the companies ...*. https://www.quora.com/As-we-submit-the-online-hackerrank-test-do-the-companies-get-to-see-the-code-we-write-down-for-each-question-or-just-the-test-cases-passed
134. *Goodhart's Law in Your LLM Eval Suite: When Optimizing the ...*. https://tianpan.co/blog/2026-04-14-goodharts-law-in-your-llm-eval-suite
135. *AI Powered Failure Mode and Effect Analysis in Safety ...*. https://www.researchgate.net/publication/403564182_AI_Powered_Failure_Mode_and_Effect_Analysis_in_Safety_Critical_Industry
136. *Goodhart’s Law (ML Context) – Neural Network Lexicon*. https://neuralnetworklexicon.com/generalization-and-evaluation/goodharts-law-ml-context
137. *Goodhart’s Law Comes for Every Benchmark You Trust*. https://cacm.acm.org/blogcacm/goodharts-law-comes-for-every-benchmark-you-trust
138. *Context & Chaos | Newsletter For Enterprise Data & AI Practitioners*. http://atlan.com/context-and-chaos
139. *Bengali.AI Handwritten Grapheme Classification | Kaggle*. https://www.kaggle.com/competitions/bengaliai-cv19
140. *Evaluation of ranked retrieval results - Stanford NLP Group*. https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html
141. *Exact Match and F1: Precision Metrics for NLP Evaluation*. https://mbrenndoerfer.com/writing/exact-match-f1-nlp-evaluation-metrics
142. [[PDF] Evaluation in information retrieval - Stanford NLP Group](https://nlp.stanford.edu/IR-book/pdf/08eval.pdf)
143. *precision recall - What are best practices for choosing the ...*. https://stats.stackexchange.com/questions/451677/what-are-best-practices-for-choosing-the-beta-for-an-f-measure-score
144. *Cost-Sensitive Classification - mlr-org*. https://mlr.mlr-org.com/articles/tutorial/cost_sensitive_classif.html
145. *Cost-sensitive classification with cost uncertainty: do we need ...*. https://link.springer.com/article/10.1007/s10994-024-06634-8
146. *2. Cost-sensitive learning*. https://fraud-detection-handbook.github.io/fraud-detection-handbook/Chapter_6_ImbalancedLearning/CostSensitive.html
147. *Misclassification Costs in Binary Classification - MATLAB Answers*. https://nl.mathworks.com/matlabcentral/answers/2001067-misclassification-costs-in-binary-classification
148. [[1505.04637] Ensemble of Example-Dependent Cost-Sensitive Decision Trees](http://arxiv.org/abs/1505.04637)
149. *Zero Numerators - James Hanley - McGill University*. http://jhanley.biostat.mcgill.ca/Reprints/If_Nothing_Goes_1983.pdf
150. *If nothing goes wrong, is everything all right? Interpreting zero numerators*. https://pubmed.ncbi.nlm.nih.gov/6827763
151. *If a little bit is wrong, how much is alright? Interpreting the significance ...*. https://associationofanaesthetists-publications.onlinelibrary.wiley.com/doi/10.1111/anae.12980
152. *difflib.py*. https://svn.python.org/projects/python/trunk/Lib/difflib.py
153. *difflib — Helpers for computing deltas — Python 3.14.6 documentation*. https://docs.python.org/3/library/difflib.html
154. *pytest - PyPI*. http://pypi.org/project/pytest
155. *GitHub - pytest-dev/pytest: The pytest framework makes it easy to write small tests, yet scales to support complex functional testing · GitHub*. http://github.com/pytest-dev/pytest
156. *Datasheets for datasets | Communications of the ACM*. https://dl.acm.org/doi/10.1145/3458723
157. *NIST.AI.800-2.ipd.pdf*. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-2.ipd.pdf
158. *Chapter: 6 Disclosure Limitation Approaches: Synthetic Data*. http://nationalacademies.org/read/27169/chapter/8
159. [[PDF] Distribution-Preserving Statistical Disclosure Limitation - Census.gov](http://www2.census.gov/ces/tp/tp-2006-04.pdf)
160. *OCR Error Correction Using Character ...*. https://arxiv.org/pdf/1604.06225
161. *Evaluate OCR Output Quality with Character Error Rate (CER ...*. https://towardsdatascience.com/evaluating-ocr-output-quality-with-character-error-rate-cer-and-word-error-rate-wer-853175297510
162. *Tesseract Open Source OCR Engine (main repository) GitHub https://github.com › tesseract*. https://github.com/tesseract-ocr/tesseract
163. *Enhancing Hindi OCR Accuracy with Large Language ...*. http://openurl.ebsco.com/contentitem/gcd%3A192975029?crl=c&id=ebsco:gcd:192975029&jrnl=03768163&sid=ebsco:plink:crawler-gcd
164. *A Comprehensive Multi-Domain Benchmark for Arabic OCR and ...*. http://aclanthology.org/2025.findings-acl.1135.pdf
