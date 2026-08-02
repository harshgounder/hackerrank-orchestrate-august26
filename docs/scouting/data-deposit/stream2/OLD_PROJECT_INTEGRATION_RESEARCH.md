# OLD_PROJECT_INTEGRATION_RESEARCH.md

**Task:** 12_stream2_old_project_integration — behavioral-quant research for the WhatsApp notification router (HackerRank Orchestrate Aug 2026).
**Date:** 2026-08-02
**Author:** Hermes subagent (research stream 2)
**Inputs:** old projects at `oldprojectsthatcanbereferencedhere/` (extracted to `/tmp/oldproj/`) — crypto-forecasting (DQS/PIT/failure-mode), human deposition (Dark Tetrad + archetypes), NEXUS adaptive-life-intelligence (Bayesian IRT), artificial-human character dev plan (effort vs latent aptitude).

**Tag legend:**
- **[V]** — VERIFIED: claim read directly in a fetched page/source this session.
- **[C]** — CORROBORATED: claim consistent with ≥2 sources, or abstract-level content confirmed but details not fully re-extracted.
- **[U]** — UNVERIFIED: could not be confirmed with a fetched source; stated as hypothesis/derivation, never as fact.

---

## PART A — DATA QUALITY SCORING (highest-priority integration)

### A1. How production DQ systems compute completeness / staleness / consistency / cross-source agreement

**Grounding (old project, [V] local):** the crypto-forecasting DQS defines four dimensions and a composite:
> "Every data stream entering the feature pipeline is assigned a real-time Data Quality Score (DQS) computed across four dimensions: completeness, staleness, consistency, and cross-source agreement. A composite DQS is computed as the geometric mean of these four sub-scores. Features derived from streams with DQS below 0.70 are flagged as degraded." — `MULTI-MODAL PROBABILISTIC CRYPTOCURRENCY FORECASTING SYSTEM 2.0.txt` §2.5 (also `Crypto_Forecasting_System_v2.txt`).

**Industry equivalents (real formulas):**

1. **Completeness — Deequ (Amazon, Spark):** `Completeness = numNonNull / numAll` — "Completeness is the fraction of non-null values in a column of a DataFrame" [V] (https://github.com/awslabs/deequ; analyzer source docstring https://raw.githubusercontent.com/awslabs/deequ/master/src/main/scala/com/amazon/deequ/analyzers/Completeness.scala; AWS blog https://aws.amazon.com/blogs/big-data/test-data-quality-at-scale-with-deequ/). AWS Glue DQDL ships a built-in rule; example: "check if more than 95 percent of the values in a column are complete" [V] (https://docs.aws.amazon.com/glue/latest/dg/dqdl-rule-types-Completeness.html).
   - **Our router mapping:** completeness of a message profile = fraction of non-null fields (sender id, text/image/voice features, timestamps) in the window — same ratio.

2. **Completeness — Great Expectations:** `expect_column_values_to_not_be_null` is backed by metrics `column_values.nonnull.unexpected_count` and `table.row_count` [V] (https://greatexpectations.io/legacy/v1/expectations/expect_column_values_to_not_be_null/). Null fraction = unexpected_count / row_count; the `mostly` parameter admits slack (e.g. `mostly=0.95` tolerates ≤5% nulls). **Formula:** pass iff `f_null = unexpected_count / row_count ≤ 1 − mostly` [V for metrics; C for mostly semantics].

3. **Completeness/statistics — TFX Data Validation (Google):** TFDV computes per-feature summary statistics: count of records, number of missing (null) values, num_zero, min/max/mean, quantiles, uniqueness, etc., then validates against a schema, flagging `FLOAT_TYPE_HAS_NAN`, missing values, and value-range violations as anomalies [V] (https://www.tensorflow.org/tfx/guide/tfdv; per-feature stats list https://dzlab.github.io/ml/2020/11/03/tfx-data-validation; anomaly reference https://www.tensorflow.org/tfx/data_validation/anomalies).

4. **whylogs (WhyLabs):** profiles are distributions + counters: count, missing/null counts, cardinality, frequent items, and distribution metrics; drift is computed as a distribution distance between reference and target profiles [V] (https://github.com/whylabs/whylogs; metrics table https://docs.whylabs.ai/docs/metrics-overview).

5. **Staleness — no first-class industry formula; the concept lives in feature stores:** Feast/Databricks define "training-serving skew" (train-time features ≠ serve-time features) as the canonical failure [V] (https://feast.dev/blog/what-is-a-feature-store/; https://www.databricks.com/blog/what-is-a-feature-store). The old project's staleness = "elapsed time since the last successful API update" [V local], with bounded forward-fill: stale features are frozen, an `is_stale` flag is passed to the model, and the model is expected to downweight them [V local, phoenix v3.5: freeze + `is_stale=True` flag; phoenix v3.5.1: "freeze the last known supply value and set a supply_staleness_flag"]. Generic form we will use: `S = exp(−(t_now − t_last)/τ)` or `max(0, 1 − age/T_max)` [U — functional form is our derivation; the old project specifies the concept, not the closed form].
   - Amazon SageMaker Model Monitor automates exactly this in production: "data quality monitoring automatically monitors ML models in production and notifies you when data quality issues occur" [V] (https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-data-quality.html; system paper https://dl.acm.org/doi/10.1145/3534678.3539145).

6. **Consistency — Deequ anomaly detection:** Deequ computes per-table/column metrics over time and detects anomalies (e.g., mean/stddev/completeness/uniqueness deviating from a learned baseline) [V] (https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/examples/anomaly_detection_example.scala; https://aws.amazon.com/blogs/big-data/test-data-quality-at-scale-with-deequ/). Evidently/NannyML operationalize "consistency" as distribution drift.

7. **Drift/consistency — Evidently:** default Data Drift Detection compares each column's distribution between reference and current windows using statistical tests with thresholds [V] (https://docs.evidentlyai.com/metrics/explainer_drift; algorithm reference https://docs-old.evidentlyai.com/reference/data-drift-algorithm). Selectable tests "including PSI, K-L divergence, Jensen-Shannon distance, Wasserstein distance" [C] (https://github.com/CodersSampling/evidently_evaluatemodels/blob/main/docs/book/reference/data-drift-algorithm.md). Common thresholds: PSI > 0.1 (0.2 for moderate), K-S p < 0.05 [C] (https://nannyml.readthedocs.io/en/v0.13.1/how_it_works/univariate_drift_detection.html).

   **Formulas (standard, widely published):**
   - PSI: `PSI = Σᵢ (pᵢ − qᵢ) · ln(pᵢ/qᵢ)` over bins i [C].
   - Jensen–Shannon: `JSD = ½·D_KL(p‖m) + ½·D_KL(q‖m)`, `m = (p+q)/2` [C].
   - Kolmogorov–Smirnov: `D = sup_x |F_p(x) − F_q(x)|` [C].

8. **Cross-source agreement — truth discovery:** the academic machinery for "how much do my sources agree, and how much should I trust each" is Truth Discovery: each source s gets a reliability weight w_s; the true value is the weighted compromise; weights and values are estimated iteratively [V] (survey: https://arxiv.org/pdf/1505.02463; KDD Explorations https://dl.acm.org/doi/10.1145/2897350.2897352). **Basic iteration:** `x̂ = argmin_x Σ_s w_s · d(x, x_s)`; then update `w_s ∝ agreement of source s with x̂` (EM-style) [C — simplified form; full EM variants in the survey]. Source weight w_s "reflects the probability of source s providing trustworthy information" [V].
   - **Production-scale example: Google Knowledge Vault** fuses 1B+ facts from web sources by *calibrating each source's precision* and deriving fact probability from supporting/opposing source precisions [V] (https://dl.acm.org/doi/10.1145/2623330.2623623; PDF https://www.cs.ubc.ca/~murphyk/Papers/kv-kdd14.pdf). This is the "reliability-weighted signal fusion" the old DQS cross-source-agreement dimension approximates with correlation.

### A2. Reliability vs completeness (the (x,o,r) distinction)

- Industry dimension lists separate them: completeness = "all necessary data present"; reliability/consistency = "data source yields consistent results over time" [V] (https://www.datafold.com/data-quality-guide/what-is-data-quality/; https://www.collibra.com/blog/the-6-dimensions-of-data-quality; https://ies.ed.gov/rel-central/2025/01/data-quality-dimensions).
- The user's (x,o,r) triples (x = correct value, o = omitted, r = unreliable/wrong) map cleanly onto the ML-data literature: Budach et al. show **incomplete** (missing) and **erroneous/inappropriate** data are distinct pollution classes with distinct effects on model performance [V] (https://arxiv.org/abs/2207.14529). A survey of DQ dimensions & tools for ML [V] (https://arxiv.org/abs/2406.19614) and an automatic DQ assessment/remediation toolkit [V] (https://www.alphaxiv.org/abs/2108.05935) treat missingness and incorrectness as separate axes.
- **Design conclusion [U→our derivation]:** in the router, completeness = presence of fields (o-axis), reliability = agreement/trustworthiness of present values (r-axis). A field can be 100% complete and 0% reliable (spoofed sender id, contradictory text/image). We will track (presence, reliability) per signal — exactly the (x,o,r) triple compressed.

### A3. Degraded-feature thresholds and handling

- Old project: **DQS < 0.70 ⇒ degraded flag** [V local]; degraded features are NOT dropped — they are flagged, forward-filled for a bounded duration (failure-mode hierarchy), and the model receives the flag so it can learn to downweight them ("The TFT can learn to ignore stale features or weight them lower via its Variable Selection Network") [V local].
- Industry: constraints/rules with explicit thresholds (Glue example: 95% completeness [V]); drift thresholds (PSI>0.1, p<0.05) [C]; monitoring systems alert rather than silently drop [V] (SageMaker Model Monitor). Budach et al. survey remediation strategies (imputation, removal) for pollution [C] (https://arxiv.org/abs/2207.14529).
- **Conclusion [C]:** there is no universal cutoff; 0.70 (old project) and 0.95 (Glue completeness rule) bracket common practice. The important, transferable pattern is *flag-and-downweight, never silently drop* — degraded signals go to the model as features with a quality flag.

### A4. Production systems that weight low-quality signals

- **Google Knowledge Vault** — per-source calibrated precision weights facts [V] (https://dl.acm.org/doi/10.1145/2623330.2623623).
- **Truth discovery systems** — reliability-weighted fusion (used in crowdsourcing, sensor fusion, knowledge bases) [V] (https://arxiv.org/pdf/1505.02463).
- **Ad-tech CTR:** Google's "Ad Click Prediction: a View from the Trenches" documents production handling of training/serving data skew and freshness (subsampling bias correction; model refresh on fresh data) [V] (https://research.google.com/pubs/archive/41159.pdf). Debiasing frameworks for CTR formalize corrections when training data quality differs from serving [C] (https://arxiv.org/pdf/2112.02767).
- **Fraud/risk:** industry practice treats data quality as an early-warning system for risk models [V] (https://www.anomalo.com/blog/risk-and-fraud-in-financial-services/; https://fraudops.ai/articles/fraud-data-quality-why-it-determines-the-quality-of-everything-in-your-counter-fraud-operations).
- **Uber Michelangelo** — production ML platform with feature management and monitoring [V] (https://www.uber.com/us/en/blog/michelangelo-machine-learning-platform).
- **Direct takeaway [C]:** production systems weight low-quality inputs either (a) multiplicatively via learned weights (attention/VSN, truth-discovery w_s), (b) via explicit quality flags as model features, or (c) by gating/alerting. We will use (a)+(b): `routing_score = Σ w_k · q_k · signal_k` where q_k ∈ [0,1] is the DQS-derived quality multiplier.

---

## PART B — DARK-TRIAD SENDER PROFILING (scam manipulation)

### B1. Grounding (old project)

The deposition defines the Dark dimension as the "subclinical personality traits widely recognized as the Dark Tetrad: Narcissism, Machiavellianism, Psychopathy, and Sadism — callous, manipulative interpersonal style, lack of empathy, indifference to morality" [V local, deposition.txt line 12], and assembles cross-dimensional archetypes including the **Brilliant Destroyer** (Creativity + Machiavellianism + Existential Nihilism: "calculated manipulation"), the **Hungry Ghost** (Narcissism + Hedonism + Gluttony: "viewing others merely as utilities"), and the **Benevolent Machiavel**-type archetype (Social Intelligence + Realism + "calculated, sometimes deceptive tactics... to protect the vulnerable") [V local, lines 40-46]. The deposition also mandates valence (Positive/Negative/Dual) before origin analysis — i.e., score the trait, then explain it [V local, line 8].

### B2. Measurable linguistic markers of the Dark Triad (published)

- **Psychopathy — canonical:** Hancock, Woodworth & Porter (2013) "Hungry like the wolf: A word-pattern analysis of the language of psychopaths": psychopathic language shows more subordinating conjunctions (because-type causal reasoning), more disfluencies (uh, um), more past-tense verbs, and less emotional language vs controls [C] (https://bpspsychub.onlinelibrary.wiley.com/doi/abs/10.1111/j.2044-8333.2011.02025.x).
- **Psychopathy in online messages:** "Psychopaths Online: The Linguistic Traces of Psychopathy in Email, Text Messaging and Facebook" — individuals higher in psychopathy "showed more evidence of psychological distancing" (fewer self-referential/emotional markers) in written digital text [C] (https://sml.stanford.edu/publications/2018/psychopaths-online-linguistic-traces-psychopathy-email-text-messagi).
- **Narcissism:** LIWC analyses across 15 samples find grandiose narcissism associated with elevated first-person singular ("I") usage and distinct emotion-word profiles [C] (https://journals.sagepub.com/doi/10.1177/0261927X19871084); ML vs LIWC comparison for narcissism inference [V] (https://journals.sagepub.com/doi/abs/10.1177/0261927X20936309). Early Twitter work (Sumner et al. 2012, "Predicting Dark Triad personality traits from Twitter") predicted DT traits from tweets [C, cited within the SAGE papers above].
- **Machiavellianism & deception:** deception research links linguistic markers (pronoun use, emotion words, detail structure) to manipulative communication [C] (https://aclanthology.org/2025.ranlp-1.108 — deception markers across languages; http://spark.stir.ac.uk/wp-content/uploads/2017/01/Spark-03-Linguistic-Correlates-of-Deception.pdf — linguistic correlates of deception in financial text; https://onlinelibrary.wiley.com/doi/10.1002/acp.4215).
- **Dark traits in review/behavior text:** dark personality traits detectable in online employee reviews [V] (https://www.nature.com/articles/s41599-026-06592-7); dark triad and online harmful behaviors [V] (https://arxiv.org/pdf/2212.07526); Facebook language and dark triad/needs [V] (https://www.tandfonline.com/doi/abs/10.1080/0144929X.2020.1805513).

### B3. Cialdini's principles scored in text — published work

- **Cialdini's principles:** 6 classic (reciprocity, commitment/consistency, social proof, authority, liking, scarcity) + **unity** (7th, added in the 2021 edition of *Influence*) [C] (https://www.psychologynoteshq.com/cialdini-persuasion-principles — 6 principles; the 7th/unity is documented in Cialdini's updated *Influence*; https://www.w3.org/community/argumentation/2016/10/18/generating-and-detecting-persuasive-rhetoric/).
- **Ferreira & Lenzini (2015), "An Analysis of Social Engineering Principles in Effective Phishing" (IEEE STAST):** maps Cialdini's principles onto phishing email structure — the canonical phishing-analysis paper using the framework [V] (https://ieeexplore.ieee.org/abstract/document/7351971; open access https://orbilu.uni.lu/handle/10993/21781; ACM DOI https://dl.acm.org/doi/10.1109/STAST.2015.10).
- **Lawall (SECURWARE 2025), "Quantifying Persuasion – A Comparative Analysis of Cialdini's Principles in Phishing Attacks":** 300 phishing samples across 10 attack types; **scarcity is the most frequent tactic but does not significantly predict compromise; liking and authority are the predictors that matter** [V] (https://www.thinkmind.org/articles/securware_2025_1_180_30071.pdf).
- **NLP persuasion detection:** ICWSM 2025 workshop, "A Hybrid Theory and Data-driven Approach to Persuasion Detection" [V] (https://workshop-proceedings.icwsm.org/pdf/2025_38.pdf); Bassi et al. (2024) "Decoding persuasion: a survey on ML and NLP methods for the study of online persuasion" — covers lexicon-based (LIWC-style) and transformer approaches [V] (https://www.frontiersin.org/journals/communication/articles/10.3389/fcomm.2024.1457433/pdf).
- **Persuasion detection in argumentation:** "Argus: Seeing the Influence of Narrative Features on Persuasion in Argumentative Texts" [V] (https://arxiv.org/html/2602.24109v1).

### B4. Scam-detection features beyond URLs

- **Smishing systematic review (2026):** SMS-phishing attacks and defenses; user-study evidence on smishing susceptibility; linguistic deception cues in SMS [V] (https://arxiv.org/html/2604.11429v1).
- **Urgency/pressure:** practitioner guidance consistently lists urgent language, threats/prizes, unsolicited links, unknown senders as smishing signals [V] (https://its.ny.gov/news/text-message-scams-dont-get-smished; https://helpcenter.trendlife.com/en-us/article/tmka-10305; https://www.keepersecurity.com/blog/2024/02/12/how-to-identify-a-fake-text-message/). Research on distinguishing genuine vs scam SMS by linguistic features [V] (https://vali.now/2026/01/16/distinguishing-genuine-messages-from-spam-and-scam-sms/).
- **Emotional contagion as a persuasion channel:** Kramer, Guillory & Hancock (2014, PNAS) — large-scale experimental evidence that emotional states propagate through text (Facebook feeds); reduced exposure to emotional words shifted users' own emotional output [V] (https://www.pnas.org/doi/10.1073/pnas.1320040111; PubMed https://pubmed.ncbi.nlm.nih.gov/24889601). Emotional expression & contagion in text-based communication [V] (https://sml.stanford.edu/publications/2012/emotional-expression-and-contagion-text-based-communication).
- **Request-grammar (imperative + credential noun):** covered as an attack grammar in the smishing review [C] (https://arxiv.org/html/2604.11429v1) and in persuasion-strategy taxonomies in the Frontiers survey [C].
- **Design conclusion [U→our derivation]:** router scam score = w₁·urgency (deadlines, exclamation, caps, "now/立刻"), w₂·request-grammar (imperative verb + credential noun: "send your OTP/ID/password"), w₃·Cialdini-profile (scarcity/liking/authority hits, weighted per Lawall's findings), w₄·sender dark-triad profile (LIWC markers + archetype), w₅·emotional-contagion load (affective word density vs sender baseline).

---

## PART C — SPARSE-DATA PER-USER MODELS

### C1. Hierarchical Bayes / empirical-Bayes shrinkage — concrete formulas

- **Partial pooling (normal-normal):** `y_ij ~ N(θ_j, σ²)`, `θ_j ~ N(μ, τ²)`. Posterior mean per unit:
  `θ̂_j = (n_j/σ² · ȳ_j + 1/τ² · μ) / (n_j/σ² + 1/τ²)`
  — i.e., the per-user MLE ȳ_j is shrunk toward the population mean μ with weight proportional to information: shrinkage factor `B_j = σ²/τ² / (n_j + σ²/τ²)`; as n_j → ∞, θ̂_j → ȳ_j (prior dominated) [V] (https://vasishth.github.io/IntroBayesSMLP2021/slides/04HLMAdditionalNotesShrinkage.pdf; https://www.pymc.io/projects/examples/en/2022.12.0/case_studies/multilevel_modeling.html; https://r-statistics.co/Bayesian-Hierarchical-Models-in-R.html).
- **Stein/James–Stein:** for p ≥ 3 normal means, the James–Stein estimator `δ_JS(X) = (1 − (p−2)/‖X‖²)·X` (positive-part variant) dominates the MLE in total MSE — the mathematical origin of "shrinkage beats per-unit MLE" [V] (https://www2.stat.duke.edu/~pdh10/Teaching/732/Notes/shrinkage.pdf; https://stat210a.berkeley.edu/fall-2024/reader/jamesstein.html).
- **Beta-binomial with population prior (the workhorse for engagement rates):** `X_j ~ Bin(n_j, θ_j)`, `θ_j ~ Beta(α, β)`. Posterior:
  `θ̂_j = (x_j + α) / (n_j + α + β)`
  with (α, β) estimated from the population (method of moments or MLE) — this is empirical Bayes [V] (https://www.cs.cmu.edu/~xuerui/papers/ctr.pdf — Wang et al., *Click-Through Rate Estimation for Rare Events in Online Advertising* (Yahoo! Labs): the canonical beta-binomial EB CTR paper; https://github.com/dgrtwo/ebbr; https://andrewpwheeler.com/2018/07/23/sorting-rates-using-empirical-bayes; http://www.probabilaball.com/2015/05/beta-binomial-empirical-bayes.html).
- **When does shrinkage beat MLE?** (a) n_j small (any new/cold user); (b) rates near 0 or 1 where MLE variance is high; (c) ranking many units by rate (sorting noise) [V] (Wheeler blog; James–Stein dominance result). For the router: user response rates with <~30 observed events should be shrunk; NEXUS already encodes the same principle: "θ_prior ~ N(population_mean_for_skill, population_variance_for_skill). For new users, population priors from the aggregate user base are used. As data accumulates, the posterior dominates the prior" [V local, NEXUS §8.1].

### C2. IRT for engagement (user ability × message difficulty × sender discrimination)

- **NEXUS uses the 3PL:** `P(correct | θ, a, b, c) = c + (1−c) / (1 + e^(−a(θ−b)))` with θ = person ability, a = discrimination, b = difficulty, c = guessing [V local, NEXUS §8.1]. 1PL = Rasch (a fixed at 1, c=0): `P = 1/(1+e^(−(θ−b)))`; 2PL adds free a [C — standard, e.g. as referenced in NEXUS and in the IRT literature below].
- **Published non-education applications:**
  - **Recommender systems:** Veldkamp, Grasman & Molenaar (2025, *Behaviormetrika*), "Recommendation with item response theory" — multidimensional IRT for recommendations, explicit control of exploration/exploitation [V] (https://link.springer.com/article/10.1007/s41237-024-00244-3).
  - **Recommender evaluation:** Liu, Medlar & Glowacka (RecSys 2023), "What We Evaluate When We Evaluate Recommender Systems… using IRT" — IRT over (user, positive item, negative item) triples; item discrimination/difficulty and user ability as latent traits [V] (https://dl.acm.org/doi/fullHtml/10.1145/3604915.3608809).
  - **Health outcomes measurement** (IRT as the standard tool for latent-trait scales) [V] (https://pubmed.ncbi.nlm.nih.gov/10982088/).
- **Router mapping [U→our derivation]:** treat each message as an "item": θ_user = latent engagement propensity (ability), b_msg = message difficulty (attention demanded: length, media, language intensity), a_sender = sender discrimination (how well this sender's messages separate attentive from inattentive users — high for close contacts, low for bulk/spam). `P(engaged | θ_u, a_s, b_m) = 1/(1+e^(−a_s(θ_u − b_m)))` — identical in form to NEXUS skill updates, with diary entries replaced by message responses.

### C3. Published engagement-rate population priors (per category)

- **WhatsApp (open/read rates are very high):** 95–98% open rate for template messages [V] (https://raiontech.io/blog/whatsapp-response-rate-benchmarks-by-industry); 90–94% open rates [V] (https://getkanal.com/blog/whatsapp-marketing-statistics-2026); 7B+ voice messages sent daily [V] (https://www.infobip.com/blog/whatsapp-statistics).
- **Push notifications (per-vertical priors):** Airship 2025 benchmarks: Android **direct open rates ~6.4%–9%+ depending on vertical**, with per-vertical breakdowns and opt-in rates [V] (https://growth.airship.com/rs/313-QPJ-195/images/Airship-2025-Push-Notification-Benchmarks-EN.pdf; report landing https://www.airship.com/resources/benchmark-report/mobile-app-push-notification-benchmarks-for-2025/). Pushwoosh 2025 study across 600+ apps: opt-in/open/CTR benchmarks by vertical (E-commerce & Retail, Fintech, Games, Media & News) [V] (https://www.pushwoosh.com/blog/push-notification-benchmarks; https://www.pushwoosh.com/blog/increase-push-notifications-ctr/). Batch 2025 benchmark [V] (https://batch.com/ressources/etudes/benchmark-notifications-push-crm-mobile).
- **Calibration targets [U→our derivation]:** Beta(α,β) population priors can be seeded from these rates — e.g., WhatsApp response/open ~0.90–0.98 ⇒ Beta(≈90, ≈10)-shaped prior; push-style "interruptive" channels ~0.06–0.10 ⇒ Beta(≈7, ≈93)-shaped prior. The router should distinguish "read/open" (high base rate) from "engaged/responded" (much lower) — two separate θ's, two separate priors.

---

## PART D — CONTEXT ENTANGLEMENT

### D1. Published work: mixed-effects / hierarchical models for notifications & attention

- **Intelligent Notification Systems survey (Mehrotra & Musolesi, ACM Computing Surveys 2018):** the reference survey on receptivity prediction — context (time, location, activity, social situation, phone state) drives whether a notification is attended; predictive models combine context + content [V] (https://arxiv.org/pdf/1711.10171).
- **Context-aware do-not-disturb (UbiComp 2015):** "A context-aware do-not-disturb service for mobile devices" — infers opportune moments from sensors [V] (https://dl.acm.org/doi/10.1145/2677972.2678003).
- **Notification timing/frequency RCT:** Morrison et al. (PLOS ONE 2017), "The Effect of Timing and Frequency of Push Notifications on Usage of a Smartphone-Based Stress Management Intervention" — exploratory trial: timing and frequency of pushes measurably affect app usage/engagement [V existence + abstract confirmed; C for effect details] (https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0169162; abstract also at https://research.tees.ac.uk/en/publications/the-effect-of-timing-and-frequency-of-push-notifications-on-usage).
- **Meta-analysis of context-aware notification management (Künzler et al.):** systematic review of CNMS efficacy, response rates/delays across studies [V] (https://cocoa.ethz.ch/downloads/2017/12/2357_Kuenzler%20et%20al%202017%20CNMS%20-%20State%20of%20Receptivity.pdf).
- **Content + context predictor (IJHCS 2019):** "Understanding smartphone notifications' user interactions and content" — ML predictor using contextual sensing + notification content [V] (https://dl.acm.org/doi/abs/10.1016/j.ijhcs.2019.03.001).
- **LLM-based notification timing (2025):** "Using LLMs to Model Notification Timing from Context-Sensitive Features" [V] (https://doi.org/10.1145/3795011.3795067).

### D2. How context enters a per-user model without overfitting

- **The statistical answer is partial pooling in a mixed-effects model:** `logit(P_ij(engage)) = β₀ + u_j + β₁·hour_ij + β₂·dnd_ij + β₃·group_size_ij + β₄·relationship_code_ij + (random slopes by user where data support them)`, with `u_j ~ N(0, τ²)` — context enters as fixed effects (shared, regularized) and user identity as a random intercept (shrunk). This avoids the overfit trap of fully-per-user models [V] (https://www.pymc.io/projects/examples/en/2022.12.0/case_studies/multilevel_modeling.html; https://vasishth.github.io/IntroBayesSMLP2021/slides/04HLMAdditionalNotesShrinkage.pdf).
- **Small-N guidance:** Gelman on fitting multilevel models with few groups — use informative priors on hierarchical variances, expect large posterior intervals, prefer partial pooling over separate fits [V] (https://statmodeling.stat.columbia.edu/2019/02/08/fitting-multilevel-models-number-groups-small/; https://statmodeling.stat.columbia.edu/2017/10/11/partial-pooling-informative-priors-hierarchical-variance-par/).
- **NEXUS principle:** "never model the user in isolation" — pairwise correlation matrix across skills/dimensions; environment features (time, prior sleep, task type) enter the same model; context entanglement is handled by including context as covariates rather than inflating per-user parameter counts [V local, NEXUS — correlation engine + environment covariates]. The character dev plan adds the effort-vs-latent-aptitude distinction: observed performance = latent aptitude × effort × environment, so engagement models should include effort proxies (message urgency, reply latency, day-of-week) to avoid attributing context effects to stable user traits [V local].
- **Router design [U→our derivation]:** two-level model — level 1 (message): hour-of-day, DND/phone state, group vs 1:1, media type, sender role; level 2 (user): random intercept + random slope on hour; relationship codes (contact tier from user_business_history / groups) as ordered categorical fixed effects. Regularization via priors (σ_user ~ half-t, per Gelman); fit periodically (daily), serve the posterior mean.

---

## DIRECTLY APPLICABLE — RANKED INTEGRATION TABLE (1–10)

| # | Finding (source) | Integration value | Implementation sketch |
|---|---|---|---|
| 1 | **DQS geometric-mean scoring, <0.70 degraded** (old project §2.5 [V]; Deequ completeness ratio [V]; Evidently drift [V]) | **10** | Per message+user-signal, compute 4 sub-scores: `C = nonnull_fields/fields`, `S = exp(−age/τ)`, `K = 1 − drift(behavior_distribution vs 90d baseline)` (PSI/JS), `X = 1 − median pairwise disagreement across text/image/voice/model confidences`. `DQS = (C·S·K·X)^(1/4)`; if DQS < 0.70 flag degraded; routing score uses `signal × DQS` multiplier, never drops the signal. |
| 2 | **Beta-binomial empirical Bayes for per-user rates** (Wang et al. CTR [V]; ebbr [V]; Wheeler [V]) | **9** | `θ̂_u = (x_u + α)/(n_u + α + β)` per action type (open/respond/engage) with (α,β) fit on all users (MM/MLE, refit weekly). Cold users get population prior; posterior variance used as uncertainty penalty. Mirrors NEXUS θ_prior ~ N(pop_mean, pop_var) [V local]. |
| 3 | **(x,o,r) reliability triples — completeness vs reliability** (Budach [V]; DQ dimensions [V]; truth discovery [V]) | **9** | Track each signal as (present?, value, reliability). Completeness = presence; reliability = agreement of independent estimators (e.g., LLM urgency score vs lexical urgency vs sender history). Feed both to the router: `score = Σ w_k·rel_k·present_k·signal_k`. |
| 4 | **IRT 2PL for engagement: user ability × message difficulty × sender discrimination** (NEXUS 3PL [V local]; Behaviormetrika MIRT [V]; RecSys IRT [V]) | **8** | `P(engage) = 1/(1+e^(−a_s(θ_u − b_m)))`. θ_u = per-user engagement latent trait (posterior from beta-binomial stage as prior); b_m from message features (length, media, intensity); a_s sender discrimination. Update θ_u by Bayesian IRT E-step per event; population prior N(0,1). |
| 5 | **Cialdini persuasion scoring for scam/mute** (Lawall 2025: scarcity common, liking+authority predict compromise [V]; Ferreira & Lenzini [V]; Frontiers survey [V]) | **8** | Lexicon+LLM scorer over 7 principles; per-message persuasion vector p ∈ [0,1]⁷; scam_risk = f(p, urgency, request-grammar, sender profile). Weight liking/authority highest per Lawall; scarcity alone is weak. Maps to user's "even wrong info is signal": persuasion cues are features, not labels. |
| 6 | **Dark-Triad sender profiling** (Hancock 2013 [C]; Psychopaths Online [C]; narcissism LIWC [C]; deposition archetypes [V local]) | **6** | Per-sender rolling LIWC-style markers: I-word rate, subordinating-conjunction rate, disfluency rate, emotion-word density, imperative rate; map to Dark-Tetrad scores; tag archetype (Benevolent Machiavel → high-value + manipulative → digest+flag; Hungry Ghost → validation-seeking → mute-prone). Valence-first per deposition. |
| 7 | **Truth-discovery source weighting for cross-source agreement** (Li et al. [V]; Knowledge Vault [V]) | **7** | Iterate: `x̂ = argmin Σ w_s·d(x, x_s)` over signal sources (text parse, image OCR/vision, voice transcript, classifier confidences); `w_s` updated by per-source agreement history. Replaces the old correlation-based cross-source score with a calibrated reliability weight per source. |
| 8 | **James–Stein / partial-pooling shrinkage for cold start** (Duke notes [V]; Berkeley [V]; PyMC [V]) | **7** | Cold user: `θ̂ = (1−B)·0 + B·ȳ_user`-style blending with global prior (B = shrinkage factor). For p≥3 traits (open/respond/mute propensities) JS estimator gives strictly lower MSE than per-user MLE. |
| 9 | **Mixed-effects router: user random intercepts + context fixed effects** (PyMC [V]; Gelman small-N [V]; Mehrotra & Musolesi [V]; Morrison [C]) | **7** | `logit P = β₀ + u_j + β·[hour, DND, group_size, rel_code, media_type]`; u_j ~ N(0,τ²). Refit daily; serve posterior means. Context = fixed effects (shared, shrunk); identity = random intercept. Avoids per-user×context overfitting; NEXUS "never model user in isolation" [V local]. |
| 10 | **Staleness flags + bounded forward-fill + degraded-feature flags as model inputs** (old project failure-mode hierarchy [V local]; SageMaker Model Monitor [V]; Feast skew [V]) | **6** | When user-state signals go stale (no events > τ), freeze last value, set `is_stale` flag, bounded forward-fill per feature type; flags enter the router as binary features so the model learns to downweight them (TFT-VSN pattern [V local]). Enforce PIT: event_timestamp < as_of_timestamp everywhere. |

---

## URL APPENDIX (all fetched/verified this session)

**Part A — data quality**
1. https://github.com/awslabs/deequ [V]
2. https://raw.githubusercontent.com/awslabs/deequ/master/src/main/scala/com/amazon/deequ/analyzers/Completeness.scala [V]
3. https://aws.amazon.com/blogs/big-data/test-data-quality-at-scale-with-deequ/ [V]
4. https://docs.aws.amazon.com/glue/latest/dg/dqdl-rule-types-Completeness.html [V]
5. https://www.tensorflow.org/tfx/guide/tfdv [V]
6. https://dzlab.github.io/ml/2020/11/03/tfx-data-validation [V]
7. https://www.tensorflow.org/tfx/data_validation/anomalies [V]
8. https://greatexpectations.io/legacy/v1/expectations/expect_column_values_to_not_be_null/ [V]
9. https://github.com/whylabs/whylogs [V]
10. https://docs.whylabs.ai/docs/metrics-overview [V]
11. https://docs.evidentlyai.com/metrics/explainer_drift [V]
12. https://docs-old.evidentlyai.com/reference/data-drift-algorithm [V]
13. https://github.com/CodersSampling/evidently_evaluatemodels/blob/main/docs/book/reference/data-drift-algorithm.md [C]
14. https://nannyml.readthedocs.io/en/v0.13.1/how_it_works/univariate_drift_detection.html [C]
15. https://arxiv.org/pdf/1505.02463 [V] — Truth Discovery survey
16. https://dl.acm.org/doi/10.1145/2897350.2897352 [V] — Truth Discovery, KDD Explorations
17. https://dl.acm.org/doi/10.1145/2623330.2623623 [V] — Knowledge Vault
18. https://www.cs.ubc.ca/~murphyk/Papers/kv-kdd14.pdf [V]
19. https://arxiv.org/abs/2207.14529 [V] — Budach et al., DQ effects on ML
20. https://arxiv.org/abs/2406.19614 [V] — DQ dimensions & tools survey
21. https://www.alphaxiv.org/abs/2108.05935 [V] — DQ Toolkit
22. https://www.datafold.com/data-quality-guide/what-is-data-quality/ [V]
23. https://www.collibra.com/blog/the-6-dimensions-of-data-quality [V]
24. https://ies.ed.gov/rel-central/2025/01/data-quality-dimensions [V]
25. https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-data-quality.html [V]
26. https://dl.acm.org/doi/10.1145/3534678.3539145 [V] — SageMaker Model Monitor paper
27. https://feast.dev/blog/what-is-a-feature-store/ [V]
28. https://www.databricks.com/blog/what-is-a-feature-store [V]
29. https://research.google.com/pubs/archive/41159.pdf [V] — Ad Click Prediction: View from the Trenches
30. https://arxiv.org/pdf/2112.02767 [C] — CTR debiasing framework
31. https://www.anomalo.com/blog/risk-and-fraud-in-financial-services/ [V]
32. https://fraudops.ai/articles/fraud-data-quality-why-it-determines-the-quality-of-everything-in-your-counter-fraud-operations [V]
33. https://www.uber.com/us/en/blog/michelangelo-machine-learning-platform [V]

**Part B — dark triad / persuasion / scam**
34. https://bpspsychub.onlinelibrary.wiley.com/doi/abs/10.1111/j.2044-8333.2011.02025.x [C] — Hungry like the wolf
35. https://sml.stanford.edu/publications/2018/psychopaths-online-linguistic-traces-psychopathy-email-text-messagi [C] — Psychopaths Online
36. https://journals.sagepub.com/doi/10.1177/0261927X19871084 [C] — LIWC narcissism markers
37. https://journals.sagepub.com/doi/abs/10.1177/0261927X20936309 [V] — LIWC vs ML narcissism
38. https://aclanthology.org/2025.ranlp-1.108 [C] — deception markers across languages
39. http://spark.stir.ac.uk/wp-content/uploads/2017/01/Spark-03-Linguistic-Correlates-of-Deception.pdf [C]
40. https://onlinelibrary.wiley.com/doi/10.1002/acp.4215 [C] — deconstructing deception
41. https://www.nature.com/articles/s41599-026-06592-7 [V] — dark traits in employee reviews
42. https://arxiv.org/pdf/2212.07526 [V] — dark triad & online harmful behaviors
43. https://www.tandfonline.com/doi/abs/10.1080/0144929X.2020.1805513 [V] — Facebook language & dark triad
44. https://www.thinkmind.org/articles/securware_2025_1_180_30071.pdf [V] — Cialdini in phishing (Lawall)
45. https://ieeexplore.ieee.org/abstract/document/7351971 [V] — Ferreira & Lenzini
46. https://orbilu.uni.lu/handle/10993/21781 [V] — Ferreira & Lenzini (open access)
47. https://dl.acm.org/doi/10.1109/STAST.2015.10 [V] — Ferreira & Lenzini ACM
48. https://workshop-proceedings.icwsm.org/pdf/2025_38.pdf [V] — persuasion detection ICWSM 2025
49. https://www.frontiersin.org/journals/communication/articles/10.3389/fcomm.2024.1457433/pdf [V] — persuasion ML/NLP survey
50. https://arxiv.org/html/2602.24109v1 [V] — Argus narrative persuasion
51. https://arxiv.org/html/2604.11429v1 [V] — smishing systematic review
52. https://its.ny.gov/news/text-message-scams-dont-get-smished [V]
53. https://helpcenter.trendlife.com/en-us/article/tmka-10305 [V]
54. https://www.keepersecurity.com/blog/2024/02/12/how-to-identify-a-fake-text-message/ [V]
55. https://vali.now/2026/01/16/distinguishing-genuine-messages-from-spam-and-scam-sms/ [V]
56. https://www.pnas.org/doi/10.1073/pnas.1320040111 [V] — Kramer et al. emotional contagion
57. https://pubmed.ncbi.nlm.nih.gov/24889601 [V]
58. https://sml.stanford.edu/publications/2012/emotional-expression-and-contagion-text-based-communication [V]
59. https://www.psychologynoteshq.com/cialdini-persuasion-principles [C]
60. https://www.w3.org/community/argumentation/2016/10/18/generating-and-detecting-persuasive-rhetoric/ [V]

**Part C — shrinkage / IRT / priors**
61. https://vasishth.github.io/IntroBayesSMLP2021/slides/04HLMAdditionalNotesShrinkage.pdf [V]
62. https://www.pymc.io/projects/examples/en/2022.12.0/case_studies/multilevel_modeling.html [V]
63. https://r-statistics.co/Bayesian-Hierarchical-Models-in-R.html [V]
64. https://www2.stat.duke.edu/~pdh10/Teaching/732/Notes/shrinkage.pdf [V]
65. https://stat210a.berkeley.edu/fall-2024/reader/jamesstein.html [V]
66. https://www.cs.cmu.edu/~xuerui/papers/ctr.pdf [V] — beta-binomial EB CTR
67. https://github.com/dgrtwo/ebbr [V]
68. https://andrewpwheeler.com/2018/07/23/sorting-rates-using-empirical-bayes [V]
69. http://www.probabilaball.com/2015/05/beta-binomial-empirical-bayes.html [V]
70. https://link.springer.com/article/10.1007/s41237-024-00244-3 [V] — MIRT recommendation
71. https://dl.acm.org/doi/fullHtml/10.1145/3604915.3608809 [V] — IRT recommender evaluation
72. https://pubmed.ncbi.nlm.nih.gov/10982088/ [V] — IRT health outcomes
73. https://www.pushwoosh.com/blog/push-notification-benchmarks [V]
74. https://www.pushwoosh.com/blog/increase-push-notifications-ctr/ [V]
75. https://growth.airship.com/rs/313-QPJ-195/images/Airship-2025-Push-Notification-Benchmarks-EN.pdf [V]
76. https://www.airship.com/resources/benchmark-report/mobile-app-push-notification-benchmarks-for-2025/ [V]
77. https://batch.com/ressources/etudes/benchmark-notifications-push-crm-mobile [V]
78. https://raiontech.io/blog/whatsapp-response-rate-benchmarks-by-industry [V]
79. https://getkanal.com/blog/whatsapp-marketing-statistics-2026 [V]
80. https://www.infobip.com/blog/whatsapp-statistics [V]

**Part D — context entanglement**
81. https://arxiv.org/pdf/1711.10171 [V] — Intelligent Notification Systems survey
82. https://dl.acm.org/doi/10.1145/2677972.2678003 [V] — context-aware DND
83. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0169162 [V] — Morrison et al.
84. https://research.tees.ac.uk/en/publications/the-effect-of-timing-and-frequency-of-push-notifications-on-usage [V]
85. https://cocoa.ethz.ch/downloads/2017/12/2357_Kuenzler%20et%20al%202017%20CNMS%20-%20State%20of%20Receptivity.pdf [V] — Künzler et al.
86. https://dl.acm.org/doi/abs/10.1016/j.ijhcs.2019.03.001 [V] — IJHCS notification predictor
87. https://doi.org/10.1145/3795011.3795067 [V] — LLM notification timing
88. https://statmodeling.stat.columbia.edu/2019/02/08/fitting-multilevel-models-number-groups-small/ [V]
89. https://statmodeling.stat.columbia.edu/2017/10/11/partial-pooling-informative-priors-hierarchical-variance-par/ [V]

**Local old-project sources (not URLs):** `/tmp/oldproj/crypto-forecasting/MULTI-MODAL PROBABILISTIC CRYPTOCURRENCY FORECASTING SYSTEM 2.0.txt` (§2.5 DQS, §2.6 failure modes), `Crypto_Forecasting_System_v2.txt` (DQS definitions), `phoenix v3.5.txt` / `v3.5.1.txt` (staleness flags, TFT downweighting), `/tmp/oldproj/deposition.txt` (Dark Tetrad, archetypes), `/tmp/oldproj/adaptive life intelligence enviroment system.txt` (§8.1–8.4 IRT/priors/correlation), `/tmp/oldproj/artifical human character dev plan .txt` (effort vs latent aptitude).

*Tagging note: [C] marks claims whose source was located and its abstract/snippet verified, but whose fine detail was not re-extracted this session. [U] items are explicitly labeled derivations for our router, not external facts.*
