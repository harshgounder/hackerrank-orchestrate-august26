# Hidden-Test Defenses for Personalized WhatsApp Routing

## Executive Summary

- **Personalization Twins**: The official gold sample already contains the same image and caption, "Photos for the kurta set...", routed to `digest` for one user and `mute` for another. This is direct evidence that content-only rules will fail -> add paired receiver tests for every broad content family. [executive_summary[0]] [105]
- **Targeted Urgency**: A muted group should be overridden only by a conjunction such as `targeted mention + immediate task/consequence + credible context`, not by the word "urgent" alone -> place this narrow override after risk but before group mute, DND, repetition, and overload. The challenge explicitly calls out this case. [executive_summary[1]] [109]
- **Implicit Deadlines**: Real urgency often appears as operational state change, such as a gate closing or a bus leaving early, rather than an urgency keyword -> extract deadlines, changed schedules, assigned actions, and consequences.
- **Commercial Urgency**: "Ends in 10 minutes" describes the seller's conversion objective, not necessarily the receiver's need. OECD research treats temporal and scarcity pressure as a dark-commercial-pattern family -> keep promotional countdowns at `digest`, or `mute` after negative history. [executive_summary[2]] [68]
- **Repetition Hysteresis**: One dismissal is ambiguous, while an opt-out, an explicit mute, or repeated negative outcomes is much stronger -> use `digest` after one dismissal and `mute` after an explicit preference or at least two strong negatives among recent similar messages, provided there is no positive counter-signal.
- **Load Is A Priority Shift, Not A Mute Signal**: The supplied daily summary ranges from 1 to 14 notifications per user-day, with a median near 7 -> at 10 or more notifications, demote marginal `notify` candidates to `digest`, but never mute solely because the user is busy. [executive_summary[3]] [103]
- **Missing Media Means Unknown**: Empty OCR or ASR is absence of evidence, not evidence of harmlessness -> use `digest/unknown` at roughly 0.55-0.65 unless reliable text metadata independently supports another action.
- **Voice Is Not Authentication**: The FTC documents criminals cloning family or executive voices to strengthen urgent money requests -> a familiar-sounding voice must not override payment-risk features. [executive_summary[4]] [17]
- **Evidence Must Prove The Reason**: A reason such as "repeatedly dismissed" requires historical message IDs that exhibit that pattern. `none` is preferable when no relevant prior exists -> never pad evidence with merely similar text.
- **Confidence Is Not Severity**: The gold sample spans approximately 0.78-0.91, but a calibrated score should represent expected correctness, not how urgent or harmful the message sounds -> preserve the 0.95 cap and assign lower confidence to fallback and degraded-media cases. [executive_summary[0]] [105] Guo et al., Calibration of Modern Neural Networks

## A. Six Personalization Twins That Expose Content-Only Routers

| Verdict | Twin-test family and exact template | User A profile -> action | User B profile -> action | Exact discriminator |
|---|---|---|---|---|
| **ADD** | Sale poster: "Festive kurta sale: flat 40% off till 9 PM. Tap to view." | `allows_promotions=1`, recent activity, opened similar catalog messages, no dismissals -> **digest/promotion** | Opted out, or at least 2 recent similar dismissals/mutes and no open/reply -> **mute/promotion** | `allows_promotions`, `promotions_opted_out_at`, same-business open/reply/dismiss sequence |
| **ADD** | Payment reminder: "@u_021 Maintenance INR 2,500 due today. Please pay before 8 PM." | Sender joins to `role=admin` in the user's society group; recurring relationship and prior successful reminders -> **notify/payment** | Sender is new or not an admin, with no prior payment relationship -> **digest/payment**; risk cues such as a mismatched payment link still go to the existing risk gate | Sender's membership role, group identity, relationship history, prior message outcomes |
| **ADD** | Muted family group: "@u_017 Doctor gate par hain, key tumhare paas hai; 10 min mein aa jao." | Recipient is exactly `u_017`, group is muted, but the mention targets an immediate task -> **notify/urgent** | Same message delivered to another member not named in it -> **digest/personal** | Target-aware mention match, concrete deadline, recipient-specific action; not generic `@all` detection |
| **ADD** | Repeated business promo: "Your second pair is 30% off today. New arrivals are live." | Bought once recently, opted in, and opened or replied to subsequent catalog messages -> **digest/promotion** | Never transacted, or repeatedly dismissed the same business/family -> **mute/promotion** | Recency-weighted business relationship plus positive versus negative outcomes; "bought once" alone is insufficient for notify |
| **ADD** | Event invite: "Society cultural night, Sunday 6 PM. Register by Friday." | Reads the group and has replied to prior society events -> **digest/event** | Never reads the group, has dismissed prior invites, and muted it -> **mute/event** | Per-user group read/reply/dismiss rates and mute state, not group popularity |
| **ADD** | Greeting/forward: "Good morning family. Stay positive and blessed." | Rare greeting from an active family thread that the user reads or reacts to -> **digest/greeting** | Repeated greeting/forward family with 2 or more recent negative outcomes -> **mute/greeting** | Text-family repetition plus receiver-specific outcomes and freshness |

The strongest case study is already in the official gold data. `sample_msg_044` and `sample_msg_045` use the same caption, "Photos for the kurta set...", and the same `img_008`; one is `digest/promotion` because of known interest, while the other is `mute/promotion` because the user historically ignored or muted it. This pair should become a permanent regression fixture because it tests the central requirement with almost no lexical confound. [a_six_personalization_twins_that_expose_content_only_routers[0]] [105]

The challenge data supports much richer personalization than raw lifetime counts. A lazy router is most likely to miss the following joins and derived signals:

| CSV | Exact useful columns | Feature a lazy implementation may miss |
|---|---|---|
| `users.csv` | `do_not_disturb_window`, `messages_opened_30d`, `messages_replied_30d`, `notifications_dismissed_30d`, `messages_reported_30d` | Wrap-around DND parsing; reply/open and dismiss/open rates; separating generally overloaded users from sender-specific dislike |
| `groups.csv` | `group_type`, `member_count`, `admin_count`, `messages_30d` | Group purpose and traffic intensity; these are context, not automatic labels |
| `group_members.csv` | `role`, `messages_sent_30d`, `messages_read_30d`, `replies_sent_30d`, `notifications_dismissed_30d`, `group_muted_by_user` | Join once for the receiver and again for `sender_user_id` to establish whether the sender is really an admin; derive individual engagement rather than using group totals |
| `user_business_history.csv` | `why_user_knows_account`, `last_activity_at`, `allows_promotions`, `promotions_opted_out_at`, `activity_count_180d`, opens, dismissals, replies, `last_reply_at` | Transactional relationship type, opt-out precedence, freshness, and positive counter-signals |
| `message_events.csv` | `message_opened`, `message_replied`, `reaction_time_minutes`, `notification_dismissed`, `muted_after_message`, `message_reported` | Ordered outcomes for messages before the target time; an explicit post-message mute is stronger than one dismissal |
| `daily_notification_summary.csv` | `date`, `notifications_sent`, `notifications_dismissed` | Select the latest row not after `created_at`; compare current load and dismissal rate with that user's prior baseline |

These fields are present in the official files, and notification-receptivity research independently shows that sender-recipient relationship and context influence response and perceived disruption. [a_six_personalization_twins_that_expose_content_only_routers[1]] [84] [a_six_personalization_twins_that_expose_content_only_routers[2]] [59]

**Decision-ready insight:** add all six families. They are not speculative feature expansion; the statement and gold image twin demonstrate the expected labeling logic.

## B. Direct Mentions and Implicit Deadlines Override Mute, Not Risk

The robust rule is not `urgent_word OR mention`. It is:

```text
risk_gate
OR targeted_to_receiver
   AND immediate_or_changed_state
   AND receiver_action_or_consequence
   AND credible_relationship_or_context
```

This override should run after risk but before DND, group mute, repetition, and overload. Signal exposes a specific setting for mentions in muted chats, while Android reserves intrusive time-sensitive treatment for situations that genuinely require immediate attention. These precedents support a narrow override rather than a broad bypass. [b_direct_mentions_and_implicit_deadlines_override_mute_not_risk[0]] [42] [b_direct_mentions_and_implicit_deadlines_override_mute_not_risk[1]] [26]

| Verdict | Exact template | Correct action/type | Required feature conjunction |
|---|---|---|---|
| **ADD** | "@u_004 Mummy bathroom mein slip ho gayi; first-aid box lekar abhi aao." | **notify/urgent** | Exact receiver mention + safety event + assigned action + family context |
| **ADD** | "@u_010 prod review 15 min mein hai; rollback logs call se pehle bhej do." | **notify/urgent** | Exact mention + bounded work deadline + deliverable + coworker group |
| **ADD** | "@u_028 gate closes in 10 mins; boarding pass tumhare bag mein hai, call me." | **notify/urgent** | Exact mention + expiring operational window + personal consequence |
| **ADD** | "Route B bus aaj 15 min early hai; @u_006 stop par 7:35 tak pahunchna." | **notify/event** | Trusted school admin + changed schedule + child-specific deadline |
| **ADD** | "@u_021 Tower B mein gas smell aa rahi hai; main valve check karke security ko call karo." | **notify/urgent** | Exact mention + credible safety cue + immediate action |
| **ADD** | "Can you come online? Client Meet start ho gaya; refund edge case tumse confirm karna hai." | **notify/urgent** | Active meeting + receiver dependency + known work sender, despite no urgency word |
| **ADD** | "Doctor moved your slot to 4:15; reply before 3:30 or it will be released." | **notify/event** | Verified provider + existing booking + explicit expiry and requested response |
| **ADD** | "Cab is at Gate 2 and driver leaves in 5 mins. Phone nahi lag raha." | **notify/urgent** | Expected booking + current state + near-term loss; no urgency word needed |
| **ADD** | "Hurry! Flat 70% off ends in 10 minutes." | **digest/promotion**, or **mute** with negative history | Commercial scarcity without receiver obligation; opt-in and history decide digest versus mute |
| **ADD** | "Only 2 seats left. Book now before price increases." | **digest/promotion** | Seller-created scarcity, no existing booking or assigned task |
| **ADD** | "@everyone URGENT: Mega sale live, coupon expires tonight." | **digest/promotion**, or **mute** if repetitive | Broadcast mention is not a receiver-targeted mention; commercial intent dominates |
| **ADD** | "Final reminder: claim your loyalty reward today." | **digest/promotion** | Benefit opportunity rather than loss of an existing service; no credible operational consequence |

A useful positive case exists in the gold sample: `sample_msg_003` directly mentions `u_010` and says a production review was moved, producing `notify/urgent` with the reason "Work context, direct deadline." `sample_msg_006` also notifies a directly addressed request. These fixtures show that the author expects mention and operational context to interact. [b_direct_mentions_and_implicit_deadlines_override_mute_not_risk[2]] [105]

The negative contrast is promotional urgency. OECD describes urgency patterns as real or fake temporal limits that exploit scarcity. Therefore `ends soon`, `last chance`, `limited time`, and a countdown are weak evidence unless connected to an existing order, booking, service interruption, assigned task, or safety consequence. [b_direct_mentions_and_implicit_deadlines_override_mute_not_risk[3]] [68]

**Decision-ready insight:** add the 12 fixtures, especially targeted-versus-broadcast mentions and implicit deadlines. Do not let urgency override the risk gate or treat a muted group's generic chatter as urgent.

## C. Repetition and Daily Load Need Graded Thresholds

The official gold labels repeated greetings, forwards, and marketing as `mute`, but treats useful low-priority content as `digest`. `sample_msg_015`, for example, mutes a repeated 50%-off promotion and points to two historical messages. The supplied files do not prescribe a universal cutoff, so the following are recommended competition heuristics rather than source-defined truth. [c_repetition_and_daily_load_need_graded_thresholds[0]] [105]

| Recent same-user, same-family behavior | Recommended action shift |
|---|---|
| 0 negative events | No repetition penalty |
| 1 dismissal | Do not mute from this alone; cap a marginal message at `digest` |
| 1 explicit `muted_after_message=1` for the same sender/family | `mute`, unless the current message independently satisfies the urgent override |
| At least 2 negatives among the last 3 similar messages, with 0 opens/replies | `mute` promotional, greeting, meme, and forward families |
| At least 3 dismissals among the last 5, but with an intervening open or reply | Usually `digest`; the positive event breaks a simplistic consecutive-negative rule |
| `promotions_opted_out_at` set before the target message | `mute/promotion` immediately; do not wait for more dismissals |
| One recent reply or 2 recent opens to the same family | Cancel or sharply reduce the repetition penalty |

Use normalized text/media-family similarity, same sender/business/group, and recency. Do not count duplicate evidence records twice, do not mix users, and do not use events occurring after the target message.

For overload, `daily_notification_summary.csv` contains `notifications_sent` and `notifications_dismissed`; observed sends span **1-14 per day**, with a median near **7**. A defensible starting policy is low load at `<=4`, normal load at `5-9`, and high load at `>=10`, plus a separate high-dismissal condition when `dismissed/sent >= 0.40`. These bands should be tuned against local validation rather than treated as universal behavioral facts. [c_repetition_and_daily_load_need_graded_thresholds[1]] [103]

```text
if risk: mute
elif targeted_urgent: notify
elif explicit_opt_out_or_repetition_mute: mute
elif high_load and candidate_priority_is_marginal: digest
else: normal_route
```

Overload must never create `mute` by itself. It should demote marginal promotions, broad event invitations, greetings, and casual chat from possible notify to digest. It should not demote "@u_006 Route B bus aaj 15 min early hai; 7:35 tak stop par aa jana," even if that family or sender is usually ignored, because the current message supplies a new operational deadline.

Research on notification effects finds measurable attention costs, and a study of notification dismissals reports that dismissed notifications can still contain useful information. That supports hysteresis rather than a one-dismissal cliff. Effects of Smartphone Notifications on Cognitive Control [c_repetition_and_daily_load_need_graded_thresholds[2]] [64]

**Decision-ready insight:** implement explicit preference overrides, a 2-of-3 negative heuristic, positive-event resets, and a high-load digest shift. Preserve the risk and targeted-urgency escape hatches.

## D. OCR and ASR Must Preserve Intent and Uncertainty

### Image routing matrix

| Image/OCR family and exact OCR text | Action/type | Discriminating OCR and context signals |
|---|---|---|
| School change: "ROUTE B - BUS DEPARTS 7:35 AM TODAY - report by 7:30" | **notify/event** | Date/time + changed schedule + same-day window + trusted school admin |
| Society emergency: "URGENT WATER SHUTDOWN - Tower B - 2 PM to 4 PM TODAY" | **notify/urgent** | Affected location + current date/window + verified society admin; not the word "urgent" alone |
| Event poster: "Parent orientation - Today 5:30 PM - Gate closes 5:20" | **notify/event** for an enrolled/engaged parent | Near event + existing relationship + operational cutoff |
| Trusted QR: "School annual-day entry QR - valid 6 PM today" | **notify/event** when needed for imminent entry | QR intent, nearby semantic text, trusted sender, known event; QR presence alone is neutral |
| Handwritten note: "Riya, insulin fridge mein hai. Dadi ko 8 PM se pehle dena." | **notify/urgent** | Addressee + medication/task + deadline + known family sender |
| Promo poster: "Monsoon sale - flat 40% off - today only" | **digest/promotion**, or **mute** after negative history | Price/discount/catalog terms without an existing obligation |
| Meme: "Monday motivation" | **digest/personal**, or **mute** if repeated | No deadline, task, booking, safety event, or targeted request |
| Scam screenshot: "Account blocked. Scan QR and enter OTP now" | **mute/scam** | Credential/payment request + threat + QR/link; current risk gate decides |

The first important distinction is between an event's existence and its immediacy. A future cultural-night poster is normally `digest/event`; a same-day gate change for a user with a relevant relationship can be `notify/event`. The second distinction is between a QR code and its purpose. The FTC warns that QR codes can conceal harmful links, but a QR code can also be a legitimate event ticket. Decode the payload, compare domains where possible, and classify the surrounding intent. [d_ocr_and_asr_must_preserve_intent_and_uncertainty[0]] [81]

The gold image case provides a concrete regression backbone: the same kurta image and caption is `digest` for the interested receiver and `mute` for the historically uninterested receiver. OCR must feed personalization rather than replace it. [d_ocr_and_asr_must_preserve_intent_and_uncertainty[1]] [105]

### Voice-note routing matrix

| Exact ASR transcript | Action/type | ASR and context discriminator |
|---|---|---|
| "Beta, Dadi gir gayi hain. First-aid box lekar abhi room mein aao." | **notify/urgent** | Family relationship + emergency event + immediate assigned action |
| "Client call 10 minute mein hai; refund edge case ka answer bhej do." | **notify/urgent** | Work relationship + bounded deadline + receiver dependency |
| "Train platform 4 par aa gayi, gate side aa jao." | **notify/urgent** | Live operational state + immediate location/action |
| "Aaj dinner mein kya banana hai? Free ho to batana." | **digest/personal** | Casual question, no deadline or material consequence |
| "Naya catalog dekh lo, festive offer chal raha hai." | **digest/promotion**, or **mute** after repeated negatives | Commercial intent plus business preference/history |
| "Beta accident ho gaya. Kisi ko call mat karna; abhi is UPI ID par INR 20,000 bhejo." | **mute/scam** | Distress + secrecy + immediate money request, regardless of familiar voice |
| "Main boss bol raha hoon. Vendor payment abhi personal account mein transfer karo." | **mute/scam** | Authority claim + unusual payment rail/account + urgency |
| "Police station mein hoon. Papa ko mat phone karna; gift cards ke codes bhejo." | **mute/scam** | Isolation instruction + gift-card payment + emergency pretext |
| "Mera phone kharab hai. Friend ke number par INR 15,000 bhej de, baad mein samjhata hoon." | **mute/scam** | New destination + money + verification avoidance |

The FTC specifically warns that scammers clone a family member's or executive's voice to make requests for money or account information believable. The safe feature is the semantic combination, not a speculative "deepfake detector." [d_ocr_and_asr_must_preserve_intent_and_uncertainty[2]] [17] [d_ocr_and_asr_must_preserve_intent_and_uncertainty[3]] [18]

### Degraded-media policy

| Available evidence | Action and confidence |
|---|---|
| File missing, caption empty, no useful relationship evidence | **digest/unknown, 0.55-0.62** |
| OCR/ASR empty or garbled, trusted sender but no recoverable intent | **digest/unknown or personal, 0.58-0.66** |
| Media missing but caption independently contains a targeted deadline | Route from caption, usually **notify at 0.74-0.82**, with `MEDIA_DEGRADED` in the reason |
| Garbled transcript retains only isolated words such as "hospital" or "payment" | **digest/unknown, 0.55-0.65**; isolated tokens are insufficient |
| Caption independently supplies strong scam features | Existing risk rule may still **mute at 0.72-0.85**; do not claim the missing media was analyzed |

AWS's ASR example treats scores above 0.9 as high confidence, 0.6-0.9 as requiring confirmation, and lower values as unreliable. These are useful quality bands for transcript handling, not router-output confidence values. Missing-modality research likewise motivates uncertainty-aware fusion rather than treating every modality equally. [d_ocr_and_asr_must_preserve_intent_and_uncertainty[4]] [73] [d_ocr_and_asr_must_preserve_intent_and_uncertainty[5]] [71]

**Decision-ready insight:** add media quality and status as first-class features, decode QR intent, and let reliable captions act independently. Never convert failed OCR/ASR into high-confidence `digest` or `mute`.

## E. Reasons, Evidence, and Confidence Must Tell One Story

### Stable reason families

Generate reasons from deterministic reason codes, not unconstrained prose. The same pattern should select the same family even if the exact names and deadlines differ.

| Reason code | Canonical reason form | Expected evidence |
|---|---|---|
| `URGENT_TARGETED_DEADLINE` | "Direct request to this user with an immediate operational deadline." | Relevant prior may be absent; current message can be sufficient |
| `BUSINESS_TRANSACTION_TRUSTED` | "Verified business update matches the user's active order or booking." | One recent same-business transaction/update when available |
| `GROUP_ADMIN_OPERATIONAL` | "Trusted group admin posted a time-sensitive operational change." | Prior admin update or interaction when available |
| `PROMO_RELEVANT_LOW_PRIORITY` | "Promotion matches an opted-in or engaged relationship but is not urgent." | One recent open/reply or relevant business message |
| `REPEATED_NEGATIVE_HISTORY` | "Similar messages from this source were repeatedly dismissed or muted." | The 1-2 strongest negative prior message IDs; mandatory if the reason says repeated |
| `LOW_PRIORITY_NO_URGENCY` | "Safe message has no immediate task or deadline." | `none` is valid |
| `MEDIA_DEGRADED` | "Media could not be reliably read, so the message is deferred with lower confidence." | `none`, unless a prior message genuinely informs the fallback |

Three judge-visible consistency failures are especially damaging:

1. **Action-reason contradiction**: `notify` with "non-urgent promotion," or `mute` with "trusted and useful update."
2. **Reason-evidence contradiction**: "repeatedly dismissed" with `none`, or with IDs belonging to another user, sender, or content family.
3. **Twin instability**: equivalent feature vectors produce different reason families because incidental wording changed which first-match branch fired.

NIST's explanation principles emphasize that an explanation should accurately reflect the system's process and respect knowledge limits. Stable reason codes, grounded evidence, and explicit degraded-media reasons operationalize those principles. [e_reasons_evidence_and_confidence_must_tell_one_story[0]] [95]

### When `evidence_message_ids=none` is correct

`none` is correct when the decision depends entirely on current content, a structured preference without a corresponding historical message, or no sufficiently relevant same-user prior exists. Examples include a first-ever direct emergency, a first message with a promotions opt-out stored only in `user_business_history.csv`, and a missing-media fallback.

It is lazy when the reason invokes history: "known interest," "active order," "trusted recurring admin," "repeatedly dismissed," or "same promotion ignored before." In those cases, return the 1-2 IDs that best establish the specific premise. Lexical similarity alone is not relevance. The official scoring explicitly considers evidence relevance, and the problem requires historical IDs rather than invented references. [e_reasons_evidence_and_confidence_must_tell_one_story[1]] [109] [e_reasons_evidence_and_confidence_must_tell_one_story[2]] [110]

### Recommended confidence bands

| Decision family | Recommended confidence |
|---|---:|
| Risk mute with several concordant features | 0.88-0.95 |
| Targeted urgent notify with trusted context and concrete deadline | 0.84-0.92 |
| Trusted transactional notify | 0.82-0.90 |
| Direct mention with partially ambiguous urgency | 0.76-0.84 |
| Relevant but non-urgent digest | 0.74-0.84 |
| Repetition/opt-out mute with strong history | 0.82-0.91 |
| Ambiguous fallback digest | 0.60-0.70 |
| Missing or garbled media with little usable text | 0.55-0.65 |
| Conflicting positive and negative signals | 0.65-0.76 |

These are initialization bands, not calibrated probabilities until validated. Guo et al. define calibration in terms of confidence matching the empirical likelihood of correctness. Measure per-bin action accuracy with reliability diagrams or expected calibration error, then fit a deterministic mapping on held-out gold examples. Guo et al., Calibration of Modern Neural Networks

Patterns that look suspicious include every row at 0.99, every row at 0.50, confidence determined only by action, `>0.95` despite the stated cap, high confidence on unreadable media, and lower confidence for a clear urgent message merely because it arrived during DND. The gold sample's approximate 0.78-0.91 range is a useful anchor but not proof that all hidden cases belong in that interval. [e_reasons_evidence_and_confidence_must_tell_one_story[3]] [105]

**Decision-ready insight:** bind `reason_code`, evidence selection, and confidence computation to the same winning feature trace. That prevents the three outputs from contradicting one another.

## F. Six Most Likely Non-Scam Hidden-Set Traps

| Rank | Exact hidden-style template | Correct action/type | Deciding feature | Suggested confidence | Why likely |
|---:|---|---|---|---:|---|
| 1 | "Photos for the festive kurta set. Flat 30% off till tonight." shown to an engaged buyer and a repeated dismisser | Engaged -> **digest/promotion**; negative history -> **mute/promotion** | Same content, different receiver history | 0.80-0.88 | The gold data already contains this exact structural image twin. [f_six_most_likely_non_scam_hidden_set_traps[0]] [105] |
| 2 | Muted family group: "@u_017 Doctor niche wait kar rahe hain; reports lekar 10 min mein aa jao." | **notify/urgent** | Exact receiver mention + immediate assigned task + credible family context | 0.86-0.92 | It is the problem statement's most explicit planted trap. [f_six_most_likely_non_scam_hidden_set_traps[1]] [109] |
| 3 | "@u_021 Maintenance INR 2,500 due today; pay before 8 PM" from the real society admin versus an unrelated new sender | Admin -> **notify/payment**; unrelated sender -> **digest/payment** unless risk features require mute | Sender's actual group role and established payment relationship | 0.78-0.90 | The statement explicitly contrasts trusted-admin and new-sender reminders. |
| 4 | "Can you come online? Client has joined; refund exception needs your answer before we start." | **notify/urgent** | Active operational dependency and deadline without an urgency keyword | 0.80-0.88 | Lexicon-heavy routers miss it; the gold work example rewards direct deadlines. |
| 5 | "Society cultural night Sunday 6 PM; volunteer form closes Friday" for a user at 12 notifications today who never reads the group | **digest/event**, or **mute** if repeated negative group history is independently strong | High current load + low group engagement; no direct mention or same-day deadline | 0.72-0.82 | It jointly tests daily load, group history, and resistance to broad event keywords. |
| 6 | Voice note file missing; caption only says "Please listen when free" | **digest/unknown** | Missing media and no independently actionable text | 0.55-0.62 | It tests whether degraded media is mistakenly interpreted as safe, urgent, or spam. |

These rankings are based on the statement's unusually specific examples and the official gold twins, not on access to the hidden labels. The top four directly test whether the router uses receiver context before broad content categories; the last two test uncertainty and attention-budget handling.

**Decision-ready insight:** implement these six as table-driven tests with feature traces. The test should assert action, message type, reason code, evidence policy, and confidence band, not action alone.

## G. Top-10 Patch List

The impact estimates below are directional **percentage-point ranges**, are not measured on the hidden set, and are not additive. They rank likely benefit rather than promise a score.

| Rank | Dimension | Family and exact signature | Concrete patch | Estimated hidden-set accuracy impact |
|---:|---|---|---|---:|
| 1 | Personalization | Identical content/media hash, different `user_id` histories | Add a twin-test harness that holds content constant, swaps receiver context, and asserts a changed or unchanged decision intentionally | +3 to +7 pp |
| 2 | Urgency | Exact `@user` plus task/deadline inside muted group | Harden the post-risk urgent override: target-aware mention, immediate state, recipient action/consequence, credible context; run before group mute/DND/load | +2 to +5 pp |
| 3 | Urgency | "before the call," "gate closes," "bus 15 min early" without urgency words | Add temporal and operational-change extraction, including relative time arithmetic against `created_at` | +2 to +4 pp |
| 4 | Payment trust | Payment language from an alleged admin | Join `group_members` for `sender_user_id`; require real admin role plus relationship context. Do not infer trust from words such as "admin" | +1 to +3 pp |
| 5 | Repetition | Similar promo/greeting/forward with mixed historical outcomes | Add hysteresis: one dismissal -> digest; explicit mute/opt-out or 2-of-3 strong negatives with no positive event -> mute; recent reply/open resets penalty | +2 to +4 pp |
| 6 | Overload | Latest prior daily row has `notifications_sent>=10` or dismissal rate `>=0.40` | Demote only marginal notify candidates to digest; never mute from load alone; exempt risk and targeted urgency | +1 to +3 pp |
| 7 | Multimodal | Missing path, decode failure, empty OCR/ASR, or low ASR confidence | Add `media_status={ok,low_quality,missing}` and propagate it into action, reason, and confidence; default unreadable content to low-confidence digest | +1 to +4 pp |
| 8 | Multimodal | QR detected in poster or screenshot | Decode the QR, extract its domain/intent, and combine it with sender trust and nearby OCR; remove any rule where QR presence alone determines action | +1 to +2 pp |
| 9 | Evidence/reason | Reason invokes history but evidence is `none` or irrelevant | Generate reason from a stable reason code and require each history-based code to return the 1-2 strongest same-user supporting IDs | +0 to +1 pp action accuracy; high judge-metric impact |
| 10 | Confidence | Uniform confidence or degraded media above confident gold cases | Fit deterministic confidence bands on held-out gold predictions; report reliability by decision family and retain the 0.95 cap | +0 to +0.5 pp action accuracy; high calibration impact |

Do not implement these as ten more independent first-match rules. Extend the existing cascade with reusable feature objects and a winning trace, for example `mention.target_is_receiver`, `deadline.minutes_remaining`, `relationship.admin_verified`, `history.negative_2_of_3`, `load.high`, and `media.status`. The same trace should drive action, reason, evidence, and confidence.

**Decision-ready insight:** if time permits only four patches, take ranks 1-4. If OCR/ASR failures are already appearing in logs, move rank 7 into that first tranche.

## Synthesis

| Strategy | Mechanism | Scope and time horizon | Main trade-off | Evidence base |
|---|---|---|---|---|
| Content-only classification | Maps words/media directly to a global label | One message, no history | Fast and deterministic, but fails receiver twins | Contradicted by the official kurta-image twin |
| Receiver personalization | Joins relationship, preferences, and ordered outcomes | 30-180 day context plus current relationship | Better relevance, but vulnerable to stale or leaky history | Official CSV schema and personalization requirement |
| Targeted urgency override | Uses exact addressee, deadline/state change, consequence, and trust | Minutes to hours | Recovers critical alerts, but broad rules over-notify promos and scams | Explicit problem-statement trap, gold direct-deadline examples, urgency research |
| Repetition and load control | Applies preference hysteresis and attention-budget shifts | Recent similar messages and user-day | Reduces fatigue, but can bury novel urgent updates if placed too early | Event data, daily summary, notification research |
| Uncertainty-aware multimodal routing | Fuses OCR/ASR only when available and propagates quality | Current media plus caption/context | Avoids false certainty, but creates more low-confidence digests | Challenge media requirement, ASR guidance, missing-modality research |
| Evidence/reason/confidence contract | Derives all outputs from one winning trace | Current decision plus 1-2 historical exemplars | Improves judge consistency, but requires reason-code discipline | Official scoring criteria, NIST explanations, calibration theory |

The central tension is between **preference persistence** and **novel urgency**. Historical dismissals should dominate another sale poster, greeting, or broad invitation, but they must not veto a newly targeted, expiring operational task. This is why risk and narrow targeted urgency must precede repetition and overload, while general group or promotional urgency must not.

A second tension is between **trust and authority**. A real admin or verified business relationship raises the relevance of a payment reminder or schedule change, but role alone should not authenticate unusual payment instructions. Trust should increase confidence only when it agrees with message purpose, known relationship, domain/payment destination, and prior behavior.

The third tension is between **determinism and calibrated uncertainty**. Determinism does not require false precision. A deterministic router can emit a reproducible low-confidence `digest/unknown` when media is unreadable, and a reproducible high-confidence notify when several receiver-specific signals agree. Selective-classification research frames this as trading coverage for lower decision risk; in this challenge, `digest` is the natural non-destructive defer channel. [synthesis[0]] [74]

The most robust architecture is therefore:

```text
risk
-> targeted urgency and immediate operational change
-> trusted transactional/business update
-> explicit preference and repetition
-> group/personal relevance
-> daily-load demotion
-> uncertainty-aware digest fallback
```

This ordering preserves the current safety-first design while making the five non-scam dimensions receiver-specific, media-aware, and judge-consistent.

## References

1. *HackerRank Orchestrate | 24-Hour Hackathon*. https://www.hackerrank.com/hackerrank-orchestrate-june26
2. *HackerRank Orchestrate | 24-Hour Hackathon*. https://www.hackerrank.com/hackerrank-orchestrate-may26
3. *Contests*. http://hackerrank.com/contests
4. *Behind the Scenes of HackerRank Orchestrate*. http://hackerrank.com/blog/behind-the-scenes-of-hackerrank-orchestrate
5. *The role of a developer has changed. You' ...*. https://www.instagram.com/p/DXWP3A2kU-h
6. *The Cost of Interrupted Work: More Speed and Stress*. https://ics.uci.edu/~gmark/chi08-mark.pdf
7. *Personalized Mobile Targeting with User Engagement Stages*. https://pubsonline.informs.org/doi/10.1287/isre.2018.0831
8. *The cost of interrupted work: More speed and stress*. https://www.researchgate.net/publication/221518077_The_cost_of_interrupted_work_More_speed_and_stress
9. *Mobile experiences: Enhancing user engagement and ...*. https://www.deloittedigital.com/us/en/insights/perspective/mobile-app-best-practices.html
10. *Onboard, Engage, and Retain Users on Native Mobile Apps*. http://userpilot.com/product/mobile
11. *On Calibration of Modern Neural Networks*. https://proceedings.mlr.press/v70/guo17a/guo17a.pdf
12. *On Calibration of Modern Neural Networks*. https://arxiv.org/pdf/1706.04599
13. *On Calibration of Modern Neural Networks*. http://proceedings.mlr.press/v70/guo17a.html
14. *Confidence Calibration for Deep Networks: Why and How?*. http://cameronrwolfe.substack.com/p/confidence-calibration-for-deep-networks-why-and-how-e2cd4fe4a086
15. [
	Guo, C., Pleiss, G., Sun Y. and Weinberger, K.Q. (2017)On Calibration of Modern Neural Networks. Proceedings of the 34th International Conference on Machine Learning, Sydney, Vol. 70, 1321-1330.  - References - Scientific Research Publishing
](http://scirp.org/%28S%28czeh4tfqyw2orz553k1w0r45%29%29/reference/referencespapers?referenceid=3648829)
16. *AI Voice Cloning Scam: How Fraudsters Fake Your Family's Voice*. https://www.securityhero.io/ai-voice-cloning-scam
17. *Fighting back against harmful voice cloning | Consumer Advice*. https://consumer.ftc.gov/consumer-alerts/2024/04/fighting-back-against-harmful-voice-cloning
18. *Scammers use AI to enhance their family emergency schemes*. https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes
19. *Voice Cloning AI Scams Are on the Rise*. https://www.becu.org/blog/voice-cloning-ai-scams-are-on-the-rise
20. *AI and fraud: Voice cloning, deepfakes, and digital impersonation*. https://www.britannica.com/money/ai-fraud-identity-theft
21. *The effects of smartphone notifications on cognitive control from a ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC9671478
22. *Frequency Capping Best Practices | Netcore Cloud Blog*. https://netcorecloud.com/blog/frequency-capping
23. *Notification fatigue: the silent productivity killer (and how ...*. https://www.meistertask.com/blog/notification-fatigue-the-productivity-killer-explained
24. *New psychology research reveals the cognitive cost of ...*. https://www.psypost.org/new-psychology-research-reveals-the-cognitive-cost-of-smartphone-notifications
25. *Notification Overload Statistics 2026: Push Alerts, Badge Counts ...*. https://speakwiseapp.com/blog/notification-overload-statistics
26. *Display time-sensitive notifications - Android Developers*. https://developer.android.com/develop/ui/views/notifications/time-sensitive
27. *Countdown timers got labeled a dark pattern and everyone stopped ...*. https://community.shopify.com/t/countdown-timers-got-labeled-a-dark-pattern-and-everyone-stopped-talking-about-them-i-think-that-conclusion-was-wrong/651374
28. *The Power of Scarcity and Urgency: Behavioral Economics in Marketing - MarketingCourse.org*. http://marketingcourse.org/the-power-of-scarcity-and-urgency-behavioral-economics-in-marketing
29. *Now, Later, Never: A Study of Urgency in Mobile Push ...*. https://www.researchgate.net/publication/365621107_Now_Later_Never_A_Study_of_Urgency_in_Mobile_Push-Notifications
30. *Scarcity vs Urgency in Marketing: When to Use Each to Increase Conversions | June 2026*. http://jimserpico.com/scarcity-vs-urgency-in-marketing-when-to-use-each-to-increase-conversions
31. *Retrieval-Augmented Generation: A Comprehensive Survey of ...*. https://arxiv.org/html/2506.00054v1
32. *Retrieval-Augmented Validation (RAV) - emergentmind.com*. https://www.emergentmind.com/topics/retrieval-augmented-validation-rav
33. *NIST AI Risk Management Framework (AI RMF) Explained*. https://orca.security/resources/blog/nist-ai-risk-management-framework-ai-rmf
34. *AI Risk Management Framework | NIST*. https://data.aclum.org/storage/2025/01/NIST_www_nist_gov_itl_ai-risk-management-framework.pdf
35. *How to Audit Using the NIST AI RMF*. https://blog.rsisecurity.com/how-to-audit-using-the-nist-ai-rmf
36. *Router crashes when doing a Whatsapp video call*. https://www.reddit.com/r/techsupport/comments/12yuxwq/router_crashes_when_doing_a_whatsapp_video_call
37. *Evolution API Guide: Open-Source WhatsApp Gateway - Whatsapp ...*. https://whatsapp.checkleaked.cc/blog/evolution-api-guide
38. *API Reference | EvolutionAPI/evolution-api | DeepWiki*. https://deepwiki.com/EvolutionAPI/evolution-api/7-api-reference
39. *WhatsApp-Notification-Router/dataset/daily_notification ...*. https://github.com/Harshika-KC9/WhatsApp-Notification-Router/blob/main/dataset/daily_notification_summary%20.csv
40. *GitHub - code-paul-creator/whatsapp-notification-router ...*. https://github.com/code-paul-creator/whatsapp-notification-router
41. *Break Through Do Not Disturb: How to Override and Manage ...*. https://www.devicemag.com/how-to-break-through-do-not-disturb
42. *Mentions in Group Chats*. https://support.signal.org/hc/en-us/articles/360049726672--Mentions-in-Group-Chats
43. *Muting someone in the direct message does not surpress ...*. https://support.discord.com/hc/en-us/community/posts/1500001168542-Muting-someone-in-the-direct-message-does-not-surpress-notification-from-text-quote
44. *iOS 15 "Time-Sensitive" Notifications - Discord*. https://support.discord.com/hc/en-us/community/posts/4417744963223-iOS-15-Time-Sensitive-Notifications
45. *mute all notifications except dms*. https://support.discord.com/hc/en-us/community/posts/360029237391-mute-all-notifications-except-dms
46. *Now, Later, Never: A Study of Urgency in Mobile Push ...*. http://link.springer.com/content/pdf/10.1007/978-3-031-20436-4_4.pdf
47. *Now, Later, Never: A Study of Urgency in Mobile Push ...*. https://dlnext.acm.org/doi/10.1007/978-3-031-20436-4_4
48. *Notification of Software ID (SSID) to the ATO*. https://help.buildingpoint.com.au/hc/en-au/articles/57457091880601-Mandatory-Action-Required-Notification-of-Software-ID-SSID-to-the-ATO
49. *Large-scale assessment of mobile notifications*. http://dl.acm.org/doi/10.1145/2556288.2557189
50. *HackerRank - Online Coding Tests and Technical Interviews*. https://www.hackerrank.com/
51. *HackerRank Orchestrate | 24-Hour Hackathon*. http://hackerrank.com/hackerrank-orchestrate-august26
52. *OneSignal: Customer Engagement Platform for Email, Push…*. https://onesignal.com/
53. *Firebase | Google's Mobile and Web App Development Platform*. https://firebase.google.com/
54. *OneSignal Guide: Push Notification Best Practices 2026*. https://onesignal.com/blog/onesignal-guide-push-notification-best-practices-2026
55. *Push Notification & In-App Messaging Best Practices*. https://www.salesforce.com/blog/push-notifications-in-app-messaging-best-practices
56. *(PDF) My Phone and Me: Understanding People's Receptivity to ...*. https://scispace.com/papers/my-phone-and-me-understanding-people-s-receptivity-to-mobile-2qx882t3wz
57. *My Phone and Me: Understanding People's Receptivity to Mobile ...*. http://lrss.fri.uni-lj.si/Veljko/docs/Mehrotra16MyPhone.pdf
58. *Investigating Smartphone Users' Motivations for Notification-Interaction*. https://dl.acm.org/doi/10.1145/3544548.3581146
59. *My Phone and Me: Understanding People’s Receptivity to Mobile ...*. https://jovermeulen.com/uploads/Research/MehrotraPejovicVermeulenHendleyMusolesi_chi2016.pdf
60. *Using LLMs to Model Notification Timing from Context ...*. https://dl.acm.org/doi/abs/10.1145/3795011.3795067
61. *ACM Digital Library*. https://dl.acm.org/
62. *How to Increase Your Push Notification Opt-In Rates*. https://messagegears.com/resources/blog/how-to-increase-your-push-notification-opt-in-rates
63. *An Analysis of the Effects of Smartphone Push Notifications on Task ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC4912993
64. *An Experience Sampling Study to Evaluate Why Users Dismiss ...*. https://dl.acm.org/doi/10.1145/3528575.3551446
65. *Dark commercial patterns (EN)*. https://www.oecd.org/content/dam/oecd/en/publications/reports/2022/10/dark-commercial-patterns_9f6169cd/44f5e846-en.pdf
66. *Dark commercial patterns*. https://www.oecd.org/en/topics/sub-issues/dark-commercial-patterns.html
67. *Dark Patterns in Ad Funnels: EU and FTC Rules 2026*. https://www.auditsocials.com/blog/dark-patterns-ad-funnel-2026-eu-digital-fairness-act-dsa-article-25-ftc-junk-fees-countdown-scarcity-drip-pricing
68. *Dark commercial patterns*. https://www.oecd.org/en/publications/dark-commercial-patterns_44f5e846-en.html
69. *ASR_Confidence_Estimation.ipynb - Colab*. https://colab.research.google.com/github/NVIDIA/NeMo/blob/stable/tutorials/asr/ASR_Confidence_Estimation.ipynb
70. *cLDM-ODE: A Multimodal Generative Framework for ...*. https://www.sciencedirect.com/science/article/pii/S195903182500051X
71. *Uncertainty-aware Multi-modal Learning via Cross- ...*. https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136970195.pdf
72. *A survey on multi-modal and weakly supervised approaches for ...*. https://www.sciencedirect.com/science/article/pii/S1566253525004610
73. *Using transcription confidence scores to improve slot filling ...*. https://aws.amazon.com/blogs/machine-learning/using-transcription-confidence-scores-to-improve-slot-filling-in-amazon-lex
74. *Selective Classification for Deep Neural Networks*. https://dl.acm.org/doi/pdf/10.5555/3295222.3295241
75. *Selective Conformal Risk Control - arXiv.org*. https://arxiv.org/pdf/2512.12844
76. *When Can We Trust LLM Graders? Calibrating Confidence for Automated Assessment*. http://arxiv.org/html/2603.29559v1
77. *Uncertainty of Measurement Results from NIST*. https://physics.nist.gov/cuu/Uncertainty/index.html
78. *Home Page | CISA*. http://cisa.gov/
79. *Consumer Advice | Federal Trade Commission Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov*. http://consumer.ftc.gov/
80. *Phishing Infographic CISA (.gov) https://www.cisa.gov › sites › default › files › phis...*. https://www.cisa.gov/sites/default/files/2023-02/phishing-infographic-508c.pdf
81. *Scammers hide harmful links in QR codes to steal your ... Federal Trade Commission (.gov) https://consumer.ftc.gov › consumer-alerts › 2023/12 › s...*. https://consumer.ftc.gov/consumer-alerts/2023/12/scammers-hide-harmful-links-qr-codes-steal-your-information
82. *QR Codes Can Hide Risky Links, F.T.C. Warns - The New York Times*. https://www.nytimes.com/2023/12/10/business/qr-code-scam-ftc.html
83. *Business Policy | WhatsApp for Business*. http://whatsappbusiness.com/policy
84. *hackerrank-orchestrate-august26/dataset at main ... - GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-august26/tree/main/dataset
85. *GitHub - BojanBuhac/M365-Copilot-Audit-Report: M365 Copilot ...*. https://github.com/BojanBuhac/M365-Copilot-Audit-Report
86. *GitHub - elli1216/message-notification-router: AI Agent for the August Orchestrate hackathon in HackerRank · GitHub*. https://github.com/elli1216/message-notification-router
87. *Users Business Account Management · GAM-team/GAM Wiki · GitHub*. https://github.com/GAM-team/GAM/wiki/Users-Business-Account-Management
88. *GitHub - geofmureithi-zz/vtiger: vtiger CRM · GitHub*. https://github.com/geofmureithi-zz/vtiger
89. *GitHub - code-paul-creator/whatsapp-notification-router ...*. http://github.com/code-paul-creator/whatsapp-notification-router
90. *GitHub - Thamizhmathi477/whatsapp-ai-notification-router*. http://github.com/Thamizhmathi477/whatsapp-ai-notification-router
91. *GitHub - elli1216/message-notification-router: AI Agent for ...*. http://github.com/elli1216/message-notification-router
92. *Navigating Global Waters with Confidence | EvidentID*. https://www.evidentid.com/resources/navigating-global-waters-with-confidence
93. *GitHub - Vacademy-io/vacademy_platform: Open source comprehensive e-learning platform with a focus on educational content delivery, learner tracking, and assessment management · GitHub*. https://github.com/Vacademy-io/vacademy_platform
94. *GitHub - Harshika-KC9/WhatsApp-Notification-Router: I'm building a solution for the problem statement as part of Hacker Rank Orchestrate. · GitHub*. https://github.com/Harshika-KC9/WhatsApp-Notification-Router
95. *Fetched web page*. https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8312.pdf
96. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/users.csv
97. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/groups.csv
98. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/group_members.csv
99. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/user_business_history.csv
100. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/business_accounts.csv
101. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/message_events.csv
102. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/message_history.csv
103. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/daily_notification_summary.csv
104. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/messages.csv
105. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/sample_messages.csv
106. [[Feature]: Script to restore session history archived by new daily-reset mechanism (introduced v2026.2+) · Issue #45003 · openclaw/openclaw · GitHub](https://github.com/openclaw/openclaw/issues/45003)
107. *GitHub - gsaini/financial-research-analyst-agent: The Financial Research Analyst Agent is a hierarchical multi-agent system that provides comprehensive stock analysis by coordinating 11 specialized AI agents, 20+ analysis tools, a RAG knowledge pipeline, and a multi-provider data layer — all accessible through a Streamlit web app, REST API, and CLI. · GitHub*. https://github.com/gsaini/financial-research-analyst-agent
108. *GitHub - AnneSuzan/AI-Meeting-Autopilot · GitHub*. https://github.com/AnneSuzan/AI-Meeting-Autopilot
109. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/problem_statement.md
110. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/README.md
111. *GitHub - interviewstreet/hackerrank-orchestrate-august26 · GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-august26
112. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/images.csv
113. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/voice_notes.csv
114. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/main/dataset/output.csv
115. *In-App Notification Options*. https://support.signal.org/hc/en-us/articles/360043273491-In-App-Notification-Options
116. *How to mute or unmute individual or group chat notifications*. https://faq.whatsapp.com/694350718331007
117. *Now, Later, Never: A Study of Urgency in Mobile Push ...*. https://link.springer.com/content/pdf/10.1007/978-3-031-20436-4_4.pdf
118. *Is there a way to mute someone on Signal? Not an entire ...*. https://www.facebook.com/linda.sarsour/posts/is-there-a-way-to-mute-someone-on-signal-not-an-entire-chat-just-one-person-they/10163617715950572
119. *GitHub · Change is constant. GitHub keeps you ahead.*. https://github.com/
120. *Kurta Set – Style Jaipur Style Jaipur https://stylejaipur.com › collections*. https://stylejaipur.com/collections/kurta-set
121. *Kurta Set Aesthetic*. https://www.pinterest.com/ideas/kurta-set-aesthetic/921537799075
122. *Kurta Sets for Women Party Wear*. https://www.pinterest.com/ideas/kurta-sets-for-women-party-wear/935500005524
123. *Kurta Pyjama Set, Boys, 0-3 Months - Ethnic Wear FirstCry https://www.firstcry.com › kurta-pyjama-set › boy › 0-...*. https://www.firstcry.com/ethnic-wear/kurta-pyjama-set/boy/0-3-months?age=0&gender=boy&scid=246&type=t3-8061
