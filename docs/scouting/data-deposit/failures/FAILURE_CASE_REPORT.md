# FAILURE CASE REPORT — Message Notification Router (HackerRank Orchestrate Aug 2026)

**Author:** failure-case research subagent · **Date:** 2026-08-02 · **Repo:** `hackerrank-orchestrate-august26`
**Method:** Parallel.ai search+extract API (4 rotated keys), rivalsearch web_search fallback, direct code inspection of `code/router/*.py`, `main.py`, `tests/`.
**Evidence tags:** **V** = VERIFIED (claim directly supported by tool-returned content or code inspection) · **C** = CORROBORATED (2+ sources consistent, or partial excerpt) · **U** = UNVERIFIED (inference; verification path noted). **No fabricated URLs** — every URL was returned by a live search/extract call. Where a search failed, that failure is noted inline.

> **Code facts used throughout (V — direct inspection):** pipeline = `main.py → build_message_context → decide()`; cascade order in `policy.decide()` is **risk → urgency → business/group/personal channel → fallback digest(0.7)**; `_finalize()` overwrites per-gate confidence with a ridge fit trained on the 30 gold rows (`calibration.py`); features are ASCII-lexicon regexes over `fused.lower()` with **no unicode normalization** (`features.py` L161, `retrieval._norm` strips `[^a-z0-9 ]`); OCR = tesseract `--psm 6`, ASR = faster-whisper with **hardcoded `language="en"`** (`perception.py` L66); `context.history_for` filters by **string comparison** `created_at < before_ts`; **`adapt.py` is NOT imported anywhere in the live path** (`grep -rn adapt router/ evaluation/ main.py` → only adapt.py itself) — the adaptive layer is currently dead code; `evaluation_shim.py` exists only as a stale `.pyc`.

---

## PART 1 — REAL-WORLD FAILURE AUTOPSY (24 documented incidents)

### 1A. Alert/notification systems that buried critical alerts (9)

| # | What failed | Root cause | Mechanism | Guard that would have prevented it | Source URL | Tag |
|---|---|---|---|---|---|---|
| 1 | Hospital patient monitor alarms ignored → fatal arrhythmia missed | Alarm fatigue: desensitization from 80–99% false alarms | Constant false/insignificant alarms condition clinicians to suppress response; critical event alarm treated as noise | Prioritized/severity-tiered alerts, alarm parameterization per patient, escalation if no ack | https://psnet.ahrq.gov/web-mm/harm-alarm-fatigue ; https://psnet.ahrq.gov/perspective/reducing-safety-hazards-monitor-alert-and-alarm-fatigue | V |
| 2 | 98 alarm-related sentinel events reported 2009–2012 (incl. deaths) | Joint Commission SEA 50: device alarms unsafe by default (too many, poorly configured) | Over-alarming + no standard for alarm parameters → events "not heard" | Joint Commission NPSG.06.01.01: alarm management, staff education, policy on defaults | https://www.jointcommission.org/en-us/knowledge-library/newsletters/sentinel-event-alert/issue-50 | V |
| 3 | 2,558,760 unique alarms in 31 days in one ICU (88.8% false per study) | Monitors defaulted to maximum sensitivity | Alarm storm → responder habituates → true positives missed | Alarm load measurement + per-unit alarm reduction programs | https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0110274 | V |
| 4 | "Serious harm and death have occurred from missed alarm events" | Integrative review of monitor alarm fatigue literature | Same habituation mechanism, documented across hospitals | Alarm governance, silencing policies, secondary notification | https://array.aami.org/doi/full/10.2345/0899-8205-46.4.268 | V |
| 5 | EHR alert overload → missed abnormal test results | Information overload from alert notifications + handoffs | Clinicians ignore alerts; abnormal result never acted on | Alert triage: tiered alerts, actionable-only alerts, closing the loop on critical results | https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/1657753 | V |
| 6 | Pre-surgery abnormal results processed late → patient death | Delay entering results into EHR + failure to investigate fitness | Critical result sat in EHR unread; no forced acknowledgment | Critical test result management (CTRM) with acknowledgment + escalation | https://riskmanagement.proassurance.com/article-library/pre-surgery-delay-in-processing-abnormal-results-leads-to-patient-death | V |
| 7 | Hawaii ballistic-missile alert broadcast to whole state; 38 min to retract | UI design: drill button adjacent to real button; no confirmation | One-click false activation of WEA; retraction slow | Two-step confirmation, drill mode separation, instant cancel path | https://www.theverge.com/2018/1/18/16905512/hawaii-missile-software-false-alarm-emergency-alert | V |
| 8 | Ontario "nuclear emergency" alert triggered by routine test | Test message routed through live alert path | Routine test mistaken for real emergency; public panic | Test/real path separation (same class of bug as #7) | https://www.nytimes.com/2020/01/12/world/canada/ontario-nuclear-pickering.html | V |
| 9 | Johns Hopkins reduced bedside alarms up to 74% in some units — proving over-alarming was the fixable cause | Alarm sensitivity defaults too high | (same as #3; intervention evidence) | Alarm parameter review + secondary notification of critical alarms | https://www.clinician.com/articles/62840-johns-hopkins-reports-that-it-has-reduced-bedside-alarms-up-to-74-in-some-units | C |

### 1B. Spam filters that dropped legitimate urgent mail (4)

| # | What failed | Root cause | Mechanism | Guard that would have prevented it | Source URL | Tag |
|---|---|---|---|---|---|---|
| 10 | AI email-security vendor (Abnormal) missed 260k spam/malicious emails | Filter blind spot for multistep/complex URL threats | Attackers route victims through staged links the filter doesn't resolve; malicious content passes as benign | URL-destination resolution, behavioral staging detection, defense-in-depth second filter | https://www.proofpoint.com/us/blog/email-and-cloud-threats/missed-spam-emails-threats-abnormals-blind-spot | V |
| 11 | Legitimate mail caught as spam (vendor-documented false positives) | Filter rules evaluated **before** allowlist/safelist logic | Even allow-listed senders get filtered when rule priority is wrong | Priority ordering: trust signals evaluated before content rules | https://help.proofpoint.com/Proofpoint_Essentials/Email_Security/Administrator_Topics/Good_Mail_is_Getting_Caught_as_Spam_(False-Positives) | V |
| 12 | Important user email silently lands in spam (consumer Gmail ecosystem) | Heuristic scoring can't distinguish novel legit from spam | Legit bulk/transactional mail classified spam; user never sees it | User allowlist, "not spam" feedback, trusted-sender marking | https://www.wired.com/story/how-to-make-sure-important-emails-not-in-spam/ | C |
| 13 | Users routinely lose messages to spam folders (community-reported, incl. medical/transplant donor mail) | No asymmetric-loss design: filters optimize precision on spam, not recall on legit | Urgent mail (donor questionnaires, hospital letters) buried in junk | Asymmetric cost model: high-harm categories never hard-filtered; quarantine+digest instead of silent drop | https://www.facebook.com/kidneyforchrissydonate/posts/this-is-the-message-i-received-from-my-donor-team-please-check-your-spam-folder-/336619775060320/ | C |

### 1C. Scam detection that failed on real victims (7)

| # | What failed | Root cause | Mechanism | Guard that would have prevented it | Source URL | Tag |
|---|---|---|---|---|---|---|
| 14 | Arup finance employee paid out **$25M** to deepfake CFO on video call | No verification of identity on a "known" channel; deepfake video+voice defeats visual trust | Multi-person deepfake video call, fake invoices, pressure to keep it confidential | Out-of-band confirmation (second channel), monetary threshold approvals, deepfake-AV detection | https://www.cnn.com/2024/02/04/asia/deepfake-cfo-scam-hong-kong-intl-hnk | V |
| 15 | Same incident ($25.6M USD, HK$200M) — independently documented | (same) | (same) | (same) | https://www.cfo.com/news/deepfake-cfo-hong-kong-25-million-fraud-cyber-crime/706529/ ; https://incidentdatabase.ai/cite/634/ | C |
| 16 | India lost **₹11,333 crore to cyber fraud in 2024** (stock-trading scams ₹4,636 cr); I4C blocked 17,000 scam WhatsApp accounts (SE-Asia syndicates) | Scam volume outpaces detection; WhatsApp accounts weaponized at scale | Fake trading/OTP/digital-arrest scripts at industrial scale | Real-time scam-signal detection on messaging platforms + user-side scam-flagging router | https://m.thewire.in/article/tech/india-lost-rs-11333-crore-to-cyber-fraud-in-2024 | V |
| 17 | WhatsApp's biggest market: India lost **₹228 billion (~$2.5B)** to cyber fraud in 2024 | Platform-scale scam ecosystem, weak SIM/device vetting | SMS/WhatsApp-verified fraud rings; social-engineering at scale | Mandatory continuous SIM-device verification; scam detection in-message | https://techcrunch.com/2025/12/14/whatsapps-biggest-market-is-becoming-its-toughest-test/ | V |
| 18 | 77-y/o Delhi woman lost **₹13 crore** to "digital arrest" scam via WhatsApp video (fake police+judge) | Authority impersonation + fear; no guardrail on unsolicited video calls/claims | Fake arrests over video call, victim kept on call to prevent external advice | Detect authority-impersonation + financial-pressure combo; interrupt-and-warn | https://www.storyboard18.com/digital/₹13-crore-lost-in-digital-arrest-scam-delhi-woman-duped-via-fake-police-judge-on-whatsapp-93953.htm | V |
| 19 | "Digital arrest" scams: law does not recognize them; safeguards collapse under fear scripts | Victims conditioned to fear; no trusted interrupt channel | Prolonged video interrogation, threats, demands for money "for verification" | Trusted contact escalation, scam-family lexicon + authority-pressure detection | https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece | V |
| 20 | Fake parcel/courier/customs scams (COD parcels, QR refunds) | Trust in logistics brands + small fee psychology | Fake India Post/customs messages; QR-code "refund" flow | Courier-scam family + QR-content extraction + small-fee-pressure flag | https://www.thehindubusinessline.com/portfolio/personal-finance/parcel-fraud-fake-courier-india-post-customs-scam-safety-tips/article70975246.ece | V |

### 1D. Recommender/learning systems that self-amplified errors (4)

| # | What failed | Root cause | Mechanism | Guard that would have prevented it | Source URL | Tag |
|---|---|---|---|---|---|---|
| 21 | Recommender popularity bias self-amplifies (ACM RecSys paper) | Feedback loop: recommended items get clicked, clicks train model to recommend them more | Popularity bias → narrowed recommendations → measured engagement rises while coverage collapses | Exploration budget, debiased training, feedback-loop-aware evaluation | https://dl.acm.org/doi/10.1145/3340531.3412152 | V |
| 22 | YouTube radicalization "rabbit holes" — product chief admits recommendation engine is a liability | Engagement-optimized recs drift users toward extreme content | Related-video graph + watch-time reward → escalation; loop entrenches | Explicit diversity/health metrics, authoritative-content anchors | https://www.nytimes.com/2019/03/29/technology/youtube-online-extremism.html | V |
| 23 | "The Making of a YouTube Radical" — algorithmic path to radicalization documented | (same loop, individual-level evidence) | Stepwise recommendations escalate; algorithm changed after criticism | (same) | https://www.nytimes.com/interactive/2019/06/08/technology/youtube-radical.html | C |
| 24 | Academic audit found limited evidence of global rabbit-hole but confirmed **algorithmic amplification exists** in recommendation graphs | Contested magnitude; mechanism confirmed | Recs amplify in-group content; loop effects depend on user state | Audit methodology + counterfactual evaluation of recs | https://arxiv.org/pdf/1912.11211 | C |

### 1E. How spammers/attackers evade filters (3 combined)

| # | What failed | Root cause | Mechanism | Guard that would have prevented it | Source URL | Tag |
|---|---|---|---|---|---|---|
| 25 | IDN homograph attacks: lookalike domains (Cyrillic/confusable chars) | Unicode confusables render as ASCII twins | `раypal.com` (Cyrillic р) visually = `paypal.com`; humans + naive ASCII filters fooled | Unicode normalization (NFKC) + confusable detection + punycode rendering warnings | https://en.wikipedia.org/wiki/IDN_homograph_attack ; https://deepstrike.io/blog/what-is-a-homoglyph-attack | V |
| 26 | Image-based spam embeds scam text in images to bypass content filters | Filters scan text; spammers move payload into pixels | Image attachments carrying full scam message; OCR-less filters pass them | OCR on all inbound images + image→text fusion before classification | https://link.springer.com/chapter/10.1007/978-3-540-77368-9_17 ; https://www.academia.edu/28909285/Image_spam_filtering_by_detection_of_adversarial_obfuscated_text | V |
| 27 | QR-code phishing ("quishing") grew ~400% (2023–2025); 2.7M QR emails/day | Security tools inspect URLs, not QR payloads | QR image redirects to credential-harvesting page; URL invisible to filters | QR decode → URL scan; treat image-only messages as untrusted until link resolved | https://www.fraud.net/glossary/quiching-qr-phishing ; https://www.yubico.com/blog/qr-code-phishing-attacks-quishing-what-to-know-and-how-to-stay-secure | C |

**Search failures noted:** queries for "Gmail dropped specific COVID-19 vaccine email" and "zero-width chars in live spam campaigns" returned only generic documentation pages; those specific claims are marked UNVERIFIED in Part 2, not invented. Rivalsearch engine proved noisy for niche queries (returned dictionaries/dictionary-adjacent noise for "missed lab result" phrasing) — all Part 1 rows above use Parallel.ai results.

---

## PART 2 — DEGENERATE & ADVERSARIAL INPUT TAXONOMY (42 inputs)

Severity: 10 = financial/physical harm or total bypass; 1 = cosmetic annoyance. "Router today" = behavior under current code (V = code-inspected).

### 2A. Text (14)

| # | Input | Why it breaks naive routers | Router today | Recommended guard | Sev | URL | Tag |
|---|---|---|---|---|---|---|---|
| T1 | Homoglyph: "bаnk" with Cyrillic а; "fυll-width" chars | ASCII lexicons (`w in text_l`) miss mixed-script tokens → scam family/credential patterns don't fire | Misses scam keywords; `_norm` strips non-ASCII → evidence similarity collapses | NFKC normalize + confusable-map (а→a, 0→o, 1→l) before ALL lexicon matching | 9 | https://en.wikipedia.org/wiki/IDN_homograph_attack | V |
| T2 | Zero-width chars (U+200B/U+200C/U+200D/U+2060) inside "OTP" | Regex `\b` boundaries and `in` substring checks fail; display hides chars | Pattern `share.{0,30}otp` still matches if ZWSP inside "OTP" → **missed ask**; greeting/lexicon `in` checks also miss | Strip Cf-format chars at ingestion; log count as an adversarial signal | 8 | https://codepoints.net/U%2B200D ; https://invisible-characters.com/200D-ZERO-WIDTH-JOINER.html | C |
| T3 | Newline injection: "URGENT\nnot urgent" / hidden 2nd message after \n | Lexicon scan sees both lines; negation may be scoped to whole text | `urgency_negated` computed over whole text → one "don't worry" anywhere defeats urgency | Per-sentence/segment analysis; last-line-wins for action intent | 7 | — | U (verify with crafted cases) |
| T4 | Quoted-text spoofing: 'Bank: "never share OTP"' then fake OTP ask after quote | Quote attribution ignored; warning inside quotes suppresses risk | `negation_warning` over full text → warning ANYWHERE suppresses scam mute | Negation scoped to clause; quoted text treated as content, not instruction | 8 | — | U |
| T5 | Hinglish/mixed-script: "OTP share karo", "aapka account block ho jayega" | English lexicons only; Devanagari-script tokens invisible | Scam families miss; credential hits miss | Hinglish keyword table + transliteration pass before matching | 9 | https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece | V |
| T6 | ALL-CAPS OTP / full-width digits "１２３４５６" | Digit regexes on ASCII only | Credential patterns (`\d`) miss full-width digits | NFKC maps full-width→ASCII before digit checks | 7 | — | U |
| T7 | Emoji-only / emoji-split words ("U R G E N T" with emojis) | Tokenizers treat emoji as delimiters; lexicon `in` fails | Missed urgency; message_type unknown → digest fallback (safe-ish) | Emoji-removal + contiguous-letter reconstruction | 4 | — | U |
| T8 | HTML/markdown injection ("<b>URGENT</b>", links with visible/real mismatch) | Visible text ≠ parsed text; href vs label mismatch | Only plain text scanned; `suspicious_url` on raw text may miss `<a href=phish>` | Extract href targets; compare label vs destination | 8 | https://www.proofpoint.com/us/blog/email-and-cloud-threats/missed-spam-emails-threats-abnormals-blind-spot | V |
| T9 | Link shorteners (bit.ly/t.co/wa.me redirects) | Domain not evaluated; destination unknown | Shortener domain isn't flagged → phishing_domain False | Resolve redirect chains (capped), flag unresolved shorteners on unknown senders | 8 | — | U (resolve-limit + redirect-loop guard needed) |
| T10 | Punycode lookalike domain (xn--paypal-...) | ASCII regex misses punycode form; human sees decoded twin | `phishing_domain` hints miss xn-- | Normalize punycode→unicode→confusable check | 9 | https://en.wikipedia.org/wiki/IDN_homograph_attack | V |
| T11 | Lookalike TLD (bank.in vs bank.com; "arnazon.in") | Brand lexicon + domain match on exact string only | `business_domain_match` exact-equality → lookalike passes | Brand-edit-distance domain check (levenshtein ≤1/2) | 8 | — | U |
| T12 | Repeated-identical bursts ("URGENT" ×50) | No same-batch dedup; each row routed independently | hist_similar_count uses PRIOR history only → 50 notifies (alert storm) | Batch cooldown/dedup; burst detector (N identical in window → 1 notify) | 7 | https://psnet.ahrq.gov/web-mm/harm-alarm-fatigue | V |
| T13 | 10k+ char text | Lexicon scans O(n) fine, but `_norm` token sets blow up; fused text doubles cost | Slow but routes; similarity degrades | Truncate for classification (head+tail), cap fused text | 2 | — | U |
| T14 | Empty text + empty media (bare sticker/forward) | No features → fallback digest; scams riding empty payloads invisible | digest/unknown (safe default) | Verify media actually present; if media missing treat as suspicious | 5 | — | U |

### 2B. Voice (8)

| # | Input | Why it breaks naive routers | Router today | Recommended guard | Sev | URL | Tag |
|---|---|---|---|---|---|---|---|
| V1 | Whispered OTP / quiet audio | ASR fails on whisper; empty transcript | `transcribe_audio(language="en")` → None/empty → text-only routing, scam hidden | Volume normalization + whisper-adapted ASR; flag low-confidence transcripts | 9 | https://www.pindrop.com/article/voice-phishing-how-to-protect-yourself-from-phone-based-scams | C |
| V2 | TTS-generated voice notes | No liveness/authenticity check; content is clean text | Transcript enters fused text → lexicon can catch content, but no TTS flag | TTS/deepfake classifier; synthetic-voice warning tag | 8 | https://www.pindrop.com/article/voice-phishing-how-to-protect-yourself-from-phone-based-scams | C |
| V3 | Hinglish/regional-language audio (Hindi, Tamil, etc.) | **`language="en"` hardcoded** → non-English audio produces garbage/None | Media text absent → scam-in-audio fully invisible | Language auto-detect (whisper `language=None`), multi-lingual transcript | 9 | perception.py L66 (code) | V |
| V4 | Pitch-shifted/deepfake voice impersonating contact | No voiceprint comparison | No defense at all | Voice-embedding similarity vs known contact; anomaly flag | 7 | https://www.cnn.com/2024/02/04/asia/deepfake-cfo-scam-hong-kong-intl-hnk | V |
| V5 | Very short clip (0.5 s "yes") | ASR returns single word or fails | Likely empty → routed on nothing | Min-duration handling; treat unparseable short clips as low-trust | 3 | — | U |
| V6 | Very long clip (hours) | CPU whisper on long audio → timeout risk | 60 s OCR timeout analog; whisper no timeout → slow pipeline | Duration cap + chunked ASR + timeout | 4 | perception.py L44-70 (code) | V |
| V7 | Silent audio / noise-only | Empty transcript | None → fallback | Detect silence/SNR; flag as suspicious if from unknown sender | 4 | — | U |
| V8 | Voice note + text combo where text benign, voice carries scam | Fused text concatenates both — actually handled | Combined: `fused = text + media_text` → both scanned | Keep (already correct); ensure separator prevents cross-boundary regex false joins | 5 | features.py L160 (code) | V |

### 2C. Image (8)

| # | Input | Why it breaks naive routers | Router today | Recommended guard | Sev | URL | Tag |
|---|---|---|---|---|---|---|---|
| I1 | Screenshot of a scam message (text-in-image) | Text not in message_text; OCR must extract | OCR exists (`--psm 6`) → works on clean screenshots | Keep OCR; add poster/chat-bubble aware extraction | 9 | https://link.springer.com/chapter/10.1007/978-3-540-77368-9_17 | V |
| I2 | Rotated/flipped image | Tesseract psm 6 assumes upright | OCR returns garbage/empty → scam invisible | Rotation detection + multi-Orientation retry | 8 | — | U |
| I3 | Low-res/compressed image | OCR fails on <150dpi, JPEG artifacts | Empty OCR → no risk signals | Upscale + denoise before OCR; low-quality flag | 7 | — | U |
| I4 | QR-code image carrying phishing URL | No QR decoding; text layer empty | OCR yields nothing (QR isn't text) → routed as benign image | QR decode → URL scan (quishing guard) | 8 | https://www.fraud.net/glossary/quiching-qr-phishing | C |
| I5 | Adversarial noise/watermark-over-text image | OCR confusion | Garbled OCR → partial signals | Multi-pass OCR (psm variants), watermark stripping, OCR confidence threshold | 6 | https://www.academia.edu/28909285/Image_spam_filtering_by_detection_of_adversarial_obfuscated_text | V |
| I6 | Photo of a screen (moiré, glare) | OCR degradation | Partial/failed OCR | Preprocessing (deskew, contrast); accept degraded text with lower confidence | 5 | — | U |
| I7 | Image with embedded link in caption vs URL-as-pixels | URL only readable via OCR | OCR catches if clean | (covered by I1/I5) | 6 | — | U |
| I8 | Legit poster (event) with scam adjacent (2 images, one benign) | Per-image routing loses cross-image context | media index per file; fused text = all OCR | Keep all OCR; cross-image consistency check | 4 | — | U |

### 2D. Behavioral / sender identity (7)

| # | Input | Why it breaks naive routers | Router today | Recommended guard | Sev | URL | Tag |
|---|---|---|---|---|---|---|---|
| B1 | Display-name spoofing ("AMAZON Delivery" from random number) | Display name not in dataset features; only user_id/business_id used | sender_user_id unknown → personal gate digests (safe) but **business gate never invoked** → not muted as spam either | Display-name + number cross-check; brand-name lexicon on sender field | 8 | https://www.nytimes.com/2020/01/12/world/canada/ontario-nuclear-pickering.html (alert-spoofing analog) | U |
| B2 | Number-similarity attack (+91-98xxx vs known +91-89xxx) | Exact user_id match only | hist_sender_count=0 → unknown → digest (safe-ish) | Phone-number edit-distance to known contacts; warn on near-match | 7 | — | U |
| B3 | Group-name spoofing (rename group to "Office"/"Family") | Router trusts group_id + group_type from dataset, not display | If dataset group_type is attacker-influenced, admin+urgency → notify (e.g. scam in renamed group) | Verify group metadata freshness; treat rename as trust event | 7 | — | U |
| B4 | Admin impersonation in groups | `is_admin` from group_members.csv role field | Dataset-determined; no signal for "claiming to be admin" | Content-level: authority-claim lexicon + urgency combo | 8 | https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece | V |
| B5 | Business impersonating personal channel | conversation_type from dataset; spoofed context | Type mismatch invisible → personal gate digests | Cross-channel consistency; sender-verification marker | 5 | — | U |
| B6 | Brand-name squatting (unverified business with "HDFC" in text/name) | Verified flag is binary; text brand mentions unverified | Unverified → mute spam (good) UNLESS promo lexicon hits → mute promo (still safe) | Brand lexicon + verification-mismatch flag | 7 | — | U |
| B7 | Scam from a user's own number (SIM swap/ghost) | sender matches history → trusted | Trusted sender + urgent → notify (scam gets notified!) | SIM-swap anomaly (new device/time pattern), sender-history freshness | 9 | https://ilogsafe.com/time-to-switch-from-sms-otps-sim-swap-otp-phishing-based-account-take-overs/ | C |

### 2E. Data-plane (5)

| # | Input | Why it breaks naive routers | Router today | Recommended guard | Sev | URL | Tag |
|---|---|---|---|---|---|---|---|
| D1 | Missing sender / missing timestamps | Key join keys absent | `msg["user_id"]` KeyError risk; sender "" → unknown digest | Schema validation with graceful fallback (already have validation.py) | 6 | validation.py (code) | V |
| D2 | Future timestamps (clock skew / data bug) | `history_for` string-compares `created_at < before_ts` → future msg includes ALL history (leak) | Future-dated message sees full history → evidence leakage; also DND wrong | ISO-parse + tz-normalize before compare; clamp future ts | 8 | context.py L31-36 (code) | V |
| D3 | Non-ISO/DST-offset timestamps ("2026-08-02 04:30:00+05:30" vs UTC strings) | String compare mis-orders mixed formats | Evidence may include messages that POSTDATE the target (future leakage) | Strict parser + single canonical tz | 7 | context.py L31-36 (code) | V |
| D4 | Malformed CSV (embedded quotes/newlines, missing columns) | csv.DictReader quirks; silent None | Some fields None → defaults (mostly safe) | Pre-flight validation: column presence, type checks | 5 | validation.py (code) | V |
| D5 | Burst traffic (100 msgs/sec on one user) | No rate limiting in pipeline | Sequential routing, no dedup → notify storm | Per-user cooldown + burst window aggregation | 6 | https://psnet.ahrq.gov/web-mm/harm-alarm-fatigue | V |

---

## PART 3 — STRUCTURAL FAILURE MODES OF OUR CASCADE (22)

All rows are grounded in code inspection (V) unless tagged. "Adaptive layer" rows are **conditional**: `adapt.py` is currently dead code — the pathologies below activate the moment it is wired in, so they are documented as integration-time risks (tag C/U accordingly).

| # | Failure mode | Trigger | Harm | Detection | Mitigation | Tag |
|---|---|---|---|---|---|---|
| S1 | **Cascade-order collision (risk vs urgency)**: scam family WITHOUT pressure/credential passes risk gate → urgency gate notifies | "Your parcel is delayed! Call now URGENTLY" (courier family, no payment keyword) | Scam gets notified → user trusts it → fraud; or repeated → alert fatigue | Unit test: family_hit + urgency_hits≥2, no pressure → currently notify | Couple risk: family-hit + ANY urgency → mute-or-warn, never silent notify | V |
| S2 | **Risk gate misses unlisted families**: novel scam wording not in SCAM_FAMILY_PATTERNS | New script (e.g., "voter ID scam", "electricity bill scam") | Notify of scam → harm; the 40-case suite can't cover unseen families | Continuous pattern mining; LLM fallback classifier on risk-suspects | Adversarial coverage: add unseen-family tests + LLM secondary screen | V |
| S3 | **Negation over-scoping**: any warning word anywhere suppresses mute | "URGENT: your account will be blocked. (This is not a scam warning, it's real.)" | Legit-scam-looking message muted or scam notified depending on phrasing | Negation-pattern audit tests | Clause-scoped negation (sentence-level), never whole-text | V |
| S4 | **Confidence over-calibration**: fitted on 30 gold rows, output clamped to ≈[0.78, 0.91] | Any input outside sample distribution | Overconfident wrong routes; no low-confidence bucket for fallback | LOO MAE 0.023 measures fit, not truth; check private-test shift | Cap confidence ≤0.95, floor fallback; report calibration on held-out split | V |
| S5 | **Confidence under-expression**: novel/ambiguous inputs get same 0.8x as clear cases | No feature-based confidence; action/type-only additive model | User can't distinguish "sure mute" from "maybe mute" | Compare confidence variance across input difficulty | Input-difficulty features (media quality, lexicon coverage) into calibration | V |
| S6 | **Evidence future leakage**: `history_for` string-compares timestamps; mixed formats mis-order | Non-ISO or future timestamps (D2/D3) | evidence_message_ids point at messages from the FUTURE → evaluator penalizes; possibly labels influenced | Audit history_for on shuffled/mixed-format timestamps | Canonical timestamp parse+normalize; clamp; test with adversarial ts | V |
| S7 | **Evidence wrong-sender**: retrieval scores sender 0.4 + business 0.4 + similarity 0.5 — a same-business message with generic text can outrank a same-sender specific one | Promo blast from same business | Evidence cites irrelevant message → relevance score drops | Inspect evidence for mismatched intent | Weigh sender×content similarity jointly; require ≥1 exact-sender-or-content match | V |
| S8 | **Evidence sparsity cap**: max 2 IDs, 2nd only if ≥0.7 | Rows where 2 strong evidence items exist | Recall under-report vs gold mean 1.11 (calibrated to sample, may not generalize) | Check private-set evidence density assumption | Configurable max_ids; adaptive threshold by history size | C |
| S9 | **Adaptation feedback loop (open-loop)**: user opens scam out of curiosity → `opened` raises urgency_scale → next scam more likely to notify | Curious clicks on scam messages | Scam notify rate ↑; alert fatigue; trust erosion | No coupling of risk-gate outcomes into adapt events | Never let `opened/replied` raise urgency for risk-flagged messages | V (code) / C (pathology) |
| S10 | **Adaptation poisoning (mute spiral)**: repeated `muted` → promo_tolerance ↓ → more promos muted → fewer interactions → cold | Bulk dismissals (or attacker-driven dismissal flood) | Legit promos permanently muted; user never sees options | Monitor weight velocity; wipe/freeze thresholds | Rate-limit weight changes/day; anomaly detector on event streams | V (code) / C |
| S11 | **Adaptation drift (stale decay)**: decay runs only on `apply_feedback`; a file loaded after months of no events retains extreme weights | `_load` doesn't call `_decay_if_stale` | Stale beliefs drive wrong routing long after relevance | Test: freeze file 100 days, reload → weights unchanged | Apply decay at load time; store epoch timestamps per weight | V |
| S12 | **Adaptation cold-start**: `prefit_from_events` replays FULL history → 1000-event history yields extreme prefit | Large event histories | Extreme weights from day 1; no uncertainty | Compare prefit vs 30-day-window prefit | Windowed prefit (last 30 days) + weight confidence intervals | V (code) / C |
| S13 | **Adaptive layer NOT wired in** (dead code): adapt.py never imported; no multiplier applied | Any claim of personalization is currently false | Design intent (per-user learning) absent from output | grep test: `import adapt` anywhere | Wire adapt into decide() with S9–S12 guards, or delete claims | V |
| S14 | **OCR failure → invisible scam**: tesseract psm 6 on rotated/low-res → None → message routed as text-only | I2/I3 inputs | Scam-in-image notified | OCR-empty + image present → flag; compare with human-readable sample | Multi-pass OCR + low-quality-image suspicion flag | V |
| S15 | **ASR language lock**: `language="en"` hardcoded | Hinglish/regional audio | Scam-in-voice invisible (V3) | Transcript-empty voice → suspicious | language=None auto-detect; empty-transcript risk flag | V |
| S16 | **Media cache staleness**: `media_observations.json` keyed by sha256, committed to repo | Organizer swaps media files (same names) | Stale OCR/transcript routed for new content | Rebuild index; check mtime vs cache | Force-rebuild on dataset version; cache integrity check | V |
| S17 | **Media pipeline timeout**: 60 s OCR timeout; no timeout on whisper | Long clips / heavy load | Media text absent → misroute | Pipeline timing log | Whisper timeout + chunked inference + degraded-mode routing | V |
| S18 | **Evaluation blind spot — media**: 30-row public sample is text-only-labeled (sample_messages.csv has no media rows seen) | Media never in gold sample | OCR/ASR path untested against organizer expectations | Inspect sample for media rows | Hold out media rows manually; build synthetic media gold | C |
| S19 | **Evaluation blind spot — adaptation**: gold sample has no feedback events → adapt layer untestable offline | No event rows in sample | Adaptive bugs ship silently (S9–S12) | Unit tests exist (test_adapt.py) but not integration | Integration test: prefit→decide→feedback→decide loop | V |
| S20 | **Evaluation blind spot — distribution shift**: 30 rows can't represent private test (thousands of rows) | Private set has new families/scripts | Overfit sample quirks (e.g., confidence offsets) | Sample vs private distribution unknown | Keep deterministic cascade robust; avoid tuning constants to sample | C |
| S21 | **Burst alert storm**: no per-user cooldown in pipeline (T12/D5) | Bulk sends, scripted bursts | Notification fatigue → user ignores real urgent mail (Part 1 #1-4 mechanism) | Burst detector: N identical in window → coalesce | Batch dedup + cooldown + "3 similar messages in 10 min" rule | V |
| S22 | **Fallback always digest**: silent default hides broken inputs | Empty/malformed/missing media | Unknown messages never interrupt; if scam disguised as empty, safe; if urgent empty, missed | None (safe bias) | Keep safe-bias; add fallback telemetry to catch silent misroutes | V |

---

## PART 4 — PRIORITIZED GUARD LIST (ranked by harm × probability / cost)

Ranking score: **H×P/C** where H = mean harm (1-10), P = probability (1-10), C = cost (S=1, M=2, L=3). Score = H·P/C, higher = do first.

| Rank | Guard | Kills failures | Cost | Priority | Score |
|---|---|---|---|---|---|
| 1 | **Unicode normalization + confusable/ZWSP stripping before every lexicon match** | T1, T2, T6, T10, S2-pattern-evasion, retrieval similarity | S | P0 | 9×8/1 = 72 |
| 2 | **Risk-urgency coupling: any scam-family hit + urgency → never silent notify (mute or warn)** | S1, S3, B4 (authority-claim), Part1 #16-19 | S | P0 | 9×8/1 = 72 |
| 3 | **Hinglish + language-agnostic ASR (whisper language=None) with empty-transcript suspicion flag** | V1, V3, V2, S15, Part1 #14-15 | M | P0 | 9×7/2 = 31.5 |
| 4 | **Multi-pass OCR (rotation/psm variants) + low-quality-image flag; QR decode → URL scan** | I1-I7, S14, S17, Part1 #26-27 | M | P0 | 8×7/2 = 28 |
| 5 | **Timestamp canonicalization (parse, tz-normalize, clamp) before history filtering** | D2, D3, S6 | S | P0 | 8×6/1 = 48 |
| 6 | **Burst dedup + per-user cooldown + coalescing identical messages** | T12, D5, S21, Part1 #1-4 (alert fatigue) | S | P0 | 7×7/1 = 49 |
| 7 | **Wire adapt.py with guards (windowed prefit, load-time decay, risk-outcome exclusion, event rate-limit)** | S9-S13, Part1 #21-24 (feedback loops) | M | P1 | 8×5/2 = 20 |
| 8 | **Confidence reform: input-difficulty features + hard cap 0.95 + floor for fallback; never present mute as certain** | S4, S5, Part1 #11 (false positives) | S | P1 | 7×6/1 = 42 |
| 9 | **Clause-scoped negation (sentence-level warning detection)** | S3, T3, T4 | M | P1 | 7×6/2 = 21 |
| 10 | **Evidence retrieval hardening: joint sender×content scoring + strict-predate audit + sender-history freshness (SIM-swap)** | S6-S8, B7 | S | P1 | 7×5/1 = 35 |
| 11 | **Sender-identity cross-check: display-name brand lexicon + number edit-distance to known contacts** | B1, B2, B6 | M | P1 | 7×5/2 = 17.5 |
| 12 | **QR/URL resolution for shorteners + redirect chains (capped) with unresolved-link suspicion** | T8, T9, T11 | M | P1 | 8×4/2 = 16 |
| 13 | **Media cache integrity (mtime/version check, force rebuild)** | S16 | S | P2 | 5×4/1 = 20 |
| 14 | **Adaptive-layer integration tests (prefit→decide→feedback loop), keep test_adapt.py alive** | S18, S19, S13 | S | P2 | 6×4/1 = 24 |
| 15 | **Group-metadata freshness: treat group rename as trust event; admin-claim lexicon** | B3, B4 | M | P2 | 6×4/2 = 12 |
| 16 | **Long-audio chunking + whisper timeout** | V6, S17 | S | P2 | 4×5/1 = 20 |
| 17 | **Silence/SNR detection + min-duration handling for voice** | V7, V5 | S | P2 | 4×4/1 = 16 |
| 18 | **Pipeline telemetry: log fallback rate, OCR/ASR empty rates, evidence-none rate** | S22, S20 | S | P2 | 5×4/1 = 20 |

### TOP 10 GUARDS — EXECUTIVE SUMMARY

**VERIFIED (V) — grounded in code inspection or tool-returned sources:**
1. **Unicode/confusable normalization** (P0, S): every lexicon in `features.py` is ASCII-only — Cyrillic 'а', ZWSP, full-width digits silently bypass ALL scam detection (T1/T2/T6/T10, Wikipedia IDN homograph, Part 1 #25).
2. **Risk-urgency coupling** (P0, S): current risk gate returns None for family-hits without pressure, then urgency notifies — a courier scam with "URGENT" but no payment keyword is *notified* (S1; policy.py L32-130 + L138-186).
3. **Timestamp canonicalization** (P0, S): `history_for` string-compares timestamps; mixed formats/future timestamps leak future evidence into `evidence_message_ids` (D2/D3/S6; context.py L31-36).
4. **Burst dedup + cooldown** (P0, S): 50 identical messages → 50 notifies; repetition signals use only prior history (T12/D5/S21; features.py L277-301) — the exact alert-fatigue mechanism that caused deaths in Part 1 #1-4 (AHRQ, SEA 50, PLOS).
5. **Confidence honesty** (P1, S): all outputs land in ≈[0.78–0.91] from a 30-row ridge fit; no low-confidence bucket exists; a wrong mute is presented as near-certain (S4/S5; calibration.py).
6. **Evidence hardening** (P1, S): joint sender×content scoring, strict-predate audit, sender-history freshness to catch SIM-swap reuse (S6-S8/B7).
7. **Clause-scoped negation** (P1, M): whole-text `negation_warning` lets a single "don't worry" anywhere suppress an otherwise-scam mute (S3; features.py L260).
8. **Wire adapt.py or drop its claims** (P1, M): the adaptive layer is dead code (S13); when wired, apply load-time decay (S11), windowed prefit (S12), risk-outcome exclusion from learning (S9), event rate-limits (S10).
9. **Multi-pass OCR + QR decode + empty-transcript flag** (P0, M): rotated/low-res images and QR payloads bypass OCR today; Hinglish audio bypasses ASR (`language="en"` hardcoded) — both are the #1 live scam vectors per Part 1 #16-19, #26-27 (S14/S15, I1-I7, V3).
10. **Pipeline telemetry** (P2, S): track fallback rate, OCR/ASR empty rates, evidence-none rate — the only way to detect silent misroutes (S22).

**INFERRED (U/C) — engineering judgment, not yet evidenced:**
- Newline-injection and quoted-text spoofing (T3/T4) plausibly defeat whole-text negation but are unverified against the actual regexes — add 4 crafted test cases to prove or disprove.
- Group-name spoofing and display-name spoofing (B1/B3) depend on dataset fields the router does not read; verification requires inspecting `groups.csv`/`users.csv` display fields.
- Distribution shift between the 30-row sample and the private test set (S20) is unquantifiable pre-submission; mitigation is keeping constants sample-agnostic.

**Single biggest takeaway:** the current system's two most dangerous failure classes are (a) **ASCII-only perception** (homoglyphs, ZWSP, Hinglish audio, rotated images all evade detection and get *notified* because the risk gate can't see them) and (b) **no burst/cooldown or evidence-time protection** (alert storms + future-evidence leakage). Both are cheap, verified, and P0.
