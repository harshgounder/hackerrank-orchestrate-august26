# A Safety-Constrained Mathematical Router for WhatsApp

## Executive Summary

- **Utility Before Importance**: Horvitz models alerting as the expected cost of interrupting now versus the expected cost of delayed information, while Iqbal shows why natural task breakpoints matter -> choose notify, digest, or mute by action-specific expected utility, not by a single importance score ([executive_summary[0]] [13]; [executive_summary[1]] [11]).
- **Personal Models With Shared Priors**: Gmail Priority Inbox predicts whether the particular user will act on a message, using per-user models and population information for sparse-history cases -> learn personal engagement, sender, and interruption parameters while shrinking them toward global priors ([executive_summary[2]] [16]).
- **Safety Constrains Engagement**: Bayesian spam filters and malicious-URL classifiers combine weak lexical, identity, and behavioral cues, but an engagement objective can reward an effective scam -> put a deterministic high-risk notify veto outside the learned engagement ranker ([executive_summary[3]] [79]; [executive_summary[4]] [80]).
- **Causal Lift Beats Click Probability**: Meta's notification filtering estimates the incremental probability of activity caused by sending, rather than merely predicting clicks -> train the router on action lift and user value where experiments permit, not raw click-through rate ([executive_summary[5]] [62]).
- **Correlated Evidence Is the Main Fusion Hazard**: Naive Bayes and Dempster's rule can become overconfident when text, OCR, URL, image, and voice features repeat the same evidence -> use a learned covariance or latent-factor layer before probability fusion ([executive_summary[6]] [32]; [executive_summary[7]] [116]).
- **No-Op Is Censored Evidence, Not a Fabricated Label**: A zero reward for the chosen route is useful policy feedback, but it does not reveal the reward of routes not taken or prove that the message was unwanted -> combine survival likelihoods for elapsed non-response with propensity-aware off-policy learning ([executive_summary[8]] [26]; [executive_summary[9]] [135]).
- **Wrong Predictions Produce Gradient**: For cross-entropy, `dL/dz = p - y`, so a confident error produces a large correction; proper scores also make honest probabilities optimal -> retain wrong notify and observed wrong mute outcomes as weighted training events, while never inventing missing counterfactuals ([executive_summary[10]] [73]).
- **Medallion Is Inspiration, Not a Reproducible Formula**: Public accounts support systematic modeling, unusually intensive historical-data cleaning, and exploitation of weak statistical regularities, but no public source discloses Medallion's signal-fusion equation -> borrow the research discipline, not purported proprietary equations ([executive_summary[11]] [52]; [executive_summary[12]] [51]).
- **The Recommended Core Is Hybrid**: Use calibrated probabilistic models for message type, scam, engagement, and interruption; explicit interaction equations for trust, urgency, promotion tolerance, and fatigue; a hard safety and DND mask; then a three-action utility optimizer -> this preserves learning flexibility without allowing engagement to override safety or user controls.

## 36 Verified Findings: What Prior Systems Actually Did

The table distinguishes documented equations from transferable interpretation. An equation marked "proposed later" is not attributed to the cited system.

### Medallion, interruption, urgency, and attention

| # | Verified finding | Mathematical content and boundary |
|---:|---|---|
| 1 | Renaissance is publicly documented as a systematic, mathematical trading organization, but Medallion's production equations remain proprietary ([36_verified_findings_what_prior_systems_actually_did[0]] [52]). | There is no defensible public "Medallion equation" to copy. |
| 2 | Published accounts describe Sandor Straus reconciling historical prices against exchange yearbooks, newspapers, and other sources ([36_verified_findings_what_prior_systems_actually_did[1]] [51]). | Data errors were investigated and normalized rather than automatically discarded. Exact transforms are not public. |
| 3 | Simons describes searching data for statistically persistent anomalies rather than beginning with a market narrative ([36_verified_findings_what_prior_systems_actually_did[0]] [52]). | The transferable principle is hypothesis generation from quantified residual structure. |
| 4 | Claims that Medallion used a particular linear/nonlinear ensemble, "hundreds" of signals, or a formal rule that every wrong prediction is signal are not supported by a disclosed specification. | Treat these as folklore unless tied to a primary source. Error-driven learning is supported independently by proper loss and online-learning mathematics below. |
| 5 | Horvitz defines expected interruption cost by marginalizing over uncertain attention states ([36_verified_findings_what_prior_systems_actually_did[2]] [13]). | `ECI(a,E) = sum_c P(c | E) C_int(a,c)`, where `c` is an attentional state and `E` is observed context. |
| 6 | Attention-sensitive alerting compares the value of informing now with interruption cost and the cost of delaying the alert ([36_verified_findings_what_prior_systems_actually_did[3]] [14]). | Alert when expected net value now exceeds the best deferral alternative. |
| 7 | Bounded deferral delays an alert to a better interruption point but imposes a maximum wait so urgent information cannot remain queued indefinitely ([36_verified_findings_what_prior_systems_actually_did[4]] [42]). | This is an optimal-stopping problem with a deadline or deferral cap, not unrestricted batching. |
| 8 | Oasis links notification delivery to coarse, medium, and fine breakpoints in goal-directed tasks ([36_verified_findings_what_prior_systems_actually_did[5]] [11]). | It estimates the probability of reaching a suitable breakpoint within a deferral interval. |
| 9 | Iqbal's notification-management experiments compare immediate, scheduled, and breakpoint-aware policies using task and user outcomes ([36_verified_findings_what_prior_systems_actually_did[6]] [12]). | Breakpoint prediction changes the interruption-cost term; it does not make message value irrelevant. |
| 10 | Fogarty and colleagues use observable activity and environmental features to estimate human interruptibility ([36_verified_findings_what_prior_systems_actually_did[7]] [112]). | Interruptibility is a conditional prediction under uncertainty, not a fixed user trait. |
| 11 | Prospect theory represents outcomes relative to a reference point, with a steeper value response to losses than gains ([36_verified_findings_what_prior_systems_actually_did[8]] [49]). | `V = sum_i pi(p_i) v(x_i)`; `v` is reference-dependent and `pi` is a decision weight rather than an objective probability. |
| 12 | Prospect theory reports certainty and probability-weighting effects, so perceived urgency need not be linear in objective deadline probability ([36_verified_findings_what_prior_systems_actually_did[8]] [49]). | The router may use a fitted weighting function, but must calibrate objective scam and safety probabilities separately. |
| 13 | Rational inattention models attention as a scarce information channel with an information-processing constraint ([36_verified_findings_what_prior_systems_actually_did[9]] [126]). | A common form is `I(state;signal) <= capacity`; attention has an opportunity cost. |
| 14 | Deadline urgency and queueing are best expressed as increasing delay loss plus a bounded service policy. | This is a synthesis of Horvitz's delay cost and bounded deferral, not a claim that prospect theory or queueing alone supplies a notification-routing formula. |

### Spam, scam, trust, and threat scoring

| # | Verified finding | Mathematical content and boundary |
|---:|---|---|
| 15 | Graham estimates a spam probability for each informative token from its frequency in personal spam and non-spam corpora ([36_verified_findings_what_prior_systems_actually_did[10]] [79]). | Token evidence is user-adaptive; Graham also biases estimates to reduce costly false positives. |
| 16 | Graham combines selected token probabilities using products of probabilities and complements ([36_verified_findings_what_prior_systems_actually_did[10]] [79]). | `P_spam = prod_i p_i / (prod_i p_i + prod_i (1-p_i))`. Correlated words can violate the independence intuition behind this aggregation. |
| 17 | Ma et al. classify malicious URLs with lexical and host-based features using naive Bayes, logistic regression, and online learning ([36_verified_findings_what_prior_systems_actually_did[11]] [80]). | `P(y|x) proportional P(y) prod_j P(x_j|y)` for naive Bayes; `P(y=1|x)=sigmoid(w^T x)` for logistic regression. |
| 18 | The Beyond Blacklists abstract reports approximately 95%-99% accuracy across its evaluated classifiers with modest false-positive rates ([36_verified_findings_what_prior_systems_actually_did[12]] [78]). | Accuracy on the paper's distribution does not establish calibration or present-day WhatsApp performance. |
| 19 | CVSS v4 combines Base, Threat, Environmental, and Supplemental metrics, with scoring based on metric combinations and macrovector lookup/interpolation rather than one short weighted-sum formula ([36_verified_findings_what_prior_systems_actually_did[13]] [36]). | Provider Urgency is supplemental. CVSS is an analogy for structured evidence, not a probability that a WhatsApp message is a scam. |
| 20 | EigenTrust converts signed interaction histories into normalized local trust and propagates them through a trust network ([36_verified_findings_what_prior_systems_actually_did[14]] [87]). | `s_ij = sat_ij - unsat_ij`; `c_ij = max(s_ij,0)/sum_k max(s_ik,0)`; damped global trust satisfies `t = (1-a) C^T t + a p`. |

### Engagement, causal delivery, and bandits

| # | Verified finding | Mathematical content and boundary |
|---:|---|---|
| 21 | Gmail Priority Inbox ranks mail by the probability that the user will perform an action on it ([36_verified_findings_what_prior_systems_actually_did[15]] [16]). | The target is behavior conditional on user and message, not an objective universal importance label. |
| 22 | Priority Inbox uses logistic regression over message, sender, and user-interaction features ([36_verified_findings_what_prior_systems_actually_did[15]] [16]). | `P(act|u,m)=sigmoid(w_u^T x_um)`. |
| 23 | Gmail combines personalization with general information to cope with sparse histories and updates models frequently ([36_verified_findings_what_prior_systems_actually_did[15]] [16]). | This supports hierarchical shrinkage or global-to-personal transfer for new users. |
| 24 | Meta's Instagram notification system models incremental value as the difference in activity probability under sending versus dropping a notification ([36_verified_findings_what_prior_systems_actually_did[16]] [62]). | `uplift_i = P(active_i | do(send)) - P(active_i | do(drop))`. This is causally stronger than CTR when treatment effects are identifiable. |
| 25 | No authoritative Google or Android publication was located for a system named "Android Smart Message Ranking" or "ASMR" with disclosed on-device ranking math. | Do not cite ASMR as established. Android does expose notification importance, ranking, channels, and DND-related controls through platform APIs ([36_verified_findings_what_prior_systems_actually_did[17]] [131]). |
| 26 | LinUCB assumes an arm's expected payoff is linear in context and adds an uncertainty bonus ([36_verified_findings_what_prior_systems_actually_did[18]] [125]). | `score_a = x^T theta_hat_a + alpha sqrt(x^T A_a^-1 x)`; choose the largest safe score. |
| 27 | Linear Thompson sampling samples a plausible parameter from the posterior and acts greedily under that sample ([36_verified_findings_what_prior_systems_actually_did[19]] [82]). | `theta_tilde ~ N(theta_hat, v^2 B^-1)` and `a = argmax_a x_a^T theta_tilde`. Randomization naturally trades exploration against exploitation. |
| 28 | Logged-bandit evaluation requires propensities because the reward is observed only for the action actually taken ([36_verified_findings_what_prior_systems_actually_did[20]] [26]). | IPS weights observations by `pi(a_i|x_i)/mu(a_i|x_i)`; clipping or variance control is needed when logging propensity `mu` is small. |

### Fusion, interrelation, errors, and negative evidence

| # | Verified finding | Mathematical content and boundary |
|---:|---|---|
| 29 | Dempster-Shafer theory assigns mass to sets of hypotheses, preserving explicit ignorance rather than forcing all mass onto singletons ([36_verified_findings_what_prior_systems_actually_did[21]] [32]). | `Bel(A)=sum_{B subseteq A}m(B)` and `Pl(A)=1-Bel(not A)`. |
| 30 | Dempster's normalized combination removes conflicting mass through `1-K` ([36_verified_findings_what_prior_systems_actually_did[21]] [32]). | `m12(A)=sum_{B intersect C=A}m1(B)m2(C)/(1-K)`, where `K=sum_{B intersect C=empty}m1(B)m2(C)`. High conflict or dependent sources can make this unstable or misleading. |
| 31 | Under conditional independence, Bayesian evidence adds in log-odds space. | `logit P(y|e_1,...,e_q)=logit P(y)+sum_q log[P(e_q|y)/P(e_q|not y)]`. Repeated or correlated evidence invalidates the simple sum, as the naive-Bayes limitation in [36_verified_findings_what_prior_systems_actually_did[11]] [80] illustrates. |
| 32 | PCA diagonalizes a covariance or correlation matrix and orders directions by explained variance ([36_verified_findings_what_prior_systems_actually_did[22]] [116]). | `S v_k = lambda_k v_k`; components `z_k=v_k^T(x-mean(x))` expose shared variation but are not automatically causal or interpretable. |
| 33 | Factor models represent correlated observations through latent common causes plus residual noise. | `x = Lambda f + epsilon`, so `Cov(x)=Lambda Cov(f)Lambda^T+Psi`. This gives the router a way to avoid treating OCR text and caption text as independent evidence. |
| 34 | Copulas separate marginal feature distributions from dependence: `F(x_1,...,x_d)=C(F_1(x_1),...,F_d(x_d))` (Nelsen). | A copula is useful when tail co-occurrence matters, but substantially increases estimation and calibration burden. |
| 35 | Mutual information measures dependence beyond linear correlation: `I(X;Y)=sum_xy p(x,y) log[p(x,y)/(p(x)p(y))]` (Cover and Thomas). | It can screen nonlinear relations, but finite-sample estimates are biased and do not establish causality. |
| 36 | Log score and Brier score are proper scoring rules, so expected score is optimized by reporting the true probability ([36_verified_findings_what_prior_systems_actually_did[23]] [73]). | Confident mistakes receive larger log-loss penalties. Right-censored non-response instead contributes a survival probability, not an invented class label ([36_verified_findings_what_prior_systems_actually_did[24]] [135]). |

**Decision-ready insight:** the evidence supports a hybrid of expected utility, calibrated classification, causal or propensity-aware feedback, and covariance-aware fusion. It does not support copying a secret Medallion formula, treating CVSS as scam probability, or claiming a documented ASMR model.

## Case Study 1: Horvitz and Iqbal Turn Interruptions Into Decisions

Horvitz's key move is to make interruption cost conditional on uncertain user state. Suppose context evidence `E` includes DND, current activity, recent device interaction, meeting state, and notification burst. The immediate cost is not a fixed penalty; it is `ECI(notify,E)=sum_c P(c|E)C_int(notify,c)`. The value of delivery must then be compared with both this cost and the cost of delayed awareness ([case_study_1_horvitz_and_iqbal_turn_interruptions_into_decisions[0]] [13]).

Iqbal and Bailey add temporal structure. Instead of choosing only "now" or "never," Oasis predicts when the user will reach a breakpoint in the current task, and bounded deferral prevents the search for a perfect breakpoint from becoming indefinite delay ([case_study_1_horvitz_and_iqbal_turn_interruptions_into_decisions[1]] [11]; [case_study_1_horvitz_and_iqbal_turn_interruptions_into_decisions[2]] [42]). This directly motivates the digest action: digest is not merely a low score, but delivery at the next estimated breakpoint subject to a message-specific maximum delay.

The design implication is precise: the router must estimate separate interruption and delay costs. A message can be valuable yet still belong in digest because the user is costly to interrupt now. Conversely, a low-engagement message can warrant notification if expected delay loss is sufficiently high and its safety evidence is strong.

## Case Study 2: Graham, Ma, and EigenTrust Separate Content From Identity

Graham's filter learns token evidence from each user's labeled mail. Its probability product demonstrates how many weak cues can jointly become decisive, but it also exposes the dependence problem: "password," "verify," and "account suspended" may all express one credential-pressure tactic rather than three independent facts ([case_study_2_graham_ma_and_eigentrust_separate_content_from_identity[0]] [79]). Ma et al. broaden the evidence to URL length, tokens, host properties, and other lexical or infrastructure features, comparing naive Bayes with discriminative and online classifiers ([case_study_2_graham_ma_and_eigentrust_separate_content_from_identity[1]] [80]).

EigenTrust addresses a different channel: behavioral identity. A sender with a history of satisfactory interactions earns a shrunk, propagated reputation, while pre-trusted anchors and damping limit pathological trust graphs ([case_study_2_graham_ma_and_eigentrust_separate_content_from_identity[2]] [87]). Content and identity must remain separate intermediate variables. Otherwise a verified account could nullify malicious content, or an unknown but benign sender could be treated as malicious solely because history is absent.

The router should therefore estimate `P(scam|content,identity,history)` but retain content-risk, identity-trust, and uncertainty as separate inputs to the action function. Verification raises trust; it does not set scam probability to zero. Credential pressure raises risk most strongly when paired with identity mismatch, a novel URL, or a request for secrets.

## Case Study 3: Gmail and Meta Reveal Two Different Engagement Targets

Gmail Priority Inbox predicts `P(user acts|user,message)`. Personal sender interactions, message properties, and general priors feed a logistic model that can be updated frequently ([case_study_3_gmail_and_meta_reveal_two_different_engagement_targets[0]] [16]). This is an appropriate target for estimating whether a user will open, reply, save, or dismiss a message under a specified route.

Meta's notification filtering asks a harder question: did sending cause additional activity? A high CTR message may have been opened later without a push, so Meta uses an incremental-value formulation comparing predicted activity under `do(send)` and `do(drop)` ([case_study_3_gmail_and_meta_reveal_two_different_engagement_targets[1]] [62]). The difference matters because a router optimized only for observed clicks preferentially sends messages to users who were likely to engage anyway.

The implementation should begin with route-conditional engagement probabilities, then estimate causal lift only where randomized or sufficiently overlapped logs support it. LinUCB or Thompson sampling can explore timing or digest composition, but exploration must be restricted to actions that already pass scam, DND, and policy constraints ([case_study_3_gmail_and_meta_reveal_two_different_engagement_targets[2]] [125]; [case_study_3_gmail_and_meta_reveal_two_different_engagement_targets[3]] [82]).

## Quantization: Every Construct Becomes Bounded and Auditable

Let `clip(z)=min(1,max(0,z))`, `sigmoid(z)=1/(1+exp(-z))`, and `logit(p)=log(p/(1-p))`. Every uncertain scalar is stored as a triple `(x_j,o_j,r_j)`: value `x_j in [0,1]`, observation mask `o_j in {0,1}`, and reliability `r_j in [0,1]`. If genuinely unknown, set `x_j=0.5`, `o_j=0`; do not encode unknown as safe. For history with `n` usable observations, use `r_j=n/(n+kappa_j)`, where `kappa_j>0` is a proposed validation-tuned shrinkage constant.

| Construct | Proposed bounded equation | Why this scale |
|---|---|---|
| Raw deadline urgency `U0` | `U_dead=q_D exp(-max(D-t,0)/tau_D)+(1-q_D)0.5`; combine with a calibrated urgency-cue model as `U0=sigmoid(b_U+w_U^T z_U)` | Exponential time-to-deadline is monotone and bounded; `q_D` carries deadline-extraction confidence. Prospect weighting is applied later, not hidden here ([quantization_every_construct_becomes_bounded_and_auditable[0]] [49]). |
| Trust `T` | Sender-history prior `T_hist=(a_T+n_good)/(a_T+b_T+n_good+n_bad)`; final `T=cal_T(sigmoid(w_T^T z_T))` | A probability scale is interpretable; the beta prior prevents extreme trust from tiny histories. Network trust can add the damped EigenTrust value ([quantization_every_construct_becomes_bounded_and_auditable[1]] [87]). |
| Reciprocity `R` | `R=(a_R+sum_i d_i reply_i)/(a_R+b_R+sum_i d_i inbound_i)`, `d_i=exp(-(t-t_i)/tau_R)` | Measures recent probability of reciprocal response while shrinking sparse histories. |
| Interruption cost state `I` | `I=cal_I(sigmoid(w_I^T[activity,focus,DND,time,burst]))` | Interpreted as probability of a high-cost interruption state, following conditional interruptibility modeling ([quantization_every_construct_becomes_bounded_and_auditable[2]] [112]). |
| Scam risk `S` | `S=cal_S(sigmoid(b_S+w_S^T z_S+z_S^T M_S z_S))` | Probability scale supports thresholds and calibration; `M_S` captures selected interactions such as pressure x domain mismatch ([quantization_every_construct_becomes_bounded_and_auditable[3]] [80]). |
| Credential pressure `C` | For calibrated cue probabilities `c_k`, `C=1-prod_k(1-c_k)` followed by calibration | Bounded noisy-OR captures multiple routes to pressure. Correlated cues are grouped before this step. |
| Promo-ness `P` | `P=P(type=promotion|m)=softmax(g(m))_promo` | A class probability is more useful than an arbitrary keyword count. |
| Verified identity `V` | `V in {0,1}` plus observation mask | Verification is categorical evidence, not a guarantee of benign content. |
| Domain match `D_match` | `1` exact approved match, `0` mismatch, `0.5` unknown/not applicable, plus mask | Separates mismatch from missingness. Similar-looking domains stay in lexical risk features. |
| Relationship code `Rel` | One-hot vector for contact, recent correspondent, group peer, business, unknown, and blocked | One-hot coding avoids claiming a false ordinal distance between relationship types. |
| Sender history `H_s` | `H_s=(a_H+n_positive)/(a_H+b_H+n_positive+n_negative)` | Beta-binomial shrinkage yields bounded personal evidence. Preserve counts and reliability. |
| Time of day | `h_sin=(1+sin(2 pi hour/24))/2`; `h_cos=(1+cos(2 pi hour/24))/2` | Two bounded cyclic coordinates avoid a discontinuity between 23:59 and 00:00. |
| DND `Z_DND` | `Z_DND in {0,1}`, with a separate allowlist bit | A user control belongs in the feasibility mask, not only as a soft model feature. Android exposes notification and DND controls ([quantization_every_construct_becomes_bounded_and_auditable[4]] [131]). |
| Burst `B` | `B=clip(log(1+N_w)/log(1+B_cap))` | Log scaling prevents one extreme burst from dominating while preserving monotonic load. `B_cap` is proposed and validation-tuned. |
| Engagement history `E_a` | `E_a=(a_E+n_success,a)/(a_E+b_E+n_exposed,a)` for each route `a`; optionally decay counts | Action-specific rates avoid confusing "the user likes this sender" with "notify is the best route" ([quantization_every_construct_becomes_bounded_and_auditable[5]] [16]). |

The same treatment applies to modality confidence. Text, OCR, image, audio transcript, acoustic urgency, URL, and identity each carry an observation mask and reliability. Missing audio is not evidence that a voice note is safe; it is uncertainty.

**Decision-ready insight:** probability-like variables, explicit missingness, and prior shrinkage make the feature system calibratable. Raw ordinal scores such as 1-10 should be avoided unless their empirical meaning is separately calibrated.

## One Interrelated System of Equations

### 1. Covariance-aware multimodal evidence

Let each modality `q` emit calibrated logits `l_q` and reliability `rho_q`. Before fusing, model shared variation:

```text
l = mu + Lambda f + epsilon
f ~ N(0,I),  epsilon ~ N(0,Psi)
Sigma = Lambda Lambda^T + Psi
f_hat = (I + Lambda^T Psi^-1 Lambda)^-1 Lambda^T Psi^-1(l-mu)
```

This factor layer prevents OCR text, image captions, and message text from being counted as independent repetitions. PCA can initialize `Lambda`, while supervised training should optimize downstream log loss ([one_interrelated_system_of_equations[0]] [116]). If dependence is weak and verified, a simpler reliability-weighted log-odds pool is:

```text
L_y = logit(prior_y) + sum_q rho_q w_q (l_q-logit(prior_y))
p_y = sigmoid(L_y)
```

Learn `w_q`; do not set every `w_q=1` unless conditional independence is defensible. Dempster-Shafer belief intervals may be retained for diagnostic ignorance, but high-conflict normalization should not control safety routing by itself ([one_interrelated_system_of_equations[1]] [32]).

### 2. Prospect-weighted urgency, trust, and scam suppression

Let `q_loss` be the calibrated probability that delay causes a material loss and `L(delta)` the predicted loss magnitude after delay `delta`. Define a proposed prospect weighting function:

```text
w_gamma(p) = p^gamma / (p^gamma + (1-p)^gamma)^(1/gamma)
v_loss(L) = lambda_loss L^alpha
U_psy(delta) = clip(w_gamma(q_loss) v_loss(L(delta))/L_scale)
```

Estimate `alpha`, `gamma`, and `lambda_loss` per population and partially personalize them. These are proposed mappings inspired by prospect theory; they are not claimed as a WhatsApp result ([one_interrelated_system_of_equations[2]] [49]). Preserve the objective `q_loss` alongside `U_psy`; perceived urgency must never alter the calibrated scam probability.

Trust and scam risk modify actionable urgency:

```text
U_eff(delta) = U_psy(delta)
               x [epsilon_T + (1-epsilon_T)T]
               x (1-S)^gamma_S
```

The floor `epsilon_T>0` prevents an unknown sender from automatically losing all legitimate urgency. High scam probability suppresses claimed urgency because credential-pressure scams deliberately manufacture urgency. Safety is still enforced by the hard mask below; this interaction alone is insufficient.

### 3. Promotion tolerance, fatigue, and interruption cost

Define recent notification fatigue:

```text
F_u(t) = 1 - exp(-sum_{i:a_i=notify} exp(-(t-t_i)/tau_F))
Tol_promo = sigmoid(b_P + b_E E_promo + b_R R - b_F F_u)
PromoBurden = P x (1-Tol_promo)
```

Thus engagement history changes promotional tolerance rather than pretending that all prior engagement means every promotion is valuable. Burst enters both fatigue and the context model.

For attentional states `c`, estimate:

```text
ECI_notify = sum_c P(c|context_u,t) C_int(notify,c)
ECI_digest = C_batch x P(user interrupted by digest window)
ECI_mute = 0
```

For each action, define delivery delays `delta_notify=0`, `delta_digest` as the next predicted breakpoint capped by `Delta_max(m)`, and `delta_mute=H`, a task horizon. The expected delay cost is:

```text
C_delay(a) = E[L(delta_a)-L(0) | x]
```

This is the Horvitz value-versus-interruption tradeoff plus bounded deferral ([one_interrelated_system_of_equations[3]] [13]; [one_interrelated_system_of_equations[4]] [42]).

### 4. Message type and action utility

Use a shared representation `h_um` and a calibrated softmax for the proposed taxonomy:

```text
K = {personal, work_service, transactional, promotion, suspicious}
q_k = exp(g_k^T h_um/T_type) / sum_j exp(g_j^T h_um/T_type)
type_hat = argmax_k q_k
```

The type-temperature `T_type` is fitted on validation data. For each action `a`, predict route-conditional engagement `p_eng(a|u,m,c)` and, where supported, causal lift `uplift(a)`.

```text
Value_m = sum_k q_k V_u,k
ScamCost(a) = lambda_s S x exposure(a)
FatigueCost(a) = lambda_f F_u x 1[a=notify]
PromoCost(a) = lambda_p PromoBurden x exposure(a)

Q(a) = p_eng(a|x) Value_m
       + lambda_up uplift(a)
       - ECI(a)
       - C_delay(a)
       - ScamCost(a)
       - FatigueCost(a)
       - PromoCost(a)
```

`V_u,k` is a learned, bounded user value for each type, regularized toward a global prior. Engagement is only one component; otherwise a compelling scam could win.

### 5. Safety mask, policy, and confidence

Let an ensemble provide scam mean `S_bar` and epistemic standard deviation `sd_S`. Define a conservative bound `S_U=clip(S_bar+zeta sd_S)`. All thresholds below are proposed policy parameters and must be chosen from validation and risk review.

```text
A_feasible = {notify,digest,mute}
if Z_DND=1 and allowlisted_emergency=0: remove notify
if S_U >= tau_block: remove notify
if S_bar >= tau_mute and scam confidence is adequate: A_feasible={mute}
if credential_pressure=1 and identity_mismatch=1 and S_U>=tau_pressure:
    remove notify
```

The first two rules make DND and detected high scam risk non-negotiable. "Never notify scam" can only be guaranteed relative to the detector and policy rule, not for undetected scams.

Calibrate the action distribution with temperature `T_action`:

```text
pi(a|x) = exp(Q(a)/T_action) / sum_{b in A_feasible} exp(Q(b)/T_action)
a_star = argmax_{a in A_feasible} Q(a)
H_pi = -sum_a pi(a|x) log pi(a|x)
Conf = [1-H_pi/log(|A_feasible|)]
       x exp(-Var_ensemble(Q)/sigma_Q^2)
       x mean_j r_j
```

If `Conf<tau_conf` and digest is feasible, choose digest as the reversible default. Output `(a_star,type_hat,Conf,q_type,S_bar,S_U,reason_codes)`. Confidence should subsequently be calibrated against decision correctness with held-out temporal data; entropy alone is not calibration.

**Decision-ready insight:** the interrelations occur before decision optimization, but the model preserves raw and calibrated intermediate probabilities. This makes it possible to audit whether trust suppressed urgency, scam risk vetoed notify, or interruption cost moved a message into digest.

## Learning Objective and the Negative-Information Principle

### Multi-task predictive loss

For engagement label `y_e`, scam label `y_s`, and type one-hot vector `y_k`, use:

```text
L_eng = -[y_e log p_e + (1-y_e)log(1-p_e)]
L_scam = -[c_FN y_s log S + c_FP(1-y_s)log(1-S)]
L_type = -sum_k y_k log q_k
L_Brier = (p_e-y_e)^2 + (S-y_s)^2 + sum_k(q_k-y_k)^2
```

Choose `c_FN >> c_FP` when a missed scam is more costly, but report both false-negative and false-positive behavior. Log and Brier scores are proper; Brier also gives an interpretable calibration-sensitive error ([learning_objective_and_the_negative_information_principle[0]] [73]).

### Censored non-response

Let `T` be time from actual exposure to engagement, `delta=1` if engagement is observed, and `delta=0` if observation ends first. With hazard `h(t|x)` and survival `Surv(t|x)`:

```text
L_surv = -delta log h(T|x) - log Surv(T|x)
```

Equivalently, an observed event contributes density `f(T)` and a censored case contributes `Surv(T)`. As time passes without a response, the survival term changes the estimated response-time distribution. Absence is therefore information without being mislabeled as an explicit rejection ([learning_objective_and_the_negative_information_principle[1]] [135]).

Resolve the R7 tension with three states:

1. **Explicit outcome**: reply, open, dismiss, report, unmute, or correction supplies a direct label for the corresponding target.
2. **Exposed zero reward**: if delivery and exposure are known but no valued action occurs in the defined reward window, record policy reward `r=0`. This is informative about the chosen route, but it is not automatically a scam, dislike, or sender-trust label.
3. **Unknown exposure or unfinished window**: treat the observation as censored. Do not set `y=0` merely because no event appears in the log.

A prediction error drives learning because, for logistic cross-entropy, `dL/dz=p-y`. A confident wrong prediction has a large residual. This is the defensible mathematical version of "wrong predictions are information"; it should not be falsely attributed as a published Medallion equation.

### Off-policy action value and wrong mutes

For logged action `a_i`, logging propensity `mu_i=mu(a_i|x_i)`, observed reward `r_i`, and reward model `q_hat(x,a)`, use a doubly robust estimate:

```text
J_DR(pi) = (1/n) sum_i [
    sum_a pi(a|x_i) q_hat(x_i,a)
    + pi(a_i|x_i)/mu_i x (r_i-q_hat(x_i,a_i))
]
```

This combines a model estimate for every action with an inverse-propensity correction for the action actually observed ([learning_objective_and_the_negative_information_principle[2]] [26]). Clip or regularize extreme weights and report effective sample size.

A wrong mute is observable only if a later event reveals it, such as the user opening the muted thread quickly, manually changing the route, searching for the sender, or labeling the message important. Without such a reveal, the counterfactual reward of notify is unknown. Safe exploration may randomize between digest times or between digest and notify only below the scam threshold and outside DND; it must never explore by notifying a high-risk scam.

### Full constrained objective

```text
min_Theta L_total =
    lambda_e L_eng
  + lambda_s L_scam
  + lambda_t L_type
  + lambda_surv L_surv
  + lambda_cal L_Brier
  - lambda_DR J_DR(pi)
  + lambda_int E_pi[ECI(a)]
  + lambda_delay E_pi[C_delay(a)]
  + lambda_reg ||Theta||_2^2
  + lambda_cov ||offdiag(Cov(residual_modalities))||_F^2

subject to:
  pi(notify|x)=0 whenever S_U>=tau_block
  pi(notify|x)=0 whenever DND=1 and allowlisted_emergency=0
  estimated scam false-negative risk <= epsilon_s with a confidence bound
  logging propensity mu(a|x)>0 for every action evaluated off-policy
```

The covariance penalty is diagnostic rather than a guarantee of independence. The hard constraints belong in serving code and in training-time policy simulation.

**Decision-ready insight:** `r=0` affects action value, censoring affects response-time belief, explicit negative labels affect classifiers, and only revealed outcomes affect wrong-mute learning. These signals are related but not interchangeable.

## Verification: Tests That Can Falsify the Design

| Test | Procedure | Required evidence before launch |
|---|---|---|
| Temporal replay | Train on earlier periods, calibrate on the next period, test on a strictly later period. Keep threads and senders within one split to prevent leakage. | Utility and safety improve over notify-all, mute-all, current-rule, and engagement-only baselines. |
| Calibration | Plot reliability curves for scam, engagement, type, and action confidence; report log loss, Brier score, ECE, and class-conditional calibration. | No high-confidence region with unacceptable empirical error. Temperature or isotonic calibration is fitted only on validation data. |
| Safety slice | Evaluate verified/unverified senders, new domains, credential requests, shortened URLs, forwarded media, OCR-only attacks, and voice transcripts. | The upper confidence bound on high-risk notify rate satisfies the proposed safety budget. |
| Relation ablation | Remove `trust x urgency`, `(1-S)^gamma_S`, engagement-based promotion tolerance, fatigue, factor fusion, and bounded deferral one at a time. | Each retained relation improves a preregistered metric or is removed. A relation is not kept merely because it sounds psychologically plausible. |
| Correlation stress | Duplicate a scam cue across text, OCR, caption, and transcript; then introduce contradictory modalities. | Fused confidence does not multiply merely because evidence was copied. Conflict lowers confidence or increases ignorance. |
| Off-policy replay | Compare IPS, self-normalized IPS, and doubly robust estimates; inspect weight tails and effective sample size. | Conclusions remain directionally stable under reasonable clipping and reward-model variants ([verification_tests_that_can_falsify_the_design[0]] [26]). |
| Wrong-mute audit | Sample muted messages with later reveals and adjudicate whether notify or digest would have been preferable. | False-mute cost and subgroup rates remain within proposed budgets; no unobserved case is counted as known counterfactual success. |
| Poisoning test | Inject proposed rates of mislabeled sender history, coordinated reciprocal interactions, copied benign text, and adversarial engagement. | Trust damping, robust training, and safety features prevent a small poisoned coalition from crossing notify thresholds. |
| Drift test | Replay new scam templates, seasonal promotions, changed relationship patterns, and new-user cohorts. | Calibration and selective risk are monitored; drift triggers fallback to digest or rules rather than confident extrapolation. |
| DND and bounded-delay test | Property-test every branch of the serving mask and every digest deadline. | No ordinary message notifies during DND; every deferred high-value message is delivered or re-evaluated by its cap. |
| Platform integration test | Verify that an OS-level route actually implements the modeled route. A prior Apple Community report indicates WhatsApp notifications may bypass Scheduled Summary (Apple Community). | Product behavior, not configuration intent, determines whether a test passes. Implement app-side digest/mute if the OS path is unreliable. |
| Bandit safety test | Explore only among feasible actions and compare LinUCB/Thompson results with a non-exploring baseline ([verification_tests_that_can_falsify_the_design[1]] [125]; [verification_tests_that_can_falsify_the_design[2]] [82]). | No exploration crosses scam or DND constraints; regret gains do not come from increased interruption harm. |

All numerical thresholds, windows, cost coefficients, and pass budgets are product proposals. They must be set before final evaluation, approved by safety and UX owners, and reported with uncertainty intervals rather than selected after viewing test results.

## Synthesis: Why the Hybrid Wins

| Approach | Mechanism | Scope | Main strength | Main failure mode | Router role |
|---|---|---|---|---|---|
| Medallion-inspired research discipline | Clean data, search residual structure, combine weak repeatable edges | Discovery and model iteration | Treats messy observations and errors as analyzable | Exact architecture is secret; folklore invites cargo culting | Process inspiration only |
| Horvitz/Iqbal interruption utility | Compare information value, interruption cost, delay cost, and breakpoints | Delivery timing | Makes digest and bounded deferral first-class decisions | Requires reliable user-state and loss estimates | Core action utility |
| Graham/Ma spam learning | Aggregate weak content and URL evidence | Scam probability | Adapts to new lexical patterns | Independence errors, adversarial drift, false positives | Calibrated safety model |
| EigenTrust | Propagate behavioral reputation with damping | Sender trust | Uses interaction history beyond message content | Sybil or collusion risk; unknown is not malicious | One bounded identity feature |
| Gmail personalization | Predict personal probability of action | Engagement | Handles heterogeneous user preferences | Engagement is not intrinsic value or causal lift | Route-conditional engagement model |
| Meta causal filtering | Estimate activity caused by send versus drop | Incremental delivery value | Avoids rewarding pushes for inevitable actions | Needs experiments or strong overlap assumptions | Uplift term where identifiable |
| LinUCB/Thompson | Explore context-dependent actions under uncertainty | Timing and content selection | Learns personalization online | Unsafe exploration and selective feedback | Safe-subspace exploration only |
| Dempster-Shafer/Bayes/factors | Fuse uncertainty and modality evidence | Multimodal inference | Represents weak, missing, and conflicting signals | Correlation can double count; high conflict destabilizes | Factor-aware probabilistic fusion |

The non-obvious tension is that urgency, engagement, and scam risk can all rise together. A credential scam is urgent, personalized, and likely to provoke action. Therefore a single learned relevance score is structurally unsafe. The router needs separate latent variables and asymmetric interactions: trust may increase actionable urgency, scam risk must decrease it, and a hard risk bound must still veto notify.

A second tension is between "all data is signal" and statistical restraint. Missing exposure, absent replies, copied multimodal cues, and wrong predictions all contain information, but not the same information. Survival analysis extracts timing evidence from non-response; IPS extracts chosen-action evidence under known propensities; covariance modeling discounts duplicated cues; proper losses convert prediction error into gradient. None licenses inventing a counterfactual label.

A third tension is between personalization and governance. Gmail-style per-user models improve relevance, but safety labels, DND, and platform behavior cannot be left to an opaque personal preference score. The recommended architecture therefore has three layers: calibrated perception, explicit interrelation and utility, and deterministic serving constraints. That separation provides the strongest combination of adaptability, auditability, and safety.

## References

1. *CVSS v3.1 Specification Document*. https://www.first.org/cvss/v3.1/specification-document
2. *Common Vulnerability Scoring System Version 4.0 FIRST - Improving Security Together https://www.first.org › cvss › v4.0*. https://www.first.org/cvss/v4.0
3. *Lexical feature based phishing URL detection using online learning*. https://dl.acm.org/doi/10.1145/1866423.1866434
4. *URL Classification Based on Lexical Features by Machine ...*. https://ieeexplore.ieee.org/document/10181514
5. *CVSS v3.1 Specification Document - FIRST*. https://www.first.org/cvss/v3-1/specification-document
6. *An attention economic perspective on the future of the ...*. https://www.sciencedirect.com/science/article/pii/S0016328723001477
7. *Loss Aversion in Sales: The Complete Psychology Guide ...*. https://www.sybill.ai/blogs/loss-aversion-in-sales
8. *Prospect theory*. https://en.wikipedia.org/wiki/Prospect_theory
9. *News in 2026: Attention Spans & Information Overload*. https://globalviewsworld.com/news-in-2026-2-7-second-attention-spans
10. *Queueing theory*. https://en.wikipedia.org/wiki/Queueing_theory
11. *A framework for linking notification delivery to the perceptual structure ...*. https://www.interruptions.net/literature/Iqbal-TOCHI10.pdf
12. *Effects of Intelligent Notification Management on Users and ...*. http://interruptions.net/literature/Iqbal-CHI08.pdf
13. *Attention-Sensitive Alerting* Eric Horvitz, Andy Jacobs, ...*. http://interruptions.net/literature/Horvitz-UAI99-attention-sensitive-alerting.pdf
14. *Attention-Sensitive Alerting - Microsoft Research*. http://microsoft.com/en-us/research/publication/attention-sensitive-alerting
15. *Balancing Awareness and Interruption: Bounded Deferral*. http://erichorvitz.com/bdef_studies.htm
16. *The Learning Behind Gmail Priority Inbox - Google Search*. https://research.google.com/pubs/archive/36955.pdf
17. *Push notification optimization is the ongoing process of ...*. https://www.zigpoll.com/content/how-can-we-use-adaptive-machine-learning-models-to-optimize-push-notification-timing-and-content-to-maximize-user-engagement-amid-rapidly-changing-consumer-behaviors
18. *The Learning Behind Gmail Priority Inbox*. https://storage.googleapis.com/gweb-research2023-media/pubtools/pdf/36955.pdf
19. *The Learning Behind Gmail Priority Inbox (pdf) : r ... - Reddit*. https://www.reddit.com/r/MachineLearning/comments/exc77/the_learning_behind_gmail_priority_inbox_pdf
20. *Thompson Sampling for Contextual Bandits with Linear Payoffs*. http://arxiv.org/abs/1209.3352
21. *Simons Foundation*. https://www.simonsfoundation.org/
22. *Renaissance Technologies*. http://en.wikipedia.org/wiki/Renaissance_Technologies
23. *The Medallion Method: How Jim Simons Used ML and AI to ...*. https://quantstrategy.io/blog/the-medallion-method-how-jim-simons-used-ml-and-ai-to
24. *Renaissance Technologies*. http://platform.tracxn.com/a/d/company/531abe83e4b0f7e16616d863/renaissance%20technologies#a:about
25. *Renaissance Technologies and The Medallion Fund - Quartr*. https://quartr.com/insights/edge/renaissance-technologies-and-the-medallion-fund
26. [[PDF] Batch Learning from Logged Bandit Feedback through ...](http://jmlr.org/papers/volume16/swaminathan15a/swaminathan15a.pdf)
27. *Proper Scoring Rules for Right-Censored Survival Data*. https://arxiv.org/abs/2606.06393
28. [Negative Likelihood Ratio [LR⁻] - Statistics By Jim](https://statisticsbyjim.com/glossary/negative-likelihood-ratio)
29. *Full article: Localizing Strictly Proper Scoring Rules*. https://www.tandfonline.com/doi/full/10.1080/01621459.2025.2576189
30. *Likelihood ratio vs Bayes Factor - Cross Validated*. https://stats.stackexchange.com/questions/27345/likelihood-ratio-vs-bayes-factor
31. *A new correlation belief function in Dempster-Shafer evidence ...*. https://www.nature.com/articles/s41598-023-34577-y
32. *Combination of Evidence in Dempster- Shafer Theory*. https://www.stat.berkeley.edu/~aldous/Real_World/dempster_shafer.pdf
33. *Dempster–Shafer theory - Wikipedia*. http://en.wikipedia.org/wiki/Dempster%E2%80%93Shafer_theory
34. *Multimodal transformer with adaptive modality weighting for ...*. https://dl.acm.org/doi/10.1016/j.neucom.2023.127181
35. *Dempster-Shafer Theory - an overview | ScienceDirect Topics*. https://www.sciencedirect.com/topics/computer-science/dempster-shafer-theory
36. *CVSS v4.0 Specification Document*. https://www.first.org/cvss/v4.0/specification-document
37. *Naive Bayes Classifier: Calculation of Prior, Likelihood ...*. https://medium.com/%40abhishek.km23/naive-bayes-classifier-calculation-of-prior-likelihood-evidence-posterior-74d7d27eec24
38. *Bayes' formula: a powerful but counterintuitive tool for medical ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC7808025
39. *Bayes' Formula*. https://prepnuggets.com/cfa-level-1-study-notes/quantitative-methods-study-notes/probability-concepts/bayes-formula
40. *Naive Bayes Classifiers*. https://www.geeksforgeeks.org/machine-learning/naive-bayes-classifiers
41. *Posterior Bayes Factors*. https://www.jstor.org/stable/2345730
42. [[PDF] Investigation of Notification Deferral Policies - Microsoft](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/bdef_studies.pdf)
43. *Horwitz Equation as Quality Benchmark In ISO/IEC 17025 ... - Bii*. https://bii.mx/documentos/horwitzCf11.pdf
44. *The Horwitz Ratio (HorRat): A Useful Index of Method ...*. https://www.feedhaccp.org/distance/elearning/LABQUALITY/readings_2019/horwitz.pdf
45. *The Science of Real Deadlines: Why Your Task Management ...*. https://paco-cantero.medium.com/the-science-of-real-deadlines-why-your-task-management-system-needs-the-due-date-deadline-d3c84b7ec33d
46. *A Rational Model of Task Priority | by Tom Gidden*. https://medium.com/%40gid/a-rational-model-of-task-priority-16789f50287d
47. *Rational inattention and information provision experiments*. https://www.ecb.europa.eu/press/research-publications/resbull/2025/html/ecb.rb250925~96f936edde.en.html
48. *Rational Inattention and Monetary Economics*. https://www.sciencedirect.com/science/article/abs/pii/B9780444532381000041
49. *The copyright to this article is held by the Econometric ...*. https://www.bridgestoexcellence.org/files/-kahneman/docs/publications/prospect_theory.pdf
50. *Jim Simons' Quantitative Trading Strategy | PDF - Scribd*. https://www.scribd.com/document/773587416/Jim-Simons-Strategy
51. *How Renaissance Technologies Solved the Market: Part 1 — Pipeline*. http://mleverything.substack.com/p/how-renaissance-technologies-solved-the-market-part-1-2814eb271dc3
52. *Jim Simons (full length interview) - Numberphile - YouTube*. https://www.youtube.com/watch?v=QNznD9hMEh0
53. *Jim Simons & the Medallion Fund: Quant Trading Story | Nurp*. https://nurp.com/algorithmic-trading-blog/jim-simons-medallion-fund-quantitative-trading
54. *The Man Who Solved the Market Quotes by Gregory Zuckerman*. https://www.goodreads.com/work/quotes/68288870-the-man-who-solved-the-market
55. *Smart Messages - Apps on Google Play*. https://play.google.com/store/apps/details?hl=en_US&id=com.messages.chat
56. *Try Google Messages. Keep what matters. - Android*. https://www.android.com/google-messages
57. *SmartWatch Notifications APK for Android Download - APKPure.com*. https://apkpure.com/smartwatch-notifications/com.lumaticsoft.smartwatchnotifications
58. *Notifications for Smart Launcher for Android - Free download*. https://notifications-for-smart-launcher.en.download.it/android
59. *Smart Watch app - BT Notifier APK for Android Download*. https://apkpure.com/smart-watch-app-bt-notifier/com.smartwatch.bluetooth.sync.notifications
60. *Engineering at Meta - Engineering at Meta Blog*. https://engineering.fb.com/
61. *Meta Research*. https://research.facebook.com/
62. *Improving Instagram notification management with machine ...*. https://engineering.fb.com/2022/10/31/ml-applications/instagram-notification-management-machine-learning
63. *Increase Your Push Notification CTR with Intelligent Delivery*. http://onesignal.com/blog/increase-open-rates-by-up-to-23-percent-with-intelligent-delivery
64. *The Learning Behind Gmail Priority Inbox - Google Research*. https://research.google/pubs/the-learning-behind-gmail-priority-inbox
65. *Priority Inbox - Gmail - Google*. https://mail.google.com/mail/help/intl/en/priority-inbox.html
66. *Priority Email System: Process Your Inbox Faster in 2026*. https://www.getmailbird.com/build-priority-email-system-process-inbox-faster
67. *Dempster's rule of combination*. https://www.sciencedirect.com/science/article/pii/S0888613X15001978
68. *Dempster–Shafer theory*. https://en.wikipedia.org/wiki/Dempster%E2%80%93Shafer_theory
69. [[PDF] Combining Multiple Hypotheses for Identifying Human Activities](https://publications.ri.cmu.edu/storage/publications/pub_files/pub4/seo_young_woo_2006_2/seo_young_woo_2006_2.pdf)
70. *Confidence-Weighted Fusion Strategy*. https://www.emergentmind.com/topics/confidence-weighted-fusion-strategy
71. *Scoring rule*. https://en.wikipedia.org/wiki/Scoring_rule
72. *Proper scoring rules for estimation and forecast evaluation*. https://arxiv.org/html/2504.01781v1
73. *Strictly Proper Scoring Rules, Prediction, and Estimation*. https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf
74. *Strictly Proper Scoring Rules, Prediction, and Estimation ResearchGate https://www.researchgate.net › publication*. https://www.researchgate.net/publication/4742807_Strictly_Proper_Scoring_Rules_Prediction_and_Estimation
75. *The Real Cost of Notification Overload (and How to Cut It)*. https://hypertask.ai/blog/real-cost-of-notification-overload
76. *(PDF) Implications of Rational Inattention - ResearchGate*. https://www.researchgate.net/publication/222512714_Implications_of_Rational_Inattention
77. *Interruption Cost Evaluation by Cognitive Workload and Task ...*. https://www.mdpi.com/2076-3417/8/10/1780
78. *Beyond blacklists: learning to detect malicious web sites from suspicious ...*. https://dl.acm.org/doi/10.1145/1557019.1557153
79. *A Plan for Spam - Paul Graham*. https://www.paulgraham.com/spam.html
80. *Learning to Detect Malicious Web Sites from Suspicious URLs*. https://cseweb.ucsd.edu/~jtma/papers/beyondbl-kdd2009.pdf
81. *A plan for spam - simonwillison.net*. https://simonwillison.net/2002/Aug/16/aPlanForSpam
82. *Thompson Sampling for Contextual Bandits with Linear Payo s*. https://proceedings.mlr.press/v28/agrawal13.pdf
83. *Thompson sampling for contextual bandits with linear payoffs*. https://dl.acm.org/doi/10.5555/3042817.3043073
84. *Thompson Sampling for Contextual Bandits with Linear Payoffs*. https://proceedings.mlr.press/v28/agrawal13.html
85. [[1209.3352] Thompson Sampling for Contextual Bandits with ...](https://arxiv.org/abs/1209.3352)
86. *Thompson Sampling for Contextual Bandits with Linear Payoffs*. https://arxiv.org/pdf/1209.3352
87. *The EigenTrust Algorithm for Reputation Management in P2P ...*. https://nlp.stanford.edu/pubs/eigentrust.pdf
88. *EigenTrust - Wikipedia*. https://en.wikipedia.org/wiki/EigenTrust
89. *The Eigentrust algorithm for reputation management in ...*. https://www.semanticscholar.org/paper/The-Eigentrust-algorithm-for-reputation-management-Kamvar-Schlosser/288368f9ac2595ed3ab66d5d2a8eb23abd39d9f4
90. *The Eigentrust algorithm for reputation management in ...*. https://dl.acm.org/doi/10.1145/775152.775242
91. *An EigenTrust-based Hybrid Trust Model in P2P File ...*. https://www.sciencedirect.com/science/article/pii/S1877050916318063
92. *A New Ranking Framework for Better Notification Quality on ...*. https://www.engineering.fyi/article/a-new-ranking-framework-for-better-notification-quality-on-instagram
93. *A New Ranking Framework for Better Notification Quality on ...*. https://engineering.fb.com/2025/09/02/ml-applications/a-new-ranking-framework-for-better-notification-quality-on-instagram
94. *Asmr 4K APK for Android - Download*. https://asmr-4k.en.softonic.com/android
95. *ASMR GOLD - Apps on Google Play*. https://play.google.com/store/apps/details?hl=en_US&id=com.shadeed.asmrgoo
96. *A New Ranking Framework for Better Notification Quality on ...*. https://code-dev.fb.com/2025/09/02/ml-applications/a-new-ranking-framework-for-better-notification-quality-on-instagram
97. *A New Diversity-Aware Ranking Framework for Better Instagram ...*. https://brainai.pro/news/en/2025/09/02/a-new-diversity-aware-ranking-framework-for-better-instagram-notification-qualit
98. *FusionLSTM-CNF: a confidence-calibrated multi-modal late ...*. https://www.nature.com/articles/s41598-026-43381-3
99. *Pooling local expert opinions for estimating mammal ...*. https://www.sciencedirect.com/science/article/abs/pii/S1617138104000470
100. *Calibrating Uncertainty Quantification of Multi-Modal LLMs ...*. https://arxiv.org/pdf/2505.03788
101. *Bayesian Sensor Fusion for Joint Vehicle Localization and ...*. https://www.merl.com/publications/docs/TR2023-074.pdf
102. *Managing Uncertainty in Multi-Sensor Fusion: Bayesian ...*. https://imerit.ai/resources/blog/managing-uncertainty-in-multi-sensor-fusion-bayesian-approaches-for-robust-object-detection-and-localization
103. *Brier Score vs Log Loss vs Calibration | MetricGate*. http://metricgate.com/blogs/brier-score-vs-log-loss-vs-calibration
104. *The Murphy Decomposition and the Calibration-Resolution ...*. https://arxiv.org/pdf/2005.01835
105. *Murphy’s Decomposition – Your Gateway to Data Mastery*. https://insightful-data-lab.com/2025/08/21/murphys-decomposition
106. *Decision-Making Under Selective Labels: Optimal Finite ... Proceedings of Machine Learning Research http://proceedings.mlr.press › ...*. http://proceedings.mlr.press/v139/wei21a/wei21a.pdf
107. *Notification fatigue: the silent productivity killer (and how ...*. https://www.meistertask.com/blog/notification-fatigue-the-productivity-killer-explained
108. *The Selective Labels Problem: Evaluating Algorithmic ... SIGKDD https://www.kdd.org › papers › view › the-...*. https://www.kdd.org/kdd2017/papers/view/the-selective-labels-problem-evaluating-algorithmic-predictions-in-the-pres
109. *Poisoning Attacks to Graph-Based Recommender Systems*. https://dl.acm.org/doi/10.1145/3274694.3274706
110. *How to Reduce Notification Fatigue: 7 Proven Product Strategies - Courier*. https://www.courier.com/blog/how-to-reduce-notification-fatigue-7-proven-product-strategies-for-saas
111. *Predicting Human Interruptibility with Sensors*. https://homes.cs.washington.edu/~jfogarty/publications/tochi2005.pdf
112. [[PDF] Predicting Human Interruptibility with Sensors](https://interruptions.net/literature/Fogarty-TOCHI05.pdf)
113. *Predicting human interruptibility with sensors - ACM Digital Library*. https://dl.acm.org/doi/10.1145/1057237.1057243
114. *Predicting Human Interruptibility with Sensors: A Wizard of Oz ...*. https://www.cs.cmu.edu/~kiesler/publications/2003pdfs/2003_Predicting-human-Oz.pdf
115. [[PDF] Constructing and Evaluating Sensor-Based Statistical Models of ...](https://homes.cs.washington.edu/~jfogarty/publications/workshop-uist2004dc.pdf)
116. *Principal Component Analysis, Second Edition*. http://cda.psych.uiuc.edu/statistical_learning_course/Jolliffe%20I.%20Principal%20Component%20Analysis%20%282ed.%2C%20Springer%2C%202002%29%28518s%29_MVsa_.pdf
117. *Principal Component Analysis | Springer Nature Link*. https://link.springer.com/book/10.1007/b98835
118. *Principal component analysis on the covariance matrix for ... Springer Nature Link https://link.springer.com › article*. https://link.springer.com/article/10.1186/s40536-025-00264-9
119. *A Gentle Introduction: The Gaussian Copula*. https://bggj.is/posts/gaussian-copula
120. *KL-Divergence Explained: Intuition, Formula, and Examples*. https://www.datacamp.com/tutorial/kl-divergence
121. *Jim Simons Trading Strategy Explained: Inside Renaissance ...*. https://www.quantvps.com/blog/jim-simons-trading-strategy
122. *The Best Jim Simons' 47+ Trading & Life Wisdoms (Tips & Secrets)*. https://setup4alpha.substack.com/p/the-best-jim-simons-47-trading-and-life-wisdoms-tips-and-tricks
123. *Simons' Strategies: Renaissance Trading Unpacked - LuxAlgo*. https://www.luxalgo.com/blog/simons-strategies-renaissance-trading-unpacked
124. *The GOAT Hedge Fund: Renaissance Technologies : r/stocks*. http://reddit.com/r/stocks/comments/f1o73u/the_goat_hedge_fund_renaissance_technologies
125. *Fetched web page*. https://arxiv.org/pdf/1003.0146
126. *Implications of rational inattention*. https://www.sciencedirect.com/science/article/abs/pii/S0304393203000291
127. *Rational Inattention to Discrete Choices*. https://www.jstor.org/stable/43497060
128. *DISCRETE CHOICE AND RATIONAL INATTENTION: A ...*. https://onlinelibrary.wiley.com/doi/abs/10.1111/iere.12469
129. *discrete choice and rational inattention: a general ...*. https://www.jstor.org/stable/48628981
130. *Notification channels | API & SDK Documentation*. https://doc.batch.com/developer/sdk/android/advanced/notification-channels
131. *NotificationManager | API reference*. https://developer.android.com/reference/android/app/NotificationManager
132. *Censored patients in Kaplan-Meier plots of cancer drugs: An ...*. https://www.ejcancer.com/article/S0959-8049%2820%2931039-X/pdf
133. *Machine Learning Methods for Survival Analysis*. http://nature.com/nature-index/topics/l4/machine-learning-methods-for-survival-analysis
134. *Multilevel Discrete-Time Event History Analysis*. http://bristol.ac.uk/media-library/sites/cmm/migrated/documents/ml-eha-march06-web.pdf
135. *Papers on Discrete-Time Survival Analysis*. http://gseacademic.harvard.edu/~willetjo/dsta.htm
136. *Efficient Nonparametric Curve Estimation for Censored ...*. https://books.google.com/books/about/Survival_Analysis.html?id=7_x60QEACAAJ
