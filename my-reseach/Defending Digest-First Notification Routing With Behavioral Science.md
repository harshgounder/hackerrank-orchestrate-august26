# Defending Digest-First Notification Routing With Behavioral Science

Target file: `my-reseach/17_DIGEST_UX_BRIEF.md`

## Executive Summary

Evidence labels used throughout:

- **[V] Verified**: directly supported by a primary study, official document, or first-party statement.
- **[C] Corroborated or conditional**: supported, but the evidence is indirect, cross-domain, context-dependent, or requires a design inference.
- **[U] Unsupported or mischaracterized**: a popular claim that the cited research does not establish, or a claim that needs correction.

- **Digest Beats Silence**: In a randomized field experiment with **237 participants**, batching notifications three times daily improved reported attentiveness, productivity, mood, control, stress, and interruption outcomes; blocking notifications entirely increased anxiety and FoMO [executive_summary[0]] [3]. -> Keep `digest` as the reversible default when value or urgency is uncertain.
- **Hourly Delay Is Not A Digest**: Fitz et al. found little improvement from hourly batching, while three predictable batches produced the broadest benefits [executive_summary[1]] [2]. -> Use a few predictable review windows, not a near-continuous delayed stream.
- **Silence Has A Social Cost**: In a **30-person**, 24-hour no-alert challenge, participants felt more productive and less distracted, but also less responsive, more worried about missing information, and less socially connected [executive_summary[2]] [110]. -> Do not use `mute` merely because a classifier is uncertain.
- **Twenty-Three Minutes Is Not A Recovery Constant**: The famous **23 minutes 15 seconds** describes elapsed time before information workers returned to the same work sphere, often after doing other work. It is not 23 minutes of mental incapacity [executive_summary[3]] [43]. -> Quote it only with this qualification.
- **Alerts Impose Measurable Costs Even When Ignored**: Four unattended call or text alerts significantly increased commission errors in a sustained-attention task; effect sizes were **dz = 0.72** for calls and **dz = 0.54** for texts [executive_summary[4]] [59]. -> `notify` needs a high cost-of-delay threshold.
- **False Alerts Consume Future Credibility**: A 31-day ICU study recorded **2,558,760 alarms** and found **88.8% of annotated arrhythmia alarms were false positives** Drew et al.. -> Treat scarce user attention and alert credibility as budgets.
- **Urgency Is More Than A Keyword**: Receptivity depends on content relevance, sender or app, current activity, phone state, and timing [executive_summary[5]] [74]. -> Require credible consequence plus a real deadline, not words such as "urgent" alone.
- **Confidence Must Be Calibrated, Not Merely Low**: Confidence displays improved trust calibration in an AI-assisted decision experiment, but did not automatically improve combined human-AI accuracy [executive_summary[6]] [127]. -> Use confidence to choose a reversible action, and do not claim that perpetual hedging itself creates trust.
- **The Apple Claim Needs Correction**: Apple's **May 5, 2026** proposed **$250M** agreement concerned advertising of delayed personalized Siri capabilities, not false notification summaries [executive_summary[7]] [104]. The summary failures were a separate 2024-2025 product incident [executive_summary[8]] [30]. -> The settlement warns against capability overclaiming; the summary incident warns against rewriting source content.

Decision-ready conclusion: the router's ordering is defensible. `Notify` should be scarce and consequence-driven, `digest` should absorb uncertainty because it is reversible, and `mute` should require strong evidence of negligible or malicious value.

## 1. Three Daily Batches Beat Both Constant Alerts And Silence

| Evidence | Exact result | Routing implication |
|---|---:|---|
| **[V] Fitz et al. randomized field experiment** | **n = 237**, two weeks, four conditions: normal delivery, hourly batches, three daily batches, and no notifications | Three daily batches are the closest direct evidence for `digest` |
| **[V] Three daily batches** | Participants reported greater attentiveness, productivity, mood, and control, plus lower stress and fewer interruptions | Use a small number of predictable digest windows |
| **[V] Hourly batches** | Produced little change relative to normal delivery | A one-hour queue may preserve most of the interruption burden |
| **[V] No notifications** | Produced higher anxiety and FoMO and few of the three-batch benefits | `Mute` is not a safe uncertainty default |
| **[V] Twenty-four hours without alerts** | **n = 30**; productivity improved, **z = -2.302, p = .011**, and distraction fell, **z = -2.054, p = .020**, but worry about missing notifications rose, **z = -3.001, p = .001** | Silence helps focus but creates monitoring and social costs |

Fitz et al. is the strongest direct case study. The study did not merely compare alerts with no alerts. It separated ordinary delivery, frequent batching, sparse predictable batching, and silence. Only the three-times-daily condition generated the broad pattern of well-being benefits [1_three_daily_batches_beat_both_constant_alerts_and_silence[0]] [3]. This supports a genuine digest, not a short deferral queue.

Pielot and Rello expose the failure mode of aggressive muting. Their volunteers disabled alerts across their devices for 24 hours. Participants became less responsive, **12 of 30** said they checked devices more often, and **8 of 30** reported missing important or urgent information. They also reported lower social connectedness, **z = -2.813, p = .002**, and were more likely to miss professional information, **z = -2.289, p = .011** [1_three_daily_batches_beat_both_constant_alerts_and_silence[1]] [110], [1_three_daily_batches_beat_both_constant_alerts_and_silence[2]] [109]. This is the behavioral mechanism behind "out of sight, out of mind": suppression may remove the reminder, but uncertainty can move the interruption into the user's head and produce manual checking.

**[C] Engagement conclusion:** Delaying a message necessarily sacrifices some immediate opens and replies. Pielot and Rello directly observed lower responsiveness under complete alert removal. However, the available studies do not establish that a later digest lowers total message reading, reply quality, or long-run engagement. The defensible claim is narrower: sparse batching improves attention-related experience while preserving later visibility; muting risks missed information and anxious checking.

**[U] Not established:** There is no universal research-backed "best digest time." Predictability and user control have stronger support than a fixed clock. Let users choose windows and preserve immediate exceptions for credible emergencies.

**Interview answer, under 30 seconds:** "We default uncertainty to digest, not mute, because a 237-person randomized field study found that three daily batches improved attention, productivity, mood, control, and stress, while total blocking increased anxiety and FoMO. A separate no-alert study found more manual checking and missed important information. Digest removes the interruption without making the message disappear."

## 2. The 23-Minute Claim, Seconds-Scale Resumption, And Error Costs

| Study | What was measured | Result that can be defended |
|---|---|---:|
| Mark, Gonzalez, and Harris, 2005 | Naturalistic work-sphere switching among **24 information workers** | **57%** of work spheres were interrupted; workers returned the same day about **77%** of the time; the widely quoted return interval is **23m15s** |
| Mark, Gudith, and Klocke, 2008 | Controlled email work with **48 participants** | Interrupted conditions finished faster but caused significantly higher stress, frustration, effort, and time pressure |
| Stothart, Mitchum, and Yehnert, 2015 | Four unattended phone alerts during a sustained-attention task; final **n = 166** | Commission errors increased; call **dz = 0.72**, text **dz = 0.54** |
| Iqbal and Bailey, 2005/2008 | Interruptions at low- versus high-workload moments and deferral to task breakpoints | Breakpoint delivery reduced resumption lag and annoyance relative to poorly timed interruption |

**[C] The 23-minute figure needs a correction, not deletion.** Mark, Gonzalez, and Harris observed real information workers and organized activity into "working spheres." The frequently repeated **23 minutes 15 seconds** is elapsed time before a person returned to the same sphere after switching. During that interval the worker often completed other activities. It is not a universal neurological recovery period, and it should not be multiplied by every notification to calculate lost labor [2_the_23_minute_claim_seconds_scale_resumption_and_error_costs[0]] [43].

The better causal case comes from controlled experiments. In Mark, Gudith, and Klocke's **48-person** study, uninterrupted participants took **22.77 minutes**, while same-context and different-context interruption conditions took **20.31** and **20.60 minutes**. Participants compensated by working faster, so error rates did not significantly differ. The cost instead appeared in self-report scores on a 1-20 scale: stress rose from **6.92** without interruption to **9.46** and **9.13**; frustration rose from **4.73** to **6.63** and **6.48**; effort rose from **9.50** to **11.04** and **11.52** [2_the_23_minute_claim_seconds_scale_resumption_and_error_costs[1]] [10]. The mechanism is compensatory speed, not necessarily visible task delay.

Stothart et al. provide a cleaner notification case. Participants received four calls or texts but did not answer or handle their phones. Commission errors still increased significantly, **chi-square(2) = 14.15, p < .001**, relative to control [2_the_23_minute_claim_seconds_scale_resumption_and_error_costs[2]] [61]. This rebuts the argument that an alert is harmless if ignored.

Iqbal and Bailey add the design remedy: interrupt at natural breakpoints rather than moments of high mental workload [2_the_23_minute_claim_seconds_scale_resumption_and_error_costs[3]] [63], [2_the_23_minute_claim_seconds_scale_resumption_and_error_costs[4]] [76]. Digest operationalizes this principle by letting the user enter a review episode voluntarily.

**Interview answer, under 30 seconds:** "We do not claim every alert destroys 23 minutes. That number is time until workers returned to the same work sphere, often after other productive work. Controlled studies give the stronger defense: ignored phone alerts increased attention errors, and interrupted workers compensated by rushing while reporting materially more stress and frustration."

## 3. When Alerts Become Wallpaper: Fatigue, Habituation, And Suppression

| Evidence domain | Exposure or reliability | Observed consequence | Transfer status |
|---|---:|---|---|
| Large-scale mobile notifications | Nearly **200M notifications** from more than **40,000 users** | Value and annoyance differed sharply by category; communication was commonly valued despite high volume | **[V] Direct mobile evidence** |
| ICU physiologic monitors | **2,558,760 alarms** across **461 patients** in 31 days | **88.8%** of annotated arrhythmia alarms were false positives | **[C] Strong mechanism, different domain** |
| Healthcare safety review | Published false-alarm estimates of **72%-99%** | High nonactionable volume is associated with missed or delayed response and reduced trust | **[C] Cross-domain warning** |
| Repeated security warnings | Repeated, visually identical warnings | Neural attention and warning adherence decline with repetition; changing warning appearance can slow habituation | **[C] Cross-domain habituation mechanism** |

Sahami Shirazi et al. supply scale without inventing a universal threshold. Their dataset contained close to **200M Android notifications from over 40,000 users** [3_when_alerts_become_wallpaper_fatigue_habituation_and_suppression[0]] [57]. Category mattered: users often valued person-to-person communication even at high volume, while low-value system or promotional material generated a different experience. The actionable lesson is not "more than X alerts causes fatigue." It is that frequency interacts with source, purpose, controllability, and expected value.

Drew et al. show the cry-wolf mechanism in a safety-critical setting. Their observational study captured **2,558,760 unique alarms** over 31 days for **461 consecutive patients**; **88.8% of 12,671 annotated arrhythmia alarms** were false positives PLOS One. An AHRQ review places published clinical false-alarm rates between **72% and 99%** [3_when_alerts_become_wallpaper_fatigue_habituation_and_suppression[1]] [102]. These are not WhatsApp dose-response estimates, but they demonstrate that low precision consumes response credibility.

Anderson et al. provide the cognitive mechanism. With fMRI and behavioral measures, they found that attention to repeated security warnings declines across exposures. Polymorphic warnings that changed visual appearance reduced, but did not abolish, habituation [3_when_alerts_become_wallpaper_fatigue_habituation_and_suppression[2]] [18]. This is the "warning becomes wallpaper" effect.

**[U] No universal smartphone fatigue curve:** The literature does not justify a hard rule such as "users stop noticing after 50 alerts" across people and message types. A router should instead monitor person-specific rates: open latency, dismissals, manual unmute, repeated sender/category volume, false-positive reports, and whether notify precision is falling.

Suppression can also backfire. The Fitz and Pielot studies show that eliminating alerts can increase FoMO, checking, and missed information. The design optimum is selective suppression: remove demonstrably repetitive or malicious alerts, batch uncertain legitimate ones, and preserve interruption for high-cost-of-delay cases.

**Interview answer, under 30 seconds:** "Alarm fatigue is a precision problem as much as a volume problem. In one ICU study, 88.8% of annotated arrhythmia alarms were false, which is how alerts lose credibility. We therefore keep notify scarce. But total suppression also causes anxious checking and missed information, so uncertain legitimate messages go to digest, not mute."

## 4. Urgency Requires Credible Consequence, Deadline, And Context

The mobile literature supports a multi-signal urgency model, not a list of magic words.

| Signal | Evidence | Router treatment |
|---|---|---|
| **Sender and channel** | Messaging and interpersonal communication are often treated as more important than generic app traffic [4_urgency_requires_credible_consequence_deadline_and_context[0]] [57] | Raise priority for verified close contacts, but do not let a compromised contact bypass scam checks |
| **Content relevance** | Receptivity improves when an interruption's content relates to the user's current concerns [4_urgency_requires_credible_consequence_deadline_and_context[1]] [74] | Model semantic relevance, not only notification category |
| **Current interruptibility** | Phone state, activity, and task breakpoint predict whether an alert is well timed [4_urgency_requires_credible_consequence_deadline_and_context[2]] [55] | If cost of delay is low, defer to a breakpoint or digest |
| **Time horizon** | The Now/Later/Never framework explicitly separates immediate, still-useful-later, and no-longer-useful content [4_urgency_requires_credible_consequence_deadline_and_context[3]] [22] | Map immediate credible loss to notify, durable value to digest, no value to mute |
| **History and preference** | PrefMiner argues that notification policy should learn individual preference rules rather than apply one global ranking [4_urgency_requires_credible_consequence_deadline_and_context[4]] [24] | Personalize conservatively and keep risk overrides deterministic |

Pielot et al.'s case study followed **24 mobile-messaging users for two weeks** and modeled whether a message would be viewed within the next few minutes [4_urgency_requires_credible_consequence_deadline_and_context[2]] [55]. Contextual signals such as recent phone use and device state materially helped predict attentiveness. The finding is important because urgency and interruptibility are different: a message can be important but arrive at a bad moment, or be unimportant while the user happens to be available.

Mehrotra and colleagues report an overall notification click rate of **62.52%** in their receptivity work, but the rate varied by notification and context [4_urgency_requires_credible_consequence_deadline_and_context[5]] [155]. A global "people usually click" statistic is therefore not a sufficient urgency rule.

**[C] Family emergency, money loss, and deadlines:** The evidence supports their components rather than a universal ranking. A genuine family emergency combines a high-value relationship, severe consequence, and short response window. Fraud, account takeover, payment failure, expiring travel changes, and same-day logistics combine irreversible or costly loss with a deadline. Those are rational `notify` candidates when the source and content are credible.

**[U] Urgency words alone:** "Urgent," "act now," countdowns, excessive capitalization, and payment threats are also common persuasion and scam devices. They should increase scrutiny, not directly trigger interruption. The router's scam/urgency guard is therefore essential: urgency must survive source validation, warning-safe negation, and consequence checks.

Recommended score components are: severity if ignored, time to harm, reversibility, sender credibility, personal relevance, and current interruptibility. High severity plus short deadline can override context. Uncertain severity or authenticity should remain visible in digest with a warning, not be silently muted.

**Interview answer, under 30 seconds:** "Research says receptivity depends on content, sender or app, activity, and timing, not the word urgent. We notify when there is a credible short deadline and meaningful cost of delay, such as a verified family emergency, fraud risk, or expiring travel change. If urgency is only rhetorical or suspicious, it goes through the scam guard instead."

## 5. Calibrated Confidence Supports Appropriate Reliance, Not Blind Trust

Lee and See define trust as an attitude that an agent will help achieve a goal under uncertainty. Their central human-factors objective is **appropriate reliance**, not maximum trust [5_calibrated_confidence_supports_appropriate_reliance_not_blind_trust[0]] [103]. Too little reliance creates disuse; too much creates misuse. Calibration means trust tracks actual capability.

| Finding | Exact evidence | Design consequence |
|---|---:|---|
| **[V] Confidence can improve calibration** | In Zhang et al.'s first experiment, **72 participants** performed an income-prediction task; the AI was **75% accurate** and unaided humans approximately **65% accurate** | Case-level confidence can help users decide when to rely on AI |
| **[V] Calibration is not enough** | Better trust calibration did not automatically produce higher combined decision accuracy | Keep human override and reversible actions |
| **[V] Miscalibration harms reliance** | Li et al. ran two experiments with **126 participants each**; miscalibrated confidence reduced appropriate reliance and decision efficacy | Never display confidence that is more precise than the model deserves |
| **[C] Accuracy disclosure shapes expectations** | Users respond both to stated model accuracy and experienced performance [5_calibrated_confidence_supports_appropriate_reliance_not_blind_trust[1]] [132] | Explain scope and update trust through observable outcomes |

Zhang et al. manipulated whether people saw AI confidence and explanations. Confidence helped participants distinguish cases in which reliance was more or less warranted, but explanations did not consistently add the expected benefit, and calibration alone did not guarantee better team decisions [5_calibrated_confidence_supports_appropriate_reliance_not_blind_trust[2]] [127], [5_calibrated_confidence_supports_appropriate_reliance_not_blind_trust[3]] [41]. Users still need independent knowledge or an override path.

Li et al. show why an overconfident router is dangerous. Across two **n = 126** experiments, over- and underconfident AI distorted reliance; miscalibration reduced decision efficacy [5_calibrated_confidence_supports_appropriate_reliance_not_blind_trust[4]] [68]. A high-confidence wrong `mute` is especially harmful because the user receives no recovery cue.

**[U] "Never sounding sure creates trust":** The evidence does not support that claim. If every decision is displayed as 0.70-0.87 regardless of true separability, users may learn that the numbers carry little information. Likewise, a 0.95 cap is a prudent policy, not proof of empirical calibration. Calibration must be checked with reliability diagrams, expected calibration error or Brier score, and action-specific false-positive/false-negative rates on held-out and live data.

The router's strongest trust argument is behavioral: uncertain cases receive `digest`, a reversible low-harm action. Confidence should drive the level of intervention. Users need plain-language reasons such as "held because urgency was unclear," not a naked decimal presented as certainty.

**Interview answer, under 30 seconds:** "Human-factors research aims for appropriate reliance, not maximum trust. Confidence displays can improve calibration, but they do not guarantee better decisions, and miscalibrated confidence makes reliance worse. Our confidence controls action severity: uncertainty defaults to reversible digest, while destructive mute requires stronger evidence and remains auditable."

## 6. Apple's $250M Agreement Was About Delayed Siri, Not Summaries

### What happened

**[V]** The primary document is the proposed class settlement in *Peter Landsheft v. Apple Inc.*, Case **5:25-cv-02668-NW**, filed as Document 78-1 on **May 5, 2026**. It creates a proposed **$250M** settlement fund, subject to the agreement's approval conditions [6_apple_s_250m_agreement_was_about_delayed_siri_not_summaries[0]] [104]. Reports describe payments of up to **$95 per eligible device**, subject to claims and the settlement formula [6_apple_s_250m_agreement_was_about_delayed_siri_not_summaries[1]] [126].

The allegation was that Apple marketed more personalized Apple Intelligence Siri capabilities for eligible iPhone 15 Pro and iPhone 16-family devices before those capabilities were available, then delayed them. Apple denied wrongdoing as part of the compromise. The agreement is not an admission that Apple committed false advertising.

### What did not happen

**[U]** Apple did not pay $250M to settle a notification-summary hallucination case. Notification summaries were part of Apple Intelligence's already released feature set. Apple's October 28, 2024 announcement described summaries for notifications, mail, and messages, alongside a more capable Siri [6_apple_s_250m_agreement_was_about_delayed_siri_not_summaries[2]] [123]. The settlement centered on advertised personalized Siri functions that were delayed.

### The separate summary failure

In December 2024 and January 2025, the BBC documented generated summaries that falsely said Luigi Mangione had shot himself and misstated other news, including a premature darts result. The BBC complained that Apple's presentation attached false information to the BBC brand [6_apple_s_250m_agreement_was_about_delayed_siri_not_summaries[3]] [42]. Apple subsequently suspended AI summaries for news and entertainment apps while working on improvements and changed presentation to make AI-generated summaries more distinguishable [6_apple_s_250m_agreement_was_about_delayed_siri_not_summaries[4]] [30]. Apple's current support material gives users controls for summarization and notification filtering [6_apple_s_250m_agreement_was_about_delayed_siri_not_summaries[5]] [124].

### Routing versus rewriting

This contrast is directly relevant. A router changes **when or whether the original message is surfaced**. A summarizer changes **what the user reads**. Generative rewriting can introduce unsupported facts, merge unrelated messages, and transfer reputational harm to the source. Your router should preserve original text, sender, timestamp, and provenance. A warning may be added in a visually separate layer, but it should not silently rewrite the message.

Digest remains the safer uncertainty action because it changes timing while retaining the source. Mute is riskier because it removes visibility, but it still does not fabricate content. The Apple episode supports routing over rewriting when the system cannot guarantee semantic fidelity.

**Interview answer, under 30 seconds:** "The premise needs correction. The May 2026 $250M proposed settlement concerned advertising delayed personalized Siri features, not notification-summary errors. Those errors were a separate incident that caused Apple to suspend news and entertainment summaries. Our router changes timing while preserving the original message, so it avoids the additional semantic risk of AI rewriting."

## 7. Seven Interview Answers To Memorize

| Challenge | Verbatim answer, each under 30 seconds |
|---|---|
| **1. Why is digest your uncertainty default?** | "Digest is the reversible middle action. A 237-person field experiment found three daily batches improved several well-being measures, while total blocking increased anxiety and FoMO. If we are wrong, the user still sees the original message later; a mistaken mute may hide it completely." |
| **2. Does delaying hurt engagement?** | "It can delay immediate opens, and no-alert research found lower responsiveness. But evidence does not show that a real digest destroys total reading or reply quality. We accept a small latency cost to avoid interruption, preserve later visibility, and let genuinely time-sensitive messages bypass the digest." |
| **3. Is every notification really a 23-minute loss?** | "No. Twenty-three minutes is elapsed time until workers returned to the same work sphere, not a fixed recovery penalty. The stronger evidence is that ignored alerts increase errors and that interrupted workers rush while reporting more stress, frustration, effort, and time pressure." |
| **4. Why not mute more aggressively to fight fatigue?** | "Because silence has costs too. In a 24-hour no-alert study, people felt more productive but became less responsive, worried more about missed information, and often checked manually. We mute proven low-value or malicious repetition; uncertain legitimate content remains recoverable in digest." |
| **5. What qualifies as urgent?** | "Urgency needs a credible source, meaningful consequence, and short deadline. A verified family emergency, fraud loss, or expiring travel change can qualify. The word urgent does not: scammers use the same cue, so suspicious urgency increases scrutiny rather than automatically triggering notify." |
| **6. Why cap confidence and admit uncertainty?** | "The goal is calibrated reliance, not appearing certain. Confidence displays can help users rely selectively, but miscalibrated confidence reduces decision quality. Our scores control intervention severity, and uncertain predictions choose digest. We also test calibration rather than treating a 0.95 cap as proof." |
| **7. What does the Apple case prove?** | "It proves two separate risks. The $250M proposed settlement was about overpromising delayed Siri capabilities. The summary incident was about generated text changing the meaning of source notifications. We avoid both by making bounded claims and routing original messages instead of rewriting them." |

These scripts should be spoken as conclusions, with a study offered only if the judge asks for detail. Do not lead with the 23-minute statistic or the clinical 99% figure; both require context.

## Synthesis: Notify, Digest, And Mute Solve Different Loss Functions

| Dimension | `notify` | `digest` | `mute` |
|---|---|---|---|
| **Mechanism** | Interrupt now | Delay visibility to a review episode | Suppress visibility |
| **Best scope** | Credible severe consequence plus short deadline | Valuable or uncertain content with tolerable delay | Proven scam, duplication, or negligible value |
| **Primary benefit** | Avoids irreversible cost of delay | Preserves information while reducing interruption | Removes noise and protects attention |
| **Primary harm** | Errors, stress, annoyance, habituation | Slower immediate response; possible accumulated queue | Missed information, anxiety, manual checking, invisible false negatives |
| **Reversibility** | Low after the interruption occurs | High | Low unless a searchable archive exists |
| **Evidence base** | Interruption and warning-compliance studies | Direct notification-batching experiments | No-alert studies show both focus benefits and social/information costs |
| **Trust requirement** | High precision and explainable urgency | Honest uncertainty and predictable review | Very high precision, auditability, and recovery controls |
| **Failure signal** | Dismissals, ignored critical alerts, declining response | Unread backlog, excessive digest size, missed deadlines | Unmute actions, searches for hidden messages, false-negative reports |

The non-obvious tension is that both notifying and muting can increase cognitive burden. Notify creates an external interruption. Mute can create internal monitoring, FoMO, and repeated manual checking [synthesis_notify_digest_and_mute_solve_different_loss_functions[0]] [109]. Digest is not merely a compromise on a single scale; it changes the interaction mode from externally initiated interruption to user-initiated review.

A second tension concerns urgency and fatigue. Every false urgent alert makes the next genuine alert less credible, as alarm-fatigue and warning-habituation research demonstrates [synthesis_notify_digest_and_mute_solve_different_loss_functions[1]] [102], [synthesis_notify_digest_and_mute_solve_different_loss_functions[2]] [18]. The router should therefore optimize not only the current message but also the future meaning of `notify`. Notify precision is a long-run product asset.

A third tension concerns confidence. An honestly uncertain system should not become indecisive. It should translate uncertainty into a bounded action. The cascade does this correctly: high-cost credible risks can interrupt, uncertain legitimate items remain visible later, and mute requires stronger evidence. This is an application of appropriate reliance [synthesis_notify_digest_and_mute_solve_different_loss_functions[3]] [103] and asymmetric loss: the cost of a false `mute` is usually less reversible than the cost of a false `digest`.

Recommended operating policy:

1. Optimize separate loss functions for `notify`, `digest`, and `mute`; do not use one confidence threshold for all three.
2. Give `mute` the highest evidentiary burden and retain an accessible audit archive.
3. Let high-severity, short-deadline messages bypass batching only after source and scam checks.
4. Offer predictable, user-selectable digest windows and cap digest size through grouping, not rewriting.
5. Preserve original message text and provenance. Keep AI warnings visually separate.
6. Monitor calibration and outcomes per action, sender type, and user, including false mutes and ignored notifies.
7. Treat absence of evidence as a reason to digest, not as evidence that a message is safe to suppress.

## References

1. *Batching smartphone notifications can improve well-being*. https://www.researchgate.net/publication/334490090_Batching_smartphone_notifications_can_improve_well-being
2. *Batching smartphone notifications can improve well-being - Scholars@Duke*. https://scholars.duke.edu/display/pub1402953
3. *Batching smartphone notifications can improve well-being*. https://www.sciencedirect.com/science/article/pii/S0747563219302596
4. *Batching smartphone notifications can improve well-being*. https://www.sciencedirect.com/science/article/abs/pii/S0747563219302596
5. *Batching smartphone notifications can improve well-being.*. https://www.prosocialdesign.org/citations/batching-smartphone-notifications-can-improve-well-being
6. *Task Interruptions*. http://interruptions.net/literature/Trafton-Reviews_HFE-3.pdf
7. *The cost of interrupted work: More speed and stress*. https://www.researchgate.net/publication/221518077_The_cost_of_interrupted_work_More_speed_and_stress
8. *Work Interruptions and Task Switching Research Guide*. http://papersflow.ai/research/topics/personal-information-management-and-user-behavior/work-interruptions-and-task-switching
9. *The cost of interrupted work: more speed and stress*. https://dl.acm.org/doi/10.1145/1357054.1357072
10. *The Cost of Interrupted Work: More Speed and Stress*. https://www.ics.uci.edu/~gmark/chi08-mark.pdf
11. *Alert Fatigue and Smartphone Notifications: A Mixed-methods Study ...*. https://journalajess.com/index.php/AJESS/article/view/2743
12. *Notification fatigue: the silent productivity killer (and how to fix it)*. https://www.meistertask.com/blog/notification-fatigue-the-productivity-killer-explained
13. *Alert Fatigue in Security Operations Centres: Research ...*. https://dl.acm.org/doi/full/10.1145/3723158
14. *Notification Overload Statistics 2026: Push Alerts, Badge Counts, and the ...*. https://speakwiseapp.com/blog/notification-overload-statistics
15. *Rise in 'alert fatigue' risks phone users disabling news notifications ...*. https://www.theguardian.com/media/2025/jun/20/increase-alert-fatigue-phone-users-disable-news-notifications-study-finds
16. *Alarm Fatigue - Making Healthcare Safer III - NCBI*. http://ncbi.nlm.nih.gov/books/NBK555522
17. *Alarm Fatigue : AACN Advanced Critical Care*. http://ovid.com/journals/adcrc/fulltext/10.1097/nci.0b013e3182a903f9~alarm-fatigue-a-patient-safety-concern
18. *Why the Brain Habituates to Security Warnings*. http://scholarsarchive.byu.edu/cgi/viewcontent.cgi?article=2987&context=facpub
19. *Insights into the Problem of Alarm Fatigue with Physiologic ...*. http://journals.plos.org/plosone/article?id=10.1371/journal.pone.0110274
20. *Effective dealing with alarm fatigue in the intensive care unit*. https://www.sciencedirect.com/science/article/abs/pii/S0964339723001775
21. *Understanding User's Receptivity to Mobile Notifications*. https://www.researchgate.net/publication/288154432_My_Phone_and_Me_Understanding_User%27s_Receptivity_to_Mobile_Notifications
22. *Now, Later, Never: A Study of Urgency in Mobile Push ...*. https://link.springer.com/content/pdf/10.1007/978-3-031-20436-4_4.pdf
23. *Now, Later, Never: A Study of Urgency in Mobile Push ...*. https://dlnext.acm.org/doi/10.1007/978-3-031-20436-4_4
24. *INTERPRETABLE MACHINE LEARNING FOR MOBILE ...*. https://www.mircomusolesi.org/papers/getmobile17.pdf
25. *Urgency of Push | MoMM22 - empushy.github.io*. https://empushy.github.io/momm22
26. *Apple Intelligence $250M iPhone Class Action Settlement ...*. https://openclassactions.com/news/apple-intelligence-iphone-16-class-action-settlement-250-million.php
27. *BBC News is complaining to Apple after the tech ...*. https://www.facebook.com/theavclub/posts/bbc-news-is-complaining-to-apple-after-the-tech-companys-latest-ai-summary-appea/963864458943819
28. *Apple suspends AI-generated news alert service after BBC complaint*. https://www.theguardian.com/technology/2025/jan/17/apple-suspends-ai-generated-news-alert-service-after-bbc-complaint
29. *Apple urged to withdraw 'out of control' AI news alerts*. http://bbc.com/news/articles/cge93de21n0o
30. *Apple Intelligence: iPhone AI news alerts halted after errors - BBC*. https://www.bbc.com/news/articles/cq5ggew08eyo
31. *Apple's $250 million Siri AI settlement moves forward*. https://www.igeeksblog.com/apple-siri-ai-settlement-250-million
32. *Apple agrees to $250 million settlement over false advertising – NBC Bay Area*. http://nbcbayarea.com/news/national-international/apple-250-million-settlement-false-advertising-ai-features-iphone/4080286
33. *Apple's $250 Million Siri AI Settlement Finally Moves Forward*. https://www.macobserver.com/news/apples-250-million-siri-ai-settlement-finally-moves-forward
34. *Apple settles lawsuit over late Siri AI features for $250 million*. https://www.reuters.com/legal/litigation/apple-settles-lawsuit-over-late-siri-ai-features-250-million-2026-05-05
35. *$250M iPhone Settlement Proposed in Apple Lawsuit Over Allegedly Misrepresented AI Features*. http://classaction.org/news/250m-iphone-16-settlement-resolves-apple-lawsuit-over-allegedly-misrepresented-ai-features
36. *How to Display AI Confidence Scores | UX/UI Principles*. https://uxuiprinciples.com/en/principles/confidence-indicator-display
37. [[2001.02114] Effect of Confidence and Explanation on Accuracy and Trust Calibration in AI-Assisted Decision Making](http://arxiv.org/abs/2001.02114)
38. *Visual uncertainty cues and the fragility of trust calibration ...*. http://sciencedirect.com/science/article/pii/S2949882126000587
39. *As Confidence Aligns: Exploring the Effect of AI Confidence on Human Self-confidence in Human-AI Decision Making*. http://arxiv.org/html/2501.12868v1
40. *Measuring and Understanding Trust Calibrations for Automated ...*. https://dl.acm.org/doi/fullHtml/10.1145/3544548.3581197
41. [[2001.02114] Effect of Confidence and Explanation on Accuracy and Trust Calibration in AI-Assisted Decision Making](https://arxiv.org/abs/2001.02114)
42. *Apple urged to withdraw 'out of control' AI news alerts*. https://www.bbc.com/news/articles/cge93de21n0o
43. *No task left behind?: examining the nature of fragmented ...*. https://dl.acm.org/doi/10.1145/1054972.1055017
44. *No Task Left Behind? Examining the Nature of Fragmented ...*. https://www.researchgate.net/publication/221516226_No_Task_Left_Behind_Examining_the_Nature_of_Fragmented_Work
45. *What Does Gloria Mark's Research Say About Interruptions at ...*. https://www.aftertone.io/common-productivity-questions/what-does-gloria-marks-research-say-about-interruptions
46. *Case Study 13-1: Gloria Mark's Interruption Research ...*. https://datafield.dev/algorithmic-addiction/part-02/chapter-13/case-study-01.html
47. *Alireza Sahami Shirazi*. https://scholar.google.com/citations?hl=en&user=CTHjWewAAAAJ
48. *Large-scale assessment of mobile notifications*. https://www.semanticscholar.org/paper/Large-scale-assessment-of-mobile-notifications-Shirazi-Henze/6c0353f7abbe654c0dacb5260655d29b8ab4dcd1
49. *Notification Design Psychology: When Alerts Help and When ...*. https://atticusli.com/blog/posts/notification-design-psychology-alerts-help-annoy
50. *Alert Fatigue - PSNet*. https://psnet.ahrq.gov/node/33586/psn-pdf
51. *Habituation of the biological response to repeated ...*. https://www.sciencedirect.com/science/article/pii/S0149763424004652
52. *Fear of missing out: A brief overview of origin, theoretical ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC8283615
53. *A gallery of smartphone notifications - MobileUp Software*. https://mobileup.io/product-news-ideas/a-gallery-of-smartphone-notifications
54. *Anxiety About the Social Consequences of Missed Group ...*. https://psycnet.apa.org/fulltext/2025-36987-001.html
55. *Didn't You See Me Message? Predicting Attentiveness to Mobile ...*. https://pielot.org/pubs/Pielot2014-CHI-AttPred.pdf
56. *(PDF) A Large-scale assessment of mobile notifications*. https://www.researchgate.net/publication/260567525_A_Large-scale_assessment_of_mobile_notifications
57. *Large-scale assessment of mobile notifications*. https://dl.acm.org/doi/10.1145/2556288.2557189
58. *Understanding smartphone notifications' user interactions and ...*. https://nielsvanberkel.com/files/publications/ijhcs2019b.pdf
59. *The Attentional Cost of Receiving a Cell Phone Notification*. https://www.researchgate.net/publication/279457726_The_Attentional_Cost_of_Receiving_a_Cell_Phone_Notification
60. *Attentional Cost of Cell Phone Notifications | PDF*. https://www.scribd.com/document/947027730/Stothart-2015-the-Attentional-Cost-of-Receiving-a-Cell-Phone-Notification
61. *The attentional cost of receiving a cell phone notification. - APA PsycNet*. https://psycnet.apa.org/record/2015-28923-001
62. *Preparing to resume an interrupted task: Effects of prospective ...*. https://act-r.psy.cmu.edu/?p=13600&post_type=publications
63. *Investigating the Effectiveness of Mental Workload as a ...*. https://www.interruptions.net/literature/Iqbal-CHI05-p1489-iqbal.pdf
64. *Scholars@Duke publication: Batching smartphone notifications ...*. https://scholars.duke.edu/publication/1402953
65. *Batching smartphone notifications can improve well-being*. https://www.academia.edu/36928325/Batching_smartphone_notifications_can_improve_well_being
66. *Batching smartphone notifications can improve well-being.*. https://psycnet.apa.org/record/2019-56597-011
67. *Batching Notifications – Prosocial Design Network*. https://www.prosocialdesign.org/library/batching-notifications
68. *Understanding the Effects of Miscalibrated AI Confidence on User Trust, Reliance, and Decision Efficacy*. http://arxiv.org/html/2402.07632v4
69. *Cognitive Forcing Functions Can Reduce Overreliance on AI ...*. https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca21trust.pdf
70. *"Are You Really Sure?" Understanding the Effects of Human Self-Confidence Calibration in AI-Assisted Decision Making | Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems*. http://dl.acm.org/doi/full/10.1145/3613904.3642671
71. *Cognitive Forcing Functions Can Reduce Overreliance on ...*. https://arxiv.org/abs/2102.09692
72. *‪Zana Buçinca‬ - ‪Google Scholar‬*. https://scholar.google.com/citations?hl=en&user=Q_RQYDgAAAAJ
73. [[PDF] Investigating episodes of mobile phone activity as indicators of ...](https://interruptions.net/literature/Fischer-MobileHCI11.pdf)
74. *Effects of content and time of delivery on receptivity to mobile interruptions*. https://dl.acm.org/doi/10.1145/1851600.1851620
75. *Effects of content and time of delivery on receptivity to mobile interruptions*. https://dl.acm.org/doi/pdf/10.1145/1851600.1851620
76. *Effects of Intelligent Notification Management on Users and ...*. http://interruptions.net/literature/Iqbal-CHI08.pdf
77. *Why the Brain Habituates to Security Warnings*. https://scholarsarchive.byu.edu/cgi/viewcontent.cgi?article=2987&context=facpub
78. *Polymorph*. https://usepolymorph.com/
79. *What Do We Really Know about How Habituation to ...*. https://www.cl.cam.ac.uk/events/shb/2017/vance1.pdf
80. *Neurobehavioral Systems*. http://neurobs.com/
81. *Presentation*. http://neurobs.com/presentation
82. *Trust in Automation: Designing for Appropriate Reliance*. https://www.researchgate.net/publication/8555432_Trust_in_Automation_Designing_for_Appropriate_Reliance
83. *Perception of Trust in Automation (Chapter 24)*. http://cambridge.org/core/books/cambridge-handbook-of-applied-perception-research/perception-of-trust-in-automation/2C76865E093BD4BD699ED68805E3F90B
84. *John D. Lee & Katrina A. See (2004) | References - Textbook of Usability*. http://textbookofusability.com/references/lee2004trust.html
85. *(PDF) Trust in Automation: Designing for Appropriate Reliance (2004) | John D. Lee | 4170 Citations*. http://scispace.com/papers/trust-in-automation-designing-for-appropriate-reliance-2uiy4o89ga
86. *Trust In Automation: Designing for Appropriate Reliance*. https://www.academia.edu/515392/Trust_In_Automation_Designing_for_Appropriate_Reliance
87. *The base-rate fallacy and the difficulty of intrusion detection*. http://dl.acm.org/doi/abs/10.1145/357830.357849
88. *The CryWolf*. https://www.centralsquare.com/solutions/public-safety-software/crywolf-false-alarm-management-solution
89. *False Alarm Software . com*. https://www.falsealarmsoftware.com/
90. *The base-rate fallacy and its implications for the difficulty of intrusion detection | Proceedings of the 6th ACM conference on Computer and communications security*. http://dl.acm.org/doi/10.1145/319709.319710
91. *iOS 18.3 Temporarily Removes Notification Summaries for ...*. https://www.reddit.com/r/apple/comments/1i2w65j/ios_183_temporarily_removes_notification
92. *Apple Intelligence notification summaries are honestly pretty bad - Ars Technica*. https://arstechnica.com/apple/2024/11/apple-intelligence-notification-summaries-are-honestly-pretty-bad
93. *iOS 18.3 makes 5 changes to Apple Intelligence ...*. https://9to5mac.com/2025/01/16/ios-18-3-temporarily-disables-apple-intelligence-notification-summaries-for-select-apps-more
94. *Apple Claims It Will Soon 'Further Clarify' Which Notifications Are AI ...*. https://daringfireball.net/2025/01/bbc_news_apple_intelligence_notification_summaries
95. *Landsheft v Apple Proposed Settlement | PDF | Class Action*. https://www.scribd.com/document/1035394118/Landsheft-v-Apple-Proposed-Settlement
96. *Class Action Defense*. http://blogs.duanemorris.com/classactiondefense
97. *Apple Pays $250 Million for Delayed AI Siri Features*. https://aitechspark.com/apple-siri-ai-settlement-delay
98. *Apple Intelligence will fix inaccurate notification summaries*. https://www.idownloadblog.com/2025/01/06/apple-promises-fix-incorrect-apple-intelligence-notification-summaries
99. *Newsroom - Apple*. https://www.apple.com/newsroom
100. *Luigi Mangione*. https://en.wikipedia.org/wiki/Luigi_Mangione
101. *Insights into the Problem of Alarm Fatigue with Physiologic Monitor Devices: A Comprehensive Observational Study of Consecutive Intensive Care Unit Patients | PLOS One*. https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0110274
102. *Alarm Fatigue - Making Healthcare Safer III: A Critical Analysis of Existing and Emerging Patient Safety Practices - NCBI Bookshelf*. https://www.ncbi.nlm.nih.gov/books/NBK555522/
103. *Trust in Automation: Designing for Appropriate Reliance - John D. Lee, Katrina A. See, 2004 *. https://doi.org/10.1518/hfes.46.1.50_30392
104. [[PDF] Landsheft v. Apple Inc. - 5:25-cv-02668](https://www.classaction.org/media/apple-iphone-16-settlement_1.pdf)
105. *Apple settles the consumer Siri lawsuit for $250M*. https://thenextweb.com/news/apple-250m-siri-settlement-landsheft-class-action
106. *Apple's $250 million class-action settlement paves way for ... ABC News - Breaking News, Latest News and Videos https://abcnews.com › GMA › News › story*. https://abcnews.com/GMA/News/apples-250-million-class-action-settlement-paves-payouts/story?id=132706335
107. *Cotchett, Pitre & McCarthy Announces a Proposed $250 ...*. https://www.businesswire.com/news/home/20260505858127/en/Cotchett-Pitre-McCarthy-Announces-a-Proposed-%24250-Million-Settlement-in-Apple-AI-False-Advertising-Case
108. *Productive, anxious, lonely: 24 hours without push ...*. https://dl.acm.org/doi/10.1145/3098279.3098526
109. *Productive, Anxious, Lonely - 24 Hours Without Push ...*. https://arxiv.org/abs/1612.02314
110. *Productive, Anxious, Lonely -24 Hours Without Push ...*. https://pielot.org/pubs/PielotRello2017-MHCI-DoNotDisturb.pdf
111. *Productive, Anxious, Lonely - 24 Hours Without Push Notifications*. https://arxiv.org/abs/1612.02314v3
112. *(PDF) Productive, Anxious, Lonely - 24 Hours Without Push ...*. https://www.researchgate.net/publication/311492712_Productive_Anxious_Lonely_-_24_Hours_Without_Push_Notifications
113. *Notification of Results & Scoring - APCA.org*. https://www.apca.org/about-apca/exam-development-scoring-security/notification-of-results-and-scoring
114. *The relationship between delay of gratification and work ...*. https://www.sciencedirect.com/science/article/pii/S2405844022013998
115. *"Sender has despatched item" notification - eBay Community*. https://community.ebay.co.uk/t5/Member-To-Member-Support/quot-Sender-has-despatched-item-quot-notification/td-p/7956923
116. *Small sample field study:The effects of team-based ...*. https://www.sciencedirect.com/science/article/abs/pii/S1044500522000476
117. [[STUDY] Instant messaging in the hotel industry | LoungeUp](https://en.loungeup.com/blog/study-instant-messaging-in-hospitality-which-guests-use-which-platforms)
118. *Apple to pay $95 million to settle Siri privacy lawsuit - Reuters*. https://www.reuters.com/legal/apple-pay-95-million-settle-siri-privacy-lawsuit-2025-01-02
119. *iPhone owners could get up to $95 from Apple settlement. Here's ...*. https://www.cbsnews.com/news/apple-iphone-settlement-95-payment-how-to-claim
120. *How Notification Batching and Digests Actually Work (2026)*. https://www.suprsend.com/post/notification-batching-and-digest
121. *Scholarly articles for  academic studies notification batching improves outcomes digest delivery ranking evidence*. https://scholar.google.com/scholar?as_sdt=0&as_vis=1&hl=en&oi=scholart&q=academic+studies+notification+batching+improves+outcomes+digest+delivery+ranking+evidence
122. *Understanding preferences for receiving health communications ...*. https://www.tandfonline.com/doi/full/10.1080/03007995.2024.2340720
123. *Apple Intelligence is available today on iPhone, iPad, and Mac - Apple*. http://apple.com/newsroom/2024/10/apple-intelligence-is-available-today-on-iphone-ipad-and-mac
124. *Summarize notifications and reduce interruptions with Apple ...*. https://support.apple.com/guide/mac-help/summarize-notifications-reduce-interruptions-mchldf5e4cb6/mac
125. *What does Apple Intelligence actually do when it's enabled? : r/iphone*. http://reddit.com/r/iphone/comments/1pc6fjv/what_does_apple_intelligence_actually_do_when_its
126. *$250M iPhone Settlement Proposed in Apple Lawsuit Over Allegedly Misrepresented AI Features*. https://www.classaction.org/news/250m-iphone-16-settlement-resolves-apple-lawsuit-over-allegedly-misrepresented-ai-features
127. *Effect of Confidence and Explanation on Accuracy and Trust Calibration in AI-Assisted Decision Making*. https://arxiv.org/pdf/2001.02114
128. *LLM Calibration and Uncertainty Quantification in Production ...*. https://zylos.ai/research/2026-04-18-llm-calibration-uncertainty-production-agents
129. *Investigating appropriate reliance on AI-Based decision ...*. https://www.tandfonline.com/doi/full/10.1080/12460125.2025.2593251
130. *Calibrating AI Reliance—A Physician's Superhuman ...*. https://jamanetwork.com/journals/jama-health-forum/fullarticle/2831560
131. *Teaching AI models to say "I'm not sure" | MIT News | Massachusetts Institute of Technology*. http://news.mit.edu/2026/teaching-ai-models-to-say-im-not-sure-0422
132. *Understanding the Effect of Accuracy on Trust in Machine ... Microsoft https://www.microsoft.com › research › publication › un...*. https://www.microsoft.com/en-us/research/publication/understanding-the-effect-of-accuracy-on-trust-in-machine-learning-models
133. *Understanding the Effect of Accuracy on Trust in Machine ... Semantic Scholar https://www.semanticscholar.org › paper › Understandi...*. https://www.semanticscholar.org/paper/Understanding-the-Effect-of-Accuracy-on-Trust-in-Yin-Vaughan/b4b1cbd74029f46ef9b462290a46111217552761
134. *Understanding the Effect of Accuracy on Trust in Machine ... Microsoft https://www.microsoft.com › research*. https://www.microsoft.com/en-us/research/publication/understanding-the-effect-of-accuracy-on-trust-in-machine-learning-models-2?lang=ko-kr
135. *…  appropriate  trust  in  AI  through  transparency  and  …*. https://scholar.google.ca/scholar_url?ei=wNFEaoaZLqPrieoPmdHY0Qc&hl=en&oi=scholarr&sa=X&scisig=ANDmEU6tjFJYrwIW81F6G1kDHAV1&url=https%3A%2F%2Fdl.acm.org%2Fdoi%2Fpdf%2F10.1145%2F3613905.3638184
136. *What is a good accuracy score in Machine Learning?*. https://deepchecks.com/question/what-is-a-good-accuracy-score-in-machine-learning
137. *Alert Fatigue*. https://psnet.ahrq.gov/primer/alert-fatigue
138. *Push notification psychology: How timing and messaging ...*. https://customer.io/learn/mobile-marketing/push-notification-psychology
139. *Reliability-targeted behaviour factor evaluation for code ...*. https://crocee.grad.hr/event/1/contributions/102/attachments/40/253/025_CroCEE_ID_125.pdf
140. *Gilson Engineering*. https://www.linkedin.com/company/gilsoneng
141. *New Research: Sleep Doesn’t Silence Threat Detection in the ...*. https://hearinghealthmatters.org/hearing-news-watch/2025/sleep-alarm-threat-detection
142. *The impact of alarm sounds on patient sleep in the intensive ...*. https://www.sciencedirect.com/science/article/pii/S0883944126001905
143. *Seismic reliability implied by behavior‐factor‐based design*. https://onlinelibrary.wiley.com/doi/abs/10.1002/eqe.3546
144. *Reuters Institute for the Study of Journalism*. https://reutersinstitute.politics.ox.ac.uk/
145. *Reuters Institute Digital News Report 2025*. https://reutersinstitute.politics.ox.ac.uk/sites/default/files/2025-06/Digital_News-Report_2025.pdf
146. *Digital News Report 2025*. https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2025
147. *Digital News Report 2026 | Reuters Institute for the Study of Journalism*. http://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026
148. *Overview and key findings of the 2026 Digital News Report | Reuters Institute for the Study of Journalism*. http://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/dnr-executive-summary
149. *Reinforcement Learning by Probability Matching*. http://papers.neurips.cc/paper/1042-reinforcement-learning-by-probability-matching
150. *Probability Matching and Reinforcement Learning*. https://figshare.le.ac.uk/articles/report/Probability_Matching_and_Reinforcement_Learning/10100066
151. *Human Reliability Jobs, Employment*. https://www.indeed.com/q-human-reliability-jobs.html
152. *Human probability matching behaviour in response to alarms of ...*. https://www.tandfonline.com/doi/abs/10.1080/00140139508925269
153. *Human probability matching behaviour in response to alarms of ...*. https://psycnet.apa.org/record/1996-18957-001
154. *Mirco Musolesi*. https://www.mircomusolesi.org/
155. *My Phone and Me: Understanding People’s Receptivity to Mobile ...*. https://jovermeulen.com/uploads/Research/MehrotraPejovicVermeulenHendleyMusolesi_chi2016.pdf
156. *My Phone and Me: Understanding People's Receptivity to Mobile ...*. https://dl.acm.org/doi/10.1145/2858036.2858566
