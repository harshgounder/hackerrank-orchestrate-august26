# Deploying Private Notification Triage at WhatsApp Scale

## Executive Summary

- **Correct Insertion Point**: WhatsApp says personal messages remain encrypted from a sender-controlled device to a recipient-controlled device, and its protocol is designed to prevent WhatsApp from obtaining plaintext. Therefore, recipient-specific content triage belongs on the recipient client, after decryption and before the local notification request, not in the server message router. [20] -> Keep servers content-blind and make the client module the deployment unit.
- **Million-Per-Second Scale Class**: WhatsApp leadership said the service was delivering roughly **100B messages/day** in 2020. That is a derived daily average of approximately **1.16M message events/second**, not a published peak and not a count of displayed notifications. [12] -> Make classification O(message), allocation-light, bounded, and independently killable.
- **Peak Evidence Is Often Misread**: The same source says users exchanged **100B messages over New Year's Eve**, a full-day total. No reviewed source publishes WhatsApp's instantaneous New Year's peak rate. [12] -> Do not present 100B as a peak-per-second statistic; obtain internal minute-level recipient-delivery histograms before capacity sign-off.
- **Notification Count Is Not Message Count**: Foreground conversations, muted chats, batching, platform summaries, group-delivery semantics, and OS policy all separate message traffic from displayed alerts. Apple and Android explicitly mediate notification delivery. [35] [75] -> Instrument candidate, requested, deferred, OS-presented, and opened notifications as different counters.
- **Abuse Detection Is the Closest WhatsApp Precedent**: WhatsApp's 2019 paper describes enforcement "at registration; during messaging; and in response to negative feedback," using IP, carrier, behavioral intensity, typing activity, and reports. It does not establish routine server-side plaintext classification. [5] -> Reuse the architectural split: server-visible metadata for account abuse, client plaintext only for recipient-side triage.
- **Model Cost Is Material**: MobileBERT reports **62 ms** inference on a four-thread Pixel 4 at sequence length 128; MobileBERTTINY reports **40 ms**. Google lists MobileBERT at **25 MB quantized**, versus an averaging word-embedding model below **1 MB**. [78] [60] -> Ship bounded deterministic rules first, then gate any tiny model by device, thermal state, locale, and measured energy.
- **Fail-Original Is the Right Platform Pattern**: Apple gives a notification service extension only about **30 seconds** to modify a payload; if its completion handlers fail, the system displays the original notification. [76] -> Copy that semantic: timeout, crash, missing model, corrupt config, or uncertainty must result in the original immediate notification.
- **Escalation Must Dominate Suppression**: The FDA warns that missed smartphone alerts for diabetes devices may cause severe harm or death. Consumer messaging is not a medical device, but the failure mechanism is directly relevant: a software decision can silence a time-sensitive event. [67] -> Never silently discard; let user rules and risk signals override low-priority predictions, and abstain to immediate delivery when uncertain.
- **Production Rollout Must Be Reversible**: The safe path is offline evaluation, no-op shadow scoring, opt-in cohorts, deterministic rules, and only then optional ML. -> Require signed configuration, per-locale quality gates, content-free telemetry, a client fallback, and a server-side kill switch before changing presentation behavior.

## 100B Messages Per Day Is a 1.16M Per Second Planning Floor

### Published facts and unresolved variables

| Claim | Status | Evidence | Engineering interpretation |
|---|---|---|---|
| More than 3B monthly WhatsApp users | **VERIFIED, published May 2025** | Meta CEO Mark Zuckerberg said WhatsApp had "more than 3 billion people using it every month." [84] | Device diversity, locale coverage, and long-tail hardware matter as much as aggregate throughput. |
| Roughly 100B messages/day | **VERIFIED, published October 2020** | Will Cathcart: "We are proud that WhatsApp is able to deliver roughly 100B messages every day." [12] | Derived average: 100B / 86,400 = approximately 1.16M message events/second. |
| 100B messages on New Year's Eve | **VERIFIED as a 24-hour historical total** | The same report says users exchanged 100B messages on the preceding New Year's Eve. [12] | This is not an instantaneous peak rate. It shows that a former special-event day had become ordinary daily scale by late 2020. |
| Exact displayed-notification volume | **UNVERIFIED / not publicly disclosed** | No reviewed WhatsApp source publishes it. | A message count cannot be relabeled as a notification count. |
| Instantaneous New Year's peak | **UNVERIFIED / not publicly disclosed** | No reviewed source provides per-second or per-minute peaks. | Capacity testing needs internal arrival distributions, not a fabricated multiplier. |
| WhatsApp-specific infrastructure geography | **UNVERIFIED / not publicly disclosed** | The reviewed WhatsApp technical papers do not name serving regions or map workloads to particular Meta data centers. | Do not copy a Meta-wide data-center map into a WhatsApp architecture diagram. |

The New Year's case is the useful scale story. A **100B-message exceptional day** was followed by a published claim of **roughly 100B every day**. The mechanism is growth turning event-scale load into baseline load; the implication is that a feature attached to every recipient message cannot depend on a scarce central classifier.

The notification implication must be expressed as a funnel, not a single number:

`recipient deliveries -> triage-eligible background deliveries -> app notification requests -> OS-allowed presentations -> user-visible alerts`

Every arrow can reduce, combine, or defer traffic. iOS can place notifications into Scheduled Summary, while Android channels and user settings govern visibility and interruption. [35] [75] Group fan-out and the exact meaning of the public "messages" counter are also not specified. The production requirement is therefore to establish separate internal counters for recipient delivery, triage execution, immediate display request, deferred queue entry, OS presentation, and open.

**Decision-ready insight:** design for the 100B/day message class, but do not claim 100B notifications/day or an undisclosed peak. Because computation occurs on recipient devices, aggregate classification capacity scales with the client fleet; central services should distribute compact policies and process content-free aggregate telemetry, not classify plaintext.

## E2EE Forces Recipient Triage Behind Decryption

WhatsApp's current technical paper defines the boundary precisely: communications "remain encrypted from a device controlled by the sender to one controlled by the recipient." It also says the Signal protocol is designed to "prevent third parties and WhatsApp from having plaintext access to messages or calls." [20] The Help Center gives the user-facing version: only the participants can read or listen, "and nobody in between, not even WhatsApp, can." [19]

For ordinary personal messaging, the deployment outline is therefore:

```text
Sender plaintext
  -> sender-side encryption
  -> WhatsApp transport and queue: ciphertext plus necessary metadata
  -> recipient-device receipt
  -> recipient-side decryption
  -> notification eligibility check
  -> deterministic escalation rules
  -> optional local model
  -> local notification builder
  -> iOS/Android Focus, DND, channel, and summary policy
  -> display now or retain in an in-app deferred inbox
```

The word "MUST" needs one qualification. A sender could run a content feature before encryption, but it would not know the recipient's Focus state, muted chats, relationship preferences, local history, or notification policy. A recipient-specific notification router must therefore run on the recipient side after decryption under WhatsApp's present trust model. Moving plaintext classification to a conventional server would contradict the quoted E2EE design.

### Case study: reporting is an explicit exception, not routine inspection

WhatsApp's reporting path shows how content can cross the normal boundary without implying that servers ordinarily read messages. When a person reports an account, "WhatsApp receives up to five of the last messages they've sent to you." The report can also include basic information about the last five calls. [126] For a reported business, WhatsApp says it receives the last five messages, the business, group, or user ID, sending time, and media type. [128]

The mechanism is affirmative client disclosure: a recipient initiates a report and uploads selected decrypted evidence. It is not evidence of continuous server-side content classification. This distinction should shape triage telemetry. Uploading message text, hashes of rare phrases, token vectors, or model features could create a new content-disclosure channel even if the original transport remains encrypted.

Business chats and Meta service interactions can have different boundaries, which the encryption paper documents separately. [20] The production proposal should scope its strongest claim to personal E2EE chats and document any business-chat treatment separately.

**Decision-ready insight:** place the triage engine in the recipient process or notification service extension after authenticated decryption and before notification construction. Keep plaintext, tokens, and embeddings local. Server control planes may send signed rule/model versions and receive coarse counters, but they should not receive content-derived traces that reconstruct the message.

## WhatsApp's Abuse System Shows the Metadata and Content Split

WhatsApp's abuse paper is the strongest public precedent for feature engineering without routine plaintext inspection. It describes three enforcement points: **"at registration; during messaging; and in response to negative feedback."** [5]

| Stage | Publicly described signals | Likely execution boundary supported by the source | Relevance to notification triage |
|---|---|---|---|
| Registration | IP address, associated carrier, and registration patterns | Server-visible account and network metadata | Useful for abuse enforcement, not for deciding whether "call me now" is urgent. |
| Messaging behavior | Intensity of activity, recipient reactions, and behavioral cues such as typing activity | Server-visible or protocol metadata; the paper does not establish routine plaintext access | Contextual risk can raise urgency without reading text, but must not become a hidden content proxy. |
| Negative feedback | Blocks and user reports reviewed and categorized by ML | Server receives explicit feedback and, for reports, a limited client-uploaded message sample | A user correction loop is possible, but content upload must remain explicit. |

The 2019 paper reported that WhatsApp removed more than **2M accounts per month**, detected more than **75%** without a recent user report, and applied roughly **20%** of bans at registration. These are historical enforcement figures, not current performance claims. [5] Their architectural importance is that substantial abuse detection occurred before any report supplied content.

### Case study: five-message reports clarify the exception

When a business is reported, WhatsApp says it receives the last five messages, identity information, timestamp information, and message type. [128] That is content-aware enforcement, but it is triggered by the recipient and bounded to a reported sample. Normal encrypted delivery and reported evidence are different data paths.

By contrast, WhatsApp's current suspicious-message guidance tells users to inspect clues such as typos, unusual requests, links, and unknown-contact context. It does not document an automated, general-purpose on-device text classifier. [87] Therefore, a claim that "WhatsApp already classifies every message on device" is **UNVERIFIED** and should not appear in the submission.

A production triage design can still reuse the precedent at the boundary level. Server metadata may identify abuse or supply non-content context, such as whether the sender is in contacts or whether the conversation is newly initiated, subject to product and privacy review. The actual words, local conversation state, and personalized urgency rules remain on device.

**Decision-ready insight:** describe the proposal as an extension of WhatsApp's architectural separation, not as a copy of an existing on-device classifier. Server systems handle account and behavioral risk; explicit reports disclose limited evidence; the new triage engine handles recipient plaintext locally and does not feed it back by default.

## Rules First, Then Device-Gated Tiny Models

The public evidence supports a large cost difference between model classes, but it does not provide a WhatsApp regex battery number. The MobileBERT paper measured **62 ms** on a four-thread Pixel 4 with a fixed sequence length of 128; MobileBERTTINY took **40 ms** under the same setup. [78] Those are representative benchmark results, not predictions for the WhatsApp device fleet.

Google's LiteRT text-classification guide lists an averaging word-embedding model below **1 MB**, MobileBERT at **25 MB with quantization** and **100 MB without it**, and BERT-Base at **300 MB**. It describes MobileBERT as 4.3 times smaller and 5.5 times faster than BERT-Base. [60] The mechanism is straightforward: transformer attention and repeated dense layers create more CPU work and memory traffic than fixed feature checks or a small averaged embedding.

| Candidate | Published evidence | Battery/latency status | Deployment recommendation |
|---|---|---|---|
| Precompiled literals, bounded regex, sender and conversation features | Android documents compiling a regex into a reusable `Pattern`, but no transferable WhatsApp device timing was found. [121] | **UNVERIFIED measured cost** on WhatsApp's device mix | Default fast path. Compile once, cap input length, ban unbounded/backtracking-heavy expressions, and benchmark every rule pack. |
| Averaging word embedding | Google lists a model below 1 MB. [60] | Size verified; fleet latency and energy unverified | Plausible second-stage model for supported locales after device testing. |
| MobileBERTTINY / MobileBERT | 40 ms / 62 ms on a four-thread Pixel 4; MobileBERT 25 MB quantized. [78] [60] | Representative latency verified; energy per inference unverified | Do not put on the unconditional per-message path. Gate by device capability, thermal/battery state, and sampling need. |
| Server NLP | Conflicts with ordinary personal-message plaintext boundary. [20] | Not an acceptable E2EE deployment path | Exclude. |

### Case study: why 62 ms changes the product design

A 62 ms benchmark can look fast in a demo. On a production receive path it competes with decryption, message-store writes, media processing, UI work, and the OS notification deadline. Bursts from busy groups also create sequential or concurrent classifications. The mechanism converting acceptable single-inference latency into user-visible cost is queueing plus CPU wake time, not average daily volume.

The right test is a device matrix, not an extrapolation. For low-end, median, and high-end phones, replay multilingual short and maximum-length messages in foreground, background, low-battery, thermal-throttled, and burst states. Record CPU time, wall time, allocations, peak memory, model-load time, thermal state, and battery change per fixed message batch. Compare rules-only, embedding, and transformer paths against an identical no-triage baseline. A fleet gate should be based on measured regression confidence rather than an invented universal millijoule budget.

**Decision-ready insight:** "regex is cheap" is currently an engineering hypothesis, not a sourced WhatsApp measurement. Phrase it honestly: deterministic bounded features are expected to be cheaper and more predictable, then require the device lab to prove it. Use ML only when it adds measurable defer precision without violating latency, battery, memory, or escalation-recall gates.

## APNs and FCM Leave One Safe Slot Before Local Display

The reference pipeline must separate encrypted message transport from OS notification delivery. Exact WhatsApp internals are not public, so the following is a deployment-compatible design, not a claim about its current implementation.

### iOS path

A provider sends a remote notification request through APNs. With `mutable-content` set, iOS can invoke a notification service extension before display. Apple says the extension has "only about 30 seconds to modify the payload." If the handler is not called before expiry, the system displays the original notification contents. [76]

The triage-compatible path is: receive an encrypted wake/envelope, access authenticated local keys, decrypt, apply deterministic escalation, optionally score a small model, and return either an immediate notification or a noninterrupting local representation. Key access while locked, message-store races, duplicate delivery, and extension memory limits must be tested. The extension deadline is a ceiling, not a latency budget; notification decisions should complete far earlier.

Apple provides Passive, Active, Time Sensitive, and Critical interruption levels. Time Sensitive notifications can break through Focus and Scheduled Summary, but users can disable that behavior. Critical Alerts can sound while the device is locked, muted, or in Do Not Disturb and require a special entitlement. [43] [29] WhatsApp triage should not label ordinary messages Critical merely because a model sees urgent language.

### Android path

FCM distinguishes notification messages, which its SDK can display automatically, from data messages, which the app processes. In the background, an FCM notification message goes to the system tray; a data message reaches `onMessageReceived`. [73] [72]

A content-aware router cannot safely use an auto-displayed notification payload as its primary path because display may happen before local triage. It needs an app-processed encrypted data path, followed by decryption, scoring, and local notification construction. Firebase warns that `onMessageReceived` has a short execution window and directs longer work to an appropriate process lifecycle or WorkManager. [72]

Since Android 8.0, notifications must use channels. Developers choose initial importance and behavior, but users control channel settings after creation. [75] DND, lock-screen privacy, conversation metadata, and user channel choices still sit after the app's request.

| Layer | Owns content? | Owns interruption decision? | Triage responsibility |
|---|---|---|---|
| WhatsApp transport | Ciphertext for ordinary E2EE messages | No | Reliable encrypted delivery and wake signaling. |
| Client receive path | Plaintext after decryption | Proposes urgency | Apply local rules/model and create immediate or deferred state. |
| iOS/Android | Need not receive message plaintext beyond notification content | Final policy authority | Apply Focus, DND, channel, summary, permission, and lock-screen rules. |
| User | Has conversation and OS preferences | Ultimate authority | Overrides, always-notify settings, mute, and correction feedback. |

**Decision-ready insight:** the triage layer belongs between recipient decryption and local notification construction. It must complement, not bypass, Focus, DND, channels, and Scheduled Summary. On Android, use an app-processed data path; on iOS, use the service-extension or in-app receive path with fail-original semantics.

## Escalation Recall and Fail-Original Rules Prevent Silent Harm

### Case study: a missed alert can become the primary failure

In February 2025, the FDA warned that a missed smartphone alert for a diabetes-related safety issue may lead to severe hypoglycemia, hyperglycemia, diabetic ketoacidosis, and death. It cited settings such as Focus or Do Not Disturb and changes involving connected audio devices as possible contributors. [67]

WhatsApp is not a medical-alert system, so the FDA evidence cannot be used to claim a measured WhatsApp harm rate. It does prove the mechanism: several individually reasonable policy layers can combine to hide a consequential notification. Adding text triage adds another such layer. The production objective cannot therefore be "maximize suppressed notifications." It must be "reduce interruptions subject to an escalation-recall constraint."

The relevant theoretical framework is **selective classification with a reject option**. A selective classifier pairs a prediction function with a selection function that can abstain when uncertainty is too high, reducing error at the cost of lower automated coverage. [99] [98] These papers do not study messaging, but the risk-coverage trade-off maps cleanly to notification deferral.

The deterministic priority lattice should be:

1. Respect explicit user choices first: always-notify contacts or chats, muted chats, OS permissions, and accessibility preferences.
2. Let hard escalation signals dominate: calls, direct mentions, replies to the user, repeated attempts, a user-designated trusted sender, and an already active urgent conversation.
3. Run bounded local text and metadata rules. Rules may escalate; a low-priority rule must not downgrade a hard escalation.
4. Run an optional model only on eligible devices and supported locales. If confidence or calibration is inadequate, abstain.
5. On timeout, crash, unavailable keys, missing model, unknown language, corrupt rule pack, or storage failure, display the original notification.
6. A deferred message remains visible in the ordinary chat list and an explicit deferred-notification inbox. It is never dropped, and a bounded timer eventually surfaces it under user-configured policy.

Emergency keyword rules alone are unsafe. Languages, euphemisms, sarcasm, short codes, misspellings, and adversarial spam all create false negatives or false positives. Relationship and interaction context can help, but the user must retain an immediate "always notify" override and a visible "why was this delayed?" correction path.

**Decision-ready insight:** implement "Escalation > risk" as code ordering, not a slogan. Any escalation signal, uncertainty, or system fault beats a model's defer prediction. Optimize defer precision and escalation recall; do not optimize raw suppression rate.

## Reference Architecture and Reversible Production Rollout

### Components and trust boundaries

| Component | Location | Inputs | Outputs | Failure behavior |
|---|---|---|---|---|
| Encrypted message transport | Server and network | Ciphertext, routing metadata | Encrypted recipient delivery or wake | Existing retry and delivery semantics; no content triage. |
| Policy control plane | Server | Approved rule/model versions, locale support, kill state | Signed compact configuration | Last-known-good config or triage disabled. No message content. |
| Decrypt and normalize | Recipient client | Ciphertext and local keys | Bounded normalized plaintext view | Existing notification displayed if processing fails. |
| Deterministic escalation engine | Recipient client | User settings, sender/chat state, bounded text features | Escalate, continue, or abstain | Escalate on error. |
| Optional tiny classifier | Recipient client | Local features only | Calibrated priority plus confidence | Abstain on unsupported locale/device or any fault. |
| Notification policy adapter | Recipient client | Triage result and OS capabilities | iOS interruption request, Android channel/local notification, or deferred entry | Request original immediate notification on failure. |
| OS policy layer | iOS/Android | App request and user settings | Presented, summarized, silenced, or withheld notification | OS and user remain authoritative. |
| Privacy-preserving telemetry | Client to server | Version, latency bucket, outcome class, error class, device tier | Aggregate health and experiment metrics | Buffer or discard; never block notification delivery. |

The data-plane pseudoflow is deliberately small:

```text
onRecipientMessage(encryptedEnvelope):
    message = decryptAndPersist(encryptedEnvelope)
    if appIsForegroundForConversation(message.chat): return
    if triageDisabledOrUnavailable(): showOriginal(message); return

    hard = evaluateUserAndEscalationRules(message, localContext)
    if hard == IMMEDIATE: showNow(message); return

    ruleDecision = evaluateBoundedRules(message, localContext)
    if ruleDecision == IMMEDIATE: showNow(message); return

    modelDecision = eligibleForModel() ? scoreLocally(message) : ABSTAIN
    if modelDecision != HIGH_CONFIDENCE_DEFER: showNow(message); return

    retainInDeferredInbox(message)
    scheduleUserVisibleSummaryUnderOSPolicy()
```

### Rollout stages

| Stage | Behavior | Required exit evidence |
|---|---|---|
| Offline harness | Synthetic, consented, and safety-reviewed test data; no production behavior | Locale coverage, adversarial cases, deterministic replay, and bounded-runtime proof. |
| Shadow mode | Production clients compute decisions but display exactly as before | Latency, memory, crash, extension-timeout, battery, and disagreement distributions. No plaintext telemetry. |
| Employee and opt-in pilot | Visible explanations and one-tap corrections | High defer precision, acceptable escalation recall, low override rate, and no accessibility regressions. |
| Rules-only limited release | Signed deterministic pack, no ML downgrade | Stable device-tier and locale results; kill-switch and rollback drills pass. |
| Device-gated model experiment | Optional model on eligible devices only | Incremental benefit over rules exceeds battery, latency, memory, and safety cost. |
| Broader locale rollout | Locale-specific calibration and monitoring | Each locale passes separately; aggregate success cannot hide a failing language or device tier. |

The operational dashboard should separate decision quality from systems health. Quality metrics include user-confirmed urgent-message recall, precision among deferred messages, abstention/coverage, overrides, delayed-item dwell time, and chat-level opt-outs. Systems metrics include p50/p95/p99 triage latency, model-load latency, memory, crashes, ANRs, extension expiries, fallback rate, duplicate notifications, and battery change per controlled message batch.

Telemetry must not include plaintext, tokens, embeddings, regex matches, or rare feature combinations that could reveal content. Log configuration version, model version, locale family, coarse device tier, decision class, confidence bucket, latency bucket, and error code. Aggregate only what is necessary to decide whether to continue or roll back.

**Decision-ready insight:** this is not a new central service on the 100B-message hot path. It is a versioned client module plus a small content-blind control plane. The kill switch disables deferral, not delivery; the last-resort state is the current untriaged notification experience.

## Synthesis

| Strategy | Mechanism | Scope and evidence base | Cost profile | Principal trade-off | Correct fallback |
|---|---|---|---|---|---|
| Server metadata enforcement | Registration, network, rate, relationship, and feedback signals | Public WhatsApp abuse precedent; account safety rather than semantic urgency | Central scalable ML, but no ordinary plaintext | Good for bulk abuse, weak for personal urgency | Continue normal encrypted delivery. |
| Client deterministic triage | Bounded user, sender, conversation, and text rules after decryption | Proposed design consistent with WhatsApp E2EE; generic regex cost remains unverified | Expected to be lowest and most predictable, but must be measured | Limited semantic coverage; rules can be brittle across locales | Immediate original notification. |
| Client tiny-model triage | Local embedding or transformer inference with confidence | MobileBERT and LiteRT provide representative size/latency evidence, not WhatsApp fleet measurements | Higher CPU, memory, model-load, and likely energy cost | Better semantic recall can introduce opaque false deferrals | Abstain to immediate delivery. |
| OS scheduling | Focus, Scheduled Summary, DND, channels, interruption levels | First-party Apple, Android, and Firebase documentation | Platform-managed | Strong user control, but app cannot guarantee final presentation | Preserve item in notification center/chat. |
| Explicit report flow | User uploads recent evidence after receiving content | First-party WhatsApp Help Center documentation | Rare and user-triggered | Enables content-aware enforcement by deliberately crossing the normal boundary | No background content export. |

Three tensions define the production design.

First, **privacy and observability pull in opposite directions**. E2EE forces semantic scoring local, while a global rollout normally demands detailed error traces. The resolution is local evaluation plus coarse, content-free telemetry, opt-in corrections, and reproducible synthetic suites. Reports remain a separate affirmative disclosure path.

Second, **notification reduction and safety are asymmetric objectives**. A false immediate alert is annoying; a false defer can conceal an emergency, security event, or time-sensitive family message. The reject-option framework resolves this by limiting automation coverage: only high-confidence low-priority cases are deferred, while uncertainty escalates. This sacrifices maximum suppression to protect escalation recall.

Third, **rules and ML solve different problems**. Rules provide bounded runtime, interpretability, and deterministic fallback. ML can handle linguistic variation but brings latency, memory, calibration, and device-fragmentation costs. MobileBERT's 40 to 62 ms representative results show why a model that succeeds in a hackathon demo cannot automatically occupy every-message production code. The right hybrid is deterministic escalation first, optional model second, and immediate delivery on abstention.

The iOS/Android contrast reinforces the same conclusion. iOS offers a notification service extension and explicit fail-original behavior; Android requires an app-processed data path if triage must precede display, while channels and DND remain user-controlled. One shared policy model can exist, but platform adapters and failure tests must differ.

**Final production recommendation:** present the router as a recipient-side, post-decryption, pre-display module. Keep the server message path content-blind. Start with signed deterministic escalation and defer rules, measure them in shadow mode, and add a sub-1-MB-class embedding model only if device and locale experiments prove incremental value. Never silently drop a message, never let an uncertain model override an escalation, and make every fault fail to the original immediate notification. That is a deployment-shaped story rather than a demo-shaped one.

## References

1. *Meta - Transparency Center*. https://transparency.meta.com/
2. *Engineering at Meta - Engineering at Meta Blog*. https://engineering.fb.com/
3. *WhatsApp's 2026 Spam Detection: What Developers Must Know*. https://www.techgig.com/news/cybersecurity/whatsapps-2026-spam-detection-what-developers-must-know/130257901
4. *WhatsApp's Fight Against Bulk Messaging Abuse | PDF ... - Scribd*. https://www.scribd.com/document/432849120/WA-StoppingAbuse-Whitepaper-020418-Update-pdf
5. *Stopping Abuse: How WhatsApp Fights Bulk Messaging and ...*. https://internetlab.org.br/wp-content/uploads/2019/10/WA_StoppingAbuse_Whitepaper_020618-Final-1.pdf
6. *tensorflow/tensorflow/lite/tools/benchmark/android/README.md ...*. https://github.com/tensorflow/tensorflow/blob/master/tensorflow/lite/tools/benchmark/android/README.md
7. *Inference time using Interpreter API on Android ...*. https://github.com/tensorflow/tensorflow/issues/66025
8. *TensorFlow Lite for Android*. https://android.googlesource.com/platform/external/tensorflow/%2B/main/tensorflow/lite/g3doc/android/index.md
9. *TensorFlow Lite Performance Benchmarks - OpenBenchmarking.org*. http://openbenchmarking.org/performance/test/pts/tensorflow-lite/c54f0992c37a5943d696b0042b8e19e02c23c54d
10. *Geekbench ML Results - Geekbench*. https://browser.geekbench.com/ml/v0/inference
11. *Global user base & growth *. http://infobip.com/blog/whatsapp-statistics
12. *WhatsApp is now delivering roughly 100 billion messages ...*. https://techcrunch.com/2020/10/29/whatsapp-is-now-delivering-roughly-100-billion-messages-a-day
13. *WhatsApp processes 140 billion messages daily*. https://www.facebook.com/groups/dullmensclub/posts/1474844573172079
14. *WhatsApp now has more than 3 billion users a month*. http://techcrunch.com/2025/05/01/whatsapp-now-has-more-than-3-billion-users
15. *WhatsApp delivers 100 billion messages every single day. With a ...*. https://www.instagram.com/p/DYXmvddE2nQ?img_index=4
16. *WhatsApp Encryption Overview: Signal Protocol | PDF ... - Scribd*. https://www.scribd.com/document/851820407/WhatsApp-Security-by-Akhilesh-Manda-Project-Whitepaper
17. *WhatsApp Encryption Overview*. https://piazza.com/class_profile/get_resource/ixlc30gojpe5fs/ixr4wegnfz649b
18. *WhatsApp Security Paper Analysis - Massachusetts Institute of ...*. https://courses.csail.mit.edu/6.857/2016/files/36.pdf
19. *About end-to-end encryption | WhatsApp Help Center*. https://faq.whatsapp.com/820124435853543
20. [WhatsApp Security Whitepaper [pdf] WhatsApp.com https://www.whatsapp.com › security](https://www.whatsapp.com/security/WhatsApp-Security-Whitepaper.pdf)
21. *Push Notifications not respecting the bypassDnd setting - GitHub*. https://github.com/expo/expo/issues/10889
22. *Firebase Cloud Messaging - Wikipedia*. http://en.wikipedia.org/wiki/Firebase_Cloud_Messaging
23. *FirebaseMessagingService.java*. https://github.com/firebase/firebase-android-sdk/blob/main/firebase-messaging/src/main/java/com/google/firebase/messaging/FirebaseMessagingService.java
24. *How to Turn On Do Not Disturb (DND) Programmatically in ...*. https://www.w3tutorials.net/blog/android-how-to-turn-on-do-not-disturb-dnd-programmatically
25. *Create and manage notification channels - Android Developers*. http://developer.android.com/develop/ui/compose/notifications/channels
26. *New Year's Eve is WhatsApp's biggest ... Facebook · Meta Newsroom 2.4K+ reactions · 5 months ago*. https://www.facebook.com/MetaNewsroom/videos/wa-nye_socialmp4/1506721827100114
27. *WhatsApp confirms a record-breaking 100 billion private ... Telemedia Magazine https://www.telemediamagazine.com › News*. https://www.telemediamagazine.com/whatsapp-confirms-a-record-breaking-100-billion-private-messages-were-sent-on-new-years-eve-worldwide
28. *WhatsApp is Now Delivering Roughly 100 Billion ... Slashdot https://tech.slashdot.org › story › whatsapp-is-now-deli...*. https://tech.slashdot.org/story/20/10/30/1540234/whatsapp-is-now-delivering-roughly-100-billion-messages-a-day
29. *Critical Alerts | Apple Developer Documentation*. https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.usernotifications.critical-alerts
30. *Preventing Alert Fatigue in Network Monitoring and Observability | LogicMonitor*. http://logicmonitor.com/blog/network-monitoring-avoid-alert-fatigue
31. *Alert Management Tools Compared: What to Use in 2026 | Rootly*. http://rootly.com/sre/alert-management-tools-compared-what-to-use-in-2026
32. *Alert triage: The complete guide for modern security ...*. https://www.exaforce.com/learning-center/alert-triage
33. *Alert Fatigue - AHRQ PSNet*. https://psnet.ahrq.gov/primer/alert-fatigue
34. *View and respond to notifications on iPhone - Apple Support*. https://support.apple.com/guide/iphone/view-and-respond-to-notifications-iph6534c01bc/ios
35. *Change notification settings on iPhone - Apple Support*. https://support.apple.com/guide/iphone/change-notification-settings-iph7c3d96bab/ios
36. *interruptionLevel | Apple Developer Documentation*. https://developer.apple.com/documentation/usernotifications/unnotificationcontent/interruptionlevel
37. *Time Sensitive notifications not w… | Apple Developer Forums*. https://developer.apple.com/forums/thread/683630
38. *Sending notification requests to APNs*. http://developer.apple.com/documentation/usernotifications/sending-notification-requests-to-apns
39. *WhatsApp now has more than 3 billion users a month*. https://finance.yahoo.com/news/whatsapp-now-more-3-billion-093553887.html
40. *WhatsApp User Statistics: How Many People Use WhatsApp?*. https://backlinko.com/whatsapp-users
41. *Monthly global unique WhatsApp users 2020-2025*. http://statista.com/statistics/1306022/whatsapp-global-unique-users
42. *UNNotificationInterruptionLevel.timeSensitive | Apple ...*. https://developer.apple.com/documentation/usernotifications/unnotificationinterruptionlevel/timesensitive
43. *Managing notifications | Apple Developer Documentation*. https://developer.apple.com/design/human-interface-guidelines/managing-notifications
44. *UNNotificationContentExtension*. https://developer.apple.com/documentation/usernotificationsui/unnotificationcontentextension
45. *WhatsApp System Design: A Complete Architecture Deep Dive*. https://medium.com/%40yadavsatale/whatsapp-system-design-a-complete-architecture-deep-dive-8949f8d4eb2b
46. *WhatsApp's End to End Encryption, How does it work? - Medium*. https://medium.com/%40panghalamit/whatsapp-s-end-to-end-encryption-how-does-it-work-80020977caa0
47. *Texas AG sues Meta over claims that WhatsApp doesn't provide end ...*. https://arstechnica.com/security/2026/05/texas-ag-sues-meta-over-claims-that-whatsapp-doesnt-provide-end-to-end-encryption
48. *WhatsApp Business Multi-Tenant Architecture: The Ultimate ...*. https://www.blog.brightcoding.dev/2026/01/15/whatsapp-business-multi-tenant-architecture-the-ultimate-guide-to-scaling-customer-communication-across-1000%2B-tenants-in-2026
49. *Benchmark: Regex vs startsWith - MeasureThat.net*. https://benchmarklab.azurewebsites.net/Benchmarks/Show/18806/0/regex-vs-startswith
50. *Catastrophic backtracking issue with large string using regular ...*. https://stackoverflow.com/questions/51590024/catastrophic-backtracking-issue-with-large-string-using-regular-expression
51. *regex-performance.Rmd*. https://github.com/jonclayden/regex-performance/blob/master/regex-performance.Rmd
52. *Regex performance — avoiding ReDoS vulnerabilities #6*. https://github.com/theluckystrike/regex-tester-chrome-extension/discussions/6
53. *re2js/README.md at main*. https://github.com/le0pard/re2js/blob/main/README.md
54. *WhatsApp | Secure and Reliable Free Private Messaging and Calling*. https://whatsapp.com/
55. *Users report problems sending, receiving WhatsApp ... CBS 17 https://www.cbs17.com › news › national-news › users-r...*. https://www.cbs17.com/news/national-news/users-report-problems-sending-receiving-whatsapp-messages
56. *US Commerce Dept Probes Meta Staff Access to WhatsApp ...*. https://brighttimesnews.com/us-commerce-dept-probes-meta-staff-access-to-whatsapp-encrypted-messages
57. *The WhatsApp Business Platform with Twilio*. https://www.twilio.com/docs/whatsapp/best-practices-and-faqs
58. *WhatsApp Encryption Overview v4 | PDF | Encryption - Scribd*. https://www.scribd.com/document/526347712/WhatsApp-Security-Whitepaper-V4-Preview
59. *DEVICE & ENERGY*. https://www.nemra.org/wp-content/uploads/2025/06/2025-BERT-Overview.pdf
60. *Text classification with TensorFlow Lite Model Maker | Google ...*. https://developers.google.com/edge/litert/libraries/modify/text_classification
61. *Benchmark LLMs on-device with AI Edge Portal - Google Cloud*. https://cloud.google.com/blog/products/ai-machine-learning/benchmark-llms-on-device-with-ai-edge-portal
62. *GitHub - google-ai-edge/LiteRT-LM: LiteRT-LM is Google's ...*. https://github.com/google-ai-edge/LiteRT-LM
63. [[2004.02984] MobileBERT: a Compact Task-Agnostic BERT for ...](https://arxiv.org/abs/2004.02984)
64. *Preventing Alert Fatigue in Network Monitoring and ...*. https://www.logicmonitor.com/blog/network-monitoring-avoid-alert-fatigue
65. *FDA Alerts Patients of Potential to Miss Critical Safety ...*. https://www.fda.gov/news-events/press-announcements/fda-alerts-patients-potential-miss-critical-safety-alerts-due-phone-settings-when-using-smartphone
66. *Alert Fatigue: What It Is and How to Prevent It*. https://www.datadoghq.com/blog/best-practices-to-prevent-alert-fatigue
67. *FDA Alerts Patients to Check Diabetes Smartphone ...*. https://www.fda.gov/medical-devices/safety-communications/fda-alerts-patients-regularly-check-diabetes-related-smartphone-device-alert-settings-especially
68. *http://slack-chats.kotlinlang.org/t/16339763/hello-guys-i-am-trying-to-implement-firebase-push-notificati*. http://slack-chats.kotlinlang.org/t/16339763/hello-guys-i-am-trying-to-implement-firebase-push-notificati
69. *Notification channels | API & SDK Documentation*. https://doc.batch.com/developer/sdk/android/advanced/notification-channels
70. *FirebaseMessaging is using "src/main/proto" for encoding ...*. https://github.com/firebase/firebase-android-sdk/issues/3628
71. *Firebase Android SDK*. https://github.com/firebase/firebase-android-sdk
72. *Receive messages in Android apps  |  Firebase Cloud Messaging*. https://firebase.google.com/docs/cloud-messaging/android/receive
73. *Firebase Cloud Messaging message types*. https://firebase.google.com/docs/cloud-messaging/customize-messages/set-message-type
74. *Create a notification  |  Jetpack Compose  |  Android Developers*. https://developer.android.com/develop/ui/views/notifications/build-notification
75. *Create and manage notification channels  |  Jetpack Compose  |  Android Developers*. https://developer.android.com/develop/ui/views/notifications/channels
76. *Modifying content in newly delivered notifications | Apple Developer Documentation*. https://developer.apple.com/documentation/usernotifications/modifying-content-in-newly-delivered-notifications
77. *Sending notification requests to APNs | Apple Developer Documentation*. https://developer.apple.com/documentation/usernotifications/sending-notification-requests-to-apns
78. *MobileBERT: a Compact Task-Agnostic BERT for Resource-Limited Devices A X*. https://arxiv.org/pdf/2004.02984
79. *Facebook to move WhatsApp workloads from IBM's cloud ...*. https://www.datacenterdynamics.com/en/news/facebook-to-move-whatsapp-workloads-from-ibms-cloud-to-its-own-data-centers
80. *The World's Data Centers by Country (2026) Data ... - Facebook*. https://www.facebook.com/Datainrace01/posts/the-worlds-data-centers-by-country-2026data-centers-form-the-backbone-of-the-dig/122222462528288433
81. *How WhatsApp moved 1.5B users across data centers - Code Sync*. https://codesync.global/media/how-whatsapp-oved-1-billion-users-across-data-centers
82. *WhatsApp Business Cloud API and On-Premise API: Key Differences*. https://www.cm.com/en-us/blog/whatsapp-cloud-api-vs-whatsapp-on-premise-api
83. *META Q1 2026 Earnings Call Transcript*. https://s21.q4cdn.com/399680738/files/doc_financials/2026/q1/META-Q1-2026-Earnings-Call-Transcript.pdf
84. *WhatsApp now has more than 3 billion users a month*. https://techcrunch.com/2025/05/01/whatsapp-now-has-more-than-3-billion-users
85. *WhatsApp, which says it has more than 3 billion users ...*. https://www.facebook.com/pix11news/posts/whatsapp-which-says-it-has-more-than-3-billion-users-globally-has-until-now-allo/1561336378913975
86. *Q1 2026 Earnings Call - Meta Investor Relations*. https://investor.atmeta.com/investor-events/event-details/2026/Q1-2026-Earnings-Call/default.aspx
87. *About suspicious messages and scams | WhatsApp Help Center*. https://faq.whatsapp.com/2286952358121083
88. *Account Protect, Device Verification, Automatic Security Codes*. https://blog.whatsapp.com/new-security-features-account-protect-device-verification-automatic-security-codes
89. *The WhatsApp Message That Pretends Someone Is Trying to ...*. https://www.softechalert.com/cyber-security-digital-safety/dangerous-apps/articles/whatsapp-account-access-scam-security-alerts
90. *Check If a Link Is Safe Before Clicking | Free URL Scanner*. http://cybercheck360.com/link-checker
91. *More*. https://www.reddit.com/r/whatsapp/comments/18djgty/linked_device_was_unexpectedly_and_automatically
92. *Frequently Asked Questions about WhatsApp for Business WhatsApp for Business https://whatsappbusiness.com › faq*. https://whatsappbusiness.com/resources/faq
93. *WhatsApp- FAQ - msg91.com*. https://msg91.com/help/whatsapp/whatsapp-faq
94. *Whatsapp not sending or receiving messages after backup ...*. https://www.reddit.com/r/whatsapp/comments/r23pnv/whatsapp_not_sending_or_receiving_messages_after
95. *How to restore your chat history*. https://faq.whatsapp.com/618575946635920
96. *WhatsApp Incoming Webhook Payload - Meta for Developers*. https://developers.facebook.com/documentation/business-messaging/whatsapp/reference/webhooks/whatsapp-incoming-webhook-payload
97. *Conformalized classifiers with reject option*. https://www.sciencedirect.com/science/article/pii/S2666827026000034
98. *Optimal Strategies for Reject Option Classifiers*. https://jmlr.org/papers/v24/21-0048.html
99. *Selective Classification for Deep Neural Networks*. https://proceedings.neurips.cc/paper_files/paper/7073-selective-classification-for-deep-neural-networks.pdf
100. *Optimal Strategies for Reject Option Classifiers*. https://jmlr.org/papers/volume24/21-0048/21-0048.pdf
101. *communicating uncertainty in medical machine learning - Nature*. https://www.nature.com/articles/s41746-020-00367-3
102. *The System Design of WhatsApp for Android: Behind ... - Medium*. https://medium.com/%40YodgorbekKomilo/the-system-design-of-whatsapp-for-android-behind-the-scenes-of-a-global-messaging-giant-c80175b18016
103. *Whatsapp System Design quick overview 1/10 Breakdown Series*. https://www.instagram.com/p/Damd06LiU7r
104. *The Complete Guide to WhatsApp Business provider migration*. https://www.interakt.shop/blog/the-guide-to-migrate-whatsapp-business-api-number-from-one-provider-to-another
105. *The Complete WhatsApp System Design Explained for Absolute ...*. https://www.instagram.com/p/DaxhfaTzWmw
106. *How to Migrate Your WhatsApp API Number: from One BSP to Another*. https://www.youtube.com/watch?v=-swvWXtCt9Y
107. *Tokens per Joule: How to Quantify and Reduce the Energy ...*. https://www.johnsnowlabs.com/tokens-per-joule-how-to-quantify-and-reduce-the-energy-footprint-of-clinical-llm-inference
108. *Profiling Energy Use in Large Language Models Inference*. https://arxiv.org/html/2407.16893v2
109. *Energy use of AI inference, efficiency pathways, and test- ...*. https://www.sciencedirect.com/science/article/pii/S2542435126001145
110. *Text classification · Hugging Face*. https://huggingface.co/docs/transformers/tasks/sequence_classification
111. *Effective text classification using BERT, MTM LSTM, and DT*. https://www.sciencedirect.com/science/article/abs/pii/S0169023X24000302
112. *TensorFlow Lite Text Classification Android Demo - GitHub*. https://github.com/tensorflow/examples/tree/master/lite/examples/text_classification/android
113. *TensorFlow Lite Performance Benchmarks - OpenBenchmarking.org*. https://openbenchmarking.org/performance/test/pts/tensorflow-lite/c54f0992c37a5943d696b0042b8e19e02c23c54d
114. *google-ai-edge/mediapipe: Cross-platform, customizable ...*. http://github.com/google-ai-edge/mediapipe
115. *TensorFlow Lite Benchmark - OpenBenchmarking.org*. https://openbenchmarking.org/test/pts/tensorflow-lite
116. *Suspicious emails, texts, and calls: what to look for — and what to do next*. http://assets.santandermedia.com/adobe/assets/urn%3Aaaid%3Aaem%3A1a8cac34-7526-4f17-9af7-a24a0f3b1aae/original/as/1217202_26%20Q2_ConsumerRetailSecurityCenterDocuments_SUSPICIOUS-CONTACT_r1_Final.pdf
117. *Fraud Alert | Davis Polk*. http://davispolk.com/fraud-alert
118. *Fetched web page*. http://invesco.com/content/dam/invesco/au/en/pdf//general/Investment-scam-warning.pdf
119. *Fetched web page*. http://invesco.com/content/dam/invesco/corporate/en/pdfs/general/WhatsApp-and-LinkedIn-Reporting-Guidance.pdf
120. *Fraud Alert | Invesco Corporate*. http://invesco.com/corporate/en/footer/fraud-alert.html
121. *Pattern | API reference | Android Developers*. https://developer.android.com/reference/java/util/regex/Pattern
122. *Pattern - Android SDK | Android Developers*. https://stuff.mit.edu/afs/sipb/project/android/docs/reference/java/util/regex/Pattern.html
123. *java - Using Android Pattern and Matcher class (Regex ...*. https://stackoverflow.com/questions/34893068/using-android-pattern-and-matcher-class-regex
124. *Java regular expressions: performance and alternative*. https://stackoverflow.com/questions/19829892/java-regular-expressions-performance-and-alternative
125. *An Overview of Regular Expressions Performance in Java*. https://www.baeldung.com/java-regex-performance
126. *About reporting and blocking on WhatsApp | WhatsApp Help Center*. https://faq.whatsapp.com/414631957536067/
127. *What Happens When You Report Someone on WhatsApp - Guiding Tech*. https://www.guidingtech.com/what-happens-when-you-report-someone-on-whatsapp/
128. *About detecting violations | WhatsApp Help Center*. https://faq.whatsapp.com/1805617343145907
129. *What Happens When You Report Someone on WhatsApp?*. https://www.aeanet.org/what-happens-when-you-report-someone-on-whatsapp/
130. *Solved: Whatsapp impersonation accounts removal - Check Point ...*. https://community.checkpoint.com/t5/External-Risk-Management/Whatsapp-impersonation-accounts-removal/td-p/269717
131. *Joule Power | AI Data Centers Free from Grid Constraints*. https://joulepower.ai/
132. *Joule Assistants - Artificial Intelligence*. https://www.sap.com/products/artificial-intelligence/ai-assistant.html
133. *Joule: The Generative AI Assistant Transforming Business - HBS*. https://www.hbs.group/en/blog/joule-the-generative-ai-assistant-transforming-business-1
134. *Energy use of AI inference, efficiency pathways, and test- ...*. https://www.cell.com/joule/fulltext/S2542-4351%2826%2900114-5
135. *How AI and ML with Joule Transforms SAP S/4HANA for ...*. https://tekleaders.com/ai-and-ml-integration-with-joule-sap-s4hana
