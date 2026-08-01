# Designing a Psychology-Grounded WhatsApp Notification Router

## Executive Summary

- **Interruption Has a Real Cognitive Price**: Audible or vibrating notifications can impair attention even when the recipient does not open the message, while interrupted workers may compensate by working faster at the cost of greater stress and frustration [executive_summary[0]] [27]; [executive_summary[1]] [14]. **CORROBORATED** -> `notify` should require evidence of time-sensitive value, not merely attention-grabbing language.
- **Timing Can Be as Important as Content**: Delivering alerts at task breakpoints reduced frustration and reaction time in Iqbal and Bailey's experiment, with an average deferral of 88.6 seconds [executive_summary[2]] [47]. **VERIFIED** -> delay noncritical alerts until an activity transition rather than suppressing them permanently.
- **Importance Is Not Salience**: A loud tone, all-caps demand, or red warning can capture attention without establishing credibility or harm from delay; notification salience itself can disrupt performance [executive_summary[1]] [14]. **INFERRED** -> calculate urgency from deadline, consequence, actionability, sender reliability, and context, while treating emotional intensity as a possible scam signal.
- **Scams Combine Persuasion Cues**: Authority, conformity, relationship maintenance, and the need to form an accurate view of reality are established compliance mechanisms [executive_summary[3]] [95]. Indian digital-arrest schemes operationalize these mechanisms through spoofed calls, police or government impersonation, and FedEx-themed stories [executive_summary[4]] [91]. **CORROBORATED** -> escalate risk when authority, fear, urgency, secrecy, and payment requests co-occur.
- **Trust Must Be Behavioral, Not Cosmetic**: In multi-state Indian fieldwork, the immediate sender and existing ideological or family ties strongly shaped whether users trusted and forwarded WhatsApp content [executive_summary[5]] [16]. **VERIFIED** -> use verified identity, relationship history, account age, historical consistency, and independent domain checks; never equate a familiar display name with authenticity.
- **Social Pressure Is Real but Read-Receipt Causality Is Understudied**: WhatsApp's two blue ticks disclose that a message was read [executive_summary[6]] [75], and a 2026 preprint found reciprocal response-speed patterns in 3.4M WhatsApp and Instagram messages [executive_summary[7]] [63]. **INFERRED** -> read status can create an availability expectation, but it should not be treated as proof that a user wants immediate alerts.
- **Personality Effects Exist but Are Too Weak for Stereotyping**: A CHI field study of 20 people and 10,372 notifications found that cognitive, physical, content, and personality factors influenced receptivity, but its personality analysis used only 11 participants [executive_summary[8]] [155]. **VERIFIED** -> prioritize each user's observed behavior over inferred introversion, extraversion, or neuroticism.
- **Older Users Need Safety Support, Not Blanket Muting**: Two studies found that older age was associated with poorer discrimination between phishing and safe messages, although both studies had important demographic and design limitations [executive_summary[9]] [40]; [executive_summary[10]] [36]. **CORROBORATED** -> provide stronger verification and simpler warnings, while preserving access to genuine family and health messages.
- **Digest Is the Best Borderline State**: Batching notifications three times daily reduced stress and improved reported well-being, whereas turning alerts off increased anxiety and fear of missing out in one field experiment [executive_summary[11]] [87]. A later disabling intervention did not reduce objective checking or screen time and increased FoMO [executive_summary[12]] [56]. **CORROBORATED** -> default uncertain, non-dangerous content to a predictable digest, not permanent mute.
- **India Requires Local Features Without Cultural Essentialism**: Indian WhatsApp misinformation is shaped by trusted senders, civic-duty narratives, and local social ties, while official Indian channels identify KYC-update, government-impersonation, payment, and SIM-related fraud communications [executive_summary[5]] [16]; [executive_summary[13]] [178]. **CORROBORATED** -> learn sender roles and language patterns locally, but do not lower safety standards simply because a sender is an elder, relative, administrator, or authority figure.

## A. Attention and Interruption Science: Notify Only When Delay Costs More

1. **VERIFIED - Interruptions induce compensatory stress.** In a laboratory study of 48 participants, interrupted workers completed the principal task faster than the uninterrupted baseline, but reported significantly greater stress, frustration, effort, and time pressure [a_attention_and_interruption_science_notify_only_when_delay_costs_more[0]] [27]. Faster completion is therefore not evidence that interruption is harmless.

   **Router implication:** Measure successful routing by stress, unwanted-interruption rate, and post-alert errors as well as response speed.

2. **VERIFIED - A notification can disrupt attention without being opened.** Stothart, Mitchum, and Yehnert found that cellular notifications alone significantly disrupted performance on an attention-demanding task; the disruption was comparable in magnitude to active phone use in their experiment [a_attention_and_interruption_science_notify_only_when_delay_costs_more[1]] [14]. Ward and colleagues separately found that a smartphone's mere presence reduced available working-memory and fluid-intelligence performance, particularly among participants reporting high phone dependence [a_attention_and_interruption_science_notify_only_when_delay_costs_more[2]] [15].

   **Router implication:** Sound, vibration, lock-screen appearance, and message delivery must be separate controls. A silent digest is not cognitively equivalent to an interruptive alert.

3. **CORROBORATED - Resumption depends on cues and breakpoints.** Altmann and Trafton's memory-for-goals account shows that interruption duration and retrieval cues affect resumption lag [a_attention_and_interruption_science_notify_only_when_delay_costs_more[3]] [29]. Iqbal and Bailey found that breakpoint delivery reduced frustration and reaction time relative to immediate delivery, while deferring notifications by an average of 88.6 seconds [a_attention_and_interruption_science_notify_only_when_delay_costs_more[4]] [47].

   **Router implication:** For `digest`-eligible messages, wait for screen unlock, app switch, call completion, navigation stop, or a calendar transition. Never infer a breakpoint from microphone content; use privacy-preserving on-device state.

4. **VERIFIED - Context can predict, but not perfectly determine, interruptibility.** Fogarty and colleagues modeled highly non-interruptible office states with 82.4% accuracy in a small four-person field dataset; whether anyone was speaking was the strongest simple signal [a_attention_and_interruption_science_notify_only_when_delay_costs_more[5]] [48]. Mehrotra and colleagues collected 10,372 notifications from 20 users and found that physical activity, cognitive context, message content, and individual characteristics affected receptivity [a_attention_and_interruption_science_notify_only_when_delay_costs_more[6]] [155].

   **Router implication:** Treat context as a probability and retain an emergency override. Meetings, driving, sleep, and calls should raise the notify threshold, not create an absolute block.

5. **INFERRED - A defensible ranking criterion is expected delay harm minus interruption cost.** Compute `notify_score = credibility x probability_of_urgency x severity_of_delay x user_relevance x actionability`, then subtract `current_interruption_cost + safety_risk`. Salience, novelty, and emotional language should not independently produce `notify` because the same cues are easy for scammers to manufacture [a_attention_and_interruption_science_notify_only_when_delay_costs_more[1]] [14]; [a_attention_and_interruption_science_notify_only_when_delay_costs_more[7]] [95].

   **Router implication:** Require both time sensitivity and credible personal relevance. Novelty is a tie-breaker, not a primary trigger.

O'Conaill and Frohlich's 1995 workplace research is historically associated with this literature, but no numerical claim from it is used here because the primary paper was not recovered. The quantitative design rules instead rest on the verified studies above.

## B. Trust Calibration and Deception: Detect Cue Combinations, Not Single Keywords

1. **VERIFIED - Influence exploits ordinary social goals.** Cialdini and Goldstein organize compliance and conformity around three goals: forming an accurate perception of reality, maintaining meaningful relationships, and preserving a favorable self-concept [b_trust_calibration_and_deception_detect_cue_combinations_not_single_keywords[0]] [95]. Authority, scarcity, social proof, reciprocity, liking, and consistency are persuasive because they provide cognitive shortcuts toward those goals, not because victims are irrational.

   **Router implication:** Detect clusters such as authority plus deadline plus threatened loss, rather than treating any one word as malicious.

2. **CORROBORATED - Indian digital-arrest fraud combines impersonation, fear, isolation, and urgency.** India's Ministry of Home Affairs describes international spoofed calls used in fake digital arrests, FedEx scams, and impersonation of government or police officials [b_trust_calibration_and_deception_detect_cue_combinations_not_single_keywords[1]] [91]. A documented victim account describes a caller claiming that a FedEx parcel contained drugs, moving the victim to a video call, and presenting men in police uniform [b_trust_calibration_and_deception_detect_cue_combinations_not_single_keywords[2]] [121].

   **Router implication:** A message or call mentioning a parcel plus contraband, police, video-call monitoring, secrecy, or a transfer should trigger a high-friction warning and suppress direct payment links.

3. **VERIFIED - KYC and OTP fraud converts institutional familiarity into credential theft.** An RBI awareness initiative warns about unsolicited contact, suspicious links, credential requests, OTP disclosure, remote-access applications, and messages threatening account consequences [b_trust_calibration_and_deception_detect_cue_combinations_not_single_keywords[3]] [152]. Sanchar Saathi explicitly accepts reports about suspected fraud involving bank accounts, wallets, SIMs, utilities, KYC updates, and government impersonation [b_trust_calibration_and_deception_detect_cue_combinations_not_single_keywords[4]] [178].

   **Router implication:** Detect `KYC/account/SIM/wallet` plus `update/blocked/expired` plus `link/OTP/PIN/app install/payment`; compare URLs and phone numbers with independently verified institutional endpoints.

4. **CORROBORATED - Familiarity is useful but can be weaponized.** Banaji and Bhat found that the immediate sender and existing family or ideological ties were central to forwarding decisions in their Indian fieldwork [b_trust_calibration_and_deception_detect_cue_combinations_not_single_keywords[5]] [16]. Caller-ID spoofing and account takeover can imitate precisely those trust signals [b_trust_calibration_and_deception_detect_cue_combinations_not_single_keywords[6]] [3].

   **Router implication:** Sender familiarity may raise relevance, but verification should depend on stable keys, account history, unusual-device signals, language consistency, and out-of-band confirmation for money or secrets.

5. **VERIFIED - Older age can reduce phishing discrimination, but age is not destiny.** In 65 cognitively healthy adults aged 54 to 83, older age correlated with poorer discrimination between safe and malicious emails [b_trust_calibration_and_deception_detect_cue_combinations_not_single_keywords[7]] [40]. A separate 182-person study spanning ages 18 to 90 found that older age predicted poorer laboratory discrimination and greater susceptibility during a 30-day simulated phishing task, with cognition moderating some risk [b_trust_calibration_and_deception_detect_cue_combinations_not_single_keywords[8]] [36].

   **Router implication:** Offer clearer provenance, a one-tap "call the real institution" action, and family-assisted verification where the user chooses it. Do not silently mute financial messages based on age.

The requested Unit 42 angle did not yield a Unit 42 source that experimentally validates urgency or authority as psychological weights. Its material is useful for current threat intelligence, but the persuasion model here rests on Cialdini and Goldstein plus official Indian scam evidence [b_trust_calibration_and_deception_detect_cue_combinations_not_single_keywords[9]] [195].

## C. Messaging Reciprocity: Model Relationships Without Manufacturing Obligation

1. **VERIFIED - Response speed can become reciprocal.** Martin, Hakobyan, and Drimalla analyzed 3,423,575 messages from 889 chats donated by 97 WhatsApp and Instagram users. Partners' response-speed distributions showed reciprocity, although the work is a 2026 preprint and its donors are not a representative population [c_messaging_reciprocity_model_relationships_without_manufacturing_obligation[0]] [63].

   **Router implication:** A user's stable reply pattern with a particular sender is more useful than a universal rule that "friends are urgent."

2. **INFERRED - Read receipts can transform a private delay into a visible social delay.** WhatsApp officially defines two blue ticks as a read receipt [c_messaging_reciprocity_model_relationships_without_manufacturing_obligation[1]] [75]. The direct causal evidence that blue ticks force replies is weak in the reviewed literature, so obligation should be treated as a hypothesis supported indirectly by response reciprocity, not as a verified effect [c_messaging_reciprocity_model_relationships_without_manufacturing_obligation[0]] [63].

   **Router implication:** Do not boost urgency merely because read receipts are enabled. Instead, let users delay visible acknowledgement or preview digest items without marking them read where platform rules permit.

3. **VERIFIED - Family-group membership can support older adults, but more groups are not necessarily better.** In an Israeli survey of 427 adults aged 64 and above, 42.6% belonged to a family WhatsApp group. Membership, but not the number of groups, predicted higher well-being, lower loneliness, and more positive self-perceptions of aging; the cross-sectional design does not establish causality [c_messaging_reciprocity_model_relationships_without_manufacturing_obligation[2]] [130].

   **Router implication:** Preserve family-group access while ranking individual messages by caregiver role, direct mention, health or travel actionability, and the user's response history.

4. **VERIFIED - Messaging adoption itself can reflect family obligation.** A qualitative study of 40 WhatsApp users aged 65 and above in Istanbul described adoption as partly driven by family and work requirements; participants also reported avoiding contentious group topics to preserve harmony [c_messaging_reciprocity_model_relationships_without_manufacturing_obligation[3]] [133]. The study is not India-specific and should not be generalized mechanically.

   **Router implication:** A polite or ritual message can be socially meaningful without requiring immediate interruption; route it to digest unless it contains a direct request, deadline, or health/safety content.

5. **INFERRED - Group type should change the prior, not dictate the outcome.** A caregiver dyad may have high delay costs; a school group may contain rare deadline-critical notices amid routine posts; a housing-society group may contain local safety alerts; a business broadcast is usually less reciprocal. These distinctions follow from relationship-specific response patterns and family-group evidence, but require local validation [c_messaging_reciprocity_model_relationships_without_manufacturing_obligation[0]] [63]; [c_messaging_reciprocity_model_relationships_without_manufacturing_obligation[2]] [130].

   **Router implication:** Learn separate sender-group-user thresholds. Direct mentions and verified administrator notices can increase rank, but administrator status must not override scam detection.

Dunbar's number originates as a proposed relationship between neocortex size and social-group size, not as a rule for mobile interruption Dunbar, 199290081-J). **INFERRED:** do not encode 150, group size, or member count as an urgency threshold; use interaction density, sender role, and message-level actionability instead.

## D. Individual Differences: Learn Preferences From Behavior, Not Demographic Stereotypes

1. **VERIFIED - Personality can affect receptivity, but the evidence is small.** Mehrotra et al. found that extraversion increased perceived disruption and that extraversion and neuroticism influenced viewing or decision timing, but personality data were available for only 11 participants [d_individual_differences_learn_preferences_from_behavior_not_demographic_stereotypes[0]] [155].

   **Router implication:** Use personality only when explicitly supplied by the user, with low weight and an explanation. Never infer a durable personality label from a few notification interactions.

2. **VERIFIED - FoMO is associated with engagement and younger age, not proven to be caused by notifications.** Przybylski and colleagues developed a 10-item FoMO scale, found higher FoMO among younger respondents, and associated FoMO with lower need satisfaction, lower mood and life satisfaction, and greater social-media engagement [d_individual_differences_learn_preferences_from_behavior_not_demographic_stereotypes[1]] [142]. Their main evidence was cross-sectional.

   **Router implication:** Frequent checking by a teen or anxious user may represent distress rather than a preference for more alerts. Optimize for chosen goals and well-being, not raw engagement.

3. **CORROBORATED - Older adults may need more phishing support while retaining relational access.** The two age-phishing studies support weaker malicious-safe discrimination with age, while family WhatsApp membership is associated with social benefits in older adults [d_individual_differences_learn_preferences_from_behavior_not_demographic_stereotypes[2]] [40]; [d_individual_differences_learn_preferences_from_behavior_not_demographic_stereotypes[3]] [36]; [d_individual_differences_learn_preferences_from_behavior_not_demographic_stereotypes[4]] [130].

   **Router implication:** Use stronger verification and accessible warnings, not age-based suppression. Provide larger text, plain language, voice playback, and a trusted-contact verification option as user-controlled accessibility features.

4. **INFERRED - Behavioral history reveals conditional preference, not global preference.** A reply is stronger evidence of desired action than an open; an immediate dismissal suggests low current value; repeated muting suggests channel overload; a report is strong negative safety feedback. All are confounded: users may open accidentally, dismiss while busy, or fail to reply because the router notified them at a bad time [d_individual_differences_learn_preferences_from_behavior_not_demographic_stereotypes[0]] [155].

   **Router implication:** Estimate preferences separately by sender, group, content class, hour, and context. Use recency weighting, confidence intervals, and minimum sample sizes before changing policy.

5. **INFERRED - The feedback hierarchy should be asymmetric.** Treat `reported` as the strongest safety-negative signal, `muted` as a strong channel-level negative, repeated `dismissed` as a moderate context-sensitive negative, `replied` as a strong action-value positive, and `opened` as a weak interest positive. Quiet-hour overrides are explicit preferences and should outweigh inferred engagement [d_individual_differences_learn_preferences_from_behavior_not_demographic_stereotypes[5]] [89].

   **Router implication:** Show users why a threshold changed and provide one-tap corrections such as "always notify from this sender," "digest this group," and "this was urgent."

## E. Digital Well-Being: Predictable Digests Beat Total Silence

1. **VERIFIED - High notification volume is normal, but response expectations differ by source.** In a one-week field study of 15 Android users, participants received a mean of about 65 notifications daily; messenger notifications were viewed within approximately 3.5 to 6.6 minutes. Silent mode did not significantly slow viewing in this small sample [e_digital_well_being_predictable_digests_beat_total_silence[0]] [57].

   **Router implication:** Use sender and content class when predicting response. Sound is not always necessary for timely awareness.

2. **VERIFIED - Batching can improve well-being, while total shutdown can backfire.** Fitz and colleagues randomized 237 Android users to notification policies over two weeks. Three daily batches reduced stress and increased reported well-being; completely switching notifications off increased anxiety and FoMO, while hourly batching produced little change [e_digital_well_being_predictable_digests_beat_total_silence[1]] [87].

   **Router implication:** Deliver digest at predictable, user-selected times, with emergency exceptions.

3. **VERIFIED - Disabling alerts does not necessarily reduce checking.** In an Android randomized trial with 205 young adults, a one-week notification-disabling intervention reduced perceived checking-habit strength but did not change objective checking frequency, screen time, or perceived productivity; FoMO increased [e_digital_well_being_predictable_digests_beat_total_silence[2]] [56].

   **Router implication:** Do not equate fewer alerts with less phone use. Evaluate objective checking, stress, missed-important-message rate, and user control separately.

4. **VERIFIED - Phantom vibration is associated with anxiety and checking, but causality is unknown.** A 2026 cross-sectional survey of 553 university students found that 41.4% reported phantom vibrations and that the experience was associated with anxiety and nighttime checking. Its single-university convenience sample cannot establish that notifications caused those outcomes [e_digital_well_being_predictable_digests_beat_total_silence[3]] [59].

   **Router implication:** Repeated nighttime checking or user-reported phantom alerts should prompt an optional well-being suggestion, not automatic psychiatric profiling.

5. **CORROBORATED - Autonomy is part of the intervention.** Self-Determination Theory identifies autonomy, competence, and relatedness as basic psychological needs [e_digital_well_being_predictable_digests_beat_total_silence[4]] [89]. Batching preserves connection while making interruption timing more controllable, whereas permanent muting can threaten relatedness and certainty [e_digital_well_being_predictable_digests_beat_total_silence[1]] [87].

   **Router implication:** `digest` should be reversible, inspectable, and scheduled by the user. `mute` should be reserved for explicit preference, high-confidence spam, abuse, or dangerous content.

**INFERRED - Abandonment failure mode:** Over-alerting can teach a user that the only effective control is to mute the entire application. The evidence above supports overload and control concerns, but the exact transition to "mute everything" should be tested rather than assumed [e_digital_well_being_predictable_digests_beat_total_silence[0]] [57]; [e_digital_well_being_predictable_digests_beat_total_silence[1]] [87].

## F. India-First Routing: Respect Relationships Without Trusting Every Forward

1. **VERIFIED - Trusted ties are a major distribution mechanism.** Banaji and Bhat conducted 65 interviews and 16 focus groups involving 275 users in Karnataka, Maharashtra, Madhya Pradesh, and Uttar Pradesh, and analyzed more than 1,000 pieces of WhatsApp content. The immediate sender, family or ideological ties, and a perceived civic duty to warn others shaped forwarding [f_india_first_routing_respect_relationships_without_trusting_every_forward[0]] [16].

   **Router implication:** Add features for forwarded status, forwarding depth where available, sender relationship, prior correction history, local-language fear narratives, and calls to warn an in-group about an out-group.

2. **VERIFIED - Authority and fear are locally instantiated in digital-arrest scams.** Official Indian releases identify fake digital arrest, FedEx, government, and police impersonation using spoofed international calls [f_india_first_routing_respect_relationships_without_trusting_every_forward[1]] [91]. Financial-cybercrime victims can report via 1930 or cybercrime.gov.in [f_india_first_routing_respect_relationships_without_trusting_every_forward[2]] [1].

   **Router implication:** Detect Hindi, English, and code-mixed variants of `digital arrest`, `parcel`, `drugs`, `customs`, `police`, `CBI`, `money laundering`, `stay on video`, and `transfer for verification`; surface 1930 and the official portal.

3. **VERIFIED - India's official fraud taxonomy includes everyday service pretexts.** Sanchar Saathi's Chakshu flow covers suspected fraud communications through calls, SMS, or WhatsApp involving bank accounts, wallets, SIMs, gas, electricity, KYC updates, government impersonation, and sextortion. It distinguishes suspected fraud from unsolicited commercial communication and directs people who have already lost money to 1930 or cybercrime.gov.in [f_india_first_routing_respect_relationships_without_trusting_every_forward[3]] [178].

   **Router implication:** Locale-specific detection should include service-disconnection threats, KYC-expiry language, remote-app installation, OTP/PIN requests, and payment links, plus a report-to-Chakshu action for recent suspected communications.

4. **INFERRED - Family rituals and actionable family messages need different treatment.** Blessings, festival greetings, "good morning" images, chain messages, and general health advice can be socially meaningful but usually have low delay cost; a direct caregiver request, medication problem, missed call from an elderly parent, or urgent health update can have high delay cost. Indian fieldwork supports the importance of trusted ties, but it does not justify assuming that every family forward is urgent [f_india_first_routing_respect_relationships_without_trusting_every_forward[0]] [16].

   **Router implication:** Create separate classifiers for ritual greeting, chain/forward, unverified health claim, direct request, caregiver update, and emergency. Default rituals to digest; verify risky health claims; notify on credible direct health action.

5. **INFERRED - Hierarchy must be represented as a user-specific sender role, not an India-wide stereotype.** Elder, teacher, school administrator, housing-society officer, employer, and government official may carry authority, but authority also increases scam leverage [f_india_first_routing_respect_relationships_without_trusting_every_forward[4]] [95]; [f_india_first_routing_respect_relationships_without_trusting_every_forward[1]] [91].

   **Router implication:** Let an authenticated role raise relevance only after identity verification. Never let title, honorific, uniform image, or group-admin status bypass the safety gate.

6. **INFERRED - High-context cues require local evaluation.** Kinship terms, honorifics, indirect requests, code-mixing, voice notes, emojis, and references to shared events can carry actionability that a literal English classifier misses. The specific feature list is a product hypothesis; validate it across Indian languages, regions, ages, religions, castes, and urban-rural contexts rather than assigning a single "Indian culture" prior [f_india_first_routing_respect_relationships_without_trusting_every_forward[0]] [16].

   **Router implication:** Use multilingual semantic models and user-confirmed sender roles, then audit false negatives by language and cohort.

## Table 1 - When to Interrupt a Human

The weights are design priorities, not psychometric constants. **INFERRED:** they should initialize the model and then be calibrated through user-controlled experiments.

| Rank | Factor | Psychological basis | Weight (1-5) | Source | Feature in the system |
|---:|---|---|---:|---|---|
| 1 | Credible imminent harm from delay | Interruption is justified when avoiding delay outweighs cognitive cost | 5 | [table_1_when_to_interrupt_a_human[0]] [27]; [table_1_when_to_interrupt_a_human[1]] [14] | Deadline extraction, health/safety/financial consequence, event time, calibrated urgency probability |
| 2 | Verified sender and relationship-specific action value | Trusted ties shape attention and forwarding, but identity can be spoofed | 5 | [table_1_when_to_interrupt_a_human[2]] [16]; [table_1_when_to_interrupt_a_human[3]] [91] | Cryptographic or platform verification, contact history, normal device/language pattern, relationship role |
| 3 | User's current non-interruptibility | Workload, conversation, task state, and activity predict receptivity | 5 | [table_1_when_to_interrupt_a_human[4]] [48]; [table_1_when_to_interrupt_a_human[5]] [155] | Quiet hours, driving, meeting/call state, sleep, device activity, on-device breakpoint prediction |
| 4 | Direct, time-bounded action request | Actionability distinguishes importance from emotional salience | 4 | [table_1_when_to_interrupt_a_human[6]] [47] | Direct mention, question/request classifier, due time, calendar or travel dependency |
| 5 | Caregiver or dependent-person relevance | Family messaging can support older-adult connection; urgent care has asymmetric delay cost | 4 | [table_1_when_to_interrupt_a_human[7]] [130] | User-confirmed caregiver/dependent role, health-action classifier, repeated calls |
| 6 | Safety-risk cue combination | Authority, fear, urgency, and secrecy can manufacture compliance | 5, negative gate | [table_1_when_to_interrupt_a_human[8]] [95]; [table_1_when_to_interrupt_a_human[9]] [178] | Scam ensemble, URL/domain mismatch, OTP/payment/remote-app request, impersonation and spoofing signals |
| 7 | Historical response to this sender and class | Receptivity is person-, content-, and context-dependent | 3 | [table_1_when_to_interrupt_a_human[5]] [155] | Recency-weighted replies, opens, dismissals, mutes, reports, user corrections |
| 8 | Group role and directness | Group membership alone does not determine importance | 3 | [table_1_when_to_interrupt_a_human[7]] [130] | Direct mention, verified admin, school/society/caregiver group type, broadcast indicator |
| 9 | Novelty or deviation from routine | Novel events can matter, but novelty also attracts attention without value | 2 | [table_1_when_to_interrupt_a_human[1]] [14] | Sender anomaly, unusual time, changed topic, new payment request; use only with credibility checks |
| 10 | Surface salience alone | Salience captures attention but does not establish importance | 1 | [table_1_when_to_interrupt_a_human[1]] [14] | All-caps, repeated punctuation, alarm emoji, loud audio; never sufficient for `notify` |

**Decision rule:** `notify` only when credible delay harm remains high after context and safety checks. Use `digest` when value is plausible but delay is tolerable. Use `mute` only for explicit user preference, high-confidence spam or abuse, or content whose presentation itself creates a safety risk.

## Table 2 - Scam and Spam Persuasion Toolkit

Quoted official terms are marked "observed." Other phrases are **INFERRED detector templates**, not quotations from a source and not claims that every message containing them is fraudulent.

| Technique | Psychology | Example phrases in Indian English | Detection signal |
|---|---|---|---|
| Urgency | Narrows deliberation and pushes immediate compliance | Template: "Act immediately," "within 24 hours," "last warning," "verify now" | Deadline plus link/payment/credential request; repeated countdowns; all-caps |
| Authority | Transfers trust to an apparently legitimate role | Observed categories: "Government official," police impersonation; template: "I am calling from RBI/CBI/TRAI/Customs" | Claimed institution plus unverified number/domain, personal payment request, or secrecy [table_2_scam_and_spam_persuasion_toolkit[0]] [91] |
| Fear or threatened loss | Makes avoidance of punishment dominate risk evaluation | Template: "legal action will be taken," "your number will be disconnected," "FIR registered" | Threat vocabulary plus immediate compliance path or remote-app request |
| Scarcity | Increases perceived value by limiting opportunity | Template: "limited slots," "offer expires today," "claim reward now" | Promotional scarcity plus unknown business, shortened URL, payment or referral request |
| Social proof | Uses apparent group behavior as evidence of correctness | Template: "everyone in the society has completed this," "forwarded by many people" | Unverifiable popularity claim, high forward velocity, identical text across unrelated groups |
| Reciprocity or reward | Creates obligation after a promised benefit | Template: "cashback credited," "refund pending," "gift for loyal customer" | Unexpected reward plus fee, OTP, QR scan, or credential request |
| Familiarity and impersonation | Exploits liking, relationship, and routine | Template: "This is your son on my new number," "I am your manager," observed: government impersonation | New number, changed writing style, urgent money request, inability to verify out of band |
| KYC expiry | Uses legitimate compliance routines and fear of service loss | Observed category: "KYC update"; template: "KYC expired, update now or account will be blocked" | KYC plus block/freeze/expire plus link, APK, screen sharing, OTP, PIN, or payment [table_2_scam_and_spam_persuasion_toolkit[1]] [178] |
| Bank or wallet blocked | Creates panic about access to money | Template: "Your bank account/payment wallet has been suspended" | Institution claim plus nonofficial URL, credentials, OTP, remote access, or transfer request |
| OTP or credential harvesting | Recasts authentication secrets as support steps | Template: "Share OTP to cancel transaction," "tell PIN for verification" | OTP/PIN/CVV/password request from any sender; high-severity warning [table_2_scam_and_spam_persuasion_toolkit[2]] [152] |
| Courier or parcel fraud | Uses a plausible service event, then adds contraband and authority | Observed theme: FedEx scam; victim wording: "parcel has drugs" | Courier brand plus drugs/customs/police, case transfer, video call, payment, or secrecy [table_2_scam_and_spam_persuasion_toolkit[0]] [91]; [table_2_scam_and_spam_persuasion_toolkit[3]] [121] |
| Digital arrest | Combines authority, isolation, surveillance, and fear | Observed term: "digital arrest"; template: "remain on video call until verification is complete" | Police/government imagery, continuous video monitoring, prohibition on contacting family, transfer for "safe account" |
| Caller-ID or account spoofing | Makes the communication appear to come from a trusted source | Observed term: "caller ID spoofing" | Number/domain inconsistency, new device, changed safety code, impossible geography [table_2_scam_and_spam_persuasion_toolkit[4]] [3] |
| Remote-access or malicious-app request | Converts persuasion into device control | Template: "install support app," "download APK to update KYC" | APK outside app store, accessibility/screen-sharing request, unknown remote-support tool [table_2_scam_and_spam_persuasion_toolkit[2]] [152] |
| Secrecy and isolation | Removes corrective social input | Template: "do not tell anyone," "this investigation is confidential" | Secrecy plus authority, fear, money, or continuous call; suggest out-of-band verification |

A safety gate should combine these signals. "Urgent" alone may describe a real emergency; "urgent + police impersonation + secrecy + payment" is much more diagnostic.

## Five Falsifiable Design Recommendations

### 1. Replace keyword urgency with an expected-delay-harm gate

**What to change:** Require credible time sensitivity, severity, personal relevance, and actionability before `notify`. Run scam detection before urgency scoring. **INFERRED** from interruption and persuasion evidence [five_falsifiable_design_recommendations[0]] [27]; [five_falsifiable_design_recommendations[1]] [95].

**Predicted effect:** In a randomized shadow-mode evaluation, the new gate should reduce unwanted alerts and self-reported disruption without increasing median response time or miss rate for independently labeled emergencies. Falsify it if emergency misses rise or users reverse more `digest` decisions than baseline.

### 2. Add privacy-preserving defer-to-breakpoint delivery

**What to change:** For messages below the emergency threshold, defer until unlock, app switch, call end, calendar boundary, or user-selected focus break. Cap deferral and expose an override [five_falsifiable_design_recommendations[2]] [47].

**Predicted effect:** Compared with immediate delivery, breakpoint delivery should reduce post-notification task switching, frustration, and dismissals while preserving eventual opens. Falsify it if deferral produces more missed deadlines or no improvement in disruption measures.

### 3. Build a compound India-specific safety gate

**What to change:** Score combinations of authority, threatened loss, KYC/account language, parcel/contraband, video-call isolation, OTP, remote-app installation, and payment. Verify claimed institutions independently and provide one-tap 1930, cybercrime.gov.in, or Chakshu reporting [five_falsifiable_design_recommendations[3]] [91]; [five_falsifiable_design_recommendations[4]] [178].

**Predicted effect:** On a multilingual red-team set, compound scoring should improve recall for digital-arrest, courier, KYC, and OTP scams at the same false-positive rate as a keyword baseline. Falsify it if legitimate bank or government notices are disproportionately suppressed.

### 4. Personalize by context-specific evidence with conservative learning

**What to change:** Maintain separate models by sender, group, message class, time, and context. Weight reports and explicit settings more strongly than opens; require sufficient observations before changing a tier; periodically ask for corrections [five_falsifiable_design_recommendations[5]] [155].

**Predicted effect:** Over four weeks, correction rate and unwanted-notify rate should fall without concentrating errors among older users or any language group. Falsify it if the model amplifies anxiety-driven checking, overfits one busy period, or produces widening cohort disparities.

### 5. Make digest predictable, reversible, and autonomy-supportive

**What to change:** Offer user-chosen digest times, an emergency bypass list, preview and search, explanations, and one-tap promotion or demotion. Reserve permanent mute for explicit choice or high-confidence harm [five_falsifiable_design_recommendations[6]] [87]; [five_falsifiable_design_recommendations[7]] [89].

**Predicted effect:** Relative to all-on and all-off policies, digest should lower stress and unwanted interruptions without increasing FoMO, manual checking, or missed-important-message reports. Falsify it if users check more often between batches or broadly disable the router.

## Five Interview-Grade One-Liners

1. "Mark, Gudith, and Klocke at CHI 2008 found that interrupted workers finished faster but paid for it with significantly more stress and frustration, so our router optimizes for the cost of delay versus the cost of interruption, not response speed alone" [five_interview_grade_one_liners[0]] [27].

2. "Stothart, Mitchum, and Yehnert showed in 2015 that a phone notification disrupts attention even when it is not opened, so `digest` must suppress the buzz as well as postpone the content" [five_interview_grade_one_liners[1]] [14].

3. "Iqbal and Bailey showed that moving alerts to task breakpoints reduced frustration with an average delay under two minutes, so we schedule noncritical messages intelligently instead of pretending every message is either instant or invisible" [five_interview_grade_one_liners[2]] [47].

4. "Banaji and Bhat's India fieldwork found that the immediate sender and trusted social ties strongly shaped WhatsApp forwarding, so family identity raises relevance but never bypasses our impersonation and misinformation gate" [five_interview_grade_one_liners[3]] [16].

5. "Fitz and colleagues found that three daily notification batches improved well-being while switching alerts off increased anxiety and FoMO, which is why our default for uncertain content is a controllable digest, not mute" [five_interview_grade_one_liners[4]] [87].

## Synthesis

| Strategy | Mechanism | Scope | Main trade-off | Evidence base | Time horizon |
|---|---|---|---|---|---|
| Strict urgency gate | Interrupt only when credible delay harm is high | Message-level | Can miss subtle emergencies if credibility features are weak | Experimental attention and interruption studies | Seconds to minutes |
| Breakpoint deferral | Moves interruption to lower-cost task transitions | Context-level | Delay may be unsafe for genuine emergencies | CHI laboratory and field studies | Seconds to minutes |
| Compound safety gate | Detects interacting persuasion and impersonation cues | Message, sender, link, and account | False positives may suppress legitimate institutional notices | Social-influence review plus Indian official advisories | Immediate and campaign-level |
| Behavioral personalization | Learns sender-, class-, and context-specific preference | User-level | Feedback is noisy and may encode anxiety or past model errors | Small HCI field studies and response-log evidence | Days to weeks |
| Predictable digest | Preserves awareness and autonomy without constant interruption | Channel-level | Users may check between batches if FoMO rises | Randomized and in-situ notification studies | Hours to weeks |
| India-localized routing | Captures local languages, roles, scam scripts, and trusted-tie dynamics | Cultural and ecosystem level | Essentialism and unequal error rates if "India" becomes a crude proxy | Multi-state qualitative fieldwork and government sources | Continuous retraining |

The central tension is that the same cue can signal both importance and manipulation. Authority can identify a real school administrator or a fake police officer. Family familiarity can signal genuine caregiver urgency or make misinformation more persuasive. Urgent language can describe a medical emergency or manufacture panic. The router therefore cannot rank messages with a single content classifier: it needs an independent safety gate, sender verification, user-specific relationship history, and context-sensitive interruption cost [synthesis[0]] [95]; [synthesis[1]] [16].

A second tension separates observed engagement from welfare. An anxious user may open every alert, a teenager with FoMO may check repeatedly, and an older user may engage with a fraudulent institutional message. Maximizing opens would reinforce the very vulnerabilities the system is supposed to reduce [synthesis[2]] [142]; [synthesis[3]] [36]. Explicit settings, reports, corrections, stress, missed-message rates, and safe outcomes should therefore outrank raw engagement.

The most defensible architecture is sequential: first detect abuse and deception; then estimate credible harm from delay; then estimate current interruption cost; finally apply the user's relationship-specific preferences. `Notify` is for credible, actionable, time-sensitive value. `Digest` is the uncertainty buffer that protects both attention and relatedness. `Mute` is for explicit preference or high-confidence harm, not for everything the model fails to understand. This design follows the strongest convergence in the evidence while keeping the weak points, including read-receipt causality, personality profiling, Dunbar-based thresholds, and culture-wide assumptions, out of the core decision rule.

## References

1. *Cyber Crime Portal*. https://cybercrime.gov.in/
2. *KYC Frauds*. https://www.canarabank.bank.in/kyc-frauds
3. *Advisories - Cyber Crime Portal*. https://cybercrime.gov.in/Webform/Advisory.aspx
4. *Courier fraud*. http://police.uk/advice/advice-and-information/fa/fraud/personal-fraud/dtdc/courier-fraud
5. *KYC Frauds in India: Types, Warning Signs & Prevention*. https://anuraagsingh.com/tech-talks/kyc-frauds-in-india
6. *Social Obligation - an overview*. https://www.sciencedirect.com/topics/psychology/social-obligation
7. *Read Receipts: The Psychology of Emotional Manipulation*. https://oozestudios.com.au/read-receipts-the-psychology-of-emotional-manipulation
8. *Sorry for the late reply: Response times and reciprocity in ...*. https://www.aimodels.fyi/papers/arxiv/sorry-late-reply-response-times-reciprocity-whatsapp
9. *Social group sizes, Dunbar’s number and implications for ...*. https://emilywebber.co.uk/social-group-sizes-dunbars-number-and-implications-for-communities-of-practice
10. *Dunbar's number - Wikipedia*. https://en.wikipedia.org/wiki/Dunbar%27s_number
11. *Attentional Cost of Cell Phone Notifications | PDF*. https://www.scribd.com/document/947027730/Stothart-2015-the-Attentional-Cost-of-Receiving-a-Cell-Phone-Notification
12. *The Attentional Cost of Receiving a Cell Phone Notification*. https://www.researchgate.net/publication/279457726_The_Attentional_Cost_of_Receiving_a_Cell_Phone_Notification
13. *The attentional cost of receiving a cell phone notification. - APA PsycNet*. https://psycnet.apa.org/record/2015-28923-001
14. *The attentional cost of receiving a cell phone notification*. https://pubmed.ncbi.nlm.nih.gov/26121498
15. *Brain Drain: The Mere Presence of One's Own Smartphone ...*. https://www.journals.uchicago.edu/doi/full/10.1086/691462
16. *WhatsApp Misinformation Report - London School of Economics ...*. https://www.lse.ac.uk/asset-library/information/whatsapp-misinformation-report.pdf
17. *Unveiling the Dynamics of Fake News Propagation on WhatsApp ...*. https://foundryjournal.net/wp-content/uploads/2024/07/27.FJ23C451.pdf
18. *Misinformation on WhatsApp: India’s Information Crisis*. https://unite4india.com/digital-india/misinformation-whatsapp-india-information-crisis
19. *WhatsApp Forwards vs Real News: A Fact-Checking Guide for ...*. https://thebalanced.news/insights/whatsapp-forwards-fact-check
20. [[PDF] An Analytical Review of Social Interaction among College Students](https://theasianthinker.com/wp-content/uploads/2026/01/12.-WhatsApp-Groups-as-Emerging-Digital-Community-Spaces-An-Analytical-Review-of-Social-Interaction-among-College-Students-in-India.pdf)
21. *http://unit42.paloaltonetworks.com/*. http://unit42.paloaltonetworks.com/
22. *The Psychology Behind Phishing Attacks | AMATAS*. https://amatas.com/blog/the-psychology-behind-phishing-attacks-and-how-to-train-against-it
23. *Cialdini's Principles of Persuasion Explained with Examples*. https://www.psychologynoteshq.com/cialdini-persuasion-principles
24. *Cialdini's 7 Principles of Persuasion: Research & Practice*. http://cognitigence.com/blog/cialdini-7-principles-of-persuasion
25. *Cialdini's 6 Principles of Persuasion Explained | Yu-kai Chou*. https://yukaichou.com/gamification-analysis/cialdini-6-principles-persuasion-octalysis-gamification-framework
26. *The cost of interrupted work: more speed and stress*. https://dl.acm.org/doi/10.1145/1357054.1357072
27. *The Cost of Interrupted Work: More Speed and Stress*. https://ics.uci.edu/~gmark/chi08-mark.pdf
28. *Task Interruptions*. http://interruptions.net/literature/Trafton-Reviews_HFE-3.pdf
29. *Task interruption: Resumption lag and the role of cues*. https://www.interruptions.net/literature/Altmann-CogSci04.pdf
30. *The cost of interrupted work: More speed and stress*. https://www.researchgate.net/publication/221518077_The_cost_of_interrupted_work_More_speed_and_stress
31. *Self-determination theory: A quarter century of human ...*. https://www.apa.org/research-practice/conduct-research/self-determination-theory
32. *Notification fatigue: the silent productivity killer (and how ...*. https://www.meistertask.com/blog/notification-fatigue-the-productivity-killer-explained
33. *Self-Determination Theory of Motivation - URMC.Rochester.edu*. https://www.urmc.rochester.edu/community-health/patient-care/self-determination-theory
34. *Self-Determination Theory and the Facilitation of Intrinsic ...*. https://selfdeterminationtheory.org/SDT/documents/2000_RyanDeci_SDT.pdf
35. *Competence, autonomy, and relatedness in the classroom*. https://www.sciencedirect.com/science/article/pii/S240584401935604X
36. *Phishing vulnerability compounded by older age ...*. https://academic.oup.com/pnasnexus/article/3/8/pgae296/7725152
37. *Investigating the links between fear of missing out, social ...*. https://www.sciencedirect.com/science/article/abs/pii/S0306460319314133
38. *Neuroticism and extraversion as predictors of first-lifetime ...*. https://www.researchgate.net/profile/Mckinley-Pawlak/publication/378206592_Neuroticism_and_extraversion_as_predictors_of_first-lifetime_onsets_of_depression_anxiety_and_suicidality_in_high-risk_adolescents/links/65df9d57c3b52a1170fec15b/Neuroticism-and-extraversion-as-predictors-of-first-lifetime-onsets-of-depression-anxiety-and-suicidality-in-high-risk-adolescents.pdf
39. *Technophobia: Older Adults Fear of Using New Technology*. https://mhseniorliving.com/seniors-and-technology/technophobia-older-adults-fear-of-using-new-technology
40. *Is This Phishing? Older Age Is Associated With Greater ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC8557838
41. *Reserve Bank of India*. https://www.rbi.org.in/commonperson/English/Scripts/FAQs.aspx?Id=3459
42. *(PDF) Phishing Attacks in Social Engineering: A Review*. https://www.researchgate.net/publication/372852282_Phishing_Attacks_in_Social_Engineering_A_Review
43. *How to Stop Phishing Scams: The Psychology of a Cyber Attack*. https://www.youtube.com/watch?v=N7VESek-_Zo
44. *Susceptibility to phishing on social network sites*. https://pubmed.ncbi.nlm.nih.gov/32501314
45. *Social Engineering Testing: Safeguarding Financial ...*. https://www.netbankaudit.com/resources/social-engineering-testing-safeguarding-cyber-threats
46. *Phishing psychology [motivations, cognitive biases, AI ...*. https://www.youtube.com/watch?v=Viw2WzBSdtI
47. *Effects of Intelligent Notification Management on Users and ...*. https://interruptions.net/literature/Iqbal-CHI08.pdf
48. *Predicting Human Interruptibility with Sensors*. https://homes.cs.washington.edu/~jfogarty/publications/tochi2005.pdf
49. *Effects of intelligent notification management on users and ...*. https://dl.acm.org/doi/10.1145/1357054.1357070
50. *Predicting Human Interruptibility with Sensors: A Wizard of Oz ...*. https://www.cs.cmu.edu/~kiesler/publications/2003pdfs/2003_Predicting-human-Oz.pdf
51. [[PDF] Constructing and Evaluating Sensor-Based Statistical Models of ...](https://homes.cs.washington.edu/~jfogarty/publications/workshop-uist2004dc.pdf)
52. *The mechanisms of pain tolerance and pain-related anxiety in ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6886278
53. *Neuroticism is a fundamental domain of personality ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC5428182
54. *Neuroticism*. https://en.wikipedia.org/wiki/Neuroticism
55. *Neuroticism Scale*. https://psycnet.apa.org/getdoi.cfm?doi=10.1037%2Ft21023-000
56. *Beyond the Buzz: Investigating the Effects of a Notification ...*. https://www.tandfonline.com/doi/full/10.1080/15213269.2024.2334025
57. *An In-Situ Study of Mobile Phone Notifications*. https://pielot.org/pubs/Pielot2014-MobileHCI-Notifications.pdf
58. *Prevalence of phantom vibration syndrome and its ...*. https://www.sciencedirect.com/science/article/pii/S2451958824001854
59. *Phantom Vibration Syndrome and Problematic Smartphone ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC12989635
60. *(PDF) Phantom Vibration Syndrome and Problematic ...*. https://www.researchgate.net/publication/398454465_Phantom_Vibration_Syndrome_and_Problematic_Smartphone_Use_A_Cross-Sectional_Study_on_Sleep_Disturbances_Mental_Health_and_Academic_Stress_Among_University_Students
61. *Notification Overload Statistics 2026: Push Alerts, Badge Counts, and the ...*. https://speakwiseapp.com/blog/notification-overload-statistics
62. *ACM Digital Library*. https://dl.acm.org/
63. *Sorry for the late reply: Response times and reciprocity in ...*. https://arxiv.org/html/2605.03687v1
64. [[2605.03687] Sorry for the late reply: Response times and ...](https://arxiv.org/abs/2605.03687)
65. *Exploring the impact of 'read receipts' in Mobile Instant ...*. https://scispace.com/pdf/exploring-the-impact-of-read-receipts-in-mobile-instant-3vid403m1p.pdf
66. *Preserving voices, one story at a time · Alfaaz*. http://alfaaz.me/
67. *150+ Good Morning Blessings with Images (2026) — Prayers ...*. https://blessinsight.com/good-morning-blessings
68. *WhatsApp Scams: Elderly Parents Alone in India Support*. https://care.samarth.community/long-distance-care-giving/elderly-parents-alone-in-india-support-whatsapp-scams
69. *How to Help Elderly Parents in India Use WhatsApp*. https://dial91.com/teach-parents-whatsapp-video-calls
70. *About parent-managed accounts - WhatsApp Help Center*. https://faq.whatsapp.com/899820539143195
71. *Message-from-Dr.-Anderson.pdf*. https://www.familycarenetwork.com/wp-content/uploads/2026/02/Message-from-Dr.-Anderson.pdf
72. *Elder Care Services in India | 24/7 NRI Support – India Roots*. https://indiaroots.org/
73. *Blueticks: WhatsApp Scheduler, Marketing Campaigns & AI ...*. https://chromewebstore.google.com/detail/blueticks-whatsapp-schedu/adgnjhngogijkkppficiiepmjebijinl
74. *Whatsapp scheduler - Schedule messages on Whatsapp web.*. https://blueticks.co/
75. *How to check read receipts*. https://faq.whatsapp.com/665923838265756
76. *Psychology says women who turn off WhatsApp blue ticks ...*. https://timesofindia.indiatimes.com/women/life-love-self/psychology-says-women-who-turn-off-whatsapp-blue-ticks-often-have-these-7-personality-traits/photostory/132115152.cms
77. *Fear of missing out, social media influencers, and the ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11999132
78. *(PDF) The Phenomenon and Effects of Fear of Missing Out*. https://www.researchgate.net/publication/376307178_The_Phenomenon_and_Effects_of_Fear_of_Missing_Out
79. *Fear of missing out: A brief overview of origin, theoretical ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC8283615
80. *Longitudinal bidirectional relation between fear of missing ...*. https://www.sciencedirect.com/science/article/pii/S2451958824001684
81. *FOMO Test - FOMO (Fear Of Missing Out) diagnostyka-umyslu.pl https://www.diagnostyka-umyslu.pl › fomo*. https://www.diagnostyka-umyslu.pl/fomo
82. *A systematic review and meta-analysis of neuroticism and anxiety ...*. https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2023.1281268/full
83. *Problematic smartphone use and academic achievement*. https://www.researchgate.net/publication/380130213_Problematic_smartphone_use_and_academic_achievement_A_systematic_review_and_meta-analysis
84. *Big Five personality traits*. https://en.wikipedia.org/wiki/Big_Five_personality_traits
85. *Neuroticism is one of the foundational "Big Five" personality traits (along with*. https://www.britannica.com/science/neuroticism
86. *What Are the Big 5 Personality Traits?*. https://www.verywellmind.com/the-big-five-personality-dimensions-2795422
87. *Batching smartphone notifications can improve well-being*. https://www.sciencedirect.com/science/article/pii/S0747563219302596
88. *Self-Determination Theory Of Motivation - Simply Psychology*. https://www.simplypsychology.org/self-determination-theory.html
89. *Theory*. https://selfdeterminationtheory.org/theory
90. *DIGITAL ARREST SCAM - PIB*. https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=2082761
91. *digital arrest scam - PIB*. https://www.pib.gov.in/PressReleasePage.aspx?PRID=2082761
92. *cases of digital arrest scams - PIB*. https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2077948
93. *Delivery Scams Are Getting SCARIER Than Ever!*. https://www.facebook.com/rossenreports/posts/delivery-scams-are-getting-scarier-than-ever/1545410356946413
94. *SOCIAL INFLUENCE: Compliance and Conformity*. http://www.communicationcache.com/uploads/1/0/8/8/10887248/social-influence_-_compliance_and_conformity_-_cialdini__goldstein_-_2004.pdf
95. *Social Influence: Compliance and Conformity*. https://www.annualreviews.org/doi/10.1146/annurev.psych.55.090902.142015
96. *(PDF) Social Influence: Compliance and Conformity*. https://www.researchgate.net/publication/8902776_Social_Influence_Compliance_and_Conformity
97. *(PDF) Do Users Focus on the Correct Cues to Differentiate ...*. https://www.researchgate.net/publication/303283612_Do_Users_Focus_on_the_Correct_Cues_to_Differentiate_Between_Phishing_and_Genuine_Emails
98. *AUTOMATIC FEATURE EXTRACTION FOR PHISHING ...*. https://uh-ir.tdl.org/server/api/core/bitstreams/8212a644-bac0-4e1e-95db-3d859bfb10ba/content
99. *Lily Parsons - Finance and Business Analytics Student at ...*. https://www.linkedin.com/in/lily-parsons-464a10294
100. *… ' susceptibility to  social engineering  in  social gaming   …*. https://scholar.google.com/scholar_url?ei=QPsmavSxHKu16rQPiYXksAI&hl=en&oi=scholarr&sa=X&scisig=ANDmEU6dXDNusR9m52X1P2n6_IJ6&url=https%3A%2F%2Fieeexplore.ieee.org%2Fiel7%2F6287639%2F6514899%2F09096355.pdf
101. *Parsons, K., McCormac, A., Pattinson, M., Butavicius, M. ...*. https://www.scirp.org/reference/referencespapers?referenceid=3904299
102. *About forwarding limits | WhatsApp Help Center*. https://faq.whatsapp.com/1053543185312573
103. *misinformation-detection · GitHub Topics · GitHub*. https://github.com/topics/misinformation-detection
104. *Interpersonal communication*. https://www.brainwareuniversity.ac.in/blog/interpersonal-communication-skills
105. *Blueticks for Google Chrome - Extension Download*. https://blueticks-l7k.en.softonic.com/chrome/extension
106. *2026 Interpersonal Communications for Auction Professionals (ICAP)*. https://www.auctioneers.org/events/2026-interpersonal-communications-for-auction-professionals-icap
107. *Never share your OTP with anyone. Scammers don't need ... Instagram · Gurdaspur Police Dec 20, 2025*. https://www.instagram.com/reel/DShD4bxExYV?hl=en
108. *Warning on Frauds and Scams*. https://www.interactivebrokers.com/en/general/warnings-on-frauds-and-scams.php
109. *Fraud Awareness*. http://axis.bank.in/fraud-awareness
110. *Never share your OTP with anyone, no matter how tempting ... Instagram · Meezan Bank Limited Mar 31, 2026*. https://www.instagram.com/reel/DWibqXIAZ7W?hl=en
111. *Fraud detection & risk management solutions for KYC & AML*. https://plaid.com/solutions/fraud
112. *An Explainable Transformer-based Model for Phishing Email ...*. https://www.semanticscholar.org/paper/An-Explainable-Transformer-based-Model-for-Phishing-Uddin-Sarker/a7f307dfb783b9486d09722029939ca2e5eafa77
113. *An explainable transformer-based model for phishing email ...*. https://www.sciencedirect.com/science/article/pii/S1389128626000733
114. *An Explainable Transformer-based Model for Phishing Email ...*. https://arxiv.org/html/2402.13871v2
115. *An improved transformer-based model for detecting phishing ...*. https://scholars.georgiasouthern.edu/en/publications/an-improved-transformer-based-model-for-detecting-phishing-spam-a
116. *Phishing Defense: A Behavioral Science View - infimasec.com*. https://infimasec.com/resources/guides/behavioral
117. *Batching smartphone notifications can improve well-being*. https://www.sciencedirect.com/science/article/abs/pii/S0747563219302596
118. *Batching smartphone notifications can improve well-being*. https://www.researchgate.net/publication/334490090_Batching_smartphone_notifications_can_improve_well-being
119. *Batching Notifications*. https://www.prosocialdesign.org/library/batching-notifications
120. *Batching smartphone notifications can improve well-being*. https://www.academia.edu/36928325/Batching_smartphone_notifications_can_improve_well_being
121. *'FedEx says your parcel has drugs': The scam that trapped an Indian ...*. https://www.bbc.com/news/articles/cevp1lvzd8ko
122. *Digital Arrest Scam Explained: Don't Be the Next Victim - - YouTube*. https://www.youtube.com/watch?v=_rU9GCv8xRk
123. *Scammers pose as Police/Govt Officials on video calls, claiming that ...*. https://www.facebook.com/MyIndianBank/videos/-beware-the-digital-arrest-scam-/25348433054829986
124. [Press Releases [ Page 1 of 5 ] - Modus Operandi](https://www.modusoperandi.com/press-releases.html)
125. *Understanding People's Receptivity to Mobile Notifications*. https://www.semanticscholar.org/paper/My-Phone-and-Me%3A-Understanding-People%E2%80%99s-Receptivity-Mehrotra-Hendley/89f7cc81c9fcf4a14fe1edf12b4b7d5fc3dbf7ff
126. *Understanding People's Receptivity to Mobile Notifications*. https://research.birmingham.ac.uk/en/publications/my-phone-and-me-understanding-peoples-receptivity-to-mobile-notif
127. *HCI International 2026*. https://2026.hci.international/
128. *Predictions for wax deposition in a pipeline carrying paraffinic or 'waxy' ...*. https://www.sciencedirect.com/science/article/pii/S2667143321000512
129. *Behavior changes: all apps - Android Developers*. https://developer.android.com/about/versions/12/behavior-changes-all
130. *Intergenerational family online community and older adults' ...*. https://liatayalon.com/wp-content/uploads/2022/08/10-1108_OIR-06-2021-0332.pdf
131. *A systematic review and meta-analysis of psychological ...*. https://www.researchgate.net/publication/397551594_A_systematic_review_and_meta-analysis_of_psychological_burden_in_family_caregivers_of_patients_with_brain_tumors
132. *WhatsApp's Influence on Social Relationships of Older Adults*. https://www.researchgate.net/publication/341506057_WhatsApp%27s_Influence_on_Social_Relationships_of_Older_Adults
133. *WHATSAPP USAGE PRACTICES OF OLDER ADULTS IN ...*. https://dergipark.org.tr/tr/download/article-file/5345510
134. *Empire Real Estate Group sa WhatsApp | Ari-arian | +91 77919 23030*. https://wa.me/empirerealestategroup?lang=fil
135. *WhatsApp to clarify how muting notifications from group ... The Times of India https://timesofindia.indiatimes.com*. https://timesofindia.indiatimes.com/technology/social/whatsapp-to-clarify-how-muting-notifications-from-group-chats-work-heres-what-it-means-for-users/articleshow/115285809.cms
136. *Whatsapp muted group notification issue - OnePlus Community*. https://community.oneplus.com/threads/whatsapp-muted-group-notification-issue.887973
137. *WhatsApp group admins can now choose who to allow in and who to block*. https://www.pocket-lint.com/whatsapp-group-admins-can-now-choose-who-to-allow-in-and-who-to-block
138. *Broadcast Text Messaging: What Is It & How to Use It*. https://www.twilio.com/en-us/blog/what-is-broadcast-messaging
139. *How Broadcast Messaging Works*. https://computer.howstuffworks.com/e-mail-messaging/broadcast-messaging.htm
140. *Motivational, Emotional, and Behavioral Correlates of Fear of ...*. https://www.researchgate.net/publication/236260708_Motivational_Emotional_and_Behavioral_Correlates_of_Fear_of_Missing_Out
141. *Motivational, emotional, and behavioral correlates of fear ...*. https://www.sciencedirect.com/science/article/pii/S0747563213000800
142. [[PDF] Motivational, emotional, and behavioral correlates of fear of missing ...](https://selfdeterminationtheory.org/wp-content/uploads/2014/04/2013_PrzybylskiMurayamaDeHaanGladwell_CIHB.pdf)
143. *Adolescent Risk Taking, Impulsivity, and Brain Development PubMed Central (PMC) (.gov) https://pmc.ncbi.nlm.nih.gov › P...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC3445337
144. *Problematic internet use and the big five personality model*. https://www.researchgate.net/publication/375714939_Problematic_internet_use_and_the_big_five_personality_model_an_updated_three-level_meta-analysis
145. *Problematic smartphone use and academic achievement - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11220804
146. *(PDF) Prevalence of problematic smartphone usage and associated ...*. https://www.researchgate.net/publication/337623681_Prevalence_of_problematic_smartphone_usage_and_associated_mental_health_outcomes_amongst_children_and_young_people_a_systematic_review_meta-analysis_and_GRADE_of_the_evidence
147. *dblp: Siguang Chen*. http://dblp.org/pid/52/7560
148. *The Association between Problematic Smartphone Use and Mental ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC10970667
149. *Modus Operandi and Precautions to be taken against ... Vikaspedia https://socialwelfare.vikaspedia.in › be-aware-and-beware-*. https://socialwelfare.vikaspedia.in/viewcontent/social-welfare/financial-inclusion/be-aware-and-beware-/modus-operandi-and-precautions-to-be-taken-against-fraudulent-transactions-banks?lgn=en
150. *Fraud Awareness Booklet - Axis Bank*. https://www.axis.bank.in/fraud-awareness/prevent-frauds/fraud-awareness-booklet
151. *Combating Fraud Waste and Abuse FWA - Modus Operandi*. https://www.modusoperandi.com/solutions/combating-fraud-waste-and-abuse-fwa.html
152. *Nationwide Intensive Awareness Programme - Axis Bank*. https://campaign.axis.bank.in/generic/fraud-awareness/rbi-nationwise-awareness-programme-english.pdf
153. [[PDF] Master Directions on Fraud Risk Management in Regulated Entities ...](https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/RISK22042025.pdf)
154. *Understanding User's Receptivity to Mobile Notifications*. https://www.researchgate.net/publication/288154432_My_Phone_and_Me_Understanding_User%27s_Receptivity_to_Mobile_Notifications
155. *My Phone and Me: Understanding People’s Receptivity to Mobile ...*. https://jovermeulen.com/uploads/Research/MehrotraPejovicVermeulenHendleyMusolesi_chi2016.pdf
156. *My Phone and Me: Understanding People's Receptivity to Mobile ...*. https://dl.acm.org/doi/10.1145/2858036.2858566
157. *Journal of the American Society for Information Science ...*. https://endnote.com/downloads/styles/journal-of-the-american-society-for-information-science-and-technology-jasist
158. *Publications - Dr. Arun Vishwanath New York*. https://www.arunvishwanath.us/publications
159. *Arun Vishwanath, PhD., MBA*. https://scholar.google.com/citations?hl=en&user=BPdPhmkAAAAJ
160. *Phishing Scam Notice: Fake Job Offers*. https://www.wright.edu/information-technology/blog/article/phishing-scam-notice-fake-job-offers
161. *Arun Vishwanath - PCC, CPF - Master - Executive Coach I ... LinkedIn · Arun Vishwanath - PCC, CPF - Master 24.7K+ followers*. https://in.linkedin.com/in/arunvishwanath
162. *BLUE TICK ISSUE? : r/whatsapp - Reddit*. https://www.reddit.com/r/whatsapp/comments/1em383j/blue_tick_issue
163. *The Delayed Response Dilemma: Not Texting Back Isn't ...*. https://prettyandsmartco.com/the-delayed-response-dilemma-not-texting-back-isnt-personal
164. *Blue Tick Agency: Home*. https://bluetick.agency/
165. *WhatsApp Blue Ticks not showing even though both users' read ...*. https://www.reddit.com/r/whatsapp/comments/udbru7/whatsapp_blue_ticks_not_showing_even_though_both
166. *Interpretations of Response Delays in Time-Sensitive ...*. https://www.researchgate.net/publication/337809709_When_Delayed_in_a_Hurry_Interpretations_of_Response_Delays_in_Time-Sensitive_Instant_Messaging
167. *A Study Of Family Caregiver Burden And The Imperative ...*. https://www.healthaffairs.org/content/forefront/study-family-caregiver-burden-and-imperative-practice-change-address-family-caregivers
168. *Protect Elderly Parents from WhatsApp Scams India (2026) - FamAI*. https://famai.in/blog/protect-parents-whatsapp-scams-india
169. *Press Releases - Reserve Bank of India*. https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx
170. *Press Releases - Reserve Bank of India*. https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=62939
171. [
	Press Release Page | Press Information Bureau
](http://pib.gov.in/PressReleasePage.aspx?PRID=2244478&lang=1&reg=3)
172. *Dear Abhishek, Please note that you can update your KYC ...*. https://x.com/pnbindia/status/2028482613569257485
173. *Know Your Customer (KYC) Policy, 2024-25 (Updated as per RBI ...*. https://www.agvb.bank.in/public/uploads/Know%20Your%20Customers%20%28KYC%29%20Policy%20of%20the%20Bank%202024-25_1754400276.pdf
174. *Blue ticks on WhatsApp: What they really mean - BBC News*. https://www.bbc.co.uk/news/newsbeat-29933261
175. *WhatsApp Business GDPR for Cloud API | Meta for Business*. https://www.facebook.com/business/business-messaging/compliance/whatsapp-gdpr
176. *Chakshu - Report Suspected Fraud Communication | National ...*. https://www.india.gov.in/services/details/chakshu-report-suspected-fraud-communication
177. *Chakshu - Report Suspected Fraud Communication सरकार.भारत https://www.इंडिया.सरकार.भारत › services › details*. https://www.xn--i1bj3fqcyde.xn--11b7cb3a6a.xn--h2brj9c/services/details/chakshu-report-suspected-fraud-communication
178. *Sanchar Saathi Suspected Fraud Communication Reporting Sanchar Saathi https://sancharsaathi.gov.in › sfc*. https://sancharsaathi.gov.in/sfc
179. *PRESS RELEASE - Advisory on Fraud Calls*. https://www.indiainnewyork.gov.in/pressevent?id=WnJwUmlDcVhhU0wyNEo4WHRxeCtzQT09
180. *Advisory on Fraudulent Calls - News*. https://www.cgisf.gov.in/section/news/advisory-on-fraudulent-calls
181. *Timespace: Geographies of Temporality*. https://books.google.com.cu/books?id=vraEAgAAQBAJ&printsec=copyright
182. *Workplace Distraction Statistics 2026: Productivity And ...*. https://www.makerstations.io/workplace-distraction-statistics
183. *Interruption Frequency, Focus Time, and the Attention Crisis*. https://speakwiseapp.com/blog/workplace-distraction-statistics
184. *Timespace: Geographies of Temporality (Critical ...*. https://www.goodreads.com/book/show/2028522.Timespace
185. *Research: What Interruptions Reveal About Company Culture*. https://hbr.org/2026/06/research-what-interruptions-reveal-about-company-culture
186. *(PDF) Reciprocity and Dating - ResearchGate*. https://www.researchgate.net/publication/258131132_Reciprocity_and_Dating
187. *How You Can Use the “Reciprocity of Liking” To Build Better ...*. https://seanjkernan.medium.com/how-you-can-use-the-reciprocity-of-liking-to-build-better-friendships-c6dfbbdff1d6
188. [[PDF] Reciprocity of Liking](https://faculty.wcas.northwestern.edu/eli-finkel/documents/38_EastwickFinkel2009_EncyclopediaOfHumanRelations_Reciprocity.pdf)
189. *Reciprocity of liking - Encyclopedia of Human Relationships*. https://sk.sagepub.com/ency/edvol/download/humanrelationships/chpt/reciprocity-liking.pdf
190. [[PDF] Does a sender's and recipient's relationship influence readers ...](https://commons.lib.jmu.edu/cgi/viewcontent.cgi?article=1195&context=masters202029)
191. *WAINDIAN — Discover Indian Community WhatsApp Groups Worldwide*. https://waindian.com/
192. *Whatsapp | Indian Diaspora*. https://www.indiandiaspora.org/whatsapp
193. *WhatsApp Groups for Indian Community Building | Vedam Vision*. https://vedamvision.com/blog/whatsapp-groups-for-indian-community-building
194. *Indians in Birmingham | hi is there any whatsapp group for ...*. https://www.facebook.com/groups/2123214401355492/posts/2646447185698875
195. *Unit 42 - Latest Cybersecurity Research | Palo Alto Networks*. https://unit42.paloaltonetworks.com/
196. *Urgency & Fear Tactics:*. https://www.helpwithmybank.gov/help-topics/fraud-scams/scams/internet-scams/phishing.html
197. *Unit42-timely-threat-intel/2025-03-06-IOCs-for-smishing ...*. https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2025-03-06-IOCs-for-smishing-activity.txt
198. *PaloAltoNetworks/Unit42-Threat-Intelligence-Article-Information ...*. https://github.com/PaloAltoNetworks/Unit42-Threat-Intelligence-Article-Information
199. *APAC’s Compromised Domains Fuel Emotet Campaign - Unit 42*. https://unit42.paloaltonetworks.com/apacs-compromised-domains-fuel-emotet-campaign
200. *Are Introverts More Neurotic? Introversion, Introspection & ...*. https://personalityjunkie.com/09/introverts-introspection-big-five-neuroticism
201. *Neuroticism and extraversion as predictors of first-lifetime ...*. https://www.cambridge.org/core/journals/development-and-psychopathology/article/neuroticism-and-extraversion-as-predictors-of-firstlifetime-onsets-of-depression-anxiety-and-suicidality-in-highrisk-adolescents/7288F97A1BD2C9A4DC7130C839361205
202. *Neuroticism - an overview | ScienceDirect Topics*. https://www.sciencedirect.com/topics/psychology/neuroticism
