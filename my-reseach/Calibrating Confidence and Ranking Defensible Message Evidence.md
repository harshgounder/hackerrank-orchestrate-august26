# Calibrating Confidence and Ranking Defensible Message Evidence

**Target file:** `my-reseach/19_CONFIDENCE_EVIDENCE_SPEC.md`

## Executive Summary

- **Calibration Target**: A confidence value can be calibrated only against a predeclared outcome such as "the notify/digest/mute route is correct"; matching the gold annotator's mean confidence, **0.838 versus 0.840**, is merely a scale-alignment check -> define a binary correctness indicator before looking at outcomes.
- **Thirty-Row Limit**: With **n=30**, it is possible to check average overconfidence or underconfidence, calculate proper scores, and look for gross calibration differences, but not to establish that every 0.80 prediction succeeds 80% of the time. Research finds substantial finite-sample bias even with hundreds of examples -> explicitly reject a per-row or conditional-calibration claim ([executive_summary[0]] [2], [executive_summary[1]] [50]).
- **Exact Small-Sample Audit**: Report accuracy, mean confidence, their signed gap, a Wilson interval for accuracy, a paired bootstrap interval for the gap, Brier and log scores, and an exact Poisson-binomial count check -> this is the strongest honest aggregate audit available from 30 rows ([executive_summary[2]] [82], [executive_summary[3]] [134]).
- **Reliability Display**: Replace 10-bin ECE with a descriptive **two-bin equal-mass plot**, about 15 rows per bin, showing bin counts and Wilson intervals; optionally add a CORP reliability curve with bootstrap bands -> do not summarize the plot as ECE ([executive_summary[4]] [100]).
- **Rule-System Honesty**: A deterministic rule can produce probabilities, but a hand-assigned score does not become a probability merely because it lies between 0 and 1 -> until an untouched dataset validates the frequency interpretation, call it `decision_strength` or `difficulty_score`, not a calibrated probability ([executive_summary[5]] [63]).
- **Evidence Retrieval**: Historical sender behavior, same-thread and same-type precedents, user actions, relationship strength, content similarity, and recency are defensible candidate signals -> use them to retrieve prior message IDs, but never export metadata without an actual supporting message ([executive_summary[6]] [51], [executive_summary[7]] [74]).
- **Relevance Before Volume**: No authoritative result says every decision needs exactly one or exactly three pieces of evidence. Human explanations are generally selective, often focusing on one or two relevant causes -> return **0-3 IDs**, target two complementary IDs, and never pad the list ([executive_summary[8]] [147]).
- **Diversified Ranking**: Score each candidate for route-specific support, then apply Maximal Marginal Relevance so that the second and third IDs add a new evidentiary facet rather than duplicate the first -> this improves defensibility without sacrificing top-rank relevance ([executive_summary[9]] [69]).
- **Judge-Facing Evaluation**: The existing **17/28 = 60.7%** exact-ID recall remains valid, but it does not measure alternate relevant evidence -> construct a blinded relevance pool and report Precision@k, judged Recall@3, and nDCG@3 separately from exact-ID overlap ([executive_summary[10]] [156]).
- **Trust Risk**: More persuasive evidence is not automatically better evidence. In a 200-person study, explanations increased reliance on correct AI advice but did not significantly improve rejection of incorrect advice -> retrieve contradictory precedents internally and lower confidence or reconsider the route instead of cherry-picking support ([executive_summary[11]] [166]).

## 1. Define What Each Confidence Value Predicts

### 1.1 Predeclare one binary event

For row `i`, let `p_i` be the emitted confidence and define:

```text
y_i = 1 if the outcome covered by p_i is correct, else 0.
```

The event must match the semantics of the CSV field. Recommended choices are:

1. **Primary target:** `y_i = 1` when the `notify/digest/mute` route matches the organizer's gold route.
2. **Secondary target:** separately audit whether `message_type` is correct.
3. **Whole-row target:** use exact correctness of all fields only if the confidence was explicitly designed to mean "the entire row is correct."

Do not use a single confidence to imply all three meanings. A free-text `reason` and a set-valued evidence field do not naturally define a binary event unless the organizer supplies a pass/fail rubric. The safest current interpretation is confidence in the routing action, because that is the operational decision.

Calibration means that among comparable forecasts with value `p`, the empirical correctness rate approaches `p`, formally `E[Y | P=p] = p`. The fact that the router is deterministic is irrelevant to this definition: a deterministic function may issue probabilities, but those values require repeated-outcome validation. The calibration literature distinguishes mean, weak, moderate, and strong calibration, and warns that strong calibration is generally unrealistic ([1_define_what_each_confidence_value_predicts[0]] [99]).

### 1.2 The gold mean is not probability ground truth

The reported difference is:

```text
router mean confidence - gold mean confidence
= 0.838 - 0.840
= -0.002
```

That is evidence that the router uses approximately the same numerical scale as the gold annotator. It does **not** test whether either set of scores equals an observed success frequency. Calibration must compare `p_i` with correctness `y_i`, not with another confidence value.

If the 30 examples influenced rule creation, thresholds, reason templates, or confidence assignments, label the analysis a **development-sample diagnostic**, not an external validation. Freeze the rules before collecting the next labeled set. Recalibration methods also need data separate from model fitting; isotonic calibration is particularly prone to overfitting on small datasets ([1_define_what_each_confidence_value_predicts[1]] [63]).

### Case study: Gmail defines importance through behavior

Gmail Priority Inbox did not define importance as agreement with another model's importance score. It modeled the probability that the particular user would take an action on a message within a time window, then combined global and personalized model weights. The paper also notes that opening a message is a strong but noisy signal because users open messages that are interesting without considering them important ([1_define_what_each_confidence_value_predicts[2]] [51]).

That case reveals the needed discipline here: define an observable event first, then interpret the number. For this router, the observable event is organizer-labeled routing correctness. Gold confidence can be reported as context, but it cannot replace the binary outcome.

**Decision-ready insight:** Freeze the confidence target as route correctness before computing any metric. If that commitment cannot be made, rename the field `decision_strength` immediately.

## 2. The Exact n=30 Calibration Audit

### 2.1 Required statistics and formulas

Let `n=30`, `S=sum(y_i)`, observed accuracy `A=S/n`, and mean confidence `C=sum(p_i)/n`.

| Output | Exact formula | Interpretation |
|---|---|---|
| Accuracy | `A = (1/n) sum y_i` | Observed frequency of correct routes |
| Mean confidence | `C = (1/n) sum p_i` | Average claimed probability |
| Signed calibration gap | `G = A - C` | Positive means underconfidence; negative means overconfidence |
| Brier score | `BS = (1/n) sum (p_i-y_i)^2` | Proper score combining calibration and resolution |
| Log loss | `LL = -(1/n) sum[y_i ln(p_i) + (1-y_i) ln(1-p_i)]` | Proper score that strongly penalizes confident errors |

Brier and logarithmic scores are proper scoring rules, meaning that truthful probabilistic forecasting optimizes expected score. They assess total probabilistic performance, however, and do not by themselves prove conditional calibration ([2_the_exact_n_30_calibration_audit[0]] [98], [2_the_exact_n_30_calibration_audit[1]] [85]).

For the 95% Wilson interval around `A`, use `z=1.959964`:

```text
denominator = 1 + z^2/n
center = (A + z^2/(2n)) / denominator
half_width = z/denominator * sqrt(A(1-A)/n + z^2/(4n^2))
CI_accuracy = [center-half_width, center+half_width]
```

Use Wilson rather than the elementary Wald interval because the latter has poor small-sample and boundary behavior ([2_the_exact_n_30_calibration_audit[2]] [82]).

### 2.2 Paired bootstrap interval for the gap

Resample complete pairs `(p_i,y_i)`, not the two columns separately. With a fixed seed and `B=20,000` replicates:

```text
for b in 1..B:
    sample n row indices with replacement
    G_b = mean(y_sample) - mean(p_sample)
CI_gap = [2.5th percentile of G_b, 97.5th percentile of G_b]
```

The paired interval preserves the relationship between each score and its result. If rows are clustered by conversation, sender, or user, resample clusters rather than individual rows when enough clusters exist. Both ordinary resampling and CORP confidence bands assume independent or at least exchangeable forecast cases, so a 30-row set containing only a few conversations cannot support a strong inferential claim ([2_the_exact_n_30_calibration_audit[3]] [100]).

### 2.3 Exact Poisson-binomial aggregate check

Under the null model that rows are independent and each route is correct with its stated probability,

```text
Y_i ~ Bernoulli(p_i)
S = sum Y_i
E[S] = sum p_i
Var(S) = sum p_i(1-p_i)
```

Because the `p_i` values differ, `S` has a Poisson-binomial distribution, the distribution of the number of successes in independent but non-identically distributed Bernoulli trials ([2_the_exact_n_30_calibration_audit[4]] [134]). Compute its probability mass exactly by dynamic programming:

```text
pmf = [1.0] + [0.0] * n
for p in probabilities:
    next = [0.0] * (n + 1)
    for s in 0..n:
        next[s] += pmf[s] * (1-p)
        if s+1 <= n:
            next[s+1] += pmf[s] * p
    pmf = next

mu = sum(probabilities)
p_value = sum(pmf[s] for s in 0..n
              if abs(s-mu) >= abs(S_observed-mu))
prediction_interval = [pmf_cdf_quantile(0.025),
                       pmf_cdf_quantile(0.975)]
```

Report whether `S_observed` falls inside that 95% prediction interval and report the discrete two-sided `p_value`. This is an **aggregate calibration check only**. A non-small p-value means the total number correct is compatible with the issued probabilities; it does not show that 0.70, 0.80, and 0.87 are individually calibrated. If row independence is implausible, omit the p-value and retain only the descriptive statistics.

### 2.4 Two-bin reliability display

Use the following exact display specification:

1. Sort rows by `p_i` without using `y_i`.
2. Form two equal-mass bins of approximately 15 rows. Do not split tied scores merely to force equal counts; show the resulting `n_b`.
3. For each bin, plot `x_b = mean(p_i)` against `y_b = mean(y_i)`.
4. Add a 95% Wilson interval around `y_b`, label `n_b`, draw the diagonal `y=x`, and add a rug plot of all 30 confidence values.
5. Optionally add a CORP reliability curve and bootstrap consistency band as a supplementary plot.
6. Do **not** calculate or publish 10-bin ECE.

Binning-and-counting diagrams are highly sensitive to bin definitions, while sparse bins have large uncertainty. CORP was designed to reduce this instability ([2_the_exact_n_30_calibration_audit[3]] [100]). Equal-mass bins are preferable to equal-width bins for finite-sample calibration-error estimation, but at n=30 even two bins are only descriptive ([2_the_exact_n_30_calibration_audit[5]] [2]).

**Decision-ready insight:** The pass condition is not "the ECE is small." The defensible result is a signed aggregate gap with an interval, an exact count-compatibility check where independence is credible, proper scores, and a visibly uncertain two-bin plot.

## 3. What Thirty Rows Can and Cannot Establish

| Claim or computation | Status at n=30 | Required wording |
|---|---|---|
| Mean accuracy and mean confidence | Compute | "Observed on this 30-row sample" |
| Signed mean gap | Compute with bootstrap interval | "Aggregate calibration gap" |
| Wilson interval for accuracy | Compute | "Sampling uncertainty is wide" |
| Brier and log scores | Compute | "Probabilistic performance scores" |
| Exact Poisson-binomial count check | Compute only under independence | "Compatibility with the issued probabilities in aggregate" |
| Two-bin reliability plot | Compute descriptively | "A coarse diagnostic, not proof" |
| `0.80 means 80% correct` | Cannot establish | Requires many independent cases around 0.80 |
| Stable calibration slope | Usually not credible here | Narrow 0.70-0.87 range and few errors make it unstable |
| Flexible calibration curve | Cannot estimate precisely | One review cites a suggested minimum of 200 events and 200 non-events for a precise curve |
| Reliable 10-bin ECE | Do not compute | Too few observations and highly bin-sensitive |
| Fit and validate a calibrator on the same 30 rows | Do not do | Would reuse outcomes and overstate performance |

The small-sample warning is not cosmetic. Kumar et al. show that finite binning can underestimate true calibration error and that calibration of a continuous range is not measurable without additional assumptions ([3_what_thirty_rows_can_and_cannot_establish[0]] [50]). Roelofs et al. report that with fewer than 500 examples, miscalibration may need to exceed 10% to be detected reliably ([3_what_thirty_rows_can_and_cannot_establish[1]] [2]). Van Calster et al. cite a suggested minimum of 200 observations with the event and 200 without it for a precise calibration curve ([3_what_thirty_rows_can_and_cannot_establish[2]] [99]). These findings make a per-score claim from 30 rows indefensible.

### Deterministic rules: probability or difficulty score?

A deterministic forecast function may validly output a probability. Weather formulas and logistic models are deterministic computations, but their outputs are interpreted probabilistically because their long-run frequencies have been evaluated. The problem is not determinism; it is the absence of empirical validation for the handcrafted mapping from rule difficulty to numbers such as 0.70 or 0.87.

Use the following naming rule:

```text
If conditional calibration has external evidence:
    label = "estimated probability route is correct"
Else:
    label = "difficulty-adjusted decision-strength score"
```

Keep the 0-1 range if the CSV schema requires it, but state that the range is a convenient score scale. When more untouched labels arrive, fit a simple sigmoid recalibration mapping on a development set and evaluate it on a separate test set. Do not fit isotonic regression on 30 rows; official documentation warns that it is more prone to overfitting on small datasets ([3_what_thirty_rows_can_and_cannot_establish[3]] [63]).

**Decision-ready insight:** The honest current claim is "coarsely audited decision strength," not "verified probability." This protects credibility more than an unstable ECE value would.

## 4. Six Signal Families Make Historical Evidence Defensible

Every exported evidence ID must identify a message available **before** the target message. Metadata may retrieve or score a candidate, but the final ID must point to an actual historical message that a judge can inspect.

| Candidate family | Candidate generation | Why it helps | Main safeguard |
|---|---|---|---|
| Sender history | Recent messages from the same person, business, or group | Shows how this source has previously behaved | A sender is not uniformly urgent; include content and action signals |
| Same thread or topic | Prior messages in the conversation or same topic cluster | Establishes local context and ongoing obligations | Exclude messages after the target timestamp |
| Same message type or template | Prior OTPs, promotions, invoices, delivery updates, requests, or announcements | Creates directly comparable precedents | Require semantic similarity to avoid a type-only match |
| User action history | Messages opened, replied to, clicked, called from, starred, dismissed, archived, muted, or ignored | Grounds routing in observed preference | Treat absent telemetry as unknown, not negative evidence |
| Relationship evidence | Reciprocal messages, repeated transactions, saved contact, active customer/vendor link | Distinguishes an active relationship from an unknown sender | Export a message showing the relationship, not merely a metadata flag |
| Recency and recurrence | Recent examples or repeated cadence at similar times | Adapts to changing relationships and message patterns | Apply decay; do not erase a strong older precedent automatically |

Add a seventh internal pool for **counterevidence**: similar messages from the same sender that produced a different action or route. Counterevidence should trigger lower confidence, a route review, or an exception in the reason. It prevents the ranker from cherry-picking only supportive history.

### Case study: Gmail's personalized importance model

Gmail Priority Inbox predicts whether a user will act on a message and combines global and user-specific weights. On 160,000 user markings, the reported error rate fell from 45% for a global model to 31% with personalized models and thresholds. The study also reports reductions of 6% in total reading time and 13% in time spent on unimportant mail for about 2,000 users ([4_six_signal_families_make_historical_evidence_defensible[0]] [51]).

The mechanism is personalization: sender identity and generic content are not enough because importance differs by user. The same principle supports using a recipient's replies, clicks, and corrections as stronger evidence than a generic rule such as "business messages notify."

### Case study: Mobile receptivity depends on relationship and context

Mehrotra et al. found that notification response time varies with ongoing-task complexity, presentation, alert modality, and sender-recipient relationship. Their data showed that users sometimes accepted notifications they described as disruptive when the content was useful or important ([4_six_signal_families_make_historical_evidence_defensible[1]] [74]). Fischer et al. likewise found that notification content affected receptivity more strongly than delivery time ([4_six_signal_families_make_historical_evidence_defensible[2]] [70]).

Pielot et al. analyzed 6,423 notifications from 24 users over two weeks and predicted rapid attentiveness using recent screen and notification-view activity, time of day, proximity state, and ringer mode ([4_six_signal_families_make_historical_evidence_defensible[3]] [73]). These studies show why sender, content, action, and context must remain separate ranking features. No single signal is a sufficient explanation.

**Decision-ready insight:** Retrieve a broad union from all candidate families, but require each selected ID to demonstrate a route-relevant fact that a judge can verify directly.

## 5. Route-Support Scoring Plus MMR Produces 0-3 Useful IDs

### 5.1 Initial scoring function

Normalize each feature to `[0,1]`. For candidate historical message `c`, target message `t`, and proposed route `r`, use:

```text
base(c,t,r) =
    0.20 * semantic_reason_similarity(c,t)
  + 0.14 * same_sender(c,t)
  + 0.14 * same_message_type(c,t)
  + 0.08 * same_thread_or_topic(c,t)
  + 0.22 * route_action_support(c,r)
  + 0.10 * relationship_strength(c,t)
  + 0.07 * recency(c,t)
  + 0.05 * directness_and_provenance(c)
  - 0.25 * strong_route_contradiction(c,r)
```

Clamp the result to `[0,1]`. Use exponential recency decay:

```text
recency(c,t) = exp(-ln(2) * age_days / half_life_days)
```

Set half-lives by message type on development data. A transaction update may need a shorter half-life than a durable relationship message.

These numerical weights are an explicit **engineering prior**, not a published optimum. The literature supports the feature families, but not these exact coefficients. Freeze the weights for the 30-row audit; do not fit eight coefficients to 30 examples. Tune only after obtaining a larger development set and retain an untouched test set.

### 5.2 Route-specific action support

| Proposed route | Strong supporting actions | Weak supporting actions | Contradictory actions |
|---|---|---|---|
| Notify | Explicit important/star, quick reply, callback, deliberate click, immediate follow-up | Prompt open without further action | Repeated dismissals, explicit mute, report/block |
| Digest | Read or handled later, delayed nonurgent reply, repeated batch processing | Opened with no urgency signal | Immediate callback or explicit urgent marking |
| Mute | Explicit mute/block/report, repeated dismissals of closely matched messages | Repeated observed non-engagement | Reply, purchase, callback, star, or importance correction |

Do not treat silence as strong mute evidence. A missing open or reply may reflect missing telemetry, device state, or a completed action outside WhatsApp. Gmail's authors similarly describe opens as strong but noisy labels ([5_route_support_scoring_plus_mmr_produces_0_3_useful_ids[0]] [51]).

### 5.3 Diversification and stopping rule

After filtering for `base >= 0.55`, select candidates using MMR. Carbonell and Goldstein introduced MMR to trade query relevance against redundancy in ranked retrieval and summarization ([5_route_support_scoring_plus_mmr_produces_0_3_useful_ids[1]] [69]). Use:

```text
marginal(c | selected) =
    0.75 * base(c,t,r)
  - 0.25 * max_similarity(c, selected)
  + 0.10 * adds_new_evidence_facet(c, selected)
```

`max_similarity` is zero for the first item. A new facet means, for example, that one ID demonstrates same-sender history while another demonstrates an explicit user action.

Use this exact top-k policy:

```text
selected = []
eligible = candidates with base >= 0.55

while len(selected) < 3 and eligible is not empty:
    c = candidate with largest marginal(c | selected)

    if selected is empty:
        selected.append(c)
    elif marginal(c | selected) >= 0.35:
        if len(selected) < 2 or adds_new_evidence_facet(c, selected):
            selected.append(c)
        else:
            break
    else:
        break

return selected message IDs in selection order
```

Operational interpretation:

- **Zero IDs:** acceptable when no prior message clears the relevance threshold. State "content-only decision; no qualifying historical evidence" rather than padding.
- **One ID:** enough when it is a direct, high-quality precedent, such as an explicit mute or an earlier same-type message followed by a reply.
- **Two IDs:** default target because two complementary facets make the reason more defensible.
- **Three IDs:** use only when the third adds a distinct facet, documents a material exception, or supports a high-impact ambiguous decision.

Miller's review finds that human explanations are contrastive and selective, often concentrating on one or two relevant causes rather than listing every cause ([5_route_support_scoring_plus_mmr_produces_0_3_useful_ids[2]] [147]). That supports a one-to-two-item default, but it does not prove a universal optimum. The three-item cap is a testable product policy balancing recall against relevance and redundancy.

### 5.4 Full pseudocode

```python
def retrieve_evidence(target, proposed_route, history):
    candidates = union(
        recent_same_sender(history, target),
        prior_same_thread(history, target),
        nearest_same_type(history, target),
        nearest_semantic_matches(history, target),
        action_linked_messages(history, target.user),
        relationship_messages(history, target.user, target.sender)
    )

    candidates = [c for c in candidates
                  if c.timestamp < target.timestamp
                  and c.message_id != target.message_id
                  and visible_to_same_user(c, target)
                  and not duplicate_message(c)]

    scored = []
    contradictions = []
    for c in candidates:
        features = compute_features(c, target, proposed_route)
        q = clamp(weighted_score(features), 0.0, 1.0)
        if features.strong_route_contradiction:
            contradictions.append((c, q, features))
        if q >= 0.55:
            scored.append((c, q, features))

    if has_material_contradiction(contradictions):
        request_route_review()
        reduce_decision_strength()

    selected = []
    while len(selected) < 3 and scored:
        best = argmax(scored,
            key=lambda x: 0.75*x.q
                - 0.25*max_similarity(x.c, selected)
                + 0.10*adds_new_facet(x.features, selected))
        gain = marginal_score(best, selected)
        if selected and gain < 0.35:
            break
        if len(selected) >= 2 and not adds_new_facet(best.features, selected):
            break
        selected.append(best)
        scored.remove(best)

    return [x.c.message_id for x in selected]
```

**Decision-ready insight:** Deploy a frozen, interpretable score followed by MMR. The rank score selects evidence; it must never be reused as the route's probability of correctness.

## 6. Judge-Facing Evaluation Separates Relevance From Exact-ID Match

The current exact-ID recall is:

```text
Exact-ID Recall = |predicted IDs intersect gold IDs| / |gold IDs|
                = 17 / 28
                = 0.607142...
                = 60.7%
```

Keep this metric. It measures reproduction of the organizer's chosen IDs. Do not claim that it understates official performance unless the organizer confirms that alternate relevant IDs receive credit. "Likely any useful evidence counts" is currently a hypothesis about the rubric.

### 6.1 Build a relevance pool

Use the TREC pooling pattern, in which top results from multiple runs are combined and then judged for relevance ([6_judge_facing_evaluation_separates_relevance_from_exact_id_match[0]] [156]). For each target row, pool:

- Every organizer gold ID.
- The top five candidates from the new ranker.
- The top five from the old ranker.
- Up to three hard negatives, such as same-sender but wrong-type messages.
- Any strong contradictory precedent found by the counterevidence pass.

Randomize IDs and hide which system retrieved them. Have two assessors independently grade each candidate:

| Grade | Definition |
|---:|---|
| 0 | Irrelevant to the routing decision |
| 1 | Contextually related but does not support or challenge the route |
| 2 | Useful evidence supporting or challenging the route |
| 3 | Direct evidence of the user's preference or a closely matched precedent |

Resolve disagreements and report raw agreement plus Cohen's kappa if feasible. The labeling question should be: "Would this historical message help a reviewer understand or test the proposed route?" This permits relevant counterevidence without confusing it with supportive evidence.

### 6.2 Metrics

| Metric | Formula or definition | Purpose |
|---|---|---|
| Exact-ID Recall | `matched gold IDs / all gold IDs` | Compatibility with organizer-selected IDs |
| Precision@k | `judged useful IDs in top k / k` | Avoids padding with weak evidence |
| Judged Recall@3 | `useful IDs retrieved in top 3 / useful IDs in judged pool` | Tests coverage of alternate evidence |
| nDCG@3 | Normalize `sum((2^grade_j-1)/log2(j+1))` for ranks 1-3 | Rewards direct evidence near the top |
| Evidence coverage | Rows with at least one grade 2+ ID / eligible rows | Detects empty retrieval failures |
| Redundancy rate | Pairs in a returned set above duplicate-similarity threshold | Tests whether MMR adds diversity |
| Contradiction capture | Rows with known contradiction where internal retrieval found it | Tests cherry-picking resistance |

Cumulated gain and DCG were designed for graded relevance and discount lower-ranked results ([6_judge_facing_evaluation_separates_relevance_from_exact_id_match[1]] [129]). Because the judgment pool is incomplete, label Recall@3 as **pooled judged recall**, not corpus-wide recall. NIST also provides `bpref` specifically for incomplete relevance judgments, which can be added if the pool remains sparse ([6_judge_facing_evaluation_separates_relevance_from_exact_id_match[2]] [158]).

Bootstrap these retrieval metrics by target row to show uncertainty. Do not tune the weights repeatedly against the same 30 judged rows and then report the resulting metrics as test performance.

### Case study: Explanation can increase reliance without improving error detection

In Schemmer et al.'s 200-person experiment, explanations increased relative reliance on correct AI advice from 29.59% to 38.87%. They did not significantly improve relative self-reliance, the ability to reject incorrect AI advice, and the human-AI teams did not achieve complementary team performance in the task ([6_judge_facing_evaluation_separates_relevance_from_exact_id_match[3]] [166]).

The mechanism is important for evidence ranking: a plausible precedent may persuade a judge without helping the judge recognize a wrong route. Therefore, quality evaluation must reward directness, contradiction handling, and relevance, not just perceived persuasiveness.

**Decision-ready insight:** Optimize top-rank judged relevance, not raw evidence count. Keep exact-ID recall as one metric while adding blinded graded judgments for alternate evidence.

## 7. Calibration Honesty Script Specification

### 7.1 Inputs and checks

The script accepts:

```text
row_id
conversation_id or sender_id, if available
predicted_route
confidence
 gold_route
```

It must:

1. Assert `0 <= confidence <= 1` and no missing route labels.
2. Create `correct = int(predicted_route == gold_route)`.
3. Record whether rules or confidence values were changed after viewing these rows.
4. Detect repeated conversation or sender clusters and flag the independence assumption.
5. Refuse to call gold confidence a correctness outcome.

### 7.2 Required output

```json
{
  "n": 30,
  "n_correct": "computed",
  "accuracy": "computed",
  "accuracy_wilson_95": ["lower", "upper"],
  "mean_confidence": 0.838,
  "aggregate_gap_accuracy_minus_confidence": "computed",
  "gap_bootstrap_95": ["lower", "upper"],
  "brier_score": "computed",
  "log_loss": "computed",
  "poisson_binomial_expected_correct": "sum(confidence)",
  "poisson_binomial_95_prediction_interval": ["lower_count", "upper_count"],
  "poisson_binomial_p_value": "computed only if independence is defensible",
  "reliability_bins": [
    {"n": "about 15", "mean_confidence": "computed", "accuracy": "computed", "wilson_95": ["lower", "upper"]},
    {"n": "about 15", "mean_confidence": "computed", "accuracy": "computed", "wilson_95": ["lower", "upper"]}
  ],
  "ece": "NOT COMPUTED: n=30 is inadequate for a stable binned estimate",
  "claim_level": "aggregate pilot audit only"
}
```

The script should render the two-bin reliability plot and a machine-readable JSON report. It should also print one of two labels:

```text
If independent held-out evidence remains inadequate:
    "DIFFICULTY-ADJUSTED DECISION-STRENGTH SCORE"
Else, after larger external validation:
    "ESTIMATED PROBABILITY THAT THE ROUTE IS CORRECT"
```

### 7.3 What the script must not print

It must not print any of the following:

- "The confidences are calibrated" based only on the 0.838 versus 0.840 mean comparison.
- "A confidence of 0.80 means an 80% chance of correctness" from this sample.
- A 10-bin ECE or a smooth calibration curve presented as stable.
- A post-hoc recalibrated result fitted and evaluated on the same 30 rows.
- A p-value without its independence assumption and effect-size interval.

### 7.4 Verbatim three-sentence interview answer

> "We do not claim that a score of 0.80 has been proven to mean 80% correctness from only 30 rows. We predefine route correctness, compare observed accuracy with mean confidence, and report a Wilson interval, a paired-bootstrap interval for the aggregate gap, proper scores, an exact count check when independence is defensible, and a two-bin reliability plot with visibly wide intervals. Until a larger untouched dataset supports conditional calibration, we describe the field as a difficulty-adjusted decision-strength score rather than a validated probability."

### 7.5 Verbatim answer about the 0.838 versus 0.840 means

> "The 0.002 difference shows that our score scale is close to the annotator's average score, but it is not a calibration test because one confidence score is being compared with another. Calibration requires comparing each issued confidence with an observed correctness event. We therefore report the mean comparison only as a scale check."

### 7.6 Verbatim evidence answer

> "Our evidence ranker retrieves prior messages from sender, thread, message-type, user-action, relationship, and recency channels, then scores route-specific support and applies MMR to remove redundant examples. We return zero to three IDs, normally one or two direct and complementary precedents, and never add an irrelevant ID merely to reach a quota. We preserve exact-ID recall but also evaluate blinded relevance with Precision@k and nDCG@3 because a different historical message may still be valid evidence if the organizer's rubric permits it."

**Decision-ready insight:** Use these answers verbatim. They replace an indefensible calibration claim with a precise description of what was measured and what remains unknown.

## Synthesis

| Dimension | Validated probability | Decision-strength score | Evidence-relevance score |
|---|---|---|---|
| Meaning | Estimated frequency of a predefined outcome | Relative rule difficulty or decisiveness | Relative usefulness of a historical message |
| Mechanism | Compare forecasts with repeated binary outcomes | Deterministic rule mapping | Weighted retrieval signals plus MMR |
| Current evidence | Insufficient for conditional calibration | Supported as an honest label | Can be evaluated through relevance judgments |
| Primary metric | Gap, intervals, proper scores, calibration plot | Rank ordering and error analysis | Precision@k, nDCG@3, pooled Recall@3 |
| Main failure | Treating mean agreement as calibration | Presenting an arbitrary 0-1 score as probability | Padding, duplication, leakage, or cherry-picking |
| Time horizon | Requires accumulating untouched outcomes | Usable now | Usable now with frozen weights and auditing |

Three tensions drive the design.

First, **average agreement is not conditional calibration**. A router can have mean confidence equal to mean accuracy while placing its high and low scores in exactly the wrong rows. The aggregate gap therefore answers a narrow question, while the two-bin plot tests only for a coarse ordering pattern. Neither supports the sentence "0.8 means 80%."

Second, **evidence recall conflicts with evidence precision**. Returning more IDs may recover more gold or alternate evidence, but it also increases the chance of irrelevant or duplicative history. MMR addresses redundancy, while the 0-3 stopping rule makes marginal usefulness, not a quota, determine set size. The correct target is two complementary IDs when available, not three by default.

Third, **convincing evidence can create overtrust**. Explanation studies distinguish trust from appropriate reliance, and the Schemmer experiment shows that explanations can increase acceptance of correct advice without improving rejection of wrong advice. The router should therefore retrieve contradictions internally, decrease decision strength when history conflicts, and avoid converting an evidence-ranking score into probability confidence.

The integrated operating policy is:

```text
1. Freeze the routing rules and define the correctness event.
2. Run the n=30 aggregate calibration audit without ECE.
3. Label confidence as decision strength unless external validation supports probability semantics.
4. Generate evidence candidates from all six historical signal families.
5. Score route-specific support, check counterevidence, and diversify with MMR.
6. Return 0-3 IDs, normally 1-2, with no padding.
7. Evaluate exact-ID overlap and blinded relevance separately.
8. Accumulate untouched labels and rerun both audits without tuning on the test set.
```

## References

1. *Proceedings of Machine Learning Research | The ... - mlr.press*. https://proceedings.mlr.press/
2. *Mitigating Bias in Calibration Error Estimation*. https://proceedings.mlr.press/v151/roelofs22a/roelofs22a.pdf
3. *Calibration of Self-Reported Confidence and Accuracy of Large ...*. https://link.springer.com/article/10.1007/s10916-026-02430-0
4. *A Confidence Interval for the ℓ₂ Expected Calibration Error*. https://arxiv.org/html/2408.08998v1
5. *Mitigating Bias in Calibration Error Estimation - PMLR*. https://proceedings.mlr.press/v151/roelofs22a.html
6. *Journal of Machine Learning Research*. http://jmlr.org/
7. *Calibration Checks: Brier Score and Reliability Diagrams*. https://www.statstest.com/calibration-checks-brier-score-reliability-diagrams
8. *Understanding Calibration Estimators in Survey Sampling*. http://www150.statcan.gc.ca/n1/pub/12-001-x/1996002/article/2973-eng.pdf
9. [[PDF] SMOOTH ECE: PRINCIPLED RELIABILITY DIAGRAMS](https://proceedings.iclr.cc/paper_files/paper/2024/file/06cf4bae7ccb6ea37b968a394edc2e33-Paper-Conference.pdf)
10. *Calibration Meets Reality: Making Machine Learning Predictions Trustworthy*. http://arxiv.org/html/2509.23665v1
11. *Probability Calibration in Machine Learning: From Classical ...*. https://diogoribeiro7.github.io/machine-learning/uncertainty-quantification/model-evaluation/probability_calibration_machine_learning
12. *Wilson Score Interval: Formula, Calculator & Examples (2026)*. http://statisticsfundamentals.com/confidence-intervals/wilson-score-interval
13. *Binomial proportion confidence interval - Wikipedia*. http://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval
14. *Brier Score: Calibration, Resolution, and Uncertainty*. https://www.emergentmind.com/topics/brier-score-term
15. *Brier Score vs Log Loss vs Calibration | MetricGate*. http://metricgate.com/blogs/brier-score-vs-log-loss-vs-calibration
16. *GitHub - code-paul-creator/whatsapp-notification-router ...*. http://github.com/code-paul-creator/whatsapp-notification-router
17. *Notifications and Churn: Frequency, Timing, Relevance*. https://www.userintuition.ai/reference-guides/notifications-and-churn-frequency-timing-relevance
18. *Sender Score - Email Marketing Education and Free Tools*. https://senderscore.org/
19. *GitHub - elli1216/message-notification-router: AI Agent for ...*. http://github.com/elli1216/message-notification-router
20. *GitHub - Thamizhmathi477/whatsapp-ai-notification-router*. http://github.com/Thamizhmathi477/whatsapp-ai-notification-router
21. *Confidence Calibration of Classifiers with Many Classes*. https://neurips.cc/virtual/2024/poster/94258
22. *Confidence score - AI Discussions - DeepLearning.AI Community*. http://community.deeplearning.ai/t/confidence-score/777890
23. *Predictive Scoring Validation: Best Practices*. http://reform.app/blog/predictive-scoring-validation-best-practices
24. *Confidence Score - an overview*. https://www.sciencedirect.com/topics/computer-science/confidence-score
25. *1.16. Probability calibration*. http://scikit-learn.org/stable/modules/calibration.html
26. *Maximal Marginal Relevance - by Anton Dergunov - Medium*. https://medium.com/%40adergunov/maximal-marginal-relevance-144c23b42be5
27. *Evidence Based AI Search Engine for Deep Tech | MadScientist*. http://madscientist.tech/
28. *Maximal Marginal Relevance (MMR) - Medium*. https://medium.com/data-science-collective/diversity-in-recommendations-maximal-marginal-relevance-mmr-0e7840c9399e
29. *Maximal Marginal Relevance (MMR) is*. https://www.elastic.co/search-labs/blog/maximum-marginal-relevance-diversify-results
30. *Explainability of Text Processing and Retrieval Methods*. https://arxiv.org/html/2212.07126v3
31. *How to evaluate your RAG pipeline with Braintrust - Articles*. http://braintrust.dev/articles/rag-evaluation-metrics
32. *Evaluation Metrics for Search and Recommendation Systems*. https://weaviate.io/blog/retrieval-evaluation-metrics
33. *Why Your Reranker Is the Last Line You Forgot to Build*. http://ranjankumar.in/rag-engineering-reranking-precision-gap
34. *Cognitive Load Theory Explained For Students And Educators*. https://tibertutor.com/blog/cognitive-load-theory-explained-for-students-and-educators
35. *Precision and recall at K in ranking and recommendations*. https://www.evidentlyai.com/ranking-metrics/precision-recall-at-k
36. *Evaluating Trust in Recommender Systems: A User Study ...*. https://www.tandfonline.com/doi/full/10.1080/10447318.2024.2313921
37. *Scholarly articles for  Evaluating Trust Recommender Systems User Study Explanations Agency Attribution Product Types*. https://scholar.google.com/scholar?as_sdt=0&as_vis=1&hl=en&oi=scholart&q=Evaluating+Trust+Recommender+Systems+User+Study+Explanations+Agency+Attribution+Product+Types
38. *User Perception of Recommendation Explanation*. https://dl.acm.org/doi/10.1145/3565480
39. *Explainable recommendation: when design meets trust ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC8327305
40. *Trust building with explanation interfaces | Proceedings of ...*. https://dl.acm.org/doi/10.1145/1111449.1111475
41. *CORP Brier-score decomposition for the probability of ...*. https://www.researchgate.net/figure/CORP-Brier-score-decomposition-for-the-probability-of-precipitation-forecasts-in-Figs-1_tbl1_349386530
42. *DIAGRAM CORP Top 13F Holdings*. https://whalewisdom.com/filer/diagram-corp
43. *A brief introduction to uncertainty calibration and reliability ...*. https://medium.com/data-science/introduction-to-reliability-diagrams-for-probability-calibration-ed785b3f5d44
44. *Reliability diagrams visualize whether a classifier model ...*. https://github.com/hollance/reliability-diagrams
45. *Stable reliability diagrams for probabilistic classifiers - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC7923594
46. *Understanding Model Calibration - A gentle introduction and visual exploration of calibration and the expected calibration error (ECE)*. http://arxiv.org/html/2501.19047v2
47. [[1909.10155] Verified Uncertainty Calibration - arXiv.org](https://arxiv.org/abs/1909.10155)
48. *Jeremy Nixon*. http://scholar.google.com/citations?hl=en&user=UdhpvA4AAAAJ
49. *Calibration in Machine Learning: Confidence, Accuracy & ECE - Interactive | Michael Brenndoerfer | Michael Brenndoerfer*. http://mbrenndoerfer.com/writing/calibration-machine-learning-confidence-accuracy-ece
50. *Verified Uncertainty Calibration - NeurIPS*. https://proceedings.neurips.cc/paper/2019/file/f8c0c968632845cd133308b1a494967f-Paper.pdf
51. *The Learning Behind Gmail Priority Inbox - Google Search*. http://research.google.com/pubs/archive/36955.pdf
52. *The Learning Behind Gmail Priority Inbox - Google Research*. https://research.google/pubs/the-learning-behind-gmail-priority-inbox
53. *How Does Gmail’s Priority Inbox Work for You? (Evidence-Based ...*. https://lifetips.alibaba.com/tech-efficiency/how-does-gmails-priority-inbox-work-for-you
54. *Tips to manage important or sensitive emails*. https://support.google.com/a/users/answer/11349123?hl=en
55. *This Gmail pro tip will change how you think about your inbox*. https://www.fastcompany.com/90365408/this-gmail-secret-will-change-how-you-think-about-your-inbox
56. *Calibration Slope and Intercept from Logistic Recalibration MetricGate https://metricgate.com › Machine Learning*. https://metricgate.com/docs/calibration-slope-intercept-logistic
57. *A calibration hierarchy for risk models was defined: from ...*. https://www.sciencedirect.com/science/article/pii/S0895435615005818
58. *Calibration: the Achilles heel of predictive analytics - PubMed*. http://pubmed.ncbi.nlm.nih.gov/31842878
59. *(PDF) Validation of clinical prediction models: what does ... ResearchGate https://www.researchgate.net › publication › 33640538...*. https://www.researchgate.net/publication/336405382_Validation_of_clinical_prediction_models_what_does_the_calibration_slope_really_measure
60. *A calibration hierarchy for risk models was defined National Institutes of Health (NIH) | (.gov) https://pubmed.ncbi.nlm.nih.gov › ...*. https://pubmed.ncbi.nlm.nih.gov/26772608
61. *Scikit correct way to calibrate classifiers with ... - Cross Validated*. https://stats.stackexchange.com/questions/263393/scikit-correct-way-to-calibrate-classifiers-with-calibratedclassifiercv
62. *CalibratedClassifierCV Scikit-learn https://scikit-learn.org › generated*. https://scikit-learn.org/stable/modules/generated/sklearn.calibration.CalibratedClassifierCV.html
63. *1.16. Probability calibration — scikit-learn 1.8.0 documentation*. https://scikit-learn.org/stable/modules/calibration.html
64. *When Your Probabilities Lie — A Hands-On Guide to ... - Medium*. https://medium.com/%40iamban/why-your-probabilities-lie-a-hands-on-guide-to-probability-calibration-5bc05e4cdb9e
65. *sklearn.calibration — scikit-learn 1.9.0 documentation Scikit-learn https://scikit-learn.org › stable › api › sklear...*. https://scikit-learn.org/stable/api/sklearn.calibration.html
66. *RAG: MMR Search in LangChain*. https://www.kaggle.com/code/marcinrutecki/rag-mmr-search-in-langchain
67. *Diversity in Recommendations - Maximal Marginal Relevance (MMR)*. https://aayushmnit.com/posts/2025-12-25-DiversityMMRPart1/DiversityMMRPart1.html
68. *The use of MMR, diversity-based reranking for reordering ...*. https://dl.acm.org/doi/10.1145/290941.291025
69. *The Use of MMR, Diversity-Based Reranking for ...*. https://www.cs.cmu.edu/~jgc/publication/The_Use_MMR_Diversity_Based_LTMIR_1998.pdf
70. *Effects of content and time of delivery on receptivity to mobile interruptions*. https://dl.acm.org/doi/10.1145/1851600.1851620
71. *Effects of content and time of delivery on receptivity to mobile interruptions*. https://dl.acm.org/doi/pdf/10.1145/1851600.1851620
72. *Didn't you see my message? | Proceedings of the SIGCHI ...*. https://dl.acm.org/doi/abs/10.1145/2556288.2556973
73. *Didn't You See Me Message? Predicting Attentiveness to Mobile ...*. https://pielot.org/pubs/Pielot2014-CHI-AttPred.pdf
74. *My Phone and Me: Understanding People’s Receptivity to Mobile ...*. https://jovermeulen.com/uploads/Research/MehrotraPejovicVermeulenHendleyMusolesi_chi2016.pdf
75. *Informing Design Practices for Explainable AI User ...*. https://www.semanticscholar.org/paper/Questioning-the-AI%3A-Informing-Design-Practices-for-Liao-Gruen/7d089d4cc4aff5c10c1704f02119e2487fc898c9
76. *Informing Design Practices for Explainable AI User ...*. https://arxiv.org/abs/2001.02478
77. *Explainable Recommendation — Building Trust for Algorithms*. https://medium.com/%40ekinceylan/explainable-recommendation-building-trust-for-algorithms-63ea7288a011
78. *Towards Human Centered Explainable AI (XAI)*. http://qveraliao.com/VeraLiao_HCXAI.pdf
79. *Towards User Centered Explainable AI (XAI)*. http://qveraliao.com/ucxai_vera_talk.pdf
80. *Probable Inference, the Law of Succession, and Statistical Inference*. https://www.tandfonline.com/doi/abs/10.1080/01621459.1927.10502953
81. *Probable Inference, the Law of Succession, and Statistical ...*. https://www.jhanley.biostat.mcgill.ca/c607/ch08/wilson_jasa_1927.pdf
82. *Probable Inference, the Law of Succession, and Statistical ...*. http://barestatistics.nl/uploads/1/1/7/9/11797954/wilson_1927.pdf
83. *Probable Inference, the Law of Succession, and Statistical Inference*. https://www.jstor.org/stable/2276774
84. *Wilson, E.B. (1927) Probable Inference, the Law of Succession ...*. https://www.scirp.org/reference/referencespapers?referenceid=3088532
85. *VERIFICATION OF FORECASTS EXPRESSED IN TERMS OF ...*. https://journals.ametsoc.org/view/journals/mwre/78/1/1520-0493_1950_078_0001_vofeit_2_0_co_2.xml
86. *verification of forecasts expressed in terms of probability*. https://www.semanticscholar.org/paper/VERIFICATION-OF-FORECASTS-EXPRESSED-IN-TERMS-OF-Brier/feee6551179612b9691f021b583d8a99b81b9b86
87. [[PDF] Verification of Probability Forecasts at Hartford, Connecticut for the ...](https://library.oarcloud.noaa.gov/noaa_documents.lib/NOAA_historic_documents/ESSA/ESSA_TM_WBTM_ER/WBTM_ER_7.pdf)
88. *The Murphy Decomposition and the Calibration-Resolution ...*. https://arxiv.org/pdf/2005.01835
89. *SciFact (Scientific Claims)*. http://kaggle.com/datasets/thedevastator/unlock-insight-into-scientific-claims-with-scifa
90. *Retrieval Evaluation: A Practical Guide (2026) - yaw*. https://yaw.sh/semantic-search-in-production/retrieval-eval
91. *SciFact: RAG for Scientific Claim Verification*. http://oss-docs.rapidfire.ai/en/latest/rag_scifact.html
92. *Fact or Fiction: Verifying Scientific Claims - ADS*. http://ui.adsabs.harvard.edu/abs/2020arXiv200414974W/abstract
93. *SciFact-Open: Towards open-domain scientific claim verification*. https://aclanthology.org/2022.findings-emnlp.347
94. *Explainability and uncertainty: Two sides of the same coin for enhancing the interpretability of deep learning models in healthcare - ScienceDirect*. http://sciencedirect.com/science/article/pii/S1386505625000632
95. *Exploring automation bias in human–AI collaboration: a review and ...*. https://www.researchgate.net/publication/392771285_Exploring_automation_bias_in_human-AI_collaboration_a_review_and_implications_for_explainable_AI
96. [[2001.02114] Effect of Confidence and Explanation on Accuracy and Trust Calibration in AI-Assisted Decision Making](http://arxiv.org/abs/2001.02114)
97. *How Much Information? Effects of Transparency on Trust in ...*. https://rene.kizilcec.com/wp-content/uploads/2016/01/kizilcec2016information.pdf
98. *Strictly Proper Scoring Rules, Prediction, and Estimation*. https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf
99. [
            Calibration: the Achilles heel of predictive analytics - PMC
        ](https://pmc.ncbi.nlm.nih.gov/articles/PMC6912996/)
100. [
            Stable reliability diagrams for probabilistic classifiers - PMC
        ](https://pmc.ncbi.nlm.nih.gov/articles/PMC7923594/)
101. *Evaluating model calibration in classification*. https://proceedings.mlr.press/v89/vaicenavicius19a.html
102. [
            Explainable recommendation: when design meets trust calibration - PMC
        ](https://pmc.ncbi.nlm.nih.gov/articles/PMC8327305/)
103. [[1803.05355] FEVER: a large-scale dataset for Fact Extraction and VERification](https://arxiv.org/abs/1803.05355)
104. *Recommendation Algorithms Explained (Netflix, Spotify ...*. https://fieldguidetoai.com/guides/recommendation-algorithms
105. *Collaborative Filtering for people-to-people recommendation ...*. https://www.sciencedirect.com/science/article/pii/S1071581914001669
106. *Recommendation Systems: Collaborative Filtering using ... Medium · SACHIN PRABHU THANDAPANI 2.8K+ likes · 7 years ago*. https://medium.com/sfu-cspmp/recommendation-systems-collaborative-filtering-using-matrix-factorization-simplified-2118f4ef2cd3
107. *collaborative filtering algorithm - an overview ScienceDirect.com https://www.sciencedirect.com › topics › computer-science*. https://www.sciencedirect.com/topics/computer-science/collaborative-filtering-algorithm
108. *Dating Matching Algorithms Explained (2026 Update)*. https://whitelabeldating.com/software/dating-search-matching-algorithms
109. *Data and models for the SciFact verification task.*. http://github.com/allenai/scifact
110. *Fact or Fiction: Verifying Scientific Claims*. http://aclanthology.org/2020.emnlp-main.609
111. [[PDF] SciFact-Open: Towards open-domain scientific claim verification | Semantic Scholar](http://semanticscholar.org/paper/SciFact-Open%3A-Towards-open-domain-scientific-claim-Wadden-Lo/f13b251c8346bc3be19b71b840449831e9716999)
112. *What is predictive email engagement scoring?*. http://paubox.com/blog/what-is-predictive-email-engagement-scoring
113. *BibSLEIGH — Email overload at work: an analysis of factors ...*. https://bibtex.github.io/CSCW-2006-DabbishK.html
114. *Email overload at work: an analysis of factors associated ...*. https://www.semanticscholar.org/paper/Email-overload-at-work%3A-an-analysis-of-factors-with-Dabbish-Kraut/d033067f69b8651d0785b014f8a0ba93d25a4549/figure/0
115. *Understanding 3 Types of Business Analytics to Improve ...*. https://www.brightlysoftware.com/blog/how-to-use-predictive-descriptive-and-prescriptive-analytics-for-data-driven-decisions
116. *(PDF) Understanding email use: Predicting action on a message*. https://www.researchgate.net/publication/221514984_Understanding_email_use_Predicting_action_on_a_message
117. *What is a Confidence Score in Machine Learning? | Ultralytics*. http://ultralytics.com/glossary/confidence
118. *Interpret and improve model accuracy and confidence scores - Foundry Tools | Microsoft Learn*. http://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept/accuracy-confidence?view=doc-intel-4.0.0
119. [[PDF] Strategies for Eliciting Calibrated Confidence Scores from Language ...](http://aclanthology.org/2023.emnlp-main.330.pdf)
120. *Cognitive Load in AI Interfaces: How Much Is Too Much?*. https://medium.com/design-bootcamp/cognitive-load-in-ai-interfaces-how-much-is-too-much-db89ec9beb96
121. *Isabelle Hurley – Human-Centered AI Researcher*. http://izzy-hurley.dev/
122. *Persuasive explanations for recommender systems: how ...*. https://www.sciencedirect.com/science/article/pii/S1071581925002757
123. *Cognitive Load - an overview | ScienceDirect Topics*. https://www.sciencedirect.com/topics/psychology/cognitive-load
124. *Cognitive load theory: Practical implications and an important ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6694886
125. *GitHub - hollance/reliability-diagrams: Reliability diagrams visualize whether a classifier model needs calibration · GitHub*. http://github.com/hollance/reliability-diagrams
126. [[PDF] Scoring Confidence in Neural Networks - EECS](http://www2.eecs.berkeley.edu/Pubs/TechRpts/2020/Archive/EECS-2020-132.pdf)
127. *Calibration in Machine Learning: Confidence, Accuracy & ECE*. https://mbrenndoerfer.com/writing/calibration-machine-learning-confidence-accuracy-ece
128. *Bootstrap Confidence Interval - an overview*. https://www.sciencedirect.com/topics/mathematics/bootstrap-confidence-interval
129. *Cumulated gain-based evaluation of IR techniques*. https://dl.acm.org/doi/10.1145/582415.582418
130. *Cumulated gain-based evaluation of IR techniques*. https://dl.acm.org/doi/abs/10.1145/582415.582418
131. *A practical guide to search relevance metrics and evaluation*. http://meilisearch.com/blog/search-relevance-metrics
132. *NDCG (Normalized Discounted Cumulative Gain)*. https://insightful-data-lab.com/2025/08/19/ndcg-normalized-discounted-cumulative-gain
133. *Normalized Discounted Cumulative Gain (NDCG) explained*. http://evidentlyai.com/ranking-metrics/ndcg-metric
134. *A Note on the Poisson's Binomial Distribution in Item ... - PMC*. http://pmc.ncbi.nlm.nih.gov/articles/PMC5978503
135. *Bernoulli, Binomial and Poisson Distribution*. https://www.kaggle.com/code/ankitnarang/bernoulli-binomial-and-poisson-distribution
136. *Binomial and Poisson Distribution Dr. D. Y. Patil Unitech Society's https://acsw.dypvp.edu.in › documents › statistics*. https://acsw.dypvp.edu.in/documents/Study-Material/statistics/Binomial-and-Poission-Distribution-6.pdf
137. *Bernoulli, Binomial, and Poisson*. https://medium.com/%40cmluna2913/bernoulli-binomial-and-poisson-c5219310c38f
138. *Poisson Distribution*. https://shivang-ahd.medium.com/data-science-interview-essentials-probability-distribution-questions-and-answers-9e6faae04ff9
139. [[PDF] Characterizing and Predicting Enterprise Email Reply Behavior](https://cseweb.ucsd.edu/classes/fa17/cse291-b/reading/sigir17a_email.pdf)
140. *Email Engagement Scoring: How to Build and Use Engagement Scores | Mailflow Authority*. http://mailflowauthority.com/list-hygiene/engagement-scoring-guide
141. *Email Engagement Scoring: Methods & Benchmarks - Count.co*. http://count.co/metric/email-engagement-scoring
142. *Effective explanations of recommendations: user-centered design*. https://dl.acm.org/doi/10.1145/1297231.1297259
143. *Explanations of recommendations | Proceedings of the 2007 ACM ...*. https://dl.acm.org/doi/10.1145/1297231.1297275
144. *Designing and Evaluating an Educational Recommender ...*. https://arxiv.org/html/2501.12894v1
145. *(PDF) The Effects of Transparency on Trust and Acceptance in Interaction ...*. https://www.researchgate.net/publication/220116348_The_Effects_of_Transparency_on_Trust_and_Acceptance_in_Interaction_with_a_Content-Based_Art_Recommender
146. *Towards a Better Understanding of Context and ...*. https://www.cs.umd.edu/class/spring2025/cmsc818G/files/contextdey.pdf
147. [[1706.07269] Explanation in Artificial Intelligence: Insights ...](https://arxiv.org/abs/1706.07269)
148. *Context-awareness*. https://sites.cc.gatech.edu/fce/pubs/icse99/node10.html
149. *Explanation in artificial intelligence: Insights from the social ...*. https://www.sciencedirect.com/science/article/pii/S0004370218305988
150. *The-Tax-Court's-Erroneous-Application-of-Avrahami-to- ... Capstone Associated Services http://www.capstoneassociated.com › 2019/01 › T...*. http://www.capstoneassociated.com/wp-content/uploads/2019/01/The-Tax-Court%E2%80%99s-Erroneous-Application-of-Avrahami-to-Reserve-PDF.pdf
151. *Explanations and User Control in Recommender Systems*. https://dl.acm.org/doi/10.1145/3345002.3349293
152. *Explanations and User Control in Recommender Systems*. https://web-ainf.aau.at/pub/jannach/files/BOOK_CHAPTER_PERSONALIZED_HCI_2019.pdf
153. *EXPLANATION Definition & Meaning - Merriam-Webster*. https://www.merriam-webster.com/dictionary/explanation
154. *Evaluation in information retrieval*. https://nlp.stanford.edu/IR-book/pdf/08eval.pdf
155. *Text REtrieval Conference (TREC) Data - English Relevance ...*. https://trec.nist.gov/data/reljudge_eng.html
156. *How To TREC - Text REtrieval Conference*. http://trec.nist.gov/howto.html
157. *Low-cost evaluation techniques for information retrieval ...*. https://www.sciencedirect.com/science/article/abs/pii/S1751157712001046
158. *1 Common Evaluation Measures*. http://trec.nist.gov/pubs/trec16/appendices/measures.pdf
159. *Artificial Intelligence, Volume 267 - DBLP*. https://dblp.org/db/journals/ai/ai267
160. *Allie K. Miller*. https://www.alliekmiller.com/
161. *One of Artificial Intelligence business leader Allie K. Miller's ...*. https://www.facebook.com/arizonasfamily/posts/one-of-artificial-intelligence-business-leader-allie-k-millers-top-predictions-f/1374764974683316
162. *Preliminary Quantitative Study on Explainability and Trust ...*. https://arxiv.org/html/2510.15769v1
163. *Investigating appropriate reliance on AI-Based decision ...*. https://www.tandfonline.com/doi/full/10.1080/12460125.2025.2593251
164. *Trust, distrust, and appropriate reliance in (X)AI*. https://www.sciencedirect.com/science/article/pii/S1389041725000373
165. *Appropriate Reliance on AI Advice: Conceptualization and the Effect ...*. https://dl.acm.org/doi/10.1145/3581641.3584066
166. [[PDF] Appropriate Reliance on AI Advice: Conceptualization and the Effect ...](https://arxiv.org/pdf/2302.02187)
