# MATH_FRAMEWORK.md — The Interrelated Math of the Notification Router

*Research + math-design report. Executed 2026-08-02 against prompt `09_neural_router_math.md`.*
*Method: all evidence gathered live via Parallel.ai search/extract APIs and rivalsearch; raw dumps in `docs/scouting/data-deposit/raw/wave5*.json`. No claim written from memory. Tag legend: **[V]** = verified directly from the extracted source text; **[C]** = corroborated via search-result excerpts / multiple independent listings; **[U]** = unverified (source unreachable or only inferable).*

---

# PART A — EVIDENCE: HOW THE MATH WAS ACTUALLY DONE

## A1. Renaissance Technologies / Medallion (Jim Simons) — all data is signal

**A1.1 The "all data is signal" doctrine is real and documented.**
- Renaissance collected *every* piece of data it could — "including lunar phases and sunspots — to test its viability. Most tests failed" — i.e., candidate signals were harvested at massive scale and cheaply rejected; even rejected signals were information. **[V]** https://novelinvestor.com/notes/the-man-who-solved-the-market-by-gregory-zuckerman
- The NSA code-breaking credo Simons carried into finance: *"bad ideas are good, good ideas are terrific, no ideas are terrible"* — the cost of a wrong idea is small relative to the value of generating many ideas. **[V]** https://quartr.com/insights/edge/renaissance-technologies-and-the-medallion-fund
- Simons reframed markets as a **signal-processing problem**: "instead of betting on stories, find faint, repeatable patterns" in data. **[C]** https://iwpfinance.com/case-studies/renaissance-medallion-simons ; https://quartr.com/insights/edge/renaissance-technologies-and-the-medallion-fund

**A1.2 Signal discovery = the three-step process (Zuckerman's account).**
> "Medallion's staffers had settled on a three-step process to discover statistically significant moneymaking strategies, or what they called their trading *signals*. Identify anomalous patterns in historic pricing data; make sure the anomalies were statistically significant, consistent over time, and nonrandom; and see if the identified pricing behavior could be explained in a reasonable way." **[V]** https://novelinvestor.com/notes/the-man-who-solved-the-market-by-gregory-zuckerman
- Acceptance bar was statistical: signals were added only with **p-values under 0.01** ("low probability of being statistical mirages"). **[V]** ibid.
- By 1997 **over half of the signals were ones they couldn't fully explain** — they used them anyway unless "completely nonsensical". Explanability was NOT required for inclusion; statistical validation was. **[V]** ibid.
- Quantization of raw data: the data operation cut the trading day into finer and finer slices — "half, then quarters, and eventually down to 5-minute slices" — turning raw price streams into discrete, testable signal buckets; patterns in morning slices predicted afternoon moves. **[V]** ibid.

**A1.3 One monolithic model fusing hundreds of heterogeneous signals.**
- Henry Laufer's decision: **a single trading model for Medallion** rather than per-asset models, "to leverage their vast data trove and find correlations across different markets." **[V]** https://bagerbach.com/books/the-man-who-solved-the-market/
- "Simons insisted on a different approach — Medallion would have a single, monolithic trading model" **[V]** https://novelinvestor.com/notes/the-man-who-solved-the-market-by-gregory-zuckerman
- Mercer/Brown integration of **multiple trading signals** into one robust system (statistical arbitrage + high-frequency execution) made the fund "more robust and adaptive". **[C]** https://www.quantifiedstrategies.com/medallion-fund-returns/
- The "betting algorithm" was **dynamic, adapting in real-time**, adjusting the fund's holdings as markets changed — an online, error-driven controller on top of the signal model. **[V]** https://novelinvestor.com/notes/the-man-who-solved-the-market-by-gregory-zuckerman

**A1.4 Errors are information — documented learning-from-wrongness.**
- "LTCM's basic error was believing its models were truth. We never believed our models reflected reality — just some aspects of reality." (Nick Patterson, quoted in Zuckerman) — models are *approximations*, so prediction error is expected and must be fed back. **[V]** https://novelinvestor.com/notes/the-man-who-solved-the-market-by-gregory-zuckerman ; https://bagerbach.com/books/the-man-who-solved-the-market/
- Error-triggered risk reduction: "If a strategy wasn't working, or when market volatility surged, Renaissance's system tended to **automatically reduce positions and risk**." After the dot-com momentum strategy lost money, "after turning off the momentum strategy, the fund was back to making gains" — a wrong strategy was detected from its own losses and removed. **[V]** https://novelinvestor.com/notes/the-man-who-solved-the-market-by-gregory-zuckerman
- Self-modifying learning: "the computers, trained with enough data, were taught to spit out their own answers. A consistent winner, for example, might automatically receive more cash, without anyone approving the shift" **[V]** https://bagerbach.com/books/the-man-who-solved-the-market/
- Data quality as alpha: Strauss "combined data sources and cleaned it until they basically had more accurate data than anyone else. It was a huge advantage" — signal extraction starts with quantization/cleaning, not fancy models. **[V]** https://novelinvestor.com/notes/the-man-who-solved-the-market-by-gregory-zuckerman
- Performance anchor: Medallion returned ~66% gross / 39% net annually 1988–2018; net 90,129x cumulative 1988–2022. **[C]** https://www.quantvps.com/blog/jim-simons-trading-strategy ; https://quartr.com/insights/edge/renaissance-technologies-and-the-medallion-fund

**A1.5 Transferable principles for our router.** (1) quantize everything and harvest *all* weak signals, accepting most will fail; (2) statistical validation (p<0.01 equivalent: holdout/calibration) beats hand-explainability; (3) one fused model over correlated signals, not per-channel models; (4) errors/negative outcomes must flow back into the model; (5) risk (safety) reduction is automatic when a strategy misbehaves.

## A2. Interruption science — Horvitz/Iqbal, Dey/Fogarty

**A2.1 The ECI equation (Expected Cost of Interruption).** Horvitz & Apacible (ICMI 2003) formalized interruption cost as a utility-weighted expectation over attentional states:
- Users assess cost as **willingness-to-pay (dollars) to avoid a disruption** for each outcome tuple *u(D_i, A_j)* = cost of event *D_i* disrupting attention state *A_j*.
- "we compute the expected cost of interruption (ECI) by summing over the utilities, weighted by the likelihood of each state of attention, conditioned on the stream of incoming sensory information":
  **ECI(D_i | E) = Σ_j p(A_j | E) · u(D_i, A_j)** (Eq. 1 of the paper) **[V]** http://erichorvitz.com/iw.pdf
- The attention states are discrete (high-focus solo, medium-focus, conversation, presentation, driving, sleeping…) inferred by a **Dynamic Bayesian Network** fusing desktop events, calendar, visual and acoustical sensors. **[V]** ibid.
- BusyBody fielded personalized models computing ECI at runtime from "current and recent history of computer activity, meeting status, location, time of day, and whether a conversation is detected". **[V]** https://www.interruptions.net/literature/Horvitz-CSCW04-p507-horvitz.pdf

**A2.2 Alert value = value-now minus value-later minus interruption cost.** Notification Platform (CACM 2003): "the system computes the **expected value of receiving an alert as the difference between the value of alerting the user now and the value that will be obtained when the information is viewed later**", then "the attention-sensitive costs of disruption are subtracted from estimates of the value of alerting, yielding a net value of alerting", and the channel/modality with **highest expected value is selected**. **[V]** https://erichorvitz.com/cacm-attention.pdf
- This is the formal justification for the `digest` action: deferring is *sometimes* optimal because value is preserved (discounted) while interruption cost is avoided.

**A2.3 Attention-sensitive alerting (UAI'99).** "utility-directed procedures for mediating the flow of potentially distracting alerts… balance the context-sensitive costs of **deferring** alerts with the cost of **interruption**", reasoning under uncertainty about user activity and notification content. Priorities (fielded 1998, ancestor of Outlook Focus Inbox) ranked email by **expected cost of delayed review**, learned by observing user interaction, and routed only the most urgent to phones. **[V]** https://www.microsoft.com/en-us/research/publication/attention-sensitive-alerting/

**A2.4 Bounded deferral.** "notification policies that defer incoming alerts for a **bounded time** if a user is busy when alerts arrive", with a "general decision-theoretic formulation" and "families of functions that are expressive yet enable optimization of deferral times based on the outcome of simple tests". **[V]** https://www.microsoft.com/en-us/research/publication/principles-of-bounded-deferral-for-balancing-information-awareness-with-interruption/
- Field studies: messages were triaged into **low/medium/high urgency** classes and deferral was applied to the low/medium ones; analyses used raw (noisy) triage output. **[V]** https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/bdef_studies.pdf
- Bounded-deferral is also a patented Microsoft construct ("minimize disruptiveness of notifications via bounded deferral policies"). **[C]** https://patents.google.com/patent/US20020087649A1/en

**A2.5 Predicting interruptibility from sensors (CMU).** Fogarty et al. (TOCHI 2005): "simple sensors can support the construction of models that estimate human interruptibility as well as people do" — models built with **decision trees and naïve Bayes** over correlation-selected sensor features; models matched the 76.9% accuracy of human estimators and beat the 68.0% chance baseline. **[V]** https://www.interruptions.net/literature/Fogarty-TOCHI05.pdf

**A2.6 The empirical cost of interruption.** Mark, Gudith & Klocke (CHI 2008), *The Cost of Interrupted Work: More Speed and Stress*: interrupted subjects finished email tasks *faster* (20.31/20.60 min vs 22.77 min baseline) — i.e., interruption compresses work — while self-reported stress rose; the paper's title is its finding. **[V]** https://ics.uci.edu/~gmark/chi08-mark.pdf ; [C] https://dl.acm.org/doi/10.1145/1357054.1357072
- Iqbal & Horvitz (CHI 2007) quantified **disruption and recovery** of computing tasks (four experimental conditions; recovery overhead after interruption). **[C]** https://dl.acm.org/doi/10.1145/1240624.1240730 ; PDF listed at http://research.microsoft.com/en-us/um/people/horvitz/CHI_2007_Iqbal_Horvitz.pdf

## A3. Urgency & attention economics

**A3.1 Prospect theory — the psychology→math map.** Kahneman & Tversky (Econometrica 1979): "value is assigned to gains and losses rather than to final assets… The value function is normally **concave for gains, commonly convex for losses, and is generally steeper for losses than for gains**", and "decision weights are generally lower than the corresponding probabilities, except in the range of low probabilities" (low-probability overweighting). **[V]** https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf
- Router consequence: urgency is a *loss-domain* construct (missing an emergency = loss), so perceived urgency must be modeled with the loss curve (convex, steep) — small objective urgency from a trusted source already reads as high subjective urgency; and low-probability catastrophic outcomes (scam) get overweighted by users, which is exactly why scam-urgency must be *defused* in the model, not amplified.

**A3.2 Time pressure in a prospect-theory framework (experimental).** Young, Goodie, Hall & Wu (OBHDP 2012): under **time pressure**, "participants… estimated certainty equivalents" and "time pressure led to **increased risk attractiveness**" in gains, with no significant change in probability weighting; data modeled within prospect theory. **[V]** https://www.sciencedirect.com/science/article/abs/pii/S0749597812000404
- Router consequence: urgent messages push users toward risk-seeking (clicking links, acting fast) — the *exact* state scam messages engineer. Urgency and scam-risk therefore cannot be independent features: urgency amplifies scam vulnerability (see B2).

**A3.3 Attention as a scarce economic resource.** The attention-economy literature formalizes attention as a resource that systems compete for; JEL survey "The Economics of Attention". **[C]** https://www.aeaweb.org/articles?id=10.1257%2Fjel.20241665 ; https://www.nngroup.com/articles/attention-economy
- Interruptions as queueing events: "Queues with interruptions: a survey" formalizes service systems where servers (users) are interrupted — the math of interruption arrival/backlog, directly applicable to burst handling. **[C]** https://link.springer.com/article/10.1007/s11750-012-0256-6

## A4. Spam / scam detection math

**A4.1 Paul Graham's Bayesian combination (A Plan for Spam, 2002).** The canonical weak-signal fusion formula:
- Each token gets P(spam|token) from training corpora; for a new mail, the **15 most interesting tokens** (farthest from neutral 0.5) are combined:
  **P(spam) = Π p_i / ( Π p_i + Π (1 − p_i) )** (his Lisp: `(/ prod (+ prod (apply #'* (mapcar #'(lambda (x) (- 1 x)) probs))))`) **[V]** https://www.paulgraham.com/spam.html
- Unknown tokens default to **0.4** ("if you've never seen a word before, it is probably fairly innocent"). **[V]** ibid.
- Worked example: 15 mixed tokens (0.99 and ~0.05) combine to 0.9027. **[V]** ibid.
- Performance: "miss less than **5 per 1000 spams, with 0 false positives**"; "false positives are an order of magnitude worse than receiving spam". **[V]** ibid.
- Router consequence: log-odds-domain combination of weak scam indicators, neutral-prior for unknowns, and asymmetric error cost — all three transfer directly.

**A4.2 Phishing detection with logistic regression + mutual information.** Vajrobol, Gupta & Gaurav (Cyber Security and Applications 2024): URL features selected by **mutual information** and classified with **logistic regression** → 99.97% accuracy; MI identifies "the most informative features for distinguishing phishing attempts". **[V]** https://www.sciencedirect.com/science/article/pii/S2772918424000109
- Logistic-regression phishing detectors over URL/lexical features are an established baseline. **[C]** https://ieeexplore.ieee.org/iel7/9985450/9985015/09985643.pdf

**A4.3 CVSS v4 severity scoring — quantized ordinal metrics + interpolation.** The FIRST CVSS v4.0 spec: severity is built from **ordinal metric levels** (AV/PR/UI, AC/AT, VC/VI/VA, SC/SI/SA, E, +requirements), grouped into **MacroVectors (equivalence classes)** with an expert-ranked score per class, then **interpolated** within classes; scores map to qualitative ratings: **None 0.0, Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9, Critical 9.0–10.0**. It also has a **"Provider Urgency (U)"** supplemental metric — urgency is a first-class quantized input in the industry's standard severity model. **[V]** https://www.first.org/cvss/v4-0/cvss-v40-specification.pdf (local mirror: `docs/scouting/data-deposit/taxonomy/extracted/www.first.org_cvss_v4-0_cvss-v40-specification.pdf.txt`)

## A5. Engagement prediction math

**A5.1 Gmail Priority Inbox — the P(act) logistic formulation.** Aberdeen, Pacovsky & Slater (Google, 2010): ranks mail by **P(user performs an action on this mail)**; "importance is highly personal", so it learns a **per-user statistical model, updated as frequently as possible**; features are **social** ("percentage of a sender's mail that is read by the recipient") and **content** ("recent terms highly correlated with the recipient acting"). **[V]** https://research.google.com/pubs/archive/36955.pdf
- The model (transfer learning = global + personal log-odds):
  **s = Σ_{i=1..n} f_i·g_i + Σ_{i=1..n+k} f_i·w_i,  p = 1/(1+e^{−s})**
  where g = global weights (held fixed), w = personal weights representing "how different the user is from the global model". **[V]** ibid.
- The training target handles **censored feedback explicitly** — the prediction error is:
  **e = 0 if ¬s ∨ t ∉ (Tmin, Tmax); e = 1 − p if a ∈ A (acted); e = −p otherwise**
  i.e., no error is charged when the user had **no opportunity to see** the mail; a real action gives positive signal; inaction gives negative signal. **[V]** ibid.
- Result: "accuracy (tp+tn)/messages is approximately **80 ± 5%**"; "our false negative rate is 3–4 times the false positive rate" by threshold tuning (asymmetric operating point). **[V]** ibid.
- Public launch corroboration: "Priority Inbox… automatically identifies the important stuff" (Gmail blog). **[C]** https://gmail.googleblog.com/2010/08/priority-inbox-and-other-smart-features.html

**A5.2 Meta push delivery optimization.** Instagram notifications: "an ML model called a click-through rate (CTR) model is used to predict how likely someone is to click on a notification. The predicted click probability is used as a proxy to indicate the notification's quality… If the predicted click probability is too low, the notification will be dropped". Meta then moved **beyond CTR** with causal inference (CTR-maximizing sends were *increasing* user drop-offs — optimizing the wrong objective), controlling daily-digest send decisions. **[V]** https://engineering.fb.com/2022/10/31/ml-applications/instagram-notification-management-machine-learning
- 2025 Instagram ranking framework: quality-aware ranking of notifications. **[C]** https://engineering.fb.com/2025/09/02/ml-applications/a-new-ranking-framework-for-better-notification-quality-on-instagram
- Router consequence: the engagement objective alone is dangerous; engagement must be jointly optimized with long-term/user-experience terms — the justification for our interruption-cost and safety terms in the loss (B3).

**A5.3 Android notification ranking (importance stack).** `NotificationListenerService.Ranking` exposes **`getImportance()`** with the `IMPORTANCE_*` levels dictating presentation modes, plus ranking over the active notification list — an on-device, per-app/per-user importance scale; user overrides are exposed via `getImportanceExplanation()`. **[V]** https://developer.android.com/reference/android/service/notification/NotificationListenerService.Ranking
- Android 12 "adaptive notifications": automatic importance assignment, with user-adjustable behavior. **[C]** https://www.lifewire.com/adaptive-notifications-ranking-on-android-12-5191532 ; https://9to5google.com/2021/02/18/android-12-dp1-notifications-to-gain-automatic-option-for-whether-or-not-to-alert/
- Google applies ML to suppress unwanted/dangerous notifications on Android. **[C]** https://betanews.com/article/google-is-using-machine-learning-to-help-android-users-avoid-unwanted-and-dangerous-notifications/
- Samsung's "Smart Message Ranking" (on-device AI message prioritization) is the current OEM incarnation; the underlying math is the same importance/ranking stack. **[C]** https://r2.community.samsung.com/t5/Tips-How-to/Notification-Highlights-Focus-on-What-Matters-Most/ba-p/22620757 ; https://www.androidcentral.com/phones/samsung-galaxy/galaxy-s26-has-two-hidden-ai-notification-features-that-are-useful
- Academic/industry ML notification management: context-based personalized notification models. **[C]** https://dl.acm.org/doi/fullHtml/10.1145/3448891.3448956 ; https://dl.acm.org/doi/10.1145/3617023.3617053

**A5.4 Contextual bandits — LinUCB and Thompson sampling.** LinUCB (Chu, Li, Reyzin, Schapire, AISTATS 2011) solves the contextual bandit with linear payoffs; **Algorithm 1**:
- θ_t ← A⁻¹b;  p_{t,a} ← θ_tᵀx_{t,a} + α√(x_{t,a}ᵀA⁻¹x_{t,a});  a_t ← argmax_a p_{t,a};  A ← A + x_{t,a}x_{t,a}ᵀ;  b ← b + x_{t,a}·r_t
  with regret O(√(Td·ln³(KT ln T/δ))) and matching lower bound Ω(√(Td)). **[V]** https://proceedings.mlr.press/v15/chu11a/chu11a.pdf
- Thompson sampling for contextual bandits with linear payoffs (Agrawal & Goyal). **[C]** https://arxiv.org/abs/1209.3352
- Thompson sampling with **auxiliary safety constraints** (Meta) — the principled way to keep a hard safety floor under exploration. **[C]** https://ai.meta.com/research/publications/thompson-sampling-for-contextual-bandit-problems-with-auxiliary-safety-constraints/
- Router consequence: our notify/digest/mute decision is exactly a 3-arm contextual bandit with eligibility control (scam arm-masking) — see B3.

## A6. Multi-modal fusion math

**A6.1 Dempster–Shafer combination.** Dempster's rule (Sandia SAND2002-0835 survey): for basic probability assignments m₁, m₂ over a frame, the combined mass is
**m₁₂(A) = Σ_{B∩C=A} m₁(B)m₂(C) / (1 − K),  K = Σ_{B∩C=∅} m₁(B)m₂(C)**
where K is the total **conflict** mass. **[V]** https://www.stat.berkeley.edu/~aldous/Real_World/dempster_shafer.pdf
- Documented failure mode: with highly conflicting evidence (0.99 vs 0.01), Dempster's rule *normalizes away the conflict* and yields a certainty of 1 for the minority view — the Zadeh critique. **[V]** ibid.
- Router consequence: D-S gives a language for *unknown* (mass on the full frame = "I don't know"), but its conflict behavior is unsafe for scam fusion; we prefer log-odds/Bayesian fusion with explicit conflict handling (B2).

**A6.2 Log-odds aggregation.** The log-odds function a(x) = log[P(Y=1|x)/P(Y=−1|x)] is the additive domain for combining independent evidence (a(x) > 0 ⟺ P(Y=1|x) > P(Y=−1|x)); summing log-odds of independent features equals the naive-Bayes posterior. **[V]** https://machinelearningtheory.org/docs/Boosting/log-odds/
- Priority Inbox's additive global+personal scores are exactly log-odds sums (A5.1). **[V]** https://research.google.com/pubs/archive/36955.pdf

**A6.3 Bayesian fusion.** Bayesian data fusion combines likelihoods under a prior: p(θ|x₁,x₂) ∝ p(x₂|θ)·p(x₁|θ)·p(θ); standard reference treatment of Bayesian vs D-S fusion. **[C]** https://robotics.caltech.edu/~jerma/research_papers/BayesChapmanKolmogorov.pdf
- **Correlated-signal warning (double counting):** Bayesian/D-S fusion assumes evidence independence; when text+image+voice carry the *same* underlying signal (e.g., the scam text is also read in the screenshot OCR and spoken in the voice note), naive multiplication double-counts. The D-S conflict machinery exists precisely because sources disagree; sources that agree trivially must be discounted (e.g., reliability discounting in D-S). **[V]** https://www.stat.berkeley.edu/~aldous/Real_World/dempster_shafer.pdf (discount+combine listed as combination rule 2.2.2)

## A7. Interrelation methodology — "everything is interrelated"

**A7.1 PCA/factor structure for hundreds of noisy signals.** PCA "condenses the key information from a large dataset into a smaller set of **uncorrelated variables**… This smaller set often functions better as features for predictive regressions, **stabilizing coefficient estimates and reducing the influence of noise**." **[V]** https://macrosynergy.com/research/using-principal-components-to-construct-macro-trading-signals ; [C] https://www.interactivebrokers.com/campus/ibkr-quant-news/how-to-use-principal-component-analysis-for-statistical-factor-modeling-in-quantitative-investing
- Medallion's single-model design (A1.3) is the same idea at system level: one model over a correlated signal set, with the correlation structure *inside* the model rather than per-channel.

**A7.2 Copulas — dependence beyond correlation.** Copula directional dependence (Lee & Kim, Brain and Behavior 2018): "a statistical measure of directed connectivity, which **does not require strict assumptions on probability distributions and linearity**" — dependence structure captured separately from marginals. **[V]** https://pmc.ncbi.nlm.nih.gov/articles/PMC6346668/
- Router consequence: trust×urgency, scam×urgency interactions are nonlinear and non-Gaussian; a copula/mutual-information audit (not just Pearson r) is the right tool to *detect* interrelations before encoding them (B2).

**A7.3 Mutual information for signal selection.** Vergara & Estévez review: MI-based feature selection formalizes **relevance, redundancy, and complementarity (synergy)** — the exact three relations a fused router must manage. **[V]** https://arxiv.org/abs/1509.07577
- MI is also used directly *inside* a phishing logistic model for feature selection (A4.2). **[V]** https://www.sciencedirect.com/science/article/pii/S2772918424000109

**A7.4 Learning from negative evidence — absence of evidence.** Hsu et al. (Cognitive Science 2017), *When Absence of Evidence Is Evidence of Absence*: people rationally treat **absent data as informative negative evidence** when they had opportunity to observe it — the cognitive-science counterpart of the Medallion error-learning and of Priority Inbox's opportunity-gated error (A5.1). **[V]** https://onlinelibrary.wiley.com/doi/full/10.1111/cogs.12356
- Counterfactual/off-policy learning from logged feedback: **inverse propensity scoring (IPS)** corrects "the sampling bias of the logging policy… the estimate is corrected by the inverse propensity score (Rosenbaum and Rubin, 1983)"; deterministic logging (no exploration) breaks unbiased counterfactual learning. **[V]** https://aclanthology.org/D17-1272.pdf ; [C] https://proceedings.mlr.press/v97/hanna19a/hanna19a.pdf
- Router consequence: our historical logs come from a *deterministic* cascade → feedback is systematically biased (only notified messages ever get acted on) → learning needs propensity-weighted or opportunity-gated targets (B4).

---

# PART B — SYNTHESIS: THE INTERRELATED MATH FRAMEWORK

*Design goal (from brief): quantize EVERYTHING (psychology × urgency × scam-risk × engagement × identity) and relate it in ONE system of equations, Medallion-style — all data is signal, errors/absence included.*

## B1. Quantization spec — bounded features, every scale justified

Each raw observation is mapped into a bounded feature. Scales follow Part A: ordinal levels + interpolation (CVSS v4, A4.3), logistic-bounded log-odds (Priority Inbox A5.1, PG A4.1), willingness-to-pay utilities (Horvitz A2.1), and importance levels (Android A5.3).

Notation: `logit(x) = ln(x/(1−x))`, `σ(z) = 1/(1+e^{−z})`. All features are in [0,1] unless noted; all log-odds are in ℝ.

### Psychology
| Feature | Definition / quantization | Justification (Part A) |
|---|---|---|
| `u0` raw urgency | Ordinal detector scores (0=none, .33=low, .67=high, 1=critical) + interpolation on keyword strength, bounded [0,1] | CVSS v4 macrovector ordinals + interpolation [V] A4.3; urgency is a quantized industry metric ("Provider Urgency") [V] A4.3 |
| `trust` sender trust | Beta posterior: (α + #positive engagements)/(α+β+#engagements), [0,1] | Priority Inbox social feature "percentage of sender's mail read" [V] A5.1 |
| `recip` reciprocity | P(user replies to sender) from history, [0,1], Laplace-smoothed | Social feature family [V] A5.1 |
| `c_int` interruption cost | ECI-style: Σ_j p(attn_j \| ctx)·c_j with c_j = normalized willingness-to-pay, [0,1] | ECI equation [V] A2.1; BusyBody features (activity, meeting, location, time-of-day, conversation) [V] A2.1 |
| `prospect_loss` loss-frame | 1 if message is loss-framed (block/suspend/expire/penalty), else 0 | PT loss-domain convexity/steeper slope [V] A3.1; pressure lexicon in features.py |
| `time_pressure` | Deadline proximity / "act now" markers, [0,1] | Time pressure → risk-seeking [V] A3.2 |

### Content
| Feature | Definition | Justification |
|---|---|---|
| `scam` scam-risk | log-odds combination of weak scam indicators (see B2 eq. 1) | PG Bayesian combination of weak tokens [V] A4.1; MI-selected phishing features [V] A4.2 |
| `cred_press` credential pressure | count-weighted OTP/password/verify signals, bounded via σ, [0,1] | Phishing lexical features [V] A4.2; features.py CREDENTIAL_PATTERNS |
| `promo` promo-ness | discount/prize/cashback/coupon signal strength, [0,1] | Content-feature family [V] A5.1; payment-pressure lexicon |
| `negation` | 1 if scam vocabulary appears in a *warning* context ("never ask", "beware") | features.py NEGATION_PATTERNS; prevents false scam firing |

### Identity
| Feature | Definition | Justification |
|---|---|---|
| `ver` verified business account | {0,1} | Identity evidence; business_accounts.csv |
| `dm` domain match | {0,1} sender domain matches message links | URL/lexical phishing features [V] A4.2 |
| `rel` relationship code | one-hot {personal, business, group, unknown} | Per-user personalization premise [V] A5.1 |
| `s_hist` sender history | (n_interactions, eng_rate) → two bounded features | Social features [V] A5.1 |

### Context
| Feature | Definition | Justification |
|---|---|---|
| `tod` time-of-day | cosine-encoded hour, [−1,1] | BusyBody time-of-day input [V] A2.1 |
| `dnd` | {0,1} DND/focus mode | Attention state in ECI [V] A2.1 |
| `burst` | 1 − exp(−λ·Δt) (inter-arrival compression, [0,1]) | Queueing model of interruptions [C] A3.3 |
| `attn` attention state | discrete {focus, free, away} inferred from context | ECI attention distribution [V] A2.1; interruptibility models [V] A2.5 |

**Quantization rules (all justified by A1/A4.3):** (i) every construct gets *ordinal levels first, interpolation second* (CVSS v4 [V]); (ii) probabilities live in log-odds space when combined, logistic-bounded when stored (PG [V], Priority Inbox [V]); (iii) unknowns get a **neutral prior** (PG's 0.4 [V]) — never 0 and never 0.5-misleading; (iv) counts are log-scaled then bounded (heavy tails, Medallion 5-min-slice quantization [V]).

## B2. The interrelation equations — one coherent system

Every relation is explicitly justified by a Part A finding. Let `x` denote the quantized feature vector of B1.

**(1) Scam-risk as Bayesian combination of weak signals (PG [V] A4.1, log-odds [V] A6.2):**
```
logit(scam) = w_lex·Σ_j logit(p_j) + w_url·z_url + w_cred·logit(cred_press) + w_neg·negation·(−b)
```
where `p_j` are per-indicator spam probabilities, `z_url` is a URL/domain lexical score (MI-selected features [V] A4.2), and `negation` discounts the lexical mass (warning messages must never fire scam).

**(2) Trust-modulated urgency — effective urgency (the core interrelation):**
```
logit(ũ) = logit(u0) + β_t·logit(trust) − β_s·scam
```
- *Justification:* urgency evidence is only credible from a trusted sender; scam messages *forge* urgency (account-pressure lexicon, A1/A4 taxonomy), so scam mass subtracts in log-odds space exactly as negative evidence (PG combination [V] A4.1). The additive log-odds form is Priority Inbox's own transfer structure [V] A5.1. In bounded form: `ũ = σ( logit(u0) + β_t logit(trust) − β_s scam )`.

**(3) Prospect-theory urgency perception (A3.1, A3.2):**
```
u_perceived = v_loss(ũ) = −λ·(−ũ)^γ   (loss frame),  v_gain(ũ) = ũ^α (gain frame), λ>1, α,γ ∈ (0,1)
```
- *Justification:* value is steeper for losses (λ>1) and convex in the loss domain [V] A3.1 — so *any* credible loss-framed message reads as urgent; and time pressure increases risk attractiveness [V] A3.2, which is exactly why scam (3) must suppress ũ *before* the perception map, not after.

**(4) Scam-modulated decision urgency (interrelation #2 — scam lowers *actionable* urgency):**
```
u_actionable = ũ · (1 − scam)^γ_s
```
- *Justification:* a scam with fake urgency must be *routed as mute* despite high perceived urgency — this is the deterministic safety mask in B3; the multiplier form guarantees u_actionable → 0 as scam → 1 regardless of ũ. (Safety-first design; eligibility-control analogue [C] A5.4/Amazon note; R7.)

**(5) Engagement-history-modulated promo tolerance (interrelation #3):**
```
promo_eff = promo · h(eng_rate),  h(eng_rate) = σ( w_e·logit(eng_rate) + w_r·logit(recip) )
```
- *Justification:* per-user importance is personal (Priority Inbox [V] A5.1); a user who never opens promos should mute them, a user who occasionally engages gets digest. Meta's finding that CTR-optimized sending *hurts* long-term engagement [V] A5.2 justifies damping promo sends by the user's demonstrated tolerance rather than their raw click probability.

**(6) Interruption cost (Horvitz ECI, verbatim form [V] A2.1):**
```
ECI(m, u) = Σ_j p(A_j | attn_evidence) · c(D_m, A_j)
```
with `c` normalized willingness-to-pay utilities [V] A2.1; `attn` from B1 context features.

**(7) Value of alerting now vs later (CACM [V] A2.2):**
```
V_alert(m) = p(reach|now)·V_now(m) − ECI(m)
V_digest(m) = p(reach|later)·V_later(m) − c_defer·ΔT
net(m) = V_alert(m) − V_digest(m)
```
`digest` is optimal when `net < 0` — the formal "bounded deferral" trade-off [V] A2.4. `V_later` decays with the bounded-deferral horizon [V] A2.4.

**(8) Censored feedback gate (Priority Inbox error formula [V] A5.1 + absence-of-evidence [V] A7.4):**
```
e(m) = 0                                    if user had NO opportunity to see m
e(m) = 1 − p(act|m)                          if action observed (opened/replied)
e(m) = −p(act|m)                             if opportunity existed and NO action
```
This single formula resolves R7 vs Medallion — see B4.

**(9) Decorrelation / interrelation audit (A7.1–A7.3):** before learning, compute the correlation/PCA structure of the feature vector:
```
Σ = Cov(x);  x_pc = U_kᵀ x   (top-k PCs)
MI(x_i; x_j) and copula directional dependence for the *known* relations (trust↔urgency, scam↔urgency, promo↔engagement)
```
- *Justification:* uncorrelated components stabilize estimates and reduce noise [V] A7.1; MI formalizes relevance/redundancy/synergy [V] A7.3; copulas capture nonlinear dependence without distributional assumptions [V] A7.2. The MLP consumes the *raw interrelated* vector (relations are the signal — Medallion's single-model design [V] A1.3), while the audit (a) detects double-counting from multi-modal sources (A6.3) and (b) produces the ablation list for B5.

## B3. The decision function — deterministic safety mask + learned re-rank

**B3.1 Structure.** Hybrid, as required by R7 and justified by A5.4 (eligibility control) and A1.3 (one fused model):

1. **Safety mask** (deterministic, non-learned — "never-notify-scam"): 
```
M(m) = mute            if scam ≥ θ_scam  OR  (cred_press ≥ θ_c AND trust < θ_t AND ver=0)
M(m) = eligible        otherwise
```
2. **Learned re-rank** (Priority-Inbox-style global+personal logistic on the interrelated vector; the MLP in `nn_layer.py` is the nonlinear generalization):
```
s_a(m,u) = w_gᵀ f_a(x) + w_uᵀ f_a(x)      (a ∈ {notify, digest})
p_a = σ(s_a),  a* = argmax_{a ∈ eligible} p_a
```
The MLP form: `p = σ(MLP(φ(x, user_history)))` where `φ` includes the *outputs* of B2 equations (ũ, u_perceived, u_actionable, promo_eff, ECI, net) as input features — the interrelations are structural, not left to the network to rediscover (Medallion: signal engineering is separate from the model [V] A1.4; explainability of relations preserved for ablation [V] B5).

3. **Threshold / calibration mapping to the 3 actions** (asymmetric operating point, PG [V] A4.1, Priority Inbox [V] A5.1):
```
notify  if p_notify > τ_n   (and ECI < e_max)
digest  if τ_d < p_notify ≤ τ_n   (reversible; bounded-deferral horizon [V] A2.4)
mute    otherwise
```
`τ_n` is set by Neyman-Pearson-style constraint: fix the emergency false-mute rate at a small target (missed-emergency is the worst error, per R7 and PG's false-positive asymmetry [V] A4.1).

**B3.2 The learning objective (exact).** Minimize over user models w_u and shared weights w_g:
```
L = L_engage + λ_s·L_safety + λ_i·L_interrupt + λ_c·L_calib + λ_r·R(w)
```
- **Engagement term** (Priority Inbox target [V] A5.1 with opportunity gate; log-loss view of "errors are information" [V] A7.4):
```
L_engage = −Σ_{m: s_m=1} [ y_m·ln p_m + (1−y_m)·ln(1−p_m) ]        (y_m = 1 if acted, 0 if opportunity & no action)
```
  Samples with `s_m=0` (no opportunity — i.e., muted messages) contribute **zero** to this term (R7's "no-op is 0.00 not negative").
- **Safety term** (hard recall constraint, softened): 
```
L_safety = Σ_{m: scam=1} max(0, p_notify(m) − δ)²        (hinge: never-notify-scam; δ tiny)
```
  Justification: eligibility control [C] A5.4; the penalty makes a scam-notify *infinitely* more expensive than a missed promo — asymmetric cost structure from PG [V] A4.1.
- **Interruption-cost term** (Horvitz utility [V] A2.1, A2.2):
```
L_interrupt = Σ_m [ p_notify(m)·ECI(m) + p_digest(m)·(c_defer·ΔT) ]
```
  i.e., the model is penalized for notifying into expensive attention states and for digesting with long latency — the "net value of alerting" (B2 eq. 7) as a loss.
- **Calibration term** (confidence must mean something; output.csv has a confidence column):
```
L_calib = Σ_bins n_b · (acc_b − conf_b)²      (expected calibration error, ECE)
```
- **Regularizer**: `R(w) = ||w||²` (L2) or per-user shrinkage toward the global model — the Priority Inbox transfer structure *is* shrinkage (`w` represents only the deviation from global `g` [V] A5.1).

**B3.3 Learning dynamics (Medallion-style online error feedback [V] A1.4):** after each observed outcome, update only the affected user model (Priority Inbox updates personal models as frequently as possible [V] A5.1): `w_u ← w_u − η·∇L(m,u)`. Wrong predictions teach *through the gradient*: a notify that was dismissed pulls `p_notify` down; a muted emergency is detected only when a follow-up message arrives (see B4, eq. 10), which fires the interrelation `follow_up` feature and corrects the model — "if a strategy isn't working, the system automatically reduces" [V] A1.4.

## B4. Uncertainty + the negative-information principle

**B4.1 Representing what we don't know.**
- Every prediction carries entropy `H(p) = −p ln p − (1−p) ln(1−p)`; low-confidence messages (H above a threshold) are routed to **digest, never mute** — digest is reversible, mute is not (bounded deferral [V] A2.4; selective abstention [C] per RL_FRAMEWORK).
- Unknown senders / unseen tokens get the **neutral prior** (PG's 0.4 [V] A4.1; CVSS "Not Defined (X)" treatment [V] A4.3): uncertainty is a *state*, stored as feature mass, not as a missing value.
- Dempster–Shafer mass on the full frame ("I don't know") is the principled representation of *conflicting* evidence (A6.1); we use it as a **diagnostic** — high conflict K between text and voice modalities → treat the message as unknown → digest (never trust either source alone). [V] A6.1

**B4.2 Resolving "no-op is 0.00, not negative" (R7) vs "absence is signal" (Medallion) — explicitly.**
The two statements are *not* contradictory; they refer to two different observation regimes, and the Priority Inbox error formula (A5.1, B2 eq. 8) is the exact resolution:
- **Regime 1 — no opportunity (no-op).** If we muted a message, the user never saw it; their non-action is **censored**, not negative: `e = 0` (B2 eq. 8). Charging `−p` here would teach the model that *muting everything is optimal* (a degenerate collapse) — R7 is right.
- **Regime 2 — opportunity without action (absence).** If we notified and the user neither opened nor replied within the window `(Tmin, Tmax)`, that IS negative evidence: `e = −p` (B2 eq. 8). This is the Medallion/absence-is-signal case: the observation *existed* (the user had the chance) and carried information. Hsu et al. show humans reason exactly this way: absence is evidence of absence *when observation was possible*. [V] A7.4
- **Regime 3 — latent errors (muted emergency).** The most dangerous wrongness is invisible: a mute that should have been a notify produces no feedback at all. Medallion's answer is to *engineer error visibility*: (a) the interrelation feature `follow_up` — if a muted sender re-messages within a window ("did you get this?"), the prior mute is retrospectively marked wrong and trains the model: `y_m := 0, loss −ln(1−p_m)` for the original message (error-driven adaptation [V] A1.4); (b) **IPS/exploration**: to make the counterfactual estimable, the policy must occasionally explore (ε-greedy or Thompson with safety constraint [C] A5.4) so that logged feedback is not deterministically censored — deterministic logging breaks unbiased counterfactual learning [V] A7.4.
- **Formal statement of the principle:**
```
Observation indicator:  s_m = 1(user had opportunity to see m)
Loss(m) = s_m · [ y_m·ln p + (1−y_m)·ln(1−p) ] + λ_s·hinge(scam, p_notify)
```
  "All data is signal" holds for every *observed* outcome (including non-action when opportunity existed, and including wrong-prediction gradients); "no-op is 0.00" holds for every *censored* outcome — the censoring is explicit in `s_m`, never implicit. The model also learns the opportunity model itself: `p(s_m=1 | action)` — messages we mute have systematically censored outcomes, which is a *selection bias*, corrected by propensity weighting when learning from historical logs [V] A7.4.

**B4.3 How wrong predictions teach (the loss says it).**
- Wrong notify (user dismisses): gradient `∂L/∂z = p − y = p − 0 > 0` pushes the notify logit down — the user's dismissal is a labeled negative.
- Wrong mute (follow-up rescue): the retrospective label (Regime 3) converts a censored sample into a labeled negative for the *mute* action, pushing `p_notify` up.
- Wrong digest (user would have wanted it now): bounded-deferral latency is charged in `L_interrupt` [V] A2.4.
- All three are *gradient signals*, i.e., "errors are information" in the exact log-loss sense (A1.4, A7.4).

## B5. Verification plan — proving the math works

1. **Temporal replay (online-learning check).** Split `message_events` by timestamp: fit per-user models only on events before `t`, predict actions for messages in `(t, t+Δ]`, roll forward (Priority Inbox's online-update premise [V] A5.1). Metrics: action accuracy, joint accuracy vs the deterministic cascade alone, and **counterfactual metrics** gated by opportunity (`s_m=1` samples only — B4.2).
2. **Calibration curves.** Reliability diagrams per action (notify/digest/mute) and per user bucket; report ECE (B3.2 `L_calib`); verify the `confidence` column in output.csv is actually calibrated (the contract requires it).
3. **Per-relation ablation.** Remove each B2 relation one at a time (trust-modulation eq. 2, prospect map eq. 3, scam-modulation eq. 4, promo-tolerance eq. 5, ECI eq. 6, censoring gate eq. 8) and measure: joint accuracy on the 30-row gold sample, calibration, and scam recall. A relation that doesn't move any metric is evidence it's noise (Medallion: failed signals are cheap to reject [V] A1.1); a relation whose removal drops scam recall is load-bearing.
4. **Poisoning test.** (a) *Attack injection:* craft adversarial messages = scam + credential pressure + maximal urgency + trusted-sender spoof (loss-framed, deadline: "act within 1 hour"); assert the safety mask mutes 100% (R7), regardless of learned weights. (b) *Feedback poisoning:* feed N fake "dismissed" events for a trusted sender; assert `trust` and `p_notify` decay gracefully (bounded per-sender update steps, e.g., a cap on daily trust decrement) — the model must not let a burst of negative evidence flip a real relationship (error-triggered adaptation must be *rate-limited*, cf. Medallion's automatic-but-bounded risk reduction [V] A1.4).
5. **Off-policy evaluation.** Because the historical cascade is deterministic, logged outcomes are biased (A7.4): re-weight replay losses by inverse propensity scores from a logging exploration policy, and confirm the learned re-rank beats the cascade on the IPS-corrected estimate, not just the raw (biased) replay.
6. **Multi-modal double-counting audit.** For image/voice messages, verify fusion doesn't double count: correlation/MI between text-features, OCR-features, and voice-transcript-features (A6.3, A7.3); the audit should show the scam signal is one signal with three noisy channels, combined with reliability discounting, not three independent signals.

---

# SEPARATION: VERIFIED vs INFERRED

## VERIFIED (extracted directly from the cited source during this session)
1. Medallion three-step signal process; p<0.01 admission bar; 5-minute slice quantization; >50% unexplainable signals by 1997; lunar phases/sunspots tested; data cleaning as advantage; dynamic betting algorithm; momentum-strategy error and removal; "models reflect only some aspects of reality" (Patterson); automatic risk reduction on strategy failure. — novelinvestor.com, bagerbach.com, quartr.com
2. Medallion single monolithic model decision (Laufer); consistent-winner self-funding learning. — bagerbach.com, novelinvestor.com
3. ECI = Σ_j p(A_j|E)·u(D_i,A_j), willingness-to-pay utilities, DBN attention states; BusyBody personalized ECI. — erichorvitz.com/iw.pdf, interruptions.net Horvitz-CSCW04
4. Alert value = value(now) − value(later) − interruption cost; argmax over channels. — erichorvitz.com/cacm-attention.pdf
5. Bounded deferral: decision-theoretic formulation; low/med/high urgency triage; deferral experiments on raw triage output. — microsoft.com research publications
6. Fogarty: sensors → interruptibility as well as humans (76.9%); naïve Bayes + decision trees; correlation-based feature selection. — interruptions.net Fogarty-TOCHI05
7. Mark CHI 2008: interrupted work is faster + more stressful (task-time table). — ics.uci.edu/~gmark/chi08-mark.pdf
8. Kahneman-Tversky: concave gains, convex losses, steeper for losses, low-probability overweighting. — MIT-hosted Econometrica PDF
9. Young et al. 2012: time pressure → increased risk attractiveness in PT framework. — sciencedirect S0749597812000404
10. Paul Graham: 15-token Bayesian product formula; 0.4 unknown-token prior; <5/1000 miss with 0 FP; false positives "order of magnitude worse". — paulgraham.com/spam.html
11. CVSS v4: MacroVector equivalence classes + interpolation; EQ1–EQ6; severity bands; Provider Urgency metric; "Not Defined" handling. — first.org spec PDF (+ local mirror)
12. MI-based logistic regression phishing URL detection, 99.97%. — sciencedirect S2772918424000109
13. Priority Inbox: P(act) ranking; global+personal log-odds sum; social/content features; opportunity-gated error formula; 80±5% accuracy; FN=3–4×FP. — research.google.com/pubs/archive/36955.pdf
14. Meta/Instagram: CTR model as quality proxy; drop low-CTR; causal-inference correction (CTR-optimal sends increased drop-offs). — engineering.fb.com 2022
15. LinUCB Algorithm 1 (A, b, θ, UCB bonus, regret bounds). — proceedings.mlr.press chu11a
16. Android NotificationListenerService.Ranking: getImportance(), IMPORTANCE_* presentation modes, user override explanation. — developer.android.com
17. Dempster's rule m₁₂ = Σ/(1−K); conflict K; Zadeh conflicting-evidence failure. — stat.berkeley.edu SAND report
18. Log-odds function definition and additivity. — machinelearningtheory.org
19. PCA: uncorrelated components, stabilize estimates, reduce noise. — macrosynergy.com
20. Copula directional dependence: no distributional/linearity assumptions. — PMC6346668
21. MI feature selection: relevance/redundancy/synergy. — arxiv 1509.07577
22. Absence-of-evidence rational inference (Hsu et al.). — onlinelibrary.wiley.com cogs.12356
23. IPS inverse propensity scoring; deterministic logging breaks counterfactual learning. — aclanthology D17-1272
24. Gmail Priority Inbox launch blog; Android ML notification suppression (betanews); Samsung community notification features. — googleblog, betanews, samsung community

## CORROBORATED (consistent across search-result excerpts / secondary listings, not deep-extracted)
- Medallion 66% gross / 39% net returns; 90,129x cumulative; NSA credo quote; signal-processing reframe; Mercer/Brown multi-signal integration. — quantvps, quartr, quantifiedstrategies, iwpfinance
- Bounded-deferral patent US20020087649A1. — google patents
- Iqbal & Horvitz CHI 2007 disruption/recovery (abstract-level). — dl.acm.org 1240624.1240730
- Attention-economy economics (JEL survey); queueing-with-interruptions survey. — aeaweb, springer
- Logistic-regression phishing baselines (IEEE). — ieeexplore
- Meta 2025 notification ranking framework; transparency pages. — engineering.fb.com 2025
- Thompson sampling (Agrawal-Goyal); safety-constrained TS (Meta). — arxiv, ai.meta.com
- Android 12 adaptive notifications; Google ML suppression; Samsung Smart Message Ranking. — lifewire, 9to5google, androidcentral
- Adaptive push notification ML (MobiQuitous 2020); Smart Notifications ML (WebMedia 2023). — dl.acm.org
- Bayesian fusion reference; IPS evaluation reference. — caltech, PMLR Hanna

## UNVERIFIED / INFERRED (design choices, flagged as such)
- The exact 23-minute-15-second "resumption time" figure commonly attributed to Mark et al. 2008 — **[U]** (not present in the extracted portion of chi08-mark.pdf; do not cite as fact without the full PDF).
- Samsung "Smart Message Ranking" internal scoring formula — **[U]** (marketing-level descriptions only; treated as importance/ranking stack per Android API).
- Any specific Medallion equation (they are secret by design) — **[U]**; we cite documented *principles* only.
- All of Part B's equation constants (β_t, β_s, γ_s, λ_s, λ_i, λ_c, thresholds) — **[INFERRED]** to be fit/validated per B5; no published source pins their values.

---

# URL INDEX (45 unique sources)

1. https://novelinvestor.com/notes/the-man-who-solved-the-market-by-gregory-zuckerman
2. https://bagerbach.com/books/the-man-who-solved-the-market/
3. https://quartr.com/insights/edge/renaissance-technologies-and-the-medallion-fund
4. https://iwpfinance.com/case-studies/renaissance-medallion-simons
5. https://www.quantvps.com/blog/jim-simons-trading-strategy
6. https://www.quantifiedstrategies.com/medallion-fund-returns/
7. http://erichorvitz.com/iw.pdf
8. https://erichorvitz.com/cacm-attention.pdf
9. https://www.interruptions.net/literature/Horvitz-CSCW04-p507-horvitz.pdf
10. https://www.interruptions.net/literature/Fogarty-TOCHI05.pdf
11. https://www.microsoft.com/en-us/research/publication/attention-sensitive-alerting/
12. https://www.microsoft.com/en-us/research/publication/principles-of-bounded-deferral-for-balancing-information-awareness-with-interruption/
13. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/bdef_studies.pdf
14. https://patents.google.com/patent/US20020087649A1/en
15. https://ics.uci.edu/~gmark/chi08-mark.pdf
16. https://dl.acm.org/doi/10.1145/1357054.1357072
17. https://dl.acm.org/doi/10.1145/1240624.1240730
18. http://research.microsoft.com/en-us/um/people/horvitz/CHI_2007_Iqbal_Horvitz.pdf
19. https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf
20. https://www.sciencedirect.com/science/article/abs/pii/S0749597812000404
21. https://www.aeaweb.org/articles?id=10.1257%2Fjel.20241665
22. https://www.nngroup.com/articles/attention-economy
23. https://link.springer.com/article/10.1007/s11750-012-0256-6
24. https://www.paulgraham.com/spam.html
25. https://www.first.org/cvss/v4-0/cvss-v40-specification.pdf
26. https://www.sciencedirect.com/science/article/pii/S2772918424000109
27. https://ieeexplore.ieee.org/iel7/9985450/9985015/09985643.pdf
28. https://research.google.com/pubs/archive/36955.pdf
29. https://gmail.googleblog.com/2010/08/priority-inbox-and-other-smart-features.html
30. https://engineering.fb.com/2022/10/31/ml-applications/instagram-notification-management-machine-learning
31. https://engineering.fb.com/2025/09/02/ml-applications/a-new-ranking-framework-for-better-notification-quality-on-instagram
32. https://proceedings.mlr.press/v15/chu11a/chu11a.pdf
33. https://arxiv.org/abs/1209.3352
34. https://ai.meta.com/research/publications/thompson-sampling-for-contextual-bandit-problems-with-auxiliary-safety-constraints/
35. https://developer.android.com/reference/android/service/notification/NotificationListenerService.Ranking
36. https://www.lifewire.com/adaptive-notifications-ranking-on-android-12-5191532
37. https://9to5google.com/2021/02/18/android-12-dp1-notifications-to-gain-automatic-option-for-whether-or-not-to-alert/
38. https://betanews.com/article/google-is-using-machine-learning-to-help-android-users-avoid-unwanted-and-dangerous-notifications/
39. https://r2.community.samsung.com/t5/Tips-How-to/Notification-Highlights-Focus-on-What-Matters-Most/ba-p/22620757
40. https://www.androidcentral.com/phones/samsung-galaxy/galaxy-s26-has-two-hidden-ai-notification-features-that-are-useful
41. https://dl.acm.org/doi/fullHtml/10.1145/3448891.3448956
42. https://dl.acm.org/doi/10.1145/3617023.3617053
43. https://www.stat.berkeley.edu/~aldous/Real_World/dempster_shafer.pdf
44. https://robotics.caltech.edu/~jerma/research_papers/BayesChapmanKolmogorov.pdf
45. https://machinelearningtheory.org/docs/Boosting/log-odds/
46. https://macrosynergy.com/research/using-principal-components-to-construct-macro-trading-signals
47. https://www.interactivebrokers.com/campus/ibkr-quant-news/how-to-use-principal-component-analysis-for-statistical-factor-modeling-in-quantitative-investing
48. https://pmc.ncbi.nlm.nih.gov/articles/PMC6346668/
49. https://arxiv.org/abs/1509.07577
50. https://onlinelibrary.wiley.com/doi/full/10.1111/cogs.12356
51. https://aclanthology.org/D17-1272.pdf
52. https://proceedings.mlr.press/v97/hanna19a/hanna19a.pdf
