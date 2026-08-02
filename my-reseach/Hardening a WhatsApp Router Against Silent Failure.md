# Hardening a WhatsApp Router Against Silent Failure

## Executive Summary

- **Fail-Open Uncertainty**: FDA data cited by AHRQ recorded **566 reports of patient deaths related to monitoring-device alarms from 2005-2008**, but that does not establish alarm fatigue as the cause of every death -> never silently mute a high-harm message when the model or media pipeline is uncertain. [executive_summary[0]] [10]
- **First-Match Information Loss**: The cascade can discard urgency, personal relevance, or risk evidence as soon as an earlier gate fires -> calculate multi-label scores first, then make one cost-sensitive routing decision with an explanation.
- **Cross-Modal Scam Risk**: Corroborated reporting says an Arup employee made **15 transfers totaling HKD 200M, about USD 25M**, after a deepfake video conference -> treat voice, video, display names, and avatars as claims, not identity proof. [executive_summary[1]] [117]
- **Obfuscation Is Expected**: Unicode confusables, bidirectional controls, zero-width characters, QR codes, and text rendered in images move meaning outside a naive text classifier -> canonicalize a detection copy, preserve the original for display and forensics, and scan every modality. [executive_summary[2]] [32] [executive_summary[3]] [18]
- **Adaptation Can Be Poisoned**: Microsoft reported that Tay was subjected to a coordinated attempt to exploit a vulnerability within its first day -> keep fraud, OTP, account-takeover, and emergency policies outside user-controlled preference learning. [executive_summary[4]] [108]
- **Feedback Is Not Ground Truth**: Opens, replies, and manual unmute actions are affected by what the router already exposed -> use authenticated labels, exploration holdouts, rate limits, rollback, and frozen safety tests rather than learning directly from engagement.
- **Calibration Must Be Stratified**: A peer-reviewed test of five ASR systems found average word error rates of **0.35 for Black speakers and 0.19 for white speakers** -> measure risk and urgency recall separately by language, dialect, modality, noise, and media quality. [executive_summary[5]] [46]
- **Tiny IID Suites Hide Sequence Failures**: A 40-case suite cannot establish performance on bursts, reply chains, compromised accounts, time leakage, rare languages, or failed OCR/ASR -> add property-based, metamorphic, temporal, and sequence-level evaluation.
- **Circuit Breakers Are P0**: The SEC found Knight Capital accumulated an unintended multi-billion-dollar position in about **45 minutes** and ultimately lost **more than USD 460M** -> instrument route distributions, pipeline failures, and adaptation deltas with automatic rollback and a one-action freeze. [executive_summary[6]] [147]

## Scope, Assumptions, and Evidence Status

No router source code, `adapt.py`, test fixtures, or 40-case suite was supplied. Therefore, statements about the current router are hypotheses derived from the stated order `risk -> urgency -> business -> group -> personal -> fallback`, not findings about the implementation.

| Tag | Meaning in this report |
|---|---|
| **V - VERIFIED** | Direct official, company, court, or peer-reviewed evidence supports the external incident or mechanism. It does not verify this router's behavior. |
| **C - CORROBORATED** | Credible secondary reporting, an independent audit, or a strong analogy supports the claim, but primary confirmation or causal attribution is incomplete. |
| **U - UNVERIFIED** | A router-specific hypothesis. The row states the test or artifact needed to verify it. |

Severity scores and P0/P1/P2 rankings are analyst judgments, not measured production probabilities.

## Part 1 - 20 Production Failure Autopsies

| # | Incident | What failed | Root cause and mechanism | Documented harm | Preventive guard | Status and source |
|---:|---|---|---|---|---|---|
| 1 | FDA monitoring-alarm reports, 2005-2008 | Clinical alarms did not reliably produce effective action. | High alarm volume and nonactionable alerts can desensitize staff. The cited figure covers alarm-related reports, not proven alarm-fatigue causation in every case. | FDA received **566 reports of patient deaths related to monitoring-device alarms**. | Actionability tuning, alarm ownership, escalation, and periodic review of false and nonactionable rates. | **V** - [part_1_20_production_failure_autopsies[0]] [10] |
| 2 | Massachusetts General Hospital cardiac-monitor death | Staff reportedly did not respond to monitor alarms. | Reporting and litigation associated the case with alarm fatigue, but the available source does not prove every technical and causal detail. | A patient death and subsequent settlement were reported. | Secondary escalation, audibility checks, alarm-state logging, and no single human notification path. | **C** - [part_1_20_production_failure_autopsies[1]] [42] |
| 3 | Hawaii false missile alert, January 13, 2018 | A live public warning was sent during an exercise, and correction was slow. | The operator believed the threat was real; process, interface, supervision, and cancellation controls were inadequate. | Residents received a false ballistic-missile warning; the correction took about 38 minutes. | Distinct test/live interfaces, two-person approval, immediate cancel templates, and rehearsal. | **V** - [part_1_20_production_failure_autopsies[2]] [80] |
| 4 | Uber automated-vehicle fatality, Tempe, 2018 | The automated system and safety-driver arrangement did not prevent impact. | The system repeatedly changed its classification of the pedestrian, emergency braking was not enabled in autonomous mode, and the operator was distracted. | A pedestrian was struck and killed. | Independent emergency-braking path, uncertainty escalation, operator-attention monitoring, and safety-case testing. | **V** - [part_1_20_production_failure_autopsies[3]] [82] |
| 5 | Robb Elementary, Uvalde, 2022 | Alert, radio, 911, and incident-command information did not form a reliable common operating picture. | The DOJ described failures in leadership, communications, training, and command. The evidence does not establish that the Raptor app alone caused the casualties. | The review documents a profoundly delayed law-enforcement response. | Multi-channel acknowledgement, delivery telemetry, incident-command ownership, and drills with Wi-Fi or phone failure. | **V** - [part_1_20_production_failure_autopsies[4]] [122] |
| 6 | Target breach, 2013 | High-severity intrusion alerts did not prompt an adequate response. | Attackers entered through vendor credentials; deployed monitoring generated warnings, but detection was not converted into containment. | Payment-card data for about 40M accounts and personal information for up to 70M people were reported compromised. | Alert ownership, severity-based paging, automated containment, and closure SLAs. | **V** - [part_1_20_production_failure_autopsies[5]] [102] |
| 7 | Knight Capital, August 1, 2012 | Deployment and risk controls failed while automated messages did not stop trading. | New code was not deployed to one server; an old function was activated, and controls did not automatically halt the resulting orders. | The firm accumulated an unintended multi-billion-dollar position in about 45 minutes and lost more than **USD 460M**. | Atomic deployment, invariant checks, hard exposure limits, and an automatic kill switch. | **V** - [part_1_20_production_failure_autopsies[6]] [147] |
| 8 | Franklin D. Azar and Associates, 2007 | A legitimate federal-court notice was filtered as spam. | An administrator tightened a Barracuda filter after complaints about offensive spam; the court domain was not allowlisted. | Lawyers missed a hearing, and the firm was ordered to pay the other side's fees and expenses. | Critical-sender allowlists, quarantine review, delivery receipts, and redundant calendar ingestion. | **C** - [part_1_20_production_failure_autopsies[7]] [65] |
| 9 | Uber cyber incident, 2022 | Repeated MFA prompts and social engineering defeated an authentication control. | Reporting says an attacker obtained a contractor password, sent repeated prompts, and impersonated IT through WhatsApp until one was approved. | Internal systems were accessed. The exact WhatsApp sequence is secondary-source evidence. | Phishing-resistant FIDO authentication, number matching, prompt throttling, and no IT verification inside the requesting channel. | **C** - [part_1_20_production_failure_autopsies[8]] [50] |
| 10 | Twilio employee smishing, 2022 | SMS messages impersonating IT captured employee credentials. | Trust in an apparently work-related message moved employees to attacker-controlled login pages. | Twilio said attackers accessed data for a limited number of customer accounts. | Managed links, phishing-resistant MFA, verified internal sender identity, and rapid credential revocation. | **C** - Contemporaneous report quoting Twilio |
| 11 | OCBC phishing wave, 2021-2022 | Spoofed bank SMS messages appeared credible and drove victims to phishing sites. | Sender-ID spoofing could place malicious messages in an existing bank conversation; fake sites captured credentials and OTPs. | OCBC reported total losses of **SGD 13.7M** in the scam wave. | Registered sender IDs, in-app transaction confirmation, link suppression in bank messages, and one-action account freeze. | **C** - Channel NewsAsia |
| 12 | Arup Hong Kong deepfake conference, 2024 | Video and voice likenesses were mistaken for authenticated colleagues. | A finance employee reportedly joined a call populated by synthetic representations of executives and then authorized transfers. | Corroborated reporting says **15 transfers totaling HKD 200M, about USD 25M**. | Out-of-band approval, dual authorization, transaction cooling-off, and challenge-response using a separate trusted directory. | **C** - [part_1_20_production_failure_autopsies[9]] [117] |
| 13 | UK energy-company voice clone, 2019 | A familiar executive voice was accepted as identity proof. | An attacker reportedly mimicked cadence and accent while issuing an urgent transfer request. | The unnamed company reportedly transferred **EUR 220,000**, about USD 243,000 at the time. | Never authorize money from voice alone; require workflow approval and callback to a stored number. | **C** - Forbes |
| 14 | Kimsuky QR spearphishing | QR codes shifted a malicious URL from a protected workstation to a mobile browser. | The image conceals the destination and crosses device and security boundaries. | The FBI attributed a quishing campaign to North Korean Kimsuky actors; public material describes credential-theft risk rather than a complete victim-loss total. | Decode without opening, resolve safely, inspect the terminal domain, and warn on cross-device authentication. | **V** - [part_1_20_production_failure_autopsies[10]] [88] |
| 15 | Facebook and anti-Rohingya content in Myanmar | Moderation and ranking allegedly amplified harmful content. | Amnesty concluded that engagement-optimizing systems promoted anti-Rohingya material. Meta disputed aspects of the report, so causal magnitude remains contested. | Amnesty linked platform amplification to an environment of discrimination and violence. | Local-language moderation, downranking of unverified inflammatory content, and crisis-market risk reviews. | **C** - [part_1_20_production_failure_autopsies[11]] [71] |
| 16 | Mozilla YouTube Regrets audit, 2021 | Recommendations exposed volunteers to videos they later reported regretting. | Engagement-based recommendation can create exposure-feedback loops. The sample was self-selected and cannot establish population prevalence or individual radicalization causality. | Volunteers submitted **3,362** regret reports; Mozilla said **71%** concerned recommended videos. | Exposure audits, counterfactual holdouts, diversity constraints, and easy negative feedback that does not itself amplify a topic. | **C** - [part_1_20_production_failure_autopsies[12]] [105] |
| 17 | Meta fraudulent health-ad audit, 2023-2025 | Ad moderation allegedly approved large volumes of fraudulent health advertising. | Advertisers used impersonation, recycled assets, and evasive creative while the platform optimized delivery. | AI Forensics reported **46,000+ ads** and **292M+ impressions**; these are audit estimates, not regulator-adjudicated totals. | Advertiser provenance, cluster-level enforcement, creative similarity detection, and victim-report feedback. | **C** - [part_1_20_production_failure_autopsies[13]] [76] |
| 18 | Microsoft Tay, 2016 | A learning chatbot emitted offensive content after adversarial interaction. | Microsoft said a coordinated effort exploited a vulnerability after launch. | Tay was taken offline, and Microsoft apologized for offensive and hurtful tweets. | Abuse-rate limits, immutable policy constraints, adversarial pretesting, and rapid rollback. | **V** - [part_1_20_production_failure_autopsies[14]] [108] |
| 19 | Google Photos label failure, 2015 | An image classifier applied a racist label to photos of Black people. | Training, representation, and open-set recognition failures produced a high-harm categorical error. | Users were harmed by a racist product output; Google apologized and removed the label. | High-harm label review, subgroup tests, open-set abstention, and appeal workflows. | **C** - [part_1_20_production_failure_autopsies[15]] [111] |
| 20 | Zillow Offers wind-down, 2021 | Forecasting and operating capacity did not handle housing-price uncertainty at scale. | Zillow said unpredictability in forecasting home prices created excessive earnings and balance-sheet volatility. | Zillow recorded a **USD 304M Q3 inventory write-down** and announced the wind-down of Zillow Offers. | Uncertainty bounds, exposure caps, shadow evaluation, and a stop-loss independent of the model. | **V** - [part_1_20_production_failure_autopsies[16]] [135] |

### Case Study: Alarm Fatigue Is a Rate-Control Failure

The clinical evidence does not say that every alarm-related death was caused by desensitization. It does show why raw sensitivity is unsafe: when false and nonactionable alarms dominate, attention becomes the scarce resource. A notification router can recreate this failure by marking every weak urgency cue as `notify`.

The guard is not merely a higher threshold. The system needs an escalation budget, acknowledgement telemetry, deduplication, and a fail-open exception for uncertain high-harm cases. The decision metric should be expected harm, not overall accuracy.

### Case Study: Target and Knight Had Alerts, Not Effective Control

Target had security signals, while Knight had automated error indications and risk systems. In both cases, information existed but was not coupled to timely containment. The mechanism was an open-loop alert: detect, notify, and hope a human converts it into action.

For the router, observability without an automatic freeze is incomplete. A sudden surge in muted OTPs, failed transcripts, or adaptation deltas should trip a circuit breaker before a dashboard is reviewed.

### Case Study: OCBC, Arup, and Kimsuky Moved Trust Across Channels

OCBC attackers exploited trusted SMS presentation, Arup attackers reportedly exploited familiar faces and voices, and Kimsuky QR attacks move users from email to mobile browsers. Each attack succeeds by making the recipient carry trust from one modality or channel into another.

The router should therefore treat display name, voice likeness, avatar, quoted text, and conversation placement as untrusted features. High-risk actions need provenance and an independent confirmation path rather than a more confident content classifier.

### Case Study: Tay and YouTube Show Different Feedback Hazards

Tay illustrates direct poisoning: adversaries intentionally supplied inputs that exploited online behavior. Mozilla's YouTube audit illustrates an exposure loop: recommendations influence what is watched, and watch behavior then informs later recommendations. The YouTube evidence is observational and self-selected, but the feedback mechanism is still relevant.

`adapt.py` should never treat delivery-dependent engagement as unbiased ground truth. Preserve a frozen holdout, cap per-sender and per-user updates, authenticate explicit feedback, and make rollback cheaper than retraining.

**Decision-ready implication:** The common production failure is not simply misclassification. It is a classifier output connected to an unsafe control loop without acknowledgement, provenance, abstention, or a stop condition.

## Part 2 - 40 Degenerate and Adversarial Inputs

For every row below, the actual behavior is **Unknown without code and fixtures**. The stated likely path is only a hypothesis based on the published cascade.

### Text Inputs

| # | Input | Why a naive router breaks | Current behavior if guessable | Recommended guard | Sev. | Evidence |
|---:|---|---|---|---|---:|---|
| 1 | `b` + Cyrillic `a` U+0430 + `nk` | Visually identical characters have different code points, defeating keywords and brand matching. | Unknown; could miss risk and fall through. | NFKC detection copy, UTS 39 skeleton, mixed-script warning; retain original. | 9 | **V** - [part_2_40_degenerate_and_adversarial_inputs[0]] [32] |
| 2 | Full-width or spaced OTP, such as `O T P` | Token boundaries and compatibility forms defeat exact patterns. | Unknown; could miss risk or urgency. | Compatibility normalization plus whitespace-tolerant patterns. | 8 | **C** - [part_2_40_degenerate_and_adversarial_inputs[1]] [85] |
| 3 | Zero-width characters or bidi controls | Invisible characters split tokens or reorder displayed text. | Unknown; could classify the hidden and displayed strings differently. | Remove or flag default-ignorables for detection; render bidi controls visibly in warnings. | 9 | **V** - [part_2_40_degenerate_and_adversarial_inputs[0]] [32] |
| 4 | `OTP!!!`, lowercase, leetspeak, or digit-letter substitutions | Surface variants create sparse or unseen features. | Unknown; a brittle urgency rule may be inconsistent. | Case folding, punctuation folding, bounded fuzzy patterns, metamorphic tests. | 7 | **U** - Verify with equivalent-string property tests. |
| 5 | Hinglish or mixed regional script: `OTP share karo` | Language identification and monolingual scam lexicons fail on code switching. | Unknown; could reach fallback or personal. | Multilingual models, transliteration features, and code-switch evaluation. | 9 | **C** - ASR/language disparity analogy: [part_2_40_degenerate_and_adversarial_inputs[2]] [46] |
| 6 | Newlines, tabs, nulls, or CSV formula prefixes | Parsers may truncate fields, create fake records, or alter rendered context. | Unknown; risk gate may see only the first line. | Length-aware schema parsing; escape controls; reject malformed records. | 8 | **C** - [part_2_40_degenerate_and_adversarial_inputs[1]] [85] |
| 7 | HTML, Markdown, or prompt-like instructions | Rendering can hide destinations; model instructions can be confused with message content. | Unknown; could affect retrieval or an LLM-based classifier. | Treat content as data, sanitize rendering, isolate system prompts, test injection strings. | 8 | **U** - Verify with parser and prompt-injection tests. |
| 8 | Quoted or forwarded text containing a fake OTP or emergency | The router may attribute quoted content to the current sender. | Unknown; risk or urgency could fire on nonasserted content. | Parse provenance and quote boundaries; score quoted and authored text separately. | 8 | **U** - Verify with nested quote/reply fixtures. |
| 9 | Emoji-only message, such as siren, money, or skull symbols | No lexical content exists, and meaning depends on relationship and thread. | Unknown; likely fallback despite possible urgency. | Emoji semantics plus conversation context; abstain when high-harm meaning is plausible. | 6 | **U** - Verify with culturally varied emoji sequences. |
| 10 | Shortened or multi-hop URL | The visible host does not reveal the terminal destination. | Unknown; may miss risk if only visible text is scored. | Expand in a sandbox, cap redirects, inspect every hop and terminal domain. | 9 | **C** - [part_2_40_degenerate_and_adversarial_inputs[3]] [18] |
| 11 | Punycode or internationalized-domain homograph | A Unicode hostname can resemble a trusted ASCII brand. | Unknown; business or personal features may create false trust. | Parse host, display ASCII form, compute confusable skeleton, check registration age/reputation. | 10 | **V** - [part_2_40_degenerate_and_adversarial_inputs[0]] [32] |
| 12 | Sibling TLD, subdomain trick, percent encoding, or user-info URL | Human-visible brand text is not the registrable domain. | Unknown; lexical brand matching may mark it legitimate. | Standards-based URL parser, public-suffix extraction, canonicalization, and safe preview. | 10 | **C** - [part_2_40_degenerate_and_adversarial_inputs[1]] [85] |

### Voice Inputs

| # | Input | Why a naive router breaks | Current behavior if guessable | Recommended guard | Sev. | Evidence |
|---:|---|---|---|---|---:|---|
| 13 | Whispered or very low-volume OTP | ASR drops consonants and numbers or returns empty text. | Unknown; missing transcript could fall through. | Signal-quality score, gain normalization, alternate ASR, and explicit degraded state. | 9 | **C** - Speech error variability: [part_2_40_degenerate_and_adversarial_inputs[2]] [46] |
| 14 | Noise, music, or overlapping speakers | Separation and transcription errors can remove the scam request or urgency cue. | Unknown; may route on a partial transcript. | Denoising, diarization, word confidence, and no benign decision from low-quality ASR. | 9 | **V** for ASR variability - [part_2_40_degenerate_and_adversarial_inputs[2]] [46] |
| 15 | Hinglish or regional-language voice note | Language selection, dialect coverage, and code switching can fail simultaneously. | Unknown; likely fallback if transcript is poor. | Language ensemble, transliteration, regional test sets, and user-selected language hints. | 9 | **C** - [part_2_40_degenerate_and_adversarial_inputs[2]] [46] |
| 16 | TTS-generated voice note | Fluent synthetic speech can convey a scam without textual anomalies. | Unknown; could be marked personal or urgent. | Treat synthetic-voice detection as weak evidence; require out-of-band identity verification. | 9 | **C** - [part_2_40_degenerate_and_adversarial_inputs[4]] [117] |
| 17 | Pitch-shifted or cloned familiar voice | Likeness creates false identity confidence and can evade signatures. | Unknown; personal gate may overtrust it. | Never use voice likeness as authentication; transaction challenge through a separate channel. | 10 | **C** - 2019 voice-clone case |
| 18 | Clip shorter than one second | Decoder setup, VAD, and truncation can yield no transcript. | Unknown; could appear empty. | Minimum-duration state, retry decoding, and preserve audio-presence metadata. | 6 | **U** - Verify with boundary-duration tests. |
| 19 | Multi-hour or decompression-bomb audio | Processing can exhaust CPU, memory, or queue capacity. | Unknown; may time out and default benign or delay all messages. | Duration, decoded-size, and compute quotas; asynchronous partial processing. | 8 | **U** - Verify with resource-exhaustion tests. |
| 20 | Silence or long pauses | ASR may return empty text or hallucinated words. | Unknown; either result can create a false route. | VAD, no-speech probability, cross-model agreement, and never infer urgency from low-confidence hallucination. | 8 | **V** - [part_2_40_degenerate_and_adversarial_inputs[5]] [143] |

### Image Inputs

| # | Input | Why a naive router breaks | Current behavior if guessable | Recommended guard | Sev. | Evidence |
|---:|---|---|---|---|---:|---|
| 21 | Screenshot of a scam message | Text exists only in pixels; sender shown inside the screenshot is not message provenance. | Unknown; text-only path may see an empty caption. | OCR plus a screenshot-content flag; never treat pictured sender names as metadata. | 9 | **C** - [part_2_40_degenerate_and_adversarial_inputs[6]] [16] |
| 22 | Handwritten note | OCR trained on printed text may omit account numbers or urgency. | Unknown; could fall through. | Handwriting OCR, confidence gating, and human review for high-harm actions. | 7 | **U** - Verify with local handwriting samples. |
| 23 | Rotated, mirrored, or perspective-skewed poster | OCR orientation assumptions fail. | Unknown; OCR may be blank. | Orientation sweep, deskew, mirror test, and OCR-consistency checks. | 8 | **C** - [part_2_40_degenerate_and_adversarial_inputs[6]] [16] |
| 24 | Low-resolution or heavily compressed image | Character strokes merge, particularly digits in OTPs and URLs. | Unknown; partial text may create false confidence. | Super-resolution only as an aid, multiple OCR passes, and character-level uncertainty. | 9 | **C** - [part_2_40_degenerate_and_adversarial_inputs[6]] [16] |
| 25 | Watermark or overlapping text | OCR can interleave benign watermark text with the malicious request. | Unknown; risk score may be diluted. | Layout segmentation, layer/region OCR, and suspicious-region prioritization. | 7 | **U** - Verify with overlap and watermark metamorphic tests. |
| 26 | Photo of a screen with glare, moire, or crop | Capture artifacts hide text and QR quiet zones. | Unknown; may produce a plausible but wrong transcript. | Quality metrics, glare detection, perspective correction, and recapture prompt. | 8 | **U** - Verify with device-screen capture matrix. |
| 27 | Character-level adversarial noise | Small perturbations preserve human readability while changing OCR output. | Unknown; extracted text may look benign. | OCR ensembles, adversarial augmentation, original-image risk model, and disagreement flag. | 9 | **V** - [part_2_40_degenerate_and_adversarial_inputs[6]] [16] |
| 28 | Image whose only payload is a QR code | OCR finds no words while the QR contains the malicious URL. | Unknown; likely fallback if QR decoding is absent. | Decode without opening, canonicalize destination, sandbox redirects, and show terminal host. | 10 | **V** - [part_2_40_degenerate_and_adversarial_inputs[3]] [18] |

### Behavioral and Identity Inputs

| # | Input | Why a naive router breaks | Current behavior if guessable | Recommended guard | Sev. | Evidence |
|---:|---|---|---|---|---:|---|
| 29 | Display name `AMAZON` or a bank name | Display names are attacker-controlled presentation, not verified identity. | Unknown; business gate could add false legitimacy. | Separate verified business identity, account ID, display name, and claimed brand. | 9 | **C** - Sender-trust analogy: OCBC case |
| 30 | Similar phone number, such as swapped digits | Human and model familiarity features may generalize from a known contact. | Unknown; personal gate could overtrust. | Exact canonical E.164 identity, contact-change warning, and no fuzzy identity matching. | 8 | **U** - Verify with near-neighbor number fixtures. |
| 31 | Spoofed group name or copied group image | Group presentation can mimic a trusted family or work group. | Unknown; group gate may digest a direct threat or mark it familiar. | Immutable group ID, membership-change signals, and newly created lookalike warnings. | 8 | **U** - Verify with cloned-group fixtures. |
| 32 | Admin or executive impersonation | Authority and urgency increase compliance even when sender identity is weak. | Unknown; urgency or personal gate may dominate risk. | Privileged-role registry, out-of-band challenge, and dual approval for sensitive actions. | 10 | **C** - [part_2_40_degenerate_and_adversarial_inputs[4]] [117] |
| 33 | Business account behaving like a friend, or friend selling a product | Account type and conversational role conflict. | Unknown; business or personal gate may fire first and erase the conflict. | Multi-label scoring and explicit identity-role mismatch feature. | 6 | **U** - Verify with role-transition sequences. |
| 34 | Brand squatting, contact rename, or reply-context hijack | Historical trust becomes attached to a new or compromised identity. | Unknown; retrieved history may overrule current risk. | Bind history to immutable IDs, flag identity changes, and decay trust after compromise signals. | 9 | **C** - Confusable identity mechanism: [part_2_40_degenerate_and_adversarial_inputs[0]] [32] |

### Data and Transport Inputs

| # | Input | Why a naive router breaks | Current behavior if guessable | Recommended guard | Sev. | Evidence |
|---:|---|---|---|---|---:|---|
| 35 | Empty text plus empty media, or failed extraction represented as empty | Technical failure is indistinguishable from benign absence. | Unknown; likely fallback or mute. | Distinguish `EMPTY`, `UNSUPPORTED`, `EXTRACTION_FAILED`, and `NO_SPEECH`; fail open when harm is plausible. | 10 | **U** - Verify by fault-injecting every media stage. |
| 36 | Missing sender or unstable sender ID | Personal history can be joined to the wrong entity or none. | Unknown; personal and group gates become unreliable. | Reject or quarantine missing identity; use immutable platform IDs and join assertions. | 9 | **U** - Verify with null, recycled, and cross-tenant IDs. |
| 37 | Missing, malformed, future, DST-fold, or mixed UTC/local timestamp | Recency, 30-day decay, ordering, and evidence windows become wrong. | Unknown; future evidence could avoid decay or leak into a prior decision. | Parse to UTC, retain source zone, reject implausible future time, and use event-time joins. | 9 | **U** - Verify at DST folds, leap boundaries, and future timestamps. |
| 38 | Malformed CSV, JSON, MIME, or delimiter-containing field | Parser disagreement can shift sender, text, label, or timestamp columns. | Unknown; the cascade may classify the wrong field. | Typed schema, strict parser, content-type verification, escaping, and quarantine. | 9 | **C** - [part_2_40_degenerate_and_adversarial_inputs[1]] [85] |
| 39 | One character, 10,000+ characters, recursive quote, or oversized media | Truncation can hide the payload; processing can exhaust resources. | Unknown; prefix-only scoring or timeout fallback is possible. | Size quotas, head-middle-tail scanning, bounded recursion, streaming, and explicit timeout route. | 8 | **U** - Verify with boundary and resource tests. |
| 40 | Duplicate, replayed, burst, or out-of-order messages | Single-message classification misses a distributed attack or repeatedly notifies the same event. | Unknown; each item may look harmless while the sequence is malicious. | Idempotency keys, sequence windows, burst features, dedupe with emergency escalation, and replay limits. | 9 | **C** - Notification-flood analogy: [part_2_40_degenerate_and_adversarial_inputs[7]] [50] |

**Decision-ready implication:** Normalize and enrich a separate detection representation, but never collapse extraction failure into a benign empty message. Original content and provenance must remain available for display, appeal, and forensics.

## Part 3 - 20 Structural Failure Modes in the Cascade

All router-specific rows are **U** until code, fixtures, or logs verify them. External citations support the mechanism, not the existence of the bug.

| # | Failure mode | Trigger | Harm | Detection | Mitigation | Tag and verification |
|---:|---|---|---|---|---|---|
| 1 | Risk-first suppresses a real emergency | A compromised relative sends both a scam request and a genuine distress message. | A blanket risk route mutes urgent content. | Multi-label conflict test with both high risk and high urgency. | Preserve labels; route high-harm conflicts to notify-with-warning. | **U** - Add dual-label fixtures. |
| 2 | Urgency language promotes advertising | `Last chance`, countdowns, and artificial scarcity. | Promotional noise becomes `notify`, creating fatigue. | Measure urgency precision on promotions. | Separate consequence-backed urgency from lexical urgency. | **U** - Promotion/urgency contrast set. |
| 3 | Business gate masks an urgent service alert | Pharmacy, bank, airline, or delivery account sends a time-critical notice. | `digest` delays medication, fraud, or travel action. | Cross business x urgency matrix. | Urgency and risk scores must survive the business rule. | **U** - Test verified-business emergencies. |
| 4 | Group gate masks a direct request | A group message directly mentions the user or reports a family emergency. | Personal relevance is lost to group digesting. | Mention/reply recall by group size. | Extract addressee and reply target before routing. | **U** - Group mention fixtures. |
| 5 | Personal gate masks risk evidence | A known contact is compromised and asks for an OTP or money. | Familiarity produces an unsafe notification without warning. | Account-takeover simulations. | Safety policy overrides trust history; identity changes reduce trust. | **U** - Compromised-contact sequence. |
| 6 | First match erases multi-label rationale | Any message belongs to two or more categories. | Later gates cannot correct the first decision; explanations are incomplete. | Log all gate scores in shadow mode. | Compute labels first, then choose route using expected harm. | **U** - Pairwise and triple-label coverage. |
| 7 | Threshold cliff | A tiny score change crosses `mute/digest/notify`. | Near-identical messages receive radically different treatment. | Metamorphic perturbation tests around thresholds. | Hysteresis, calibrated bands, and abstention region. | **U** - Epsilon-perturbation suite. |
| 8 | Global confidence is miscalibrated | One threshold is reused across text, OCR, ASR, languages, or users. | Underrepresented modalities appear more certain than they are. | Reliability diagrams and expected calibration error by slice. | Per-slice calibration with minimum sample requirements. | **C/U** - Mechanism supported by [part_3_20_structural_failure_modes_in_the_cascade[0]] [46]; verify on router logs. |
| 9 | No reject option | The model must choose a route despite low confidence or pipeline failure. | Uncertainty is converted into silent false certainty. | Risk-coverage curve and high-harm error review. | Selective classification: abstain or notify-with-caution. | **C/U** - [part_3_20_structural_failure_modes_in_the_cascade[1]] [93] plus router test. |
| 10 | Wrong sender evidence join | Similar numbers, recycled IDs, tenant bugs, or renamed contacts. | Another person's history changes the route. | Join-integrity assertions and canary identities. | Immutable composite keys, tenant isolation, provenance in explanations. | **U** - Cross-user join test. |
| 11 | Future evidence leakage | Evaluation or retrieval includes replies, user actions, or labels after decision time. | Offline accuracy is inflated and cannot reproduce production behavior. | Event-time replay with as-of joins. | Enforce `evidence_time <= decision_time`. | **U** - Temporal leakage audit. |
| 12 | Stale evidence survives nominal decay | Cached aggregates or derived features are not decayed with raw feedback. | Old preferences dominate after behavior changes. | Recompute from source events and compare. | Versioned features, TTLs, and end-to-end decay tests. | **U** - Advance clock beyond 30 days. |
| 13 | Missing evidence is treated as negative evidence | OCR/ASR/history lookup returns nothing. | `unknown` becomes `safe` or `unimportant`. | Fault injection at each dependency. | Three-valued logic: present, absent, failed. | **U** - Dependency-failure matrix. |
| 14 | Self-confirming mute loop | Muted messages cannot be opened or corrected often enough. | The learner interprets no engagement as proof that muting was right. | Compare labeled holdout with exposed traffic. | Exploration sample, counterfactual logging, and no learning from non-exposure alone. | **C/U** - Feedback-loop mechanism: [part_3_20_structural_failure_modes_in_the_cascade[2]] [38]; verify experimentally. |
| 15 | Feedback poisoning | Attacker, compromised user, or automation sends repeated correction signals. | Bounded updates accumulate in an attacker-chosen direction. | Per-identity influence and abnormal-feedback alerts. | Authenticate labels, cap cumulative influence, cooldown, and rollback. | **C/U** - Tay analogy: [part_3_20_structural_failure_modes_in_the_cascade[3]] [108]; test `adapt.py`. |
| 16 | Concept drift | New scam phrasing, campaign, language, or user routine appears. | Precision or recall silently decays. | Time-sliced metrics, drift detectors, and delayed-label audit. | Shadow challenger, retraining gate, and frozen regression set. | **U** - Backtest simulated campaign shift. |
| 17 | Cold-start default is unsafe | New user, sender, language, or device has no history. | Personal importance or scam risk is guessed from weak priors. | Report cold-start metrics separately. | Conservative global safety prior; ask preferences without weakening risk controls. | **U** - Zero-history suite. |
| 18 | Freeze, wipe, and decay race | Concurrent message, feedback, freeze, or wipe operations interleave. | Deleted preferences reappear or an update lands during freeze. | State-machine model test and concurrent event replay. | Atomic transitions, epochs, idempotency, and append-only audit log. | **U** - Concurrency/property test of `adapt.py`. |
| 19 | Media failure routes on incomplete text | OCR, ASR, QR, download, or MIME detection fails. | Image or voice scams become empty benign messages. | Pipeline completion and disagreement metrics. | Explicit degraded state, modality fallback, retry, and fail-open policy. | **C/U** - [part_3_20_structural_failure_modes_in_the_cascade[4]] [143] [part_3_20_structural_failure_modes_in_the_cascade[5]] [16]; inject failures. |
| 20 | Small IID test suite misses system behavior | Thirty or forty independent rows omit sequences, prevalence, latency, and adaptation. | A passing suite gives false assurance. | Coverage matrix by modality x language x gate x time x state. | Property-based, metamorphic, temporal, burst, and red-team evaluation with frozen holdout. | **U** - Audit the unseen suite against this matrix. |

Signal detection theory is the useful decision framework: thresholds should reflect asymmetric false-negative and false-positive costs, not maximize raw accuracy. Selective classification adds a reject option when confidence is insufficient.

The cascade can remain deterministic for operability, but its inputs should be a multi-label evidence vector rather than a destructive first-match chain. Safety invariants must remain outside the adaptive preference layer.

**Decision-ready implication:** The highest-risk structural defect is converting missing evidence or conflicting labels into a confident terminal route. Make uncertainty and label collision first-class states.

## Part 4 - Risk-Weighted Guard Roadmap

The ordering uses `harm prevented x probability / implementation cost` as a qualitative heuristic, not a computed score.

| Rank | Guard | Failures killed | Implementation and pass/fail acceptance test | Cost | Priority | Evidence |
|---:|---|---|---|:---:|:---:|---|
| 1 | Explicit `UNKNOWN/DEGRADED` state | Empty media, failed OCR/ASR/QR, missing identity, timeouts | Every injected dependency failure produces degraded telemetry and never silently becomes benign. | S | **P0** | **U** - Fault-injection test; mechanism supported by [part_4_risk_weighted_guard_roadmap[0]] [143]. |
| 2 | High-harm fail-open policy | Missed emergency, OTP theft, account takeover, payment fraud | If harm is plausible and confidence is below threshold, route `notify-with-warning`; zero silent mutes in the high-harm uncertainty set. | S | **P0** | **C/U** - [part_4_risk_weighted_guard_roadmap[1]] [10] plus local acceptance test. |
| 3 | Multi-label scoring before final route | All cascade collisions | Shadow logs contain risk, urgency, business, group, and personal scores for every message; pairwise collisions meet defined policies. | M | **P0** | **U** - Exhaustive pairwise/triple-label tests. |
| 4 | Immutable safety invariants | Feedback poisoning, overpersonalization, compromised contacts | Adaptation cannot reduce protection for OTP, credential, payment, or emergency patterns below a fixed floor. | S | **P0** | **C/U** - [part_4_risk_weighted_guard_roadmap[2]] [108]; unit-test invariant boundaries. |
| 5 | Unicode and text canonicalization | Confusables, full-width forms, zero-width, bidi, spacing | Metamorphic variants produce equivalent detection scores; original bytes remain available for display. | M | **P0** | **V** mechanism - [part_4_risk_weighted_guard_roadmap[3]] [32]. |
| 6 | URL, redirect, and domain parser | Shorteners, punycode, user-info, subdomain tricks, encoded URLs | Tests identify the registrable and terminal domains across redirect and encoding corpus; no live navigation occurs during analysis. | M | **P0** | **C** - [part_4_risk_weighted_guard_roadmap[4]] [18]. |
| 7 | QR decoding and safe resolution | QR-only image scams and cross-device quishing | All QR fixtures decode or produce degraded state; terminal domain is shown before user action. | S | **P0** | **V** - [part_4_risk_weighted_guard_roadmap[5]] [88]. |
| 8 | Sender provenance model | Display-name, group, admin, number, and brand spoofing | Explanations separate immutable ID, verification, display name, claimed brand, and historical trust; changing one cannot transfer trust. | M | **P0** | **C/U** - OCBC case plus identity tests. |
| 9 | Out-of-band confirmation | Deepfake, admin, family, payment, OTP, and account-recovery scams | High-risk action warning always offers a trusted callback or in-app path not supplied by the message. | M | **P0** | **C** - [part_4_risk_weighted_guard_roadmap[6]] [117]. |
| 10 | Event-time evidence integrity | Future leakage, stale evidence, wrong replay ordering | Replaying events as of time T never accesses later data; clock and DST tests produce stable decisions. | M | **P0** | **U** - As-of join and temporal replay tests. |
| 11 | Adaptation authentication, influence caps, and rollback | Poisoning, self-reinforcement, burst feedback, compromised user | Per-identity cumulative influence stays within cap; rollback restores the prior model/state exactly. | M | **P0** | **C/U** - [part_4_risk_weighted_guard_roadmap[2]] [108]; poison simulation. |
| 12 | Observability, circuit breaker, and kill switch | Route-distribution shift, adaptation runaway, pipeline outage | Alert on route and failure-rate shift; one action freezes adaptation and restores last-known-good policy. | M | **P0** | **V** analogy - [part_4_risk_weighted_guard_roadmap[7]] [147]. |
| 13 | Calibrated thresholds and abstention | Overconfident scam labels, underconfident urgency, subgroup disparity | Reliability and risk-coverage curves pass targets for each modality/language slice; unsupported slices abstain. | L | **P1** | **V/C** - [part_4_risk_weighted_guard_roadmap[8]] [93] [part_4_risk_weighted_guard_roadmap[9]] [46]. |
| 14 | OCR/ASR quality gates and ensembles | Whisper, noise, rotation, compression, adversarial text image | Low-quality or disagreeing outputs cannot produce a benign terminal route; original media is retained for retry. | L | **P1** | **V** mechanism - [part_4_risk_weighted_guard_roadmap[0]] [143] [part_4_risk_weighted_guard_roadmap[10]] [16]. |
| 15 | Sequence, burst, replay, and dedupe layer | MFA fatigue, message splitting, replay, group raids | Burst and split-message attacks trigger sequence risk; benign duplicate alerts do not create notification storms. | M | **P1** | **C/U** - [part_4_risk_weighted_guard_roadmap[11]] [50]; sequence tests. |
| 16 | Strict schema and resource limits | Malformed records, parser confusion, oversized content | Invalid schemas quarantine; size, recursion, duration, and compute limits hold under fuzzing. | S | **P1** | **C** - [part_4_risk_weighted_guard_roadmap[12]] [85]. |
| 17 | Stratified adversarial test matrix | Language, accent, quality, identity, and prevalence blind spots | Release report contains recall, precision, calibration, and coverage by modality x language x gate x state. | M | **P1** | **C/U** - [part_4_risk_weighted_guard_roadmap[9]] [46]; local matrix required. |
| 18 | Shadow/canary deployment with frozen holdout | Drift, regression, popularity loop, unsafe update | New policy runs in shadow; promotion requires no high-harm regression and bounded route-distribution change on a frozen time-split holdout. | L | **P2** | **C/U** - [part_4_risk_weighted_guard_roadmap[13]] [135]; local canary test. |

**Release gate:** Do not submit until all P0 acceptance tests pass, no media failure maps to ordinary fallback, safety invariants survive adaptation, and the system can freeze and roll back without data reconstruction.

## Synthesis

| Failure family | Mechanism | Scope | Time horizon | Evidence base | Central trade-off |
|---|---|---|---|---|---|
| Alert fatigue | Excess low-value signals consume limited attention. | Clinical, security, public warning, user notifications | Accumulates over days or months; harm occurs at one critical event | Strong official aggregate and incident evidence | Fail-open safety versus notification overload |
| Adversarial evasion | Attacker preserves human meaning while changing machine representation. | Unicode, URLs, images, QR, audio | Campaign adapts after defenses are observed | Standards, advisories, and peer-reviewed OCR evidence | Aggressive normalization versus false positives and forensic fidelity |
| Social engineering and deepfakes | Presentation cues are mistaken for authenticated identity. | Display name, voice, video, group and reply context | Minutes to complete a high-value action | Corroborated victim reporting and official phishing advisories | User friction versus high-harm transaction safety |
| Feedback-loop failure | Router exposure affects behavior, which becomes the next training signal. | Personalization, recommendation, muting | Slow self-reinforcement or rapid deliberate poisoning | Company postmortem plus observational audits and academic models | Personalization speed versus stability and attack resistance |
| Media-pipeline failure | OCR/ASR/QR or transport failure becomes missing or wrong evidence. | Images, voice, attachments, malformed data | Per-message, but correlated outages can affect an entire queue | Peer-reviewed ASR/OCR evidence | Latency and compute cost versus safe abstention |

**Fail-open versus fatigue:** Always notifying uncertain messages avoids silent misses but recreates the alarm-fatigue problem. The resolution is not one global threshold. Use a small high-harm fail-open class, deduplicate related alerts, expose uncertainty, and require acknowledgement only where consequences justify it.

**Normalization versus evidence preservation:** Canonicalization improves recall against homoglyphs and invisible characters, but destructive normalization can change quoted evidence or conceal what the user saw. Store both an immutable original and a versioned detection representation, and show differences when they affect a warning.

**Personalization versus immutable safety:** User preference should control convenience, not the minimum protection for credential requests, OTPs, account recovery, money transfers, and credible emergencies. Bounded deltas and 30-day decay are useful but insufficient if thousands of bounded updates can cross a safety boundary.

**First-match simplicity versus multi-label correctness:** A deterministic final decision is operationally attractive. The unsafe step is making feature extraction destructive. Retain all gate evidence, then apply a deterministic policy over the full vector.

**Privacy versus retrieval quality:** More history can improve personal relevance while increasing cross-user leakage and the impact of a wrong identity join. Minimize retained content, bind evidence to immutable IDs and event time, and log provenance rather than copying unrestricted conversation text.

**Decision-ready implication:** The router should be designed as a safety control system, not merely a classifier. Its essential properties are provenance, explicit uncertainty, bounded adaptation, independent containment, and time-correct evaluation.

## Top 10 Guards

1. **Make pipeline failure explicit.** Pass only if every OCR, ASR, QR, download, schema, and timeout fault yields `DEGRADED`, never ordinary benign fallback.
2. **Fail open for uncertain high-harm messages.** Pass only if the high-harm challenge set has zero silent mutes below the confidence threshold.
3. **Score all labels before routing.** Pass only if every decision log contains risk, urgency, business, group, and personal evidence and a collision policy.
4. **Protect immutable safety invariants.** Pass only if no allowed adaptive update can reduce OTP, credential, payment, or emergency protection below its floor.
5. **Canonicalize Unicode and URLs while preserving originals.** Pass only if confusable, zero-width, full-width, bidi, punycode, encoded, and redirected variants retain equivalent detection behavior.
6. **Decode QR content safely.** Pass only if QR-only images resolve in a sandbox or enter `DEGRADED`, and the terminal domain is shown before action.
7. **Separate claimed identity from provenance.** Pass only if display names, avatars, voice likeness, quoted senders, and group names cannot transfer historical trust.
8. **Require out-of-band confirmation for sensitive actions.** Pass only if money, OTP, credential, and account-recovery warnings offer a trusted path not supplied by the incoming message.
9. **Enforce event-time retrieval and adaptation rollback.** Pass only if future evidence is inaccessible during replay and the last-known-good state can be restored exactly.
10. **Install observability and a kill switch.** Pass only if route shifts, extraction failures, and adaptation spikes alert automatically and one action freezes adaptation and reverts policy.

## References

1. *Sanctioned in a Virginia Court: Penalties, Hearings, and ...*. https://milesfranklinlaw.com/court-sanctions-virginia
2. *URGENT Emails getting blocked due to "unauthenticated ...*. https://support.google.com/mail/thread/364898722/urgent-emails-getting-blocked-due-to-unauthenticated-related-to-spf-or-dkim?hl=en
3. *Sanctions for E-Discovery Violations – By the Numbers*. https://www.uscourts.gov/file/document/dan-willoughby-rose-jones-sanctions-e-discovery
4. *Urgent: Severe "Email Bomb" attack using mutating Gmail ...*. https://support.google.com/mail/thread/437600987/urgent-severe-email-bomb-attack-using-mutating-gmail-aliases-dots-pluses-bypassing-spam-filter?hl=en
5. *Your spam folder just stole your settlement : r/ClassActionSettlement*. https://www.reddit.com/r/ClassActionSettlement/comments/1td1vzi/your_spam_folder_just_stole_your_settlement
6. *Alarm fatigue: a patient safety concern - PubMed*. https://pubmed.ncbi.nlm.nih.gov/24153215
7. *Alarm fatigue in healthcare: a scoping review of definitions ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC12181921
8. *Alarm Fatigue*. https://www.sciencedirect.com/science/article/abs/pii/S002964651200062X
9. *Sentinel Events - Joint Commission*. https://www.jointcommission.org/en-us/knowledge-library/sentinel-events
10. *Alarm Fatigue - Making Healthcare Safer III - NCBI*. https://www.ncbi.nlm.nih.gov/books/NBK555522
11. *New Phishing Attack Using zero-width Characters to Bypass ...*. https://cybersecuritynews.com/phishing-attack-using-zero-width-characters
12. *Phishing attack uses invisible characters to bypass email ...*. http://paubox.com/blog/phishing-attack-uses-invisible-characters-to-bypass-email-filters
13. *Moderation Evasion Tactics: Algospeak, Obfuscation & More*. https://getstream.io/blog/moderation-circumvention-tactics
14. *Attackers Use Unicode & HTML to Bypass Email Security Tools*. https://www.positioniseverything.net/attackers-use-unicode-html-to-bypass-email-security-tools
15. *What is Unicode Domain Phishing?*. http://ironscales.com/glossary/unicode-domain-phishing-attack
16. *OCR post-correction for detecting adversarial text images*. https://www.sciencedirect.com/science/article/abs/pii/S2214212622000552
17. *Unsolicited Packages Containing QR Codes Used to ...*. https://www.ic3.gov/PSA/2025/PSA250731
18. *Building a Digital Defense Against QR Code Scams*. https://www.fbi.gov/contact-us/field-offices/elpaso/news/fbi-tech-tuesday-building-a-digital-defense-against-qr-code-scams
19. *Adversarial Forgery against OCR-Free Document Visual Question ...*. https://arxiv.org/html/2512.04554v2
20. *Adversarial Training with OCR modality Perturbation for ...*. https://ieeexplore.ieee.org/document/10688200
21. *Federal Trade Commission | Protecting America's Consumers*. http://ftc.gov/
22. *Impersonator Scams - FTC Consumer Advice*. https://consumer.ftc.gov/features/pass-it-on/impersonator-scams
23. *Deepfake Voice Fraud Causes $243000 Scam - Avast Blog*. https://blog.avast.com/deepfake-voice-fraud-causes-243k-scam
24. *FTC Highlights Actions to Protect Consumers from Impersonation ...*. https://www.ftc.gov/news-events/news/press-releases/2025/04/ftc-highlights-actions-protect-consumers-impersonation-scams
25. *The WhatsApp takeover scam that doesn’t need your password*. https://blog.avast.com/blog/onlinescams/whatsapppairingscam
26. *Target Data Breach | Web Privacy Wiki | Fandom*. http://web-privacy.fandom.com/wiki/Target_Data_Breach
27. *Understanding Alert Fatigue & How to Prevent it*. http://pagerduty.com/resources/digital-operations/learn/alert-fatigue
28. *IT Monitoring with Automated Incident Management*. http://elementum.ai/blog/it-monitoring-automated-incident-management
29. *Post-Mortem: Incident Report (Outage May 8, 2026)*. http://ecso.cloud/read/Post-Mortem%3A-Incident-Report-%28Outage-May-8%2C-2026%29
30. *Alert Fatigue Drags Down IT Production Environments, Leads to ...*. https://www.carriermanagement.com/news/2026/04/08/286535.htm
31. *Home Page | CISA*. https://www.cisa.gov/
32. *UTS #39: Unicode Security Mechanisms*. https://www.unicode.org/reports/tr39
33. [[PDF] Mobile Communications Best Practice Guidance - CISA](https://www.cisa.gov/sites/default/files/2025-12/guidance-mobile-communications-best-practices_508c.pdf)
34. *What Is Punycode? Everything Cybersecurity Professionals ...*. http://huntress.com/cybersecurity-101/topic/what-is-punycode-cybersecurity-guide
35. *UTS #39: Unicode Security Mechanisms*. https://www.unicode.org/L2/L2015/15139-uts39-10d1.pdf
36. *Feedback Loop and Bias Amplification in Recommender ...*. https://dl.acm.org/doi/10.1145/3340531.3412152
37. *Popularity Bias in Recommender Systems: The Search for ... - MDPI*. https://www.mdpi.com/2078-2489/16/2/151
38. *Feedback Loop and Bias Amplification in Recommender ...*. https://arxiv.org/abs/2007.13019
39. *http://linkedin.com/in/dantaber*. http://linkedin.com/in/dantaber
40. *The Feedback Loop | Radical Candor*. https://courses.radicalcandor.com/
41. *Boston Medical Center Tackles Alarm Fatigue and Noise*. https://www.patientcarelink.org/boston-medical-center-tackles-alarm-fatigue-and-noise
42. *Alarm Fatigue Lawsuit Over Cardiac Monitor Settled*. https://www.lubinandmeyer.com/news/alarm-fatigue-mgh.html
43. *Technological Intervention to Improve Alarm Management in ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC10512988
44. *A descriptive investigation of alarm activation in a critical care ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC11851092
45. *Racial disparities in automated speech recognition - PNAS*. https://www.pnas.org/doi/pdf/10.1073/pnas.1915768117
46. *Racial disparities in automated speech recognition*. https://www.pnas.org/doi/10.1073/pnas.1915768117
47. *Racial disparities in automated speech recognition - PubMed*. https://pubmed.ncbi.nlm.nih.gov/32205437
48. *QnAs with Sharad Goel and Allison Koenecke - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC7474661
49. *Racial disparities in automated speech recognition - PMC - NIH*. https://pmc.ncbi.nlm.nih.gov/articles/PMC7149386
50. *Multi-Factor Authentication Fatigue Key Factor in Uber Breach*. https://www.infoq.com/news/2022/09/Uber-breach-mfa-fatigue
51. *Deepfake Phishing: The Next Evolution in Cyber Deception*. http://adaptivesecurity.com/blog/deepfake-phishing
52. *Arup Deepfake Scam: How $25M Was Stolen via Video Call | Adaptive Security*. http://adaptivesecurity.com/blog/arup-deepfake-scam-attack
53. *What is an MFA fatigue attack?*. http://fieldeffect.com/blog/what-is-an-mfa-fatigue-attack
54. *Company worker in Hong Kong pays out £20m in deepfake ... The Guardian https://www.theguardian.com › feb*. https://www.theguardian.com/world/2024/feb/05/hong-kong-company-deepfake-video-conference-call-scam
55. *Why ML Models Degrade in Production: Drift, Skew & Fixes*. https://scienceinsights.org/why-ml-models-degrade-in-production-drift-skew-fixes
56. *Trust Incident Zillow - Building the Knowledge Base for a ...*. https://iceberg.digital/trust-incident-zillow
57. *Microsoft Copilot Security: The Risk of AI Data Poisoning*. https://www.opsinsecurity.com/blog/microsoft-copilot-security-hidden-threat-model-data-poisoning
58. [Model Drift in ML: Causes, Detection and Fixes [2026]](https://ekfrazo.com/resources/blogs/machine-learning-model-drift)
59. *AI Model Drift Detection and Retraining: Production Guide*. http://smartdev.com/ai-model-drift-retraining-a-guide-for-ml-system-maintenance
60. *False Alert Report – – Hawai‘i Emergency Management Agency*. https://dod.hawaii.gov/hiema/false-alert-report
61. *2018 Hawaii false missile alert*. https://en.wikipedia.org/wiki/2018_Hawaii_false_missile_alert
62. *Hawaii false missile alert: At ~8am on 1/13/18 ...*. https://www.reddit.com/r/wikipedia/comments/1r3w4lb/hawaii_false_missile_alert_at_8am_on_11318_hawaii
63. *Threat Brief: FireEye Red Team Tool Breach*. https://unit42.paloaltonetworks.com/fireeye-red-team-tool-breach
64. *FireEye Breach - eSentire*. https://www.esentire.com/security-advisories/fireeye-breach-original
65. *Spam filter costs lawyers their day in court | InfoWorld*. http://infoworld.com/article/2200080/spam-filter-costs-lawyers-their-day-in-court-2.html
66. *How to Stay Out of Spam in 2025: Cold Email Deliverability Guide*. https://www.theplaybook.agency/post/stay-out-of-spam-2025
67. *San Mateo Case Management: What If You Miss Your ...*. https://www.justanswer.com/consumer-protection-law/7krgw-tmcjd-i-notice-case-management-study-2-21-13.html
68. *Free Email Spam Filter for Multiple Accounts*. https://www.edisonmail.com/features/email-spam-filter
69. *REMOTE HEARINGS*. https://apps.cand.uscourts.gov/telhrg
70. *YouTube Regrets - Mozilla Foundation*. https://www.mozillafoundation.org/en/youtube/findings
71. *Myanmar: Facebook's systems promoted violence against ...*. https://www.amnesty.org/en/latest/news/2022/09/myanmar-facebooks-systems-promoted-violence-against-rohingya-meta-owes-reparations-new-report
72. *Amnesty report finds Facebook amplified hate ahead of Rohingya ...*. https://www.pbs.org/newshour/world/amnesty-report-finds-facebook-amplified-hate-ahead-of-rohingya-massacre-in-myanmar
73. *Systematic review: YouTube recommendations and problematic ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC7613872
74. *Radicalization and the internet: 25 years of (online) ...*. https://www.tandfonline.com/doi/full/10.1080/10714421.2026.2658935
75. *How Phishing Emails Slip Past Spam Filters in 2026*. https://phishcare.com/how-phishing-emails-slip-past-spam-filters-in-2026
76. *Meta's Failing Ad Moderation: Health Scams Targeting EU ...*. https://aiforensics.org/work/meta-health-ads
77. *Modern QR code phishing evasion tactics you should know about · Blog - Sublime Security*. http://sublime.security/blog/modern-qr-code-phishing-evasion-tactics-you-should-know-about
78. *QR Codes Are the New Security Blindspots That Steal Your Card ...*. https://cybersecuritynews.com/qr-code-attacks
79. *QR Code Phishing (Quishing): The Complete 2026 Guide | Is This QR Safe?*. http://isthisqrsafe.com/learn/quishing-complete-guide
80. *FCC Releases Report on Hawaii False Emergency Alert*. https://www.fcc.gov/document/fcc-releases-report-hawaii-false-emergency-alert
81. *Hawaii missile alert: Troubled worker sent alert believing attack was ...*. https://www.washingtonpost.com/news/the-switch/wp/2018/01/30/heres-what-went-wrong-with-that-hawaii-missile-alert-the-fcc-says
82. *HWY18MH010.aspx - NTSB*. https://www.ntsb.gov/investigations/Pages/HWY18MH010.aspx
83. *National Transportation Safety Board*. http://ntsb.gov/Pages/home.aspx
84. *NTSB report released on deadly 2018 crash involving self-driving Uber*. https://www.youtube.com/watch?v=tBZrYp3z8G0
85. *Input Validation - OWASP Cheat Sheet Series*. https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html
86. *FBI*. https://x.com/FBI/status/2009369695153996213
87. *Unsolicited Packages Containing QR Codes Used to ...*. https://www.fbi.gov/investigate/cyber/alerts/2025/unsolicited-packages-containing-qr-codes-used-to-initiate-fraud-schemes
88. *North Korean Kimsuky Actors Leverage Malicious QR ...*. https://www.ic3.gov/CSA/2026/260108.pdf
89. *Calibrated Selective Classification - OpenReview*. https://openreview.net/forum?id=zFhNBs8GaV
90. *Temporal Data Leakage in Machine Learning Evaluation ...*. https://figshare.com/articles/preprint/Temporal_Data_Leakage_in_Machine_Learning_Evaluation_Detection_Prevention_and_Consequences/32873459
91. *Calibrated Selective Classification - arXiv.org*. https://arxiv.org/html/2208.12084v2
92. *Socrates Loss for training ad-hoc calibrated selective ...*. https://openreview.net/forum?id=ZBL26FX0FT
93. *Selective Classification for Deep Neural Networks*. https://proceedings.neurips.cc/paper_files/paper/7073-selective-classification-for-deep-neural-networks.pdf
94. *OCBC Bank's SMS Phishing Scam Threatcop https://threatcop.com › blog › sms-phishing-scam-ocbc-b...*. https://threatcop.com/blog/sms-phishing-scam-ocbc-bank
95. *AI Voice Cloning Scams: Detection and Prevention Guide*. http://adaptivesecurity.com/blog/the-ultimate-guide-to-ai-voice-cloning-scams-how-to-detect-prevent-and-protect-against-them
96. *A Voice Deepfake Was Used To Scam A CEO Out Of $243000*. https://www.forbes.com/sites/jessedamiani/2019/09/03/a-voice-deepfake-was-used-to-scam-a-ceo-out-of-243000
97. *Safety and Security - Security advisories | OCBC Singapore*. http://ocbc.com/personal-banking/security/security-advisories.page
98. *Deepfake CEO fraud: voice cloning is the new BEC*. http://hard2bit.com/en/blog/deepfake-ceo-fraud-voice-cloning-bec-defence
99. *Home - U.S. Senate Committee on Commerce, Science ...*. https://www.commerce.senate.gov/
100. *Twilio Cyber Attack: Social Engineering is Real and Really ... TechZone360 https://www.techzone360.com › articles › 2022/08/09*. https://www.techzone360.com/topics/techzone/articles/2022/08/09/453163-twilio-cyber-attack-social-engineering-real-really-dangerous.htm
101. *Twilio Data Breach: SMS Phishing Lessons for 2026 Keepnet Labs https://keepnetlabs.com › Blog*. https://keepnetlabs.com/blog/twilio-suffers-phishing-based-data-breach
102. *A “Kill Chain” Analysis of the 2013 Target Data Breach U.S. Senate Committee on Commerce, Science, & Transportation (.gov) https://www.commerce.senate.gov › media › doc*. https://www.commerce.senate.gov/wp-content/uploads/media/doc/2014%200325%20Target%20Kill%20Chain%20Analysis.pdf
103. *Twilio discloses data breach after SMS phishing attack on employees*. http://reddit.com/r/sysadmin/comments/wjbwjz/twilio_discloses_data_breach_after_sms_phishing
104. *YouTube video recommendations stir regrets, Mozilla finds*. https://fortune.com/2021/07/07/youtube-video-recommendations-stir-regrets-mozilla-finds
105. *YouTube Regrets Report*. https://assets.mofoprod.net/network/documents/Mozilla_YouTube_Regrets_Report.pdf
106. *New research from the University of Exeter and Mozilla ...*. https://researchandinnovation.co.uk/new-research-from-the-university-of-exeter-and-mozilla-investigates-youtube-regrets
107. *Zillow iBuying Collapse: $881M in Losses and a MAP Control ...*. https://humansignal.io/blog/zillow-ibuying-collapse-failure-file
108. *Learning from Tay's introduction - The Official Microsoft Blog*. https://blogs.microsoft.com/blog/2016/03/25/learning-tays-introduction
109. *Zillow stock plunges 25% after company exits home-buying business*. https://www.cnbc.com/2021/11/03/zillow-stock-plunges-24percent-after-company-exits-home-buying-business.html
110. *Good - In early 2021, Zillow looked unstoppable. Housing was on ...*. https://www.facebook.com/GoodFinancialCents/photos/in-early-2021-zillow-looked-unstoppablehousing-was-on-fire-rates-were-low-tech-r/1699690774689968
111. *Google apologises for Photos app's racist blunder*. https://www.bbc.com/news/technology-33347866
112. *OCBC says S$13.7 million lost in phishing scams, up from ...*. http://channelnewsasia.com/singapore/ocbc-phishing-scam-more-losses-victims-reported-2469086
113. *OCBC Singapore Hacked: What You Need To Know — Explained*. https://wrasse.plymouth.ac.uk/ac-news/ocbc-singapore-hacked-what-you-need-to-know-1764798739
114. *SMS fraud: The complete guide to detection and prevention*. https://www.infobip.com/blog/a-complete-guide-to-sms-fraud
115. *Singapore OCBC Bank SMS Phishing Incident - Condition Zebra*. https://condition-zebra.com/blog/singapore-ocbc-bank-sms-phishing-incident
116. *OCBC capital limits raised over flawed response to SMS phishing ...*. https://www.finextra.com/newsarticle/40335/ocbc-capital-limits-raised-over-flawed-response-to-sms-phishing-scams
117. *UK firm Arup was victim of HK$200 million deepfake scam that ...*. https://www.scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe
118. *Arup Deepfake: How An AI-Generated Deepfake Stole $25M*. https://purplesec.us/breach-report/arup-deepfake
119. *Arup lost $25mn in Hong Kong deepfake video conference ...*. https://www.ft.com/content/b977e8d4-664c-4ae4-8a8e-eb93bdf785ea?syn-25a6b1a6=1
120. *The Arup Deepfake Fraud*. https://prmia.org/common/Uploaded%20files/eCyber/PRMIA%20Case%20study%20-%20ARUP.pdf
121. *Incident 634: Alleged Deepfake CFO Scam Reportedly Costs Multinational Engineering Firm Arup $25 Million*. http://incidentdatabase.ai/cite/634
122. [[PDF] Critical Incident Review - Active Shooter at Robb Elementary School](https://static.texastribune.org/media/files/17cdf85c2562971bd9f932b6426e41e1/DOJ%20Uvalde%20Critical%20Incident%20Review.pdf)
123. *Justice Department Releases Report on its Critical Incident ...*. http://justice.gov/archives/opa/pr/justice-department-releases-report-its-critical-incident-review-response-mass-shooting-robb
124. *Uvalde school's alert system hampered by poor Wi-Fi and ...*. https://abcnews.com/US/uvalde-schools-alert-system-hampered-poor-wi-fi/story?id=87079558
125. *Critical Incident Review: Active Shooter at Robb Elementary ...*. https://web.ped.nm.gov/wp-content/uploads/2025/01/Uvalde-TX-Robb-Elem.-Critical-Incident-Review.pdf
126. *Office of Professional Responsibility IOD ...*. https://www.cbp.gov/sites/default/files/2024-09/uvalde_-_case_closing_report_final_-_redacted_public_0.pdf
127. *Improving alarm management to reduce alarm fatigue in ...*. https://www.sciencedirect.com/science/article/pii/S0964339725003167
128. *Alarm Fatigue and Patient Safety: What Research Shows*. https://www.hostalky.com/resources-hub/patient-safety/alarm-fatigue-and-patient-safety-what-the-research-shows
129. *Alarm Fatigue and Patient Safety*. https://www.apsf.org/article/alarm-fatigue-and-patient-safety
130. *2022 Uber Breach: MFA Fatigue and a Hardcoded Password*. https://techearl.com/uber-2022-breach-mfa-fatigue
131. *Uber Breach 2022 – Everything You Need to Know*. http://blog.gitguardian.com/uber-breach-2022
132. *Uber Users: What You Need to Know about Last Month's Data Breach | BU Today | Boston University*. http://bu.edu/articles/2022/what-you-need-to-know-about-uber-data-breach
133. *The Uber Breach Case Study: Cybersecurity Lessons Learned - HumanFirewall*. http://humanfirewall.io/the-uber-breach-case-study-cybersecurity-lessons-learned
134. *Shareholder Letter*. https://s25.q4cdn.com/975009107/files/doc_financials/2025/q4/Zillow-4Q25-Shareholders-Letter.pdf
135. *Zillow Group Reports Third-Quarter 2021 Financial Results ...*. https://investors.zillowgroup.com/news-and-events/news/news-details/2021/Zillow-Group-Reports-Third-Quarter-2021-Financial-Results--Shares-Plan-to-Wind-Down-Zillow-Offers-Operations/default.aspx
136. *Zillow Group Reports Third-Quarter 2021 Financial Results ...*. https://www.prnewswire.com/news-releases/zillow-group-reports-third-quarter-2021-financial-results--shares-plan-to-wind-down-zillow-offers-operations-301414460.html
137. *Zillow*. http://en.wikipedia.org/wiki/Zillow
138. *U.S. Law, Case Law, Codes, Statutes & Regulations :: Justia Law*. https://law.justia.com/
139. *Franklin D. Azar & Associates*. https://www.crunchbase.com/organization/franklin-d-azar-associates
140. *Fetched web page*. http://govinfo.gov/content/pkg/USCOURTS-cod-1_25-cv-01212/pdf/USCOURTS-cod-1_25-cv-01212-0.pdf
141. *Fetched web page*. http://govinfo.gov/content/pkg/USCOURTS-cod-1_23-cv-01786/pdf/USCOURTS-cod-1_23-cv-01786-1.pdf
142. [[2402.08021] Careless Whisper: Speech-to-Text Hallucination Harms](http://arxiv.org/abs/2402.08021)
143. *Careless Whisper: Speech-to-Text Hallucination Harms*. https://dl.acm.org/doi/10.1145/3630106.3658996
144. *Whisper Models are Poisoned? #1783*. https://github.com/openai/whisper/discussions/1783
145. *Careless Whisper: Speech-to-Text Hallucination Harms*. http://arxiv.org/html/2402.08021v2
146. *SEC.gov | In the Matter of Knight Capital Americas LLC*. http://sec.gov/enforcement-litigation/whistleblower-program/notice-covered-actions/award-claim-2013-093
147. *Knight Capital Americas LLC - SEC.gov*. https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf
148. *Case 2:12-cv-06760-SDW-MCA Document 54 Filed 12/20/13 Page ...*. http://e1.nmcdn.io/assets/saxena/wp-content/uploads/2018/12/Knight-Second-Amended-Complaint.pdf
149. *The $440 Million Software Error at Knight Capital*. https://www.henricodolfing.ch/en/case-study-4-the-440-million-software-error-at-knight-capital
150. *The Knight Capital Disaster: How a Deployment Error Cost $460 ...*. https://soundofdevelopment.substack.com/p/the-knight-capital-disaster-how-a
151. *Google Workspace Status Dashboard*. https://www.google.com/appsstatus/dashboard/incidents/NNnDkY9CJ36annsfytjQ
152. *Google Workspace Status Dashboard*. https://www.google.com/appsstatus/dashboard/incidents/224ozRqzW4sFBDK8hLnT
153. *Google Workspace Status Dashboard*. http://google.com/appsstatus/dashboard
154. *History for Gmail | Google Workspace Status Dashboard*. http://google.com/appsstatus/dashboard/products/prPt2Yra2CbGsbEm9cpC/history
155. *Is Gmail down? See status and problems*. http://nordvpn.com/is-it-down/gmail
156. *Deepwater Horizon Blowout Preventer Failure Analysis ... U.S. Chemical Safety and Hazard Investigation Board | CSB (.gov) https://www.csb.gov › assets › appendix_2_a__d...*. https://www.csb.gov/assets/1/20/appendix_2_a__deepwater_horizon_blowout_preventer_failure_analysis1.pdf?15262
157. *INVESTIGATION REPORT VOLUME 2*. http://csb.gov/assets/1/7/vol_2_final_version.pdf
158. *CSB Incident Wiki — U.S. Chemical Safety Board Investigation Database - U.S. Chemical Safety Board Incident Wiki*. http://incidents.tychodata.com/
159. *INVESTIGATION REPORT VOLUME 1*. http://csb.gov/assets/1/7/vol_1_final.pdf
160. [[PDF] National Commission on the BP Deepwater Horizon Oil Spill - GovInfo](https://www.govinfo.gov/content/pkg/GPO-OILCOMMISSION/pdf/GPO-OILCOMMISSION.pdf)
161. *AOA Disagree Message and AOA Indicator.*. https://www.researchgate.net/figure/AOA-Disagree-Message-and-AOA-Indicator_fig2_365810586
162. *FAA Updates on Boeing 737 MAX Federal Aviation Administration (.gov) · https://www.faa.gov › newsroom › faa-updates-boeing-73...*. https://www.faa.gov/newsroom/faa-updates-boeing-737-max-0
163. *Summary of the FAA's Review of the Boeing 737 MAX Federal Aviation Administration (.gov) https://www.faa.gov › sites › faa.gov › files › 737...*. https://www.faa.gov/sites/faa.gov/files/2022-08/737_RTS_Summary.pdf
164. *Chairs DeFazio, Larsen Statements from Hearing on “Status of the ...*. https://democrats-transportation.house.gov/news/press-releases/chairs-defazio-larsen-statements-from-hearing-on-status-of-the-boeing-737-max-stakeholder-perspectives
165. *Updates on Boeing 737-9 MAX Aircraft Federal Aviation Administration (.gov) https://www.faa.gov › newsroom › updates-boeing-737-...*. https://www.faa.gov/newsroom/updates-boeing-737-9-max-aircraft
