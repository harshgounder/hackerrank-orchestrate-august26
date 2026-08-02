# Safely Expose Personalization Without Surrendering Determinism

Target file: `my-reseach/16_ADAPTIVE_WIRE_OR_DELETE.md`

This environment does not expose a filesystem-write tool, so I cannot actually create the file. The memo below is ready to save at that exact path.

## Executive Summary

- **Recommended Decision**: [U] Choose **hybrid shadow wiring**. Put `adapt.py` behind a versioned, deterministic adapter that runs in the live pipeline but has no action authority during judging. Keep the static cascade as the sole source of `notify`, `digest`, `mute`, and `message_type`. Run `nn_layer_v3.py` as a shadow diagnostic only. -> This removes the dead-code surprise without risking hidden-set instability.

- **Thirty-Minute Safety Rule**: [U] If the team cannot implement and regression-test shadow wiring before the interview, choose **deliberate non-wiring** and correct the documentation. Do not rush a stateful decision override merely to preserve the word "personalization." Google's production guidance explicitly says not to fear launching without ML and advises keeping the first model simple and getting the infrastructure right ([executive_summary[0]] [50]).

- **Feedback Is Not Ground Truth**: [V] Gmail Priority Inbox predicts the probability of a user action, conditions examples on whether the user had an opportunity to see the message, combines global and personal models, and gives manual corrections special weight. It does not blindly treat every non-action as dislike ([executive_summary[1]] [6]; [executive_summary[2]] [8]). -> Never train a notification router on silence as a negative label.

- **Learned Mutes Are A Blind Spot**: [V/U] Recommender research describes implicit feedback as missing not at random, while Netflix distinguishes open from closed feedback loops (MNAR implicit-feedback study; [executive_summary[3]] [1]). Applying that mechanism to notifications, a learned mute removes future exposure and therefore future evidence. -> Permit mute only through explicit user or static-policy decisions, never through adaptation.

- **The Neural Result Is Not Deployment Evidence**: [U] The prompt reports **0.748 test accuracy on 412 historical rows**, but supplies no majority-class baseline, class distribution, split method, user-disjoint evaluation, confusion matrix, calibration, or action-cost analysis. NIST emphasizes test, evaluation, verification, validation, and ongoing monitoring rather than reliance on one aggregate metric (NIST AI RMF; [executive_summary[4]] [111]). -> `nn_layer_v3.py` should have zero action authority for this evaluation.

- **Production Failures Are Concrete**: [V/C] Tay was poisoned within 24 hours; YouTube users reported algorithmically recommended harmful content; Facebook ad-delivery experiments found demographic skew from optimization; Zillow wound down Offers after forecasting unpredictability; Netflix Prize records were de-anonymized; and Strava's aggregate heatmap exposed sensitive locations. -> Mutable personalization needs bounded authority, privacy minimization, monitoring, and rollback.

- **Judges Do Not Universally Require Learning**: [V] Sampled hackathon rubrics emphasize technical implementation, reliability, documentation, impact, feasibility, and presentation, not online learning ([executive_summary[5]] [25]; [executive_summary[6]] [53]; [executive_summary[7]] [23]). -> A reliable deterministic system is defensible; a mismatch between documentation and code is not.

- **Honesty Has The Best Risk-Adjusted Return**: [U] No public source establishes how this specific AI judge will score the project. The defensible statement is therefore narrow: explain exactly which modules execute, which component owns the final action, what remains shadow-only, and why. -> Never claim live personalization if the adaptive score cannot affect the final route.

## Decision Matrix: Hybrid Shadow Wiring Wins

| Option | What the judge sees | Determinism | Immediate engineering risk | Honest claim available | Recommendation |
|---|---|---:|---:|---|---|
| Wire `adapt.py` with live action overrides now | Personalization affects output | Medium to low unless state is frozen | High: order dependence, feedback bugs, hidden-set changes | "Bounded live personalization" only if every guard is implemented and tested | Do not do this in 30 minutes |
| Wire `nn_layer_v3.py` into actions | Neural score affects output | Inference may be deterministic, but decision quality is unvalidated | Very high: unknown baseline, leakage, calibration, and class costs | "Neural engagement routing" | Reject |
| Deliberately wire neither module | Static cascade remains visible and reproducible | High | Low | "Personalization was prototyped but intentionally withheld" | Strong fallback if no safe patch can be tested |
| Hybrid: shadow-call `adapt.py`, optionally shadow-call the NN | Candidate scores and reasons are visible; static cascade owns actions | High with frozen state | Low to medium | "Personalization is instrumented in shadow mode, not yet action-authoritative" | **Recommended** |
| Delete both modules before judging | No dead code, but evidence of experimentation disappears | High | Medium: rushed deletion and broken imports/docs | "We scoped them out" | Inferior to honest quarantine |

[U] The hybrid recommendation is conditional. It is only better than deliberate non-wiring if the adapter is real, its tests pass, and the documentation says "shadow personalization." A cosmetic call whose result is silently discarded may look more deceptive than unused experimental code. The output should therefore expose `adaptive_score`, `candidate_action`, `reason_code`, `profile_version`, and `mode="shadow"` in a debug trace or audit object, while leaving the public action unchanged.

This is consistent with Google's advice to begin with simple, testable infrastructure rather than forcing ML into a product ([decision_matrix_hybrid_shadow_wiring_wins[0]] [50]). Reproducibility precedents also favor identifiable code, configuration, and metadata sufficient to recreate results (MLCommons submission rules). They do not establish that every model must control an output.

**Decision-ready insight:** Implement shadow wiring only if it can be made observable and regression-tested. Otherwise, correct the documentation and use the deliberate non-wiring answer. Under no condition should `nn_layer_v3.py` gain action authority before the interview.

## Eight Documented Cases: Amplification, Poisoning, Drift, Bias, and Privacy

The cases are not all identical to notification personalization. The table explicitly distinguishes direct adaptive-feedback evidence from adjacent production-ML warnings.

| Case | Tag | Documented event and mechanism | Outcome | Router lesson |
|---|---|---|---|---|
| Microsoft Tay, 2016 | [V] | Microsoft said a coordinated attack exploited a vulnerability and caused Tay to produce inappropriate material within 24 hours ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[0]] [65]). | Microsoft took Tay offline and added safeguards. | Untrusted feedback must not directly update action policy. |
| YouTube Regrets, 2020-2021 study | [C] | Mozilla studied reports from 37,380 participants; **71%** of submitted "regretted" videos were reached through recommendations rather than deliberate search ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[1]] [45]). | The study documented harmful recommendation pathways, but it is a volunteer-participant study rather than a population estimate. | Engagement optimization can amplify the wrong objective. |
| Facebook ad delivery, 2019 | [V] | Peer-reviewed real-platform experiments found that Facebook's delivery optimization could produce skewed demographic delivery even when advertisers used inclusive targeting ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[2]] [106]). | Optimization, not just advertiser targeting, affected who saw ads. | A neutral-looking objective can create selective exposure. |
| Amazon recruiting, reported 2018 | [C] | Reuters reported that a recruiting model trained on historical resumes learned patterns that disadvantaged women; Amazon abandoned the project ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[3]] [59]). | Historical behavior reproduced historical imbalance. | Past behavior is not automatically a legitimate target label. |
| Zillow Offers, 2021 | [V] | Zillow said home-price forecasting unpredictability exceeded expectations and announced a wind-down, including a **$304M** inventory write-down and planned workforce reduction ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[4]] [57]). | Model uncertainty became balance-sheet risk. | Adjacent non-stationarity case: do not give a drifting model irreversible authority. |
| Google Flu Trends, 2011-2013 analysis | [V] | Researchers documented persistent forecasting errors and described "algorithm dynamics," including changes in the underlying search environment ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[5]] [95]). | Search-based estimates diverged from later CDC reports. | Historical correlations decay when behavior and platforms change. |
| Netflix Prize, 2006 onward | [V] | Researchers demonstrated that the released "anonymous" ratings of **500,000 subscribers** could be linked to external IMDb data ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[6]] [31]). | Privacy concerns contributed to cancellation of a planned second contest ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[7]] [79]). | Pseudonymous behavioral logs can still reveal individuals. |
| Strava Heatmap, 2017-2018 | [C] | Reporting showed that an aggregate heatmap built from approximately **3T data points** exposed activity around sensitive military locations ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[8]] [33]; [eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[9]] [35]). | Aggregate telemetry exposed bases and routes. | Metadata can be sensitive even when message content is absent. |

### Case study: Tay and the cost of trusting incoming behavior

Microsoft's Tay did not merely make a bad static prediction. Attackers deliberately shaped the inputs reaching a learning-oriented conversational system, and Microsoft reported that they found a vulnerability the team had not anticipated. The company took Tay offline within a day ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[0]] [65]).

A WhatsApp router has a smaller attack surface, but the mechanism transfers: if repeated opens, dismissals, or feedback commands change a user's policy, a sender or automated client may manipulate those events. The safe response is not to assume all engagement is authentic. Rate-limit feedback, distinguish explicit preference changes from implicit behavior, reject impossible event sequences, and keep every adaptive effect reversible.

### Case study: Facebook and YouTube show selective exposure

The Facebook delivery study is especially relevant to self-confirming mutes. It shows that an optimization system can change who receives an opportunity even when upstream targeting appears neutral ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[2]] [106]). Mozilla's YouTube study similarly documents that recommendation, not deliberate search, was the route to much of the participant-reported regretted content ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[1]] [45]).

Once the system controls exposure, observed engagement is partly a product of the system itself. For a notification router, "the user never engaged with muted type X" is circular evidence if the system stopped showing type X. Exposure and action must therefore be logged separately, and non-exposure can never become a negative label.

### Case study: Netflix and Strava make privacy a design constraint

Netflix removed direct identifiers, but researchers could connect sparse ratings and dates to public IMDb behavior. Strava published aggregate location activity, yet analysts could infer sensitive facilities and routes. These were different systems, but both show that high-dimensional behavioral metadata can remain identifying or sensitive ([eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[6]] [31]; [eight_documented_cases_amplification_poisoning_drift_bias_and_privacy[8]] [33]).

For this router, "we do not store message text" is necessary but insufficient. Per-user message types, timestamps, opens, and dismissals can still reveal routines or interests. Retain only coarse counters required for the bounded decision, use pseudonymous IDs, impose a short retention period, and do not export raw histories.

**Decision-ready insight:** These incidents do not prove that all adaptation is unsafe. They prove that adaptation should receive no more authority than its labels, monitoring, privacy controls, and rollback path can support.

## Gmail and Netflix: Feedback Is A Censored Observation, Not A Label

[V] Gmail Priority Inbox is the closest precedent. Its objective is not an abstract, permanent notion of importance. It predicts the probability that a user will take an action on a message. The system constructs examples within time windows and considers whether the user had an opportunity to see the mail. It combines a global model with a per-user model, which supplies a fallback when personal history is sparse. Manual importance corrections receive stronger treatment than ordinary behavioral evidence ([gmail_and_netflix_feedback_is_a_censored_observation_not_a_label[0]] [6]). Users can also mark messages important or not important, and Gmail explains that it learns from these corrections ([gmail_and_netflix_feedback_is_a_censored_observation_not_a_label[1]] [8]).

That architecture addresses three risks relevant here. First, **cold start** uses shared evidence rather than pretending a new user's empty history means indifference. Second, explicit corrections are more reliable than a missed or delayed action. Third, feedback is time- and exposure-aware. Netflix describes the broader problem as a distinction between open and closed feedback loops: in a closed loop, the next training set has already been shaped by earlier recommendations ([gmail_and_netflix_feedback_is_a_censored_observation_not_a_label[2]] [1]).

[V/U] The self-confirming-mute warning is an application of established exposure-bias research, not a publicly documented incident involving this router. Implicit-feedback work describes missing observations as missing not at random: an unobserved item may be unwanted, unseen, or unavailable (PMC study). If this router learns `mute`, subsequent non-engagement says nothing because the message was not presented. That makes a learned mute both consequential and epistemically unrecoverable.

A safe label hierarchy is therefore:

1. **Highest trust**: explicit user settings and explicit "more/less important" corrections.
2. **Medium trust**: action after confirmed exposure, such as opening a delivered notification within a defined window.
3. **Low trust**: passive non-action after confirmed exposure; use only for aggregate diagnostics, not direct suppression.
4. **No label**: non-exposure, delivery failure, offline omission, hidden message, or model-created mute.

Cold-start behavior should always fall back to the static router. Netflix's deployed work on cold-starting live events also treats new content types as a distinct engineering problem rather than silently applying ordinary historical behavior ([gmail_and_netflix_feedback_is_a_censored_observation_not_a_label[3]] [36]).

**Decision-ready insight:** Treat adaptation as an estimate conditioned on exposure, not a truth-generating loop. An absence of engagement must never justify `mute`.

## Exact Safe Wiring Contract

### Mode 1: The judged build uses deterministic shadow wiring

[U] The exact recommended contract for the current build is:

```text
mode = SHADOW

base = static_router(message)          # sole action authority
profile = frozen_profile[user_id]      # read-only, versioned snapshot
adaptive = adapt.score(base, profile)  # no state write
neural = nn_layer_v3.score(message)    # optional diagnostic only

return {
    action: base.action,
    message_type: base.message_type,
    confidence: base.confidence,
    reason_code: base.reason_code,
    shadow: {
        adaptive_delta_bp: adaptive.delta_bp,
        adaptive_candidate: adaptive.candidate_action,
        nn_engagement_score: neural.score,
        profile_version: profile.version,
        mode: "shadow"
    }
}
```

No profile updates occur while the 110-message evaluation batch is running. This prevents output from depending on message order. If feedback must be simulated, collect it in a separate event log and apply it only to create a new, explicitly versioned snapshot after all judged outputs have been emitted. On missing profiles, exceptions, non-finite values, or unknown message types, return the unmodified static result.

The documentation must say: **"Personalization candidates are computed in shadow mode; the static deterministic router remains action-authoritative in the evaluated build."** Do not say "live personalized routing."

### Mode 2: A later bounded pilot may alter only notify versus digest

The following proposed constants are [U] conservative starting controls, not empirically validated thresholds:

| Control | Initial value | Purpose |
|---|---:|---|
| `MAX_DELTA_BP` | 500 basis points | Caps the confidence adjustment at +/-0.05 |
| `WEAK_BAND_BP` | 500 basis points | Allows an override only within +/-0.05 of the static notify/digest threshold |
| `MIN_EXPLICIT_EVENTS` | 5 | Requires direct preference evidence |
| `MIN_EXPOSED_EVENTS` | 20 | Prevents action changes during sparse cold start |
| `MIN_ACTIVE_DAYS` | 7 | Avoids learning from a single unusual session |
| `MAX_OVERRIDES_PER_DAY` | 2 | Bounds interruption or delay harm |
| `PROFILE_TTL_DAYS` | 30 | Expires stale evidence |
| `MUTE_AUTHORITY` | false | Prohibits learned mute |

An active override is eligible only if all conditions pass:

1. Personalization is explicitly enabled for the user.
2. The base action is `notify` or `digest`, never `mute`.
3. The message type is on a reviewed low-risk allowlist.
4. No explicit user setting, compliance rule, safety rule, or protected message type has locked the route.
5. Static confidence is inside the weak band.
6. Evidence minimums and freshness requirements pass.
7. The daily cap has not been reached.
8. The adjusted confidence crosses the existing static threshold after integer-basis-point quantization.
9. The change is exactly one step between `notify` and `digest`.
10. A kill switch, version rollback, and complete reason-coded audit record are available.

Security alerts, authentication codes, payment events, emergencies, explicit user mutes, and any unknown or unclassified types should be hard-locked to static policy. The actual protected list must be derived from this router's message taxonomy; it should not be guessed from the labels above.

Only coarse aggregates should be retained: pseudonymous user ID, message-type bucket, confirmed exposure count, explicit positive/negative count, profile version, and expiry. Do not store message text in the personalization profile. NIST recommends lifecycle risk management, monitoring, and the ability to intervene when a system deviates from expected operation (NIST AI RMF).

**Decision-ready insight:** For the interview build, shadow mode is the safe subset. The bounded active mode is a post-evaluation pilot design, not something to enable in the remaining 30 minutes.

## Why 0.748 Accuracy on 412 Rows Confers No Action Authority

[U] The only known neural-model facts are those supplied in the prompt: pure NumPy implementation, 412 historical rows, and test accuracy of 0.748. Even the implied number of correct test predictions cannot be computed because the test-set size is not given.

Before `nn_layer_v3.py` can change a route, require the following evidence separately:

| Required check | Question it answers | Release gate |
|---|---|---|
| Majority-class and static-router baselines | Does 0.748 beat a trivial or existing system? | Both comparisons reported |
| Split definition and deduplication | Did related rows leak across train and test? | Reproducible split manifest |
| User-disjoint evaluation | Does it generalize to unseen users? | No user overlap |
| Class distribution | Is accuracy hiding an imbalanced target? | Counts for every class |
| Confusion matrix | Which routing mistakes occur? | All classes represented |
| Per-class precision and recall | Does a minority class fail despite good aggregate accuracy? | Predefined minimums met |
| Calibration or reliability plot | Does a score of 0.8 behave like 80% likelihood? | Bounded calibration error |
| Confidence interval | How uncertain is performance on the small test set? | Interval reported, not only point estimate |
| Temporal holdout | Does it survive non-stationarity? | Later-period test completed |
| Ablation against `adapt.py` and static rules | Which module adds value? | Measured incremental gain |
| Cost-weighted action evaluation | Are harmful demotions weighted more heavily than harmless promotions? | Safety-weighted metric passes |
| Deterministic replay | Are all 110 outputs identical across repeated runs? | Byte-identical outputs |

Accuracy is not synonymous with safety or calibration. NIST's TEVV material emphasizes rigorous measurement and evaluation, while the AI RMF calls for monitoring because data, models, and concepts can drift ([why_0_748_accuracy_on_412_rows_confers_no_action_authority[0]] [111]; NIST AI RMF). The Amazon recruiting and Zillow cases show different versions of the same governance failure: a model can optimize a measurable historical target while still being unsuitable for consequential authority ([why_0_748_accuracy_on_412_rows_confers_no_action_authority[1]] [59]; [why_0_748_accuracy_on_412_rows_confers_no_action_authority[2]] [57]).

**Decision-ready insight:** Report 0.748 as an experimental offline result, not proof of production readiness. Keep the NN shadow-only until it beats both static and trivial baselines under user-disjoint, calibrated, cost-sensitive evaluation.

## Judge Precedent: Determinism Is Not A Disqualifier

[V] Google's first Rule of ML is "Don't be afraid to launch a product without machine learning," and Rule 4 advises teams to keep the first model simple and get the infrastructure right ([judge_precedent_determinism_is_not_a_disqualifier[0]] [50]). This is production guidance rather than a hackathon rubric, but it directly refutes the proposition that an engineered product is invalid merely because rules remain authoritative.

Hackathon rubrics vary. Devpost's general guidance describes common criteria such as idea quality, implementation, impact, and presentation ([judge_precedent_determinism_is_not_a_disqualifier[1]] [25]). The Meta Horizon competition explicitly scored technical implementation, experience design, innovation, and polish ([judge_precedent_determinism_is_not_a_disqualifier[2]] [53]). Opportunity Hack's published framework includes scope, documentation, security, and sustainability-oriented considerations ([judge_precedent_determinism_is_not_a_disqualifier[3]] [23]). None of these sampled sources says that a deterministic rule system must be penalized or that online learning is required.

Reproducibility and hidden evaluation are different concepts. Codabench supports leaderboards hidden from competitors, which helps preserve unseen evaluation ([judge_precedent_determinism_is_not_a_disqualifier[4]] [73]). MLCommons requires enough source, scripts, and metadata to reproduce benchmark results (MLCommons). Neither source proves that a hidden evaluation always demands deterministic algorithms, but stable replay and frozen state make reproducibility substantially easier.

[U] Evidence that judges explicitly reward "honesty" is weaker. Rubrics reward documentation, feasibility, reliability, and presentation; accurate scoping supports all four, but the inference is ours. There is also no public evidence about the behavior of this particular voice-interview judge. The defensible conclusion is conditional rather than universal: **a deterministic system is not inherently penalized, while a demonstrable contradiction between code and documentation creates avoidable credibility risk.**

For this project, the largest judging vulnerability is not that learning is absent. It is that the docs apparently claim personalization while the action path is static. Correct that mismatch before optimizing anything else.

**Decision-ready insight:** Judges can assess only the published rubric and the artifact in front of them. Reliability plus precise scope is safer than an untested adaptive feature added for appearance.

## Three Verbatim Interview Answers

### Variant A: Use only if bounded action wiring is truly implemented and tested

> "We wired the adaptive layer, but we did not give it unrestricted routing authority. The static rules still establish the message type, enforce explicit preferences, and lock all protected cases. Adaptation can only change confidence by a capped amount and can only move a low-risk, weak-confidence decision one step between notify and digest. It can never learn a mute, override an explicit setting, demote a protected message, or update state during the evaluation batch. Profiles are frozen and versioned, every override has a reason code and daily cap, and any error falls back to the static result. The neural model remains shadow-only because 0.748 accuracy on 412 historical rows is not enough evidence of calibration or safety. So the live claim is bounded personalization, not autonomous learning."

[U] Do not use this answer if even one stated control is absent from the code.

### Variant B: Deliberate non-wiring

> "We deliberately did not wire either experimental learner into the evaluated decision path. The evaluated artifact has 110 offline messages and is judged on deterministic, reproducible outputs. Updating per-user state inside that run would make outputs depend on ordering and would contaminate the stable reference behavior. The neural model's reported 0.748 accuracy on 412 historical rows also lacks the baseline, user-disjoint split, calibration, and cost-sensitive validation we would require before it could suppress or delay a message. We therefore kept the rule cascade authoritative, marked both modules as experimental, and corrected the documentation so it does not claim live personalization. That is deliberate risk control, not an accidental omission."

[V/U] This is fully defensible if the docs and code labels are actually corrected.

### Variant C: Recommended hybrid answer

> "We took a hybrid approach. The deterministic rule cascade remains the only component that chooses notify, digest, mute, and message type for the judged run. We integrated the adaptive module as a read-only shadow stage using a frozen, versioned profile, so the audit trace shows its confidence adjustment, hypothetical action, and reason code without changing the output. The neural model is also diagnostic only because its 0.748 result on 412 rows is not sufficient deployment evidence. We do not learn mutes, we do not treat non-engagement as ground truth, and we do not update profiles during hidden-set evaluation. This lets us demonstrate the personalization architecture honestly while preserving byte-stable reproducibility. Bounded notify-versus-digest overrides are the next pilot only after user-disjoint validation, calibration, caps, privacy controls, and rollback tests."

[U] This is the most defensible answer if the shadow trace genuinely exists. If it does not, use Variant B instead of bluffing.

**Decision-ready insight:** Interview wording must follow the code, never the reverse. Variant C is best after a tested shadow integration; Variant B is best if time or test coverage is inadequate.

## Thirty-Minute Execution Plan

| Time | Action | Acceptance test |
|---|---|---|
| Minutes 0-5 | Freeze the decision: hybrid shadow if a minimal adapter is feasible; otherwise deliberate non-wiring | One owner states the chosen mode |
| Minutes 5-15 | Add `personalization_mode = "shadow"`, call `adapt.py` read-only, and expose a structured shadow trace | Final action and message type remain unchanged |
| Minutes 15-20 | Optionally call NN inference behind the same shadow object; do not update or ensemble | Any NN failure returns the static result |
| Minutes 20-25 | Run all 110 messages twice from clean state | Outputs are byte-identical and match the pre-patch baseline |
| Minutes 25-28 | Update README and architecture diagram | No sentence says live personalization controls actions |
| Minutes 28-30 | Rehearse Variant C; retain Variant B as fallback | Every spoken claim points to visible code |

[U] Also add a small regression test asserting that `final.action == static.action` and `final.message_type == static.message_type` for every message in shadow mode. Record the model and profile versions, but do not include message bodies in adaptive telemetry. If any test fails, revert the integration and use the deliberate non-wiring position.

Do not spend the remaining time implementing feedback updates, learned mutes, random exploration, model retraining, new thresholds, or profile persistence. Those changes create additional state transitions that cannot be adequately validated before the interview. NIST's emphasis on lifecycle testing and monitoring supports deferring authority until controls are testable (NIST AI RMF).

**Decision-ready insight:** The immediate goal is not to maximize apparent ML complexity. It is to make the artifact, documentation, and spoken explanation agree.

## Synthesis: Authority Should Scale With Evidence and Reversibility

The three approaches differ along four dimensions. **Full wiring** maximizes the appearance of personalization but gives weak evidence consequential authority. It also introduces order dependence and feedback contamination into an evaluation whose stated strengths are offline determinism and reproducibility. **Deliberate non-wiring** maximizes stability and is easy to explain, but leaves no executable demonstration of the adaptive architecture. **Hybrid shadow wiring** demonstrates that the integration boundary exists while preserving the static gold behavior.

The production cases expose a common mechanism despite their different domains. Tay shows that incoming behavior can be adversarial. Facebook and YouTube show that optimization changes exposure and therefore the data later observed. Gmail and Netflix show why systems must model that exposure process rather than call every non-action a negative. Zillow and Google Flu Trends show that historical relationships can fail under changing conditions. Netflix Prize and Strava show that behavioral metadata creates privacy risk even when direct content or identifiers are removed.

The crucial divergence is reversibility. A confidence annotation is inspectable and harmless. A notify-versus-digest change is bounded but may interrupt or delay. A learned mute removes both service and future evidence. The authority hierarchy should therefore be: shadow score first, bounded notify/digest pilot second, and **no learned mute at all**. Explicit user settings and static safety policy always outrank inferred preference.

There is also a tension between "dead code" and "honest scope." Invoking a module solely to make a judge see it does not create legitimate personalization. The hybrid only succeeds when the result is observable, labeled shadow-only, and useful for later validation. Otherwise, the cleaner engineering decision is to leave it out and say why.

**Final recommendation:** [U] Implement **hybrid shadow wiring for `adapt.py`**, keep **`nn_layer_v3.py` shadow-only**, freeze all adaptive state during the 110-message run, and change the docs from "personalized routing" to "shadow personalization architecture." If a tested shadow adapter cannot be completed, choose deliberate non-wiring and use Variant B. Do not enable learned action changes before the interview.

## References

1. *Navigating the Feedback Loop in Recommender Systems*. https://research.netflix.com/publication/navigating-the-feedback-loop-in-recommender-systems-insights-and-strategies
2. *Feedback Loop and Bias Amplification in Recommender ...*. https://arxiv.org/abs/2007.13019
3. *Incident 263: YouTube Recommendations Implicated in ...*. https://incidentdatabase.ai/cite/263
4. *Feedback Loop and Bias Amplification in Recommender ...*. https://dl.acm.org/doi/10.1145/3340531.3412152
5. *YouTube Recommendation Reportedly Pushed Election ...*. https://incidentdatabase.ai/cite/348
6. *The Learning Behind Gmail Priority Inbox - Google Search*. https://research.google.com/pubs/archive/36955.pdf
7. *importance markers don't work anymore - Gmail Community*. https://support.google.com/mail/thread/3980314/importance-markers-don-t-work-anymore?hl=en
8. *Importance markers in Gmail - Google Help*. https://support.google.com/mail/answer/186543?hl=en
9. *Noisy Label Processing for Classification: A Survey*. https://arxiv.org/abs/2404.04159
10. *How Does Gmail’s Priority Inbox Work for You? (Evidence-Based ...*. https://lifetips.alibaba.com/tech-efficiency/how-does-gmails-priority-inbox-work-for-you
11. *Safely Deploying ML Models to Production: Four Controlled ...*. https://www.marktechpost.com/2026/03/21/safely-deploying-ml-models-to-production-four-controlled-strategies-a-b-canary-interleaved-shadow-testing
12. *Shadow Deployment vs Canary Deployment for ML Models*. https://mljourney.com/shadow-deployment-vs-canary-deployment-for-ml-models
13. *Model Deployment Strategies: Discover How to Boost your ML ...*. https://medium.com/%40juanc.olamendy/model-deployment-strategies-discover-how-to-boost-your-ml-deployment-success-d82b320ac118
14. *Guardrails and controls overview in Microsoft Foundry*. http://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview
15. *A Practical Guide to Production LLM Deployments*. http://codeant.ai/blogs/llm-production-deployment-guide
16. *The Machine Learning Reproducibility Checklist (v2.0, Apr.7 2020)*. http://cs.mcgill.ca/~jpineau/ReproducibilityChecklist.pdf
17. *Kaggle Competition Documentation*. https://www.kaggle.com/docs/competitions
18. *Reproducibility in Machine Learning-based Research*. https://arxiv.org/html/2406.14325v3
19. *A Reproducible Benchmarking Methodology for Machine ...*. https://www.mdpi.com/1999-4893/19/5/363
20. *Getting Started on Kaggle | Kaggle*. https://www.kaggle.com/docs/notebooks
21. *Devpost - The home for hackathons*. http://devpost.com/
22. *Judging Criteria - Hackathon 2026 | PDF | Computing | Design*. https://www.scribd.com/document/1015422364/Copy-of-Judging-Criteria-Hackathon-2026
23. *Hackathon Judging Criteria & Scorecard Template | Opportunity ...*. https://www.ohack.dev/hackathon-judging-criteria
24. *Hackathon Evaluation Criteria Rubric*. https://www.scribd.com/document/919749169/Hackathon-Evaluation-Rubric-Formatted
25. *Understanding hackathon submission and judging criteria: What really counts - Devpost*. https://info.devpost.com/blog/understanding-hackathon-submission-and-judging-criteria
26. *Manipulating AI memory for profit: The rise of AI ...*. https://www.microsoft.com/en-us/security/blog/2026/02/10/ai-recommendation-poisoning
27. *Poisoning Attacks to Graph-Based Recommender Systems*. https://arxiv.org/abs/1809.04127
28. *Poisoning Attacks to Graph-Based Recommender Systems*. https://dl.acm.org/doi/10.1145/3274694.3274706
29. *Poisoning Attacks to Graph-Based Recommender Systems*. https://scholars.duke.edu/individual/pub1395598
30. *Machine Learning in Cybersecurity: SVM Poisoning Attack*. https://cheese-hub.github.io/machine-learning/03-svm-poisoning/index.html
31. *How To Break Anonymity of the Netflix Prize Dataset*. https://arxiv.org/abs/cs/0610105
32. *Netflix Prize data*. https://www.kaggle.com/datasets/netflix-inc/netflix-prize-data
33. *Fitness tracking app Strava gives away location of secret ...*. https://www.theguardian.com/world/2018/jan/28/fitness-tracking-app-gives-away-location-of-secret-us-army-bases
34. *Strava Fitness App's Global Heatmap Reveals Sensitive ...*. https://westoahu.hawaii.edu/cyber/global-weekly-exec-summary/strava-fitness-apps-global-heatmap-reveals-sensitive-military-locations
35. *Fitness app Strava lights up staff at military bases*. https://www.bbc.com/news/technology-42853072
36. *Cold Starting a New Content Type: A Case Study with Netflix ...*. https://dl.acm.org/doi/full/10.1145/3705328.3748112
37. *The Cold-Start Problem in Recommendation Systems (and What to ...*. https://www.neuronsearchlab.com/blog/cold-start-recommendations
38. *Catastrophic Forgetting of Recommender Systems*. https://medium.com/better-ml/catastrophic-forgetting-of-recommender-systems-7914645582e2
39. *Recommender System Based on Temporal Models*. https://www.mdpi.com/2076-3417/10/7/2204
40. [[PDF] Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf?source=download)
41. *NIST AI RMF Explained: Framework & Adoption - Orca Security*. https://orca.security/resources/blog/nist-ai-risk-management-framework-ai-rmf
42. *AI Safety & Security Guides*. http://aisecurityandsafety.org/en/guides
43. *NIST AI Risk Management Framework (AI RMF) - Palo Alto Networks*. http://paloaltonetworks.com/cyberpedia/nist-ai-risk-management-framework
44. *Guiding Principles - GMLP*. https://www.fda.gov/media/153486/download
45. *YouTube Regrets*. https://www.mozillafoundation.org/en/youtube/findings
46. *Mozilla says YouTube must open up recommendation ...*. https://www.rappler.com/technology/mozilla-regretsreporter-youtube-open-up-recommendation-algorithm-audits
47. *YouTube Regrets Report*. https://assets.mofoprod.net/network/documents/Mozilla_YouTube_Regrets_Report.pdf
48. *References*. https://www.mozillafoundation.org/en/research/library/towards-responsible-recommending/towards-responsible-recommending-report/references
49. *To protect teens' mental health, YouTube is limiting ...*. https://www.fiercehealthcare.com/digital-health/youtube-updates-algorithm-harmful-content-recommendations-teens
50. *Rules of Machine Learning: | Google for Developers*. https://developers.google.com/machine-learning/guides/rules-of-ml
51. *How do to mitigate or design out hidden feedback loops when ...*. https://ai.stackexchange.com/questions/6906/how-do-to-mitigate-or-design-out-hidden-feedback-loops-when-designing-ml-systems
52. *Feedback Loops in Machine Learning Systems - Medium*. https://medium.com/data-science/feedback-loops-in-machine-learning-systems-701296c91787
53. *Judging Criteria - Meta Horizon Start Developer Competition - Devpost*. https://start-developer-competition.devpost.com/details/judging
54. *Hackathon Judge - PraisonAI*. https://docs.praison.ai/docs/examples/hackathon-judge
55. *CBB Hackathon 2026 Judging Rubric*. https://scripps-cbb.github.io/assets/cbb_hackathon_2026_rubrics.pdf
56. *Shareholder Letter*. https://s24.q4cdn.com/723050407/files/doc_earnings/2023/q4/presentation/Zillow-4Q23-Shareholders-Letter.pdf
57. *Zillow Group, Inc. - Zillow Group Reports Third-Quarter 2021 ...*. https://investors.zillowgroup.com/news-and-events/news/news-details/2021/Zillow-Group-Reports-Third-Quarter-2021-Financial-Results--Shares-Plan-to-Wind-Down-Zillow-Offers-Operations/default.aspx
58. *Shareholder Letter*. https://s25.q4cdn.com/975009107/files/doc_financials/2024/q4/Zillow-4Q24-Shareholders-Letter.pdf
59. *Amazon scraps secret AI recruiting tool that showed bias against women*. https://www.reuters.com/article/world/insight-amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women-idUSKCN1MK0AG
60. *Zillow Group Reports Third-Quarter 2021 Financial Results ...*. https://www.prnewswire.com/news-releases/zillow-group-reports-third-quarter-2021-financial-results--shares-plan-to-wind-down-zillow-offers-operations-301414460.html
61. *Popularity Bias in Recommendation Engines | by Kamalmeet Singh*. https://medium.com/%40kamalmeet/popularity-bias-in-recommendation-engines-2542d1cdb353
62. *Modeling Dynamic Missingness of Implicit Feedback for ... - PMC*. http://pmc.ncbi.nlm.nih.gov/articles/PMC6453574
63. *Feedback Loop and Bias Amplification in Recommender Systems*. https://www.researchgate.net/publication/346267408_Feedback_Loop_and_Bias_Amplification_in_Recommender_Systems
64. *Microsoft Tay Chatbot Failure M - prmia.org*. https://prmia.org/common/Uploaded%20files/eAI/PRMIA%20Case%20study%20-%20TayChatBot.pdf
65. *Learning from Tay's introduction - The Official Microsoft Blog The Official Microsoft Blog https://blogs.microsoft.com › blog › 2016/03/25 › learni...*. https://blogs.microsoft.com/blog/2016/03/25/learning-tays-introduction
66. *Tay (chatbot) - Wikipedia*. https://en.wikipedia.org/wiki/Tay_%28chatbot%29
67. *Our Approach to Facebook Feed Ranking | Transparency Center*. https://transparency.meta.com/features/ranking-and-content
68. *The Wall Street Journal*. http://linkedin.com/company/the-wall-street-journal
69. *policies/submission_rules.adoc at master · mlcommons/ ...*. http://github.com/mlcommons/policies/blob/master/submission_rules.adoc
70. *Competition posts - DrivenData*. https://drivendata.co/tag/competition
71. *Leaderboard Features - Codabench Wiki*. https://docs.codabench.org/v1.21.0/Organizers/Benchmark_Creation/Leaderboard-Functionality
72. *MLPerf Mobile Inference Benchmark*. http://proceedings.mlsys.org/paper_files/paper/2022/file/a2b2702ea7e682c5ea2c20e8f71efb0c-Paper.pdf
73. *Leaderboard Functionality - Codabench Docs*. https://docs.codabench.org/latest/Organizers/Benchmark_Creation/Leaderboard-Functionality
74. *Engagement, user satisfaction, and the amplification of ...*. https://www.researchgate.net/publication/389590032_Engagement_user_satisfaction_and_the_amplification_of_divisive_content_on_social_media
75. *Engagement, user satisfaction, and the amplification of ...*. https://academic.oup.com/pnasnexus/article/4/3/pgaf062/8052060
76. *Social Media Algorithms and Toxic Discourse: SCI Researchers ...*. https://www.sci.pitt.edu/news/social-media-toxic-discourse-sci-researchers-connections-new-study
77. *Algorithmic amplification of politics on Twitter - PNAS*. https://www.pnas.org/doi/10.1073/pnas.2025334119
78. *Unintended Consequences – Digital & Telephone Security ...*. https://unintended-consequences.com/
79. *Netflix Cancels Contest over Privacy Concerns - Epic.org*. https://archive.epic.org/2010/03/netflix-cancels-contest-over-p.html
80. *Strava*. http://platform.tracxn.com/a/d/company/531afb2ce4b0f7e1661d48da/strava#a:about
81. *Netflix Prize*. https://en.wikipedia.org/wiki/Netflix_Prize
82. *Strava Heatmap | CAF Strava http://heatmaps.strava.com › caf*. http://heatmaps.strava.com/caf
83. *Chavez v. Netflix, Inc.*. https://www.ftc.gov/sites/default/files/documents/amicus_briefs/chavez-v.netflix-inc./netflixamicusbrief.pdf
84. *JUDGING RUBRIC - Ethical AI Hackathon*. https://research.cgu.edu/hackathon/home/judging-rubric
85. *Hackathon Evaluation Rubric 2025-26 | PDF | Usability - Scribd*. https://www.scribd.com/document/906222723/Rubrics-for-Hackathon
86. *Judging Criteria and Scoring - Innovation Competition*. https://ticamericas.net/cic/rules/judging-criteria-and-scoring
87. *The Learning Behind Gmail Priority Inbox*. https://storage.googleapis.com/gweb-research2023-media/pubtools/pdf/36955.pdf
88. *The Learning Behind Gmail Priority Inbox - Google Research*. https://research.google/pubs/the-learning-behind-gmail-priority-inbox
89. *Baseline Machine Learning Models: Importance and ...*. https://medium.com/%40rashmika.nawaratne/baseline-machine-learning-models-importance-and-applications-6d2f5995a952
90. *Baseline Heuristics - Your Gateway to Data Mastery*. https://insightful-data-lab.com/2025/08/17/baseline-heuristics
91. [[D] What are the heuristics for setting good baselines when ...](https://www.reddit.com/r/MachineLearning/comments/uno6lu/d_what_are_the_heuristics_for_setting_good)
92. *Understanding Baseline Models in Machine Learning*. https://medium.com/%40preethi_prakash/understanding-baseline-models-in-machine-learning-3ed94f03d645
93. *Google Flu Trends is no longer good at predicting ...*. https://www.theguardian.com/technology/2014/mar/27/google-flu-trends-predicting-flu
94. *Google Flu Trends Failure Shows Drawbacks of Big Data*. https://time.com/23782/google-flu-trends-big-data-problems
95. *The Parable of Google Flu: Traps in Big Data Analysis*. https://dash.harvard.edu/bitstreams/7312037d-0e0d-6bd4-e053-0100007fdf3b/download
96. *Google Flu Trends promises are overstated, researchers say*. https://www.theguardian.com/technology/2014/jul/04/google-flu-trends-medical-big-data-promises-overstated
97. *Reappraising the utility of Google Flu Trends - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6693776
98. *Privacy Framework | NIST*. https://www.nist.gov/privacy-framework/privacy-framework
99. *Privacy Framework | NIST*. https://www.nist.gov/privacy-framework
100. *NIST Privacy Framework: Standardize Your Privacy Program*. https://hyperproof.io/nist-privacy-framework
101. *The NIST Privacy Framework Inadequately Addresses ...*. https://www.newamerica.org/insights/nist-privacy-framework-inadequately-addresses-risks-associated-data-collection
102. *NIST CSWP 40 Initial Public Draft, NIST Privacy Framework 1*. https://csrc.nist.rip/external/nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.40.ipd.pdf
103. *How Facebook's Ad Delivery Can Lead to Biased Outcomes*. https://www.researchgate.net/publication/337135215_Discrimination_through_Optimization_How_Facebook%27s_Ad_Delivery_Can_Lead_to_Biased_Outcomes
104. *How Facebook's ad delivery can lead to skewed outcomes*. https://arxiv.org/abs/1904.02095
105. *Discrimination through optimization: How Facebook's ad delivery can lead to skewed outcomes*. http://huggingface.co/papers/1904.02095
106. *How Facebook's Ad Delivery Can Lead to Biased Outcomes*. https://www.khoury.northeastern.edu/~amislove/publications/FacebookDelivery-CSCW.pdf
107. *Algorithmic Bias? An Empirical Study into Apparent Gender ...*. https://lbsresearch.london.edu/id/eprint/967/1/AlgorithmicBias_Mar2018.pdf
108. *The Learning Behind Gmail Priority Inbox - DocsLib*. https://docslib.org/doc/11574635/the-learning-behind-gmail-priority-inbox
109. [[Correction] Gmail can read your emails and attachments to power ...](https://www.malwarebytes.com/blog/news/2025/11/gmail-is-reading-your-emails-and-attachments-to-train-its-ai-unless-you-turn-it-off)
110. *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf
111. *AI test, evaluation, validation and verification (TEVV) | NIST*. https://www.nist.gov/ai-test-evaluation-validation-and-verification-tevv
112. *Resampling approaches to handle class imbalance: a review ...*. https://link.springer.com/article/10.1186/s40537-025-01119-4
113. *Keeping AI Reliable in Production with Zoho CRM*. http://zoho.com/agents/resources/help/conceptual-articles/ai-operations.html
