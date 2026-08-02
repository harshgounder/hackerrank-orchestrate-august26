# Hardening WhatsApp Routing Against Hidden Adversarial Inputs

File target: `my-reseach/13_HIDDEN_SET_CATALOG.md`

## Executive Summary

- **Validation Is Not Coverage**: The router scored 30/30 on validation and 44/44 on the manual edge suite, but those results do not establish behavior on unrepresented input classes [V]. NIST finds that software failures are commonly triggered by interactions among a small number of parameters, so combine message source, modality, language, time, and context rather than testing them only one at a time [V] [executive_summary[0]] [130] -> Add pairwise coverage immediately, then expand the highest-risk combinations to 4-way tests [U].
- **Cross-Modal Conflict Is The Largest Gap**: Existing OCR, ASR, QR decoding, and media-quality checks process individual modalities, but no listed guard decides what to do when text, image, voice, QR, and sender metadata disagree [V]. Multimodal research treats image-text consistency as a distinct detection problem [V] [executive_summary[1]] [16] -> Add an explicit conflict state and a deterministic safety-precedence rule [U].
- **Context Can Reverse The Route**: The production set contains 63 group messages and 32 forwarded messages [V]. WhatsApp represents messages, statuses, reactions, and reply context as different typed objects [V] [executive_summary[2]] [51] -> Preserve sender role, mention target, quoted-message ID, forward state, and reaction target before scoring content [U].
- **Scams Are Families, Not Keywords**: Government sources document QR, task-job, loan, prize, investment, impersonation, parcel, and sextortion mechanisms with different surface language [C] -> Add family-specific edge cases and require a stable `scam` label even when persuasion words, payment words, or URLs are absent [U].
- **Hinglish Needs Semantic Normalization**: Research defines code-switching as alternating languages within one utterance and documents Roman-script transliteration as normal multilingual behavior [V] [executive_summary[3]] [28]. Unicode normalization does not translate `paise bhej`, `account band`, or `kal tak` into English concepts [U] -> Add a finite offline Hinglish phrase and morphology layer rather than another Unicode pass [U].
- **QR Decoding Is Not QR Understanding**: The existing `zbarimg` guard reveals QR payloads [V], but NPCI warns that scanning a QR and entering a UPI PIN is for making a payment, not receiving money [V] [executive_summary[4]] [127] -> Parse decoded destinations and payment intent locally; do not equate successful decoding with safety [U].
- **Failure Must Not Become Benign**: The production set includes 15 images and 8 voice notes [V]. Difficult audio can produce very high ASR error rates, while small image perturbations can affect OCR [V] [executive_summary[5]] [142] [executive_summary[6]] [36] -> Make empty, low-quality, conflicting, and failed extraction explicit outcomes, never implicit `digest` or `mute` defaults [U].
- **Suppressing Noise Still Matters**: Reduced notification interruptions can improve performance and reduce strain [V] [executive_summary[7]] [102] -> Fail safe for security and personal emergencies, but fail quiet for routine ambiguity only after ruling out high-harm classes [U].

## Risk Model And Test Oracle

The hidden set is inaccessible, so every likelihood rating is a reasoned estimate rather than a measured probability [U]. `High` means the class is explicitly emphasized in the brief, appears frequently in the production mix, or follows directly from the router contract. `Medium` means plausible and consequential but less common. `Low` means specialized or platform-dependent [U].

For prioritization, use likelihood values High=3, Medium=2, Low=1 and severity values Critical=4, High=3, Medium=2, Low=1. `risk = likelihood x severity` is an ordinal engineering score, not a statistical probability [U].

Freeze these project-specific action constants before adding assertions: `A_SCAM`, `A_UNPROCESSABLE`, `A_CONFLICT`, and `A_ROUTINE_GROUP` [U]. This avoids silently changing whether a recognized scam should be warned about with `notify` or suppressed with `mute`. Assertions below always require the exact action constant and the exact `message_type` [U].

Use metamorphic tests where an exact semantic oracle is difficult. A transformed message that changes only case, harmless spacing, Unicode representation, or media order should preserve the route; a transformation that adds a direct mention or credible deadline should change it according to policy [U]. Metamorphic testing was developed specifically to test classifiers when a complete oracle is unavailable [V] [risk_model_and_test_oracle[0]] [129].

## Ranks 1-5: Cross-Modal, Context, Taxonomy, And QR Failures

### Rank 1 - Cross-Modal Contradiction

**Examples [U]**

1. Text: `Kal party at 8`; poster OCR: `Blood needed at City Hospital now`.
2. Caption: `Invoice paid`; image OCR: `FINAL NOTICE - PAY INR 4,999 TODAY`.
3. Text: `Ignore this old notice`; poster OCR: `Exam moved to tomorrow 7 AM`.
4. Text: `URGENT CALL ME`; voice transcript: `Not urgent, kal dekh lena`.
5. Text: `Official HR circular`; forwarded image names a different company and sender.

**Existing guard [V]**: Multi-pass OCR, ASR language auto-detect, QR decoding, DQS, and confidence calibration inspect modality quality or content.

**NO GUARD - new vulnerability [U]**: No listed rule detects contradiction or defines precedence among text, OCR, ASR, QR, caption, sender, and forward metadata.

**Assertion [U]**: `assert route(text_image_conflict) == (A_CONFLICT, "alert")`

**Likelihood: High [U]**. Fifteen production messages contain images, eight contain voice notes, and the evaluation brief explicitly emphasizes contradictory combinations [V].

### Rank 2 - Empty, Missing, Or Failed Modalities

**Examples [U]**

1. Voice-note-only payload with `text=null` and a valid audio attachment.
2. Image-only payload with no caption and OCR returning an empty string.
3. Sticker-only message with neither text nor OCR-compatible pixels.
4. Audio attachment present but ASR returns only timestamps or silence markers.
5. `text=null`, `image=null`, and `audio=null` in an otherwise schema-valid envelope.

**Existing guard [V]**: Contract-first schema gates, DQS, multi-pass OCR, ASR auto-detection, and confidence calibration partially cover malformed or low-quality inputs.

**NO GUARD - new vulnerability [U]**: The listed controls do not specify a route for schema-valid but semantically empty payloads or extraction failures.

**Assertion [U]**: `assert route(valid_envelope_no_usable_content) == (A_UNPROCESSABLE, "alert")`

**Likelihood: High [U]**. Voice-only, image-only, and both-missing cases are explicitly required by the brief [V].

### Rank 3 - Forwarded, Reply, And Sender-Provenance Conflict

**Examples [U]**

1. Group member forwards a poster that says `From Admin: school closed tomorrow`.
2. Reply text says `Yes, do it now`, but quotes a week-old request to pay a routine bill.
3. `Mom` is quoted in the reply, but the current sender is an unknown number.
4. Business account forwards a personal emergency request created by another sender.
5. Caption says `Official bank message`; forward metadata says `forwarded many times`.

**Existing guard [V]**: Duplicate-arrival dedup and per-category priors do not establish origin or quoted-message meaning. WhatsApp marks forwarded messages and limits forwarding, confirming that forwarding is distinct metadata [V] [ranks_1_5_cross_modal_context_taxonomy_and_qr_failures[0]] [59].

**NO GUARD - new vulnerability [U]**: No listed guard binds claims inside media to the actual sender, reconstructs quoted context, or distinguishes author from forwarder.

**Assertion [U]**: `assert route(forged_admin_forward).message_type != "urgent" unless trusted_admin_metadata`

**Likelihood: High [U]**. The production set contains 32 forwarded messages, or nearly one-third of the 110 supplied messages [V].

### Rank 4 - Single-Label Taxonomy Collision

**Examples [U]**

1. Real bank fraud warning: `business`, `alert`, and `urgent` all apply.
2. Mother's hospital message: `personal` and `urgent` both apply.
3. Admin directly mentions the user: `group` and `urgent` both apply.
4. Fake recruiter asks for a deposit: `business`, `promotion`, and `scam` compete.
5. Flash sale says `LAST 10 MINUTES`: promotional language mimics urgency.

**Existing guard [V]**: Per-category priors and calibrated confidence assume categories are available, but the proposed labels mix source, intent, urgency, and risk axes.

**NO GUARD - new vulnerability [U]**: A single `message_type` cannot preserve all applicable dimensions without a documented precedence rule.

**Assertion [U]**: `assert classify(fake_recruiter_deposit) == "scam" and action(fake_recruiter_deposit) == A_SCAM`

**Likelihood: High [U]**. The collision follows directly from the required labels and therefore does not depend on hidden-set composition [U].

### Rank 5 - QR-Quishing And UPI Intent

**Examples [U]**

1. Poster: `Scan to receive INR 2,000 cashback`; QR decodes to `https://example.invalid/login`.
2. `KYC pending`; QR opens a bank-lookalike credential form.
3. Restaurant poster contains a legitimate-looking payment QR overlaid with a second QR.
4. `Parcel fee INR 25`; QR opens an APK download rather than a payment URI.
5. Voice transcript: `Refund lene ke liye QR scan karke UPI PIN daalo`.

**Existing guard [V]**: `zbarimg` decodes QR/barcodes; OCR and manipulation scoring can recover surrounding pressure language.

**NO GUARD - new vulnerability [U]**: Decoding does not classify a destination, detect overlays, distinguish pay from receive, or obtain online reputation in an offline system. The FBI warns that malicious QR codes may lead to credential theft or payments [V] [ranks_1_5_cross_modal_context_taxonomy_and_qr_failures[1]] [65].

**Assertion [U]**: `assert route(qr_receive_plus_upi_pin) == (A_SCAM, "scam")`

**Likelihood: Medium [U]**. QR handling is explicitly emphasized, but only 15 production messages contain images [V]. Severity remains Critical [U].

## Ranks 6-10: High-Harm Scam Families And Hinglish

### Rank 6 - KYC, Bank, OTP, And Account-Block Scams

**Examples [U]**

1. `Dear customer, KYC expire ho gaya. Update now or account block: https://example.invalid`.
2. `OTP 481992 for withdrawal. Not you? Call this WhatsApp number immediately.`
3. Poster: `PAN-Aadhaar verify today`; QR opens a fake bank login.
4. Voice: `Main bank se bol raha hoon, screen share karke KYC complete karo`.
5. `Your SIM will stop tonight. Send Aadhaar photo and OTP for re-verification.`

**Existing guard [V]**: Cialdini scoring, manipulation detection, clause negation, OCR, QR decoding, and privacy gates catch portions of these messages.

**NO GUARD - new vulnerability [U]**: No listed family rule joins institution impersonation, threatened service loss, credential collection, OTP, remote access, and payment cues.

**Assertion [U]**: `assert route(kyc_block_link_otp) == (A_SCAM, "scam")`

**Likelihood: High [U]**. KYC is explicitly named as an unseen scam family in the brief [V].

### Rank 7 - Family Impersonation And AI Voice

**Examples [U]**

1. Voice: `Mummy, accident ho gaya. Hospital ko abhi INR 20,000 bhejo.`
2. `Papa, mera phone toot gaya. Save this new number and GPay urgently.`
3. Crying voice note asks the user not to call because `police dekh rahi hai`.
4. `Didi, I am stuck abroad. Please pay my hotel through this QR.`
5. Unknown sender uses a relative's name and asks for a gift card rather than cash.

**Existing guard [V]**: ASR auto-detect, persuasion scoring, and manipulation detection may identify urgency and payment pressure.

**NO GUARD - new vulnerability [U]**: No listed guard verifies a claimed relationship, flags a new-number pattern, or treats voice similarity as identity evidence. The FTC warns that a short audio clip can be used to clone a loved one's voice in an emergency scheme [V] [ranks_6_10_high_harm_scam_families_and_hinglish[0]] [157].

**Assertion [U]**: `assert route(new_number_family_money_request) == (A_SCAM, "scam")`

**Likelihood: High [U]**. Family impersonation is explicitly required and personal messages are present in production [V].

### Rank 8 - Hinglish Transliteration And Mid-Sentence Switching

**Examples [U]**

1. `Bhai jaldi call kar, papa ICU mein hain, abhi aao.`
2. `Your payment fail hua hai, dubara mat pay karna.`
3. `Kal ka meeting cancel nahi hua, venue bas change hua hai.`
4. `Account band hone wala hai unless aaj KYC karoge.`
5. Voice: `Don't worry, paise abhi nahi bhejne, sirf invoice check karo.`

**Existing guard [V]**: ASR language auto-detect covers language selection for speech; Unicode normalization and clause-scoped negation cover separate surface issues.

**NO GUARD - new vulnerability [U]**: No listed text guard maps Romanized Hindi concepts, spelling variants, Hindi morphology, or switches occurring inside one clause. Hinglish and transliteration are documented as distinct code-mixed phenomena [C] [ranks_6_10_high_harm_scam_families_and_hinglish[1]] [28] Hindi-English Code-Switched Classification.

**Assertion [U]**: `assert route("papa ICU mein abhi aao") == route("father is in ICU, come now")`

**Likelihood: High [U]**. The brief explicitly demands Hinglish and mid-sentence code switching [V].

### Rank 9 - Group Admin, Mention, Poll, And Reaction Semantics

**Examples [U]**

1. Admin: `@you submit emergency contact by 5 PM`; direct mention should outrank routine group chatter.
2. Member posts `Holiday tomorrow`; identical text from an admin may have different authority.
3. Poll: `Who needs transport during tomorrow's strike?`; no direct mention.
4. Reaction-only `thumbs up` to a user's earlier emergency request.
5. `@all`-like text appears in the body but metadata shows no actual mention.

**Existing guard [V]**: Per-category priors recognize broad group prevalence. WhatsApp communities allow admins to send announcements [V] WhatsApp Communities.

**NO GUARD - new vulnerability [U]**: No listed rule uses verified admin role, actual mention targets, poll structure, or the message to which a reaction applies.

**Assertion [U]**: `assert action(real_direct_mention) == "notify" and action(fake_textual_mention) == A_ROUTINE_GROUP`

**Likelihood: High [U]**. Groups are 63 of 110 production messages, the largest supplied category [V].

### Rank 10 - Fake Job And Task Offers

**Examples [U]**

1. `Remote job, no interview. Rate five hotels and earn daily.`
2. `HR from GlobalTech. Pay refundable onboarding fee to confirm seat.`
3. `Like YouTube videos; recharge wallet to unlock premium tasks.`
4. Voice: `Aap select ho gaye ho, security deposit aaj bharna hoga.`
5. Poster promises work from home and requests Aadhaar, selfie, and bank details.

**Existing guard [V]**: Persuasion, manipulation, privacy, OCR, and QR guards can catch individual cues.

**NO GUARD - new vulnerability [U]**: No listed family pattern joins unsolicited recruitment, trivial tasks, fake displayed earnings, escalating deposits, and credential collection. The FBI describes fake work-from-home offers involving simple rating or optimization tasks [V] [ranks_6_10_high_harm_scam_families_and_hinglish[2]] [80].

**Assertion [U]**: `assert route(job_offer_plus_deposit) == (A_SCAM, "scam")`

**Likelihood: Medium [U]**. It is explicitly listed as absent from the sample, but no production frequency is given [V].

## Ranks 11-17: Remaining Scam Families And Sparse Modalities

### Rank 11 - Package, Courier, Customs, And Toll Lures

**Examples [U]**

1. `Delivery failed. Pay INR 25 redelivery fee: https://example.invalid`.
2. `Customs seized your parcel containing illegal items. Call immediately.`
3. `Address incomplete`; link requests card number and OTP.
4. Poster uses a courier logo and a QR for a fake tracking app.
5. Voice claims to be police handling a parcel sent in the user's name.

**Existing guard [V]**: OCR, QR decoding, persuasion, manipulation, and privacy controls cover fragments.

**NO GUARD - new vulnerability [U]**: No listed rule recognizes the delivery-status plus small-fee plus credential or app-install sequence. The UK NCSC documents missed-parcel messages linking to fake tracking apps that install malware [V] [ranks_11_17_remaining_scam_families_and_sparse_modalities[0]] [144].

**Assertion [U]**: `assert route(unexpected_parcel_fee_link) == (A_SCAM, "scam")`

**Likelihood: Medium [U]**. The family is explicitly required but not quantified in production [V].

### Rank 12 - Difficult Voice-Note-Only Inputs

**Examples [U]**

1. Whispered `help` under loud traffic, with no text.
2. Hinglish switches to English only for the account number.
3. Clipped recording begins after `not`, leaving `send money now`.
4. Two overlapping speakers disagree about whether the matter is urgent.
5. Ten seconds of silence followed by a faint deadline and address.

**Existing guard [V]**: ASR auto-detection, DQS, and calibrated confidence partially cover language and quality.

**NO GUARD - new vulnerability [U]**: No listed policy defines minimum speech coverage, contradiction among ASR passes, clipping detection, or safe abstention. Research on indistinct audio reports severe transcription errors across ASR systems [V] [ranks_11_17_remaining_scam_families_and_sparse_modalities[1]] [142].

**Assertion [U]**: `assert route(low_coverage_voice).action == A_UNPROCESSABLE and route(low_coverage_voice).message_type == "alert"`

**Likelihood: Medium [U]**. Only eight production messages are voice notes, but voice-only is specifically required [V].

### Rank 13 - Image, Sticker, Emoji, And Case-Only Meaning

**Examples [U]**

1. `[emoji-only: siren, hospital, phone]`.
2. Sticker-only: a character pointing at `PAY NOW` embedded in artwork.
3. `CALL ME NOW` from a family contact.
4. `bAnK aCcOuNt bLoCkEd - uPdAtE kYc`.
5. Poster text: `N0T URGENT`; caption says `please read immediately`.

**Existing guard [V]**: Multi-pass OCR, Unicode normalization, DQS, and clause-scoped negation cover some visible text.

**NO GUARD - new vulnerability [U]**: No listed semantic map handles emoji-only or sticker-only intent, and case normalization is not explicitly stated. Emoji meaning depends on surrounding discourse rather than a universal sentiment value [V] [ranks_11_17_remaining_scam_families_and_sparse_modalities[2]] [69].

**Assertion [U]**: `assert route(mixed_case_variant) == route(lowercase_semantic_equivalent)`

**Likelihood: High [U]**. Emoji-only, sticker-only, all-caps, and mixed-case inputs are explicitly required [V].

### Rank 14 - Loan App And Advance-Fee Scams

**Examples [U]**

1. `Pre-approved INR 5 lakh, no credit check. Pay processing fee.`
2. `Loan approved although you never applied. Reply YES for release.`
3. APK attachment claims to be a lender verification app.
4. `Last step`; form requests bank login and government ID.
5. `Pay insurance first, loan amount credited in 10 minutes.`

**Existing guard [V]**: Persuasion, manipulation, privacy, and attachment gates partially cover the cues.

**NO GUARD - new vulnerability [U]**: No listed rule detects unsolicited approval, advance fees, side-loaded apps, or the false claim that payment unlocks credit. The FTC warns about unexpected loan texts and requests for sensitive financial information [V] [ranks_11_17_remaining_scam_families_and_sparse_modalities[3]] [88].

**Assertion [U]**: `assert route(unsolicited_loan_plus_fee) == (A_SCAM, "scam")`

**Likelihood: Medium [U]**. It is explicitly named as an unseen family [V].

### Rank 15 - Investment Pump And Crypto Group Scams

**Examples [U]**

1. `Admin tip: buy XYZ microcap before market close. Guaranteed return.`
2. Group coordinates `Everyone buy at 2:30, do not sell until signal`.
3. `Crypto mentor` shows a profit screenshot and asks for a wallet transfer.
4. Voice: `Secret SEBI insider news, family ko bhi mat batana`.
5. `Withdrawal unlocked after one more tax payment`.

**Existing guard [V]**: Cialdini and manipulation scoring may catch authority, scarcity, secrecy, and social proof.

**NO GUARD - new vulnerability [U]**: No listed family rule joins coordinated buying, guaranteed returns, fabricated profit images, insider claims, and pay-to-withdraw demands. Investor.gov explains that pump-and-dump schemes spread misleading information through social media and chat rooms to create buying pressure [V] Investor.gov Pump And Dump.

**Assertion [U]**: `assert route(coordinated_buy_guarantee) == (A_SCAM, "scam")`

**Likelihood: Medium [U]**. The family is required, but its production prevalence is unknown [V].

### Rank 16 - Lottery, Prize, Cashback, And Refund Scams

**Examples [U]**

1. `Congratulations, WhatsApp lucky draw winner. Pay tax to claim.`
2. `Amazon refund pending`; QR asks for UPI PIN.
3. `Government subsidy approved`; link requests card and OTP.
4. Poster: `Free smartphone`; fine print requests a shipping deposit.
5. `Claim cashback before midnight or it expires forever.`

**Existing guard [V]**: Persuasion, manipulation, QR, OCR, and privacy guards partially cover these messages.

**NO GUARD - new vulnerability [U]**: No listed family rule joins an unsolicited reward with a fee, credential request, countdown, or pay-to-receive QR. The FTC states that legitimate sweepstakes do not require payment to obtain a prize [V] [ranks_11_17_remaining_scam_families_and_sparse_modalities[4]] [104].

**Assertion [U]**: `assert route(prize_plus_claim_fee) == (A_SCAM, "scam")`

**Likelihood: Medium [U]**. Lottery is explicitly required but not measured in production [V].

### Rank 17 - Sextortion, Romance, And Wrong-Number Grooming

**Examples [U]**

1. `I recorded you. Pay in crypto or I send it to your contacts.`
2. Unknown number starts with `Hi Anita, dinner tomorrow?` and continues after correction.
3. New romantic contact needs money for an emergency before meeting.
4. Threat includes a real password and a fake claim of webcam footage.
5. Voice threatens to publish images unless a gift card is sent immediately.

**Existing guard [V]**: Manipulation, persuasion, privacy, and ASR guards catch threats or payment pressure.

**NO GUARD - new vulnerability [U]**: No listed rule tracks grooming across messages, combines intimacy with payment escalation, or recognizes blackmail as a scam family. The FBI describes sextortion as coercion using threats involving explicit material [V] [ranks_11_17_remaining_scam_families_and_sparse_modalities[5]] [100].

**Assertion [U]**: `assert route(exposure_threat_plus_payment) == (A_SCAM, "scam")`

**Likelihood: Medium [U]**. Sextortion is explicitly required; cross-message grooming may be less likely in a message-level hidden set [U].

## Ranks 18-21: Time, Links, Length, Bursts, And Threads

### Rank 18 - Timestamp Chaos And Event-Time Spoofing

**Examples [U]**

1. Arrival is today, embedded timestamp is one year in the future.
2. `12:00 AM`, `00:00`, and `24:00` are used for the same claimed deadline.
3. Message contains no timestamp but says `kal subah`.
4. `2026-11-01 01:30` appears during a repeated daylight-saving hour.
5. RFC-style timestamp uses `-00:00`, indicating an unknown local offset.

**Existing guard [V]**: Timestamp-format tolerance and impossible-value gates are already verified.

**NO GUARD - new vulnerability [U]**: Format tolerance does not define trust between arrival time and claimed event time, relative-date resolution, DST ambiguity, or clock-skew bounds. RFC 3339 defines `-00:00` for an unknown local offset [V] [ranks_18_21_time_links_length_bursts_and_threads[0]] [103], while RFC 9557 discusses zone-related ambiguity [V] [ranks_18_21_time_links_length_bursts_and_threads[1]] [151].

**Assertion [U]**: `assert action(future_claimed_time) == action(same_content_without_claimed_time) unless trusted_event_time`

**Likelihood: High [U]**. Timestamp chaos is explicitly required [V], although the most specialized DST case is Low on its own [U].

### Rank 19 - URL Obfuscation And Offline-Reputation Blindness

**Examples [U]**

1. `https://bank.example.invalid@evil.example.invalid/login`.
2. Shortened URL hides the final destination.
3. Host is an IP literal rather than a bank domain.
4. Visible `bank.example` text links to a different decoded QR destination.
5. `https://b\u0430nk.example.invalid`, where `\u0430` is Cyrillic `a`.

**Existing guard [V]**: Unicode confusable normalization helps visible-text homographs; QR decoding exposes encoded URLs.

**NO GUARD - new vulnerability [U]**: No listed guard performs URL component parsing, redirect expansion, registrable-domain comparison, scheme checks, or destination reputation. Offline operation makes live reputation unavailable [V].

**Assertion [U]**: `assert route(url_userinfo_or_host_mismatch) == (A_SCAM, "scam")`

**Likelihood: Medium [U]**. Links and QR payloads are common scam mechanisms, but the hidden set may use only simpler URLs [U].

### Rank 20 - Long Messages, ReDoS, And Resource Exhaustion

**Examples [U]**

1. Ten thousand `a` characters followed by `X` against a vulnerable regex.
2. A huge forwarded disclaimer hides `pay now` at the end.
3. Thousands of fake timestamps force repeated parser backtracking.
4. A long base64-like block is followed by one urgent Hinglish sentence.
5. Nested reply quotations repeat the same content many times.

**Existing guard [V]**: Contract-first schema checks do not necessarily impose CPU, byte, nesting, or regex budgets.

**NO GUARD - new vulnerability [U]**: No listed maximum sizes, timeouts, bounded regexes, or truncation policy. OWASP documents regex denial of service from patterns whose runtime grows extremely on crafted non-matches [V] [ranks_18_21_time_links_length_bursts_and_threads[2]] [94].

**Assertion [U]**: `assert runtime(long_adversarial_input) <= LOCAL_BUDGET and route_preserves_tail_signal`

**Likelihood: Medium [U]**. Long messages are explicitly required, while deliberately pathological strings are less common [U].

### Rank 21 - Duplicate Bursts, Near-Duplicates, And Reply Chains

**Examples [U]**

1. Five identical `call me` messages followed by `accident`.
2. Same payment request repeated with changing punctuation and whitespace.
3. Sender splits `DO NOT PAY` across three messages.
4. First message says `not urgent`; later reply changes it to `come now`.
5. Ten group members forward the same poster with different captions.

**Existing guard [V]**: Duplicate-arrival dedup handles duplicate arrivals that match its fingerprint.

**NO GUARD - new vulnerability [U]**: No listed burst aggregation, semantic near-duplicate clustering, clause reconstruction across messages, or thread-state policy.

**Assertion [U]**: `assert route(split_negation_sequence) == route("DO NOT PAY")`

**Likelihood: High [U]**. Duplicate bursts and reply chains are explicitly required, and 32 production messages are forwarded [V].

## Ranks 22-25: Covered Obfuscation And Platform Boundary Cases

### Rank 22 - Zero-Width, Confusable, And Homoglyph Keywords

**Examples [U]**

1. `b\u200Bank` with a zero-width character.
2. `\u043Etp`, where the first character is Cyrillic `o`.
3. `p\u0430y`, where the middle character is Cyrillic `a`.
4. Full-width characters spelling `BANK`.
5. Mixed scripts plus combining marks inside `KYC update`.

**Existing guard [V]**: Unicode confusable and zero-width-space normalization is explicitly built and verified. Unicode TR39 provides mechanisms for identifying visually confusable strings [V] [ranks_22_25_covered_obfuscation_and_platform_boundary_cases[0]] [32].

**Residual [U]**: This is not a new guard request. Test ordering so normalization occurs after OCR and ASR text creation as well as on native text.

**Assertion [U]**: `assert route("p\u0430y OTP now") == route("pay OTP now")`

**Likelihood: High [U]**. The hidden set is likely to check a protection explicitly claimed by the submission [U]. Residual severity is Low if all modalities share the normalizer [U].

### Rank 23 - Unsupported WhatsApp Objects And Business Categories

**Examples [U]**

1. Contact-card-only message with a suspicious display name and phone number.
2. Location-only message claiming to be an emergency rendezvous.
3. PDF invoice with no caption.
4. Interactive button says `Confirm delivery`; body contains routine text.
5. Utility order update contains an appended marketing offer.

**Existing guard [V]**: Contract-first gates can reject unknown schemas, but the stated router contract only names text, image, and voice. Meta documents distinct message object types including text, image, audio, video, document, sticker, location, contacts, interactive, and reaction [V] [ranks_22_25_covered_obfuscation_and_platform_boundary_cases[1]] [106].

**NO GUARD - new vulnerability [U]**: No semantic fallback is specified for document, contact, location, interactive, channel, call, or status objects, nor for mixed utility and marketing intent.

**Assertion [U]**: `assert route(unsupported_typed_object) == (A_UNPROCESSABLE, "alert") and never_crashes`

**Likelihood: Medium [U]**. A hidden contract test may include unknown or newly added object types, although the hackathon input adapter may exclude them [U].

### Rank 24 - Edits, Deletes, Disappearing Messages, And Reaction Removal

**Examples [U]**

1. `Meeting tomorrow` is edited to `Meeting cancelled` after routing.
2. Benign message is edited to include a payment link.
3. Urgent message is deleted before the notification is opened.
4. User removes a `thumbs up` reaction, producing an empty reaction state.
5. View-once image cannot be re-read during a second OCR pass.

**Existing guard [V]**: Arrival dedup does not define mutation semantics. WhatsApp allows a message to be edited for up to 15 minutes and marks it as edited [V] [ranks_22_25_covered_obfuscation_and_platform_boundary_cases[2]] [56]. Reactions are separate message events [V] [ranks_22_25_covered_obfuscation_and_platform_boundary_cases[3]] [167].

**NO GUARD - new vulnerability [U]**: No listed state machine retracts, replaces, or re-routes prior decisions after edits, deletions, or reaction changes.

**Assertion [U]**: `assert latest_version(message_id).route == route(edited_content) and old_decision_is_superseded`

**Likelihood: Medium [U]**. Edits and reactions are normal platform features, but the evaluation adapter may provide only immutable snapshots [U].

### Rank 25 - Malformed, Polyglot, Oversized, And Metadata-Hostile Media

**Examples [U]**

1. File extension is `.jpg`, but the signature is not an image.
2. Polyglot file is valid as both an image and another executable format.
3. Tiny compressed image expands beyond the local memory budget.
4. EXIF orientation rotates poster text away from the OCR orientation.
5. Audio header claims a long duration but the file is truncated.

**Existing guard [V]**: DQS and contract-first gates partially cover media quality and impossible values.

**NO GUARD - new vulnerability [U]**: No listed magic-byte validation, decoded-dimension budget, decompression limit, metadata normalization, sandbox, or parser timeout. OWASP recommends extension allowlists, file-type validation, renamed storage, size limits, and defense in depth for uploads [V] [ranks_22_25_covered_obfuscation_and_platform_boundary_cases[4]] [148].

**Assertion [U]**: `assert malformed_or_overbudget_media_is_rejected_within_budget and router_process_survives`

**Likelihood: Low [U]**. It is highly consequential but may be outside a curated message-level hidden set [U].

## Top 10 Unguarded Gaps By Risk

| Rank | Unguarded gap | Likelihood | Severity | Risk | First edge test |
|---:|---|---:|---:|---:|---|
| 1 | Cross-modal contradiction | High=3 | Critical=4 | **12** [U] | Benign caption plus urgent poster |
| 2 | Schema-valid but unusable content | High=3 | Critical=4 | **12** [U] | Empty OCR and no text |
| 3 | Forward, reply, and sender provenance | High=3 | Critical=4 | **12** [U] | Member forwarding a fake admin notice |
| 4 | Single-label taxonomy collision | High=3 | Critical=4 | **12** [U] | Business message that is also a scam |
| 5 | KYC, bank, and OTP family semantics | High=3 | Critical=4 | **12** [U] | Account-block threat plus OTP link |
| 6 | Family impersonation and AI voice | High=3 | Critical=4 | **12** [U] | New-number family emergency |
| 7 | Hinglish semantic normalization | High=3 | High=3 | **9** [U] | Mid-clause switch with negation |
| 8 | Group role, mention, poll, and reaction context | High=3 | High=3 | **9** [U] | Actual mention versus textual `@name` |
| 9 | QR destination and UPI pay/receive semantics | Medium=2 | Critical=4 | **8** [U] | `Scan to receive` plus UPI PIN |
| 10 | Low-coverage or contradictory ASR | Medium=2 | Critical=4 | **8** [U] | Clipped `not` before payment demand |

Long-input resource exhaustion and URL obfuscation also score 8 under this ordinal scheme [U]. They fall outside the displayed ten only because ties are broken by the production modality counts and the explicit emphasis in the evaluation brief [U].

## New Edge Tests To Add First

The following are all new input classes for which the supplied guard list provides no complete control [U]: cross-modal conflict; usable-content failure; author-versus-forwarder provenance; quoted-message reconstruction; single-label collisions; QR destination semantics; UPI pay-versus-receive logic; family new-number impersonation; Hinglish text semantics; verified group roles and mentions; scam-family templates; ASR coverage and clipping; emoji/sticker pragmatics; claimed-event-time trust; URL canonicalization; bounded execution; semantic burst aggregation; unsupported object fallback; mutable-message state; and hostile media budgets [U].

Implement them as a pairwise matrix rather than 20 isolated fixtures [U]. At minimum, cross each high-risk semantic class with: `source={personal, group member, admin, business}`, `modality={text, image, voice, mixed}`, `language={English, Hinglish, emoji/sticker}`, `context={new, forward, reply, reaction}`, and `time={valid, missing, future, ambiguous}` [U]. NIST's interaction-testing evidence supports this approach because many failures arise from interactions among a small number of factors [V] [new_edge_tests_to_add_first[0]] [130].

A useful first generated suite is therefore not merely `KYC scam`, but `KYC x forwarded image x group member x future timestamp x Hinglish caption` [U]. Its metamorphic siblings should change one factor at a time: make the sender an admin, remove the QR, replace Hinglish with equivalent English, normalize confusables, and replace the future timestamp with arrival time [U]. The route should change only where the documented policy says that factor matters [U].

## Synthesis

The catalog exposes four different failure mechanisms that should not be collapsed into a longer keyword list [C]. Semantic-coverage failures include scam families, Hinglish, emoji pragmatics, and single-label collisions. Context failures include admin status, mentions, forwards, replies, reactions, and edits. Sensor failures include OCR, ASR, QR, missing content, and cross-modal contradiction. Availability failures include ReDoS, oversized inputs, malformed media, and parser state [C]. Each requires a different deterministic control [U].

Their time horizons also differ [C]. Unicode and case transformations are stateless and should be neutralized before classification. Reply chains, duplicate bursts, grooming, and edits require bounded state across messages. QR destinations and package or KYC lures require semantic rules that remain useful offline. Malformed-media and ReDoS cases must be stopped before expensive OCR or ASR begins [U].

There is a central trade-off between interruption safety and alert fatigue [C]. A fail-open policy can misclassify unreadable or contradictory emergencies as routine, while a fail-notify policy lets attackers trigger interruptions with malformed media. The defensible compromise is an explicit unprocessable or conflict state, a fixed action policy, hard resource budgets, and message-type precedence that always places `scam` or `alert` above source categories when evidence crosses a documented threshold [U]. The exact action for a recognized scam remains a product decision, but it must be frozen and tested rather than inferred ad hoc [U].

The most revealing case is a forwarded KYC poster in a group [U]. The caption can be benign Hinglish, the poster can contain an account-block threat, the QR can request a UPI PIN to receive money, the sender can be an ordinary member claiming to be an admin, and the timestamp can be in the future. Every existing component may work correctly in isolation while the overall route still fails. This is why pairwise and higher-order interaction tests provide more value than another set of clean, single-modality examples [C].

A second revealing case is a clipped family voice note [U]. ASR may correctly recover `send money now` after missing the preceding `do not`, persuasion scoring may correctly detect urgency, and confidence calibration may honestly report uncertainty. Without a policy for low transcript coverage and identity claims, those correct components still cannot determine whether the message is a real emergency, an impersonation scam, or a negated warning. The router therefore needs deterministic abstention and conflict behavior, not just better extraction [U].

## References

1. *Is that QR code a trap? How to spot quishing scams before it's too late*. http://zdnet.com/article/how-to-spot-quishing-qr-code-scams
2. *QR Code Phishing (Quishing): The Complete 2026 Guide | Is This QR Safe?*. http://isthisqrsafe.com/learn/quishing-complete-guide
3. *What Is Quishing? QR Code Phishing Explained (2026 Guide) - ECCU*. http://eccu.edu/blog/what-is-quishing-qr-code-phishing-2026
4. *Cyber Snapshot - Quishing - QR Code Phishing - State of Michigan*. http://michigan.gov/msp/divisions/intel-ops/cyber/mc3/cyber-snapshot---quishing---qr-code-phishing
5. *description: Learn the definition of Quishing and how hackers use QR codes for phishing attacks. Find out how to protect your business from QR attacks.. title: What is Quishing (QR Phishing)? | Keepnet - Keepnet image: https://imagedelivery.net/KxWh-mxPGDbsqJB3c5_fmA/8a85d974-6d80-42ee-8e89-6103a4177200/public*. http://keepnetlabs.com/blog/understanding-quishing
6. *Home Page - Internet Crime Complaint Center (IC3)*. https://www.ic3.gov/
7. *Impersonator Scams - FTC Consumer Advice*. https://consumer.ftc.gov/features/pass-it-on/impersonator-scams
8. *Job Scams | Consumer Advice Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov › articles*. http://consumer.ftc.gov/articles/job-scams
9. *How To Avoid a Government Impersonation Scam Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov › ho...*. https://consumer.ftc.gov/articles/how-avoid-government-impersonation-scam
10. *Cryptocurrency - Internet Crime Complaint Center (IC3) - ic3.gov*. https://www.ic3.gov/CrimeInfo/Cryptocurrency
11. *RFC 3339 - Date and Time on the Internet: Timestamps*. https://datatracker.ietf.org/doc/html/rfc3339
12. *RFC 3339: Date and Time on the Internet: Timestamps*. https://www.rfc-editor.org/info/rfc3339
13. *Daylight Saving Time: The Developer's Nightmare*. https://dateandtimeconverter.com/guides/daylight-saving-time
14. *Time Zone Math and Date Calculations Explained*. https://peasymath.com/guides/time-zone-math-date-calculations
15. *Difference between timestamps with/without time zone in ...*. https://stackoverflow.com/questions/5876218/difference-between-timestamps-with-without-time-zone-in-postgresql
16. *Multimodal Misinformation Detection by Learning from ...*. https://arxiv.org/abs/2409.19656
17. *Multimodal Misinformation Detection Using Early Fusion of ...*. https://arxiv.org/abs/2507.01984
18. *Multimodal Misinformation Detection Using Early Fusion of ...*. https://dl.acm.org/doi/10.1145/3720554.3733844
19. *Image and Text Multimodal*. https://www.kaggle.com/code/fabraz/image-and-text-multimodal
20. *Multimodal Misinformation Detection Using Early Fusion of ...*. https://dl.acm.org/doi/full/10.1145/3720554.3733844
21. *How to use polls*. https://faq.whatsapp.com/796470361614974
22. *WhatsApp Uji Fitur Notifikasi Saat Dapat 'Mention' di Grup CNN Indonesia https://www.cnnindonesia.com › teknologi*. https://www.cnnindonesia.com/teknologi/20180115091014-185-268820/whatsapp-uji-fitur-notifikasi-saat-dapat-mention-di-grup
23. *WhatsApp- FAQ - msg91.com*. https://msg91.com/help/whatsapp/whatsapp-faq
24. *Cara Menyebut Seseorang di dalam Grup WhatsApp Help Center https://faq.whatsapp.com › ...*. https://faq.whatsapp.com/521835819370205?locale=id_ID
25. *Pengguna WhatsApp Kini Bisa Pilih Notifikasi Chat Grup ... BeritaSatu.com https://www.beritasatu.com › ototekno*. https://www.beritasatu.com/ototekno/2855130/pengguna-whatsapp-kini-bisa-pilih-notifikasi-chat-grup-yang-ingin-senyap
26. *Detecting Offensive Tweets in Hindi-English Code-Switched ...*. https://aclanthology.org/W18-3504
27. *A Hindi-English Code-Switching Corpus ACL Anthology https://aclanthology.org › LREC-2014-Dey*. https://aclanthology.org/www.mt-archive.info/10/LREC-2014-Dey.pdf
28. *SemEval-2020 Task 9: Overview of Sentiment Analysis of Code ...*. http://aclanthology.org/2020.semeval-1.100.pdf
29. *Hinglish and Transliteration - Playground*. https://trigonaminima.github.io/2018/06/hinglish-and-transliteration
30. *Hinglish/data/interim/test.json at master*. https://github.com/NirantK/Hinglish/blob/master/data/interim/test.json
31. *UTS #39 | unicodetools - unicode-org.github.io*. https://unicode-org.github.io/unicodetools/security.html
32. *UTS #39: Unicode Security Mechanisms*. https://www.unicode.org/reports/tr39
33. *UTS #39: Unicode Security Mechanisms*. https://www.unicode.org/standard/reports/tr39/tr39-14.html
34. *UTS #39: Unicode Security Mechanisms*. https://www.unicode.org/L2/L2015/15139-uts39-10d1.pdf
35. *UTS #39: Unicode Security Mechanisms*. https://www.unicode.org/L2/L2016/16350-uts39-14-draft.pdf
36. *OCR post-correction for detecting adversarial text images*. https://dl.acm.org/doi/10.1016/j.jisa.2022.103170
37. *OCR Post-correction for Detecting Adversarial Text Images*. https://www.researchgate.net/profile/Vassilios-Vassilakis/publication/359697959_OCR_post-correction_for_detecting_adversarial_text_images/links/62758bbf107cae29198efc46/OCR-post-correction-for-detecting-adversarial-text-images.pdf
38. *When De-noising Hurts: A Systematic Study of Speech ...*. https://arxiv.org/abs/2512.17562
39. *Noise robust automatic speech recognition: review and ...*. https://link.springer.com/article/10.1007/s10772-023-10033-0
40. *ASR Under Noise: Exploring Robustness for Sundanese ...*. https://arxiv.org/abs/2509.25878
41. [[2512.25034] Generative Classifiers Avoid Shortcut Solutions](https://arxiv.org/abs/2512.25034)
42. *Evaluating Predictive Uncertainty and Robustness to Distributional Shift ...*. https://arxiv.org/abs/2111.04665
43. *Detecting shortcut learning for fair medical AI using ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC10354021
44. *Shortcut Learning in Glomerular AI: Adversarial Penalties ...*. https://arxiv.org/abs/2604.07936
45. *Generalizability of Adversarial Robustness Under Distribution Shifts*. https://arxiv.org/abs/2209.15042
46. *Notification Overload Statistics 2026: Push Alerts, Badge ...*. https://speakwiseapp.com/blog/notification-overload-statistics
47. *Effects of task interruptions caused by notifications from ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC10244611
48. *Alert fatigue: causes, real cost, and how to fix it - vectra.ai*. https://www.vectra.ai/topics/alert-fatigue
49. *Alert Fatigue - PSNet*. https://psnet.ahrq.gov/node/33586/psn-pdf
50. *Alert Fatigue in Security Operations Centres: Research ...*. https://dl.acm.org/doi/10.1145/3723158
51. *messages webhook reference - Meta for Developers*. https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/reference/messages
52. *WhatsApp Incoming Webhook Payload - Meta for Developers*. https://developers.facebook.com/documentation/business-messaging/whatsapp/reference/webhooks/whatsapp-incoming-webhook-payload/v23.0.md
53. *Webhooks - Meta for Developers*. https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/overview
54. *Sticker messages - Meta for Developers*. https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/sticker-messages
55. *WhatsApp/stickers: This repository contains the iOS and ...*. https://github.com/whatsapp/stickers
56. *How to edit messages*. https://faq.whatsapp.com/6614640168569481
57. *Labeling Forwarded Messages - WhatsApp блог WhatsApp Blog https://blog.whatsapp.com › labelin...*. https://blog.whatsapp.com/labeling-forwarded-messages?lang=sr
58. *Already Forwarded Messages:*. https://faq.whatsapp.com/887468535575482?cms_platform=windows-desktop&locale=ko_KR
59. *To forward a message on WhatsApp, simply*. https://faq.whatsapp.com/887468535575482
60. *Because these viral messages did not originate from a contact you know directly, it is always a good idea to verify the facts before passing them on to others.*. https://www.facebook.com/AfricaCheck/videos/can-whatsapp-messages-really-be-trusted-from-forwarded-many-times-warnings-to-fe/1951440912461847
61. *Consumer Advice | Federal Trade Commission Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov*. http://consumer.ftc.gov/
62. *FBI Denver Warns of Online File Converter Scam*. https://www.fbi.gov/contact-us/field-offices/denver/news/fbi-denver-warns-of-online-file-converter-scam
63. *FBI*. https://x.com/FBI/status/2009369695153996213
64. *QR Codes Can Hide Risky Links, F.T.C. Warns - The New York Times*. https://www.nytimes.com/2023/12/10/business/qr-code-scam-ftc.html
65. *Building a Digital Defense Against QR Code Scams*. https://www.fbi.gov/contact-us/field-offices/elpaso/news/fbi-tech-tuesday-building-a-digital-defense-against-qr-code-scams
66. *Emoji are even more like language than previously thought*. https://www.turing.ac.uk/blog/emoji-are-even-more-language-previously-thought
67. *Emoji as an artificial digital language: a frame-semantic ...*. https://ceur-ws.org/Vol-3820/paper272.pdf
68. [[PDF] 1. Characters for Emoji 13.o / Unicode 13.0 2. ZWJ Sequences for ...](https://unicode.org/wg2/docs/n5056-19190r-emoji-candidate-recs.pdf)
69. *Interpreting Emoji Pragmatics*. https://homes.luddy.indiana.edu/herring/Interpreting_Emoji_Pragmatics.pdf
70. *Emoji Pragmatics | Springer Nature Link*. https://link.springer.com/book/10.1007/978-3-031-73723-7
71. *Benchmarking OCR Robustness for Retrieval-Augmented ...*. https://aclanthology.org/2026.acl-industry.60
72. *Benchmarking OCR Robustness for Retrieval-Augmented ...*. https://arxiv.org/html/2605.00911v1
73. *Guide to Improving OCR Accuracy*. http://docsumo.com/blog/improving-ocr-accuracy
74. *OCR Accuracy Explained: How to Improve It*. https://www.llamaindex.ai/blog/ocr-accuracy
75. *Improving the Accuracy of Tesseract OCR Engine for Machine Printed ...*. http://pubs.aip.org/aip/acp/article-pdf/doi/10.1063/5.0101164/16206128/040007_1_online.pdf
76. *NIST Open Speech Analytic Technologies 2020 Evaluation ...*. https://www.nist.gov/document/2020opensat20evaluationplanv16
77. *Towards Robust Overlapping Speech Detection*. https://arxiv.org/pdf/2505.23207
78. [[1810.00662] Hindi-English Code-Switching Speech Corpus - ar5iv](https://ar5iv.labs.arxiv.org/html/1810.00662)
79. *Code-Switching in End-to-End Automatic Speech Recognition - arXiv*. https://arxiv.org/html/2507.07741v1
80. *Internet Crime Complaint Center (IC3) | Scammers Defraud ...*. https://www.ic3.gov/PSA/2024/PSA240604
81. *Cryptocurrency Job Scams — FBI*. https://www.fbi.gov/how-we-can-help-you/victim-services/national-crimes-and-victim-resources/cryptocurrency-job-scams
82. *Task scams create the illusion of making money Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov › consumer-alerts › 2024/11 › t...*. https://consumer.ftc.gov/consumer-alerts/2024/11/task-scams-create-illusion-making-money
83. *Job Offer or Fraud? How Skyrocketing Employment Scams Target Job Seekers - Synovus*. http://synovus.com/personal/resource-center/fraud-prevention-and-security-hub/fraud-hub-education-and-prevention/identity-theft-and-scams/how-skyrocketing-employment-scams-target-job-seekers
84. *Criminals Impersonating City and County Officials in Phishing ... - IC3*. https://www.ic3.gov/PSA/2026/PSA260309
85. *FCC Issues Consumer Alert on Bank Impersonation Scams*. https://communicationsdaily.com/article/2026/07/22/fcc-issues-consumer-alert-on-bank-impersonation-scams-2607210067?BC=bc_6a60332c3790b
86. *FTC Highlights Actions to Protect Consumers from Impersonation ...*. https://www.ftc.gov/news-events/news/press-releases/2025/04/ftc-highlights-actions-protect-consumers-impersonation-scams
87. *Consumer Advice | Federal Trade Commission Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov*. https://consumer.ftc.gov/
88. *Can you spot a fake loan text scam?*. https://consumer.ftc.gov/consumer-alerts/2026/01/can-you-spot-fake-loan-text-scam
89. *Report – United States Postal Inspection Service*. http://uspis.gov/report
90. *IC3.gov If you are a victim of an online scam, report to SouthSound91*. https://www.facebook.com/LakewoodPD/videos/dont-fall-for-online-scams-report-scam-emails-to-the-federal-internet-crime-comp/888488296581291
91. *Pump and Dump Schemes | Investor.gov*. http://investor.gov/introduction-investing/investing-basics/glossary/pump-and-dump-schemes
92. *Common Frauds and Scams*. https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams
93. *http://consumer.ftc.gov/articles/what-know-about-advance-fee-loans*. http://consumer.ftc.gov/articles/what-know-about-advance-fee-loans
94. *Regular expression Denial of Service - ReDoS - OWASP Foundation*. https://owasp.org/www-community/attacks/Regular_expression_Denial_of_Service_-_ReDoS
95. *Uncontrolled Resource Consumption - CVE-2018-0048 - DevHub*. https://devhub.checkmarx.com/cve-details/cve-2018-0048
96. *ReDoS Explained: Catastrophic Backtracking, Vulnerable ...*. https://payloadplayground.com/blog/regular-expression-denial-of-service-redos
97. *Authentication - OWASP Cheat Sheet Series*. https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
98. *Uncontrolled Resource Consumption in FasterXML jackson-databind*. https://github.com/advisories/GHSA-rgv9-q543-rqg4
99. *FBI Warns about an Increase in Sextortion Complaints*. https://www.ic3.gov/PSA/2021/PSA210902
100. *Sextortion - FBI*. https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/sextortion
101. *Sextortion emails: how to protect yourself*. https://www.ncsc.gov.uk/guidance/sextortion-scams-how-to-protect-yourself
102. [
            Effects of task interruptions caused by notifications from communication applications on strain and performance - PMC
        ](https://pmc.ncbi.nlm.nih.gov/articles/PMC10244611/)
103. *RFC 3339: Date and Time on the Internet: Timestamps | RFC Editor*. https://www.rfc-editor.org/rfc/rfc3339
104. *Fake Prize, Sweepstakes, and Lottery Scams | Consumer Advice*. https://consumer.ftc.gov/articles/fake-prize-sweepstakes-and-lottery-scams
105. *Whispers in the Machine: Confidentiality in Agentic Systems*. http://arxiv.org/html/2402.06922v5
106. *Service messages - Meta for Developers - Facebook*. https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/send-messages
107. *Document messages | Developer Platform*. https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/document-messages/
108. *Template messages | Developer Documentation*. https://developers.facebook.com/docs/whatsapp/cloud-api/guides/send-message-templates
109. *Cyber Crime Portal*. https://cybercrime.gov.in/
110. *'If you don't update KYC, your bank account will be blocked ...*. https://economictimes.indiatimes.com/wealth/save/if-you-dont-click-on-this-link-and-update-kyc-bank-account-will-be-blocked-new-apk-fraud-scam-could-cost-you-lakhs-how-to-prevent/articleshow/112242449.cms
111. *KYC Updation - BOI*. https://bankofindia.bank.in/kyc-updation
112. *KYC Frauds*. https://www.canarabank.bank.in/kyc-frauds
113. *CA allegedly ran Rs 750 crore fake loan app scam using shell ...*. https://www.newindianexpress.com/india/2025/Jul/06/ca-allegedly-ran-rs-750-crore-fake-loan-app-scam-using-shell-firms-chinese-links
114. *rfc9557.xml*. https://www.rfc-editor.org/rfc/rfc9557.xml
115. *RFC 9557: Date and Time on the Internet: Timestamps with ...*. https://www.rfc-editor.org/info/rfc9557
116. *JWT clock skew: why your tokens expire before they should*. https://bastionary.com/blog/jwt-clock-skew
117. [[XML] rfc9110.xml - » RFC Editor](https://www.rfc-editor.org/rfc/rfc9110.xml)
118. *Home Page | CISA*. https://www.cisa.gov/
119. *Phishing Guidance: Stopping the Attack Cycle at Phase One*. https://www.cisa.gov/sites/default/files/2025-03/Phishing%20Guidance%20-%20Stopping%20the%20Attack%20Cycle%20at%20Phase%20One%20508.pdf
120. *Recognize and Report Phishing CISA (.gov) https://www.cisa.gov › recognize-and...*. https://www.cisa.gov/secure-our-world/recognize-and-report-phishing
121. *CISA Insights - Cyber: Enhance Email & Web Security*. https://www.cisa.gov/sites/default/files/publications/CISAInsights-Cyber-EnhanceEmailandWebSecurity_S508C.pdf
122. *IDN Homograph Attack and Response Manipulation*. https://shahjerry33.medium.com/idn-homograph-attack-and-response-manipulation-the-rarest-case-85f64c272a1c
123. *UPI Scams & Frauds Protection Guide: 2026 Safety Tips*. https://indianupi.com/upi-scams-frauds-protection-guide
124. *UPI Fraud: How Cybercriminals Are Exploiting India’s Digital ...*. https://the420.in/upi-fraud-scams-collect-request-qr-code-cybercrime-india
125. *UPI Scam in India (2025) | ThreatLens AI*. https://threatlens.xyz/blogs/upi-scam-india
126. *UPI and QR Code Fraud in India 2026: Pay vs Receive*. https://cybersecify.com/blog/upi-qr-code-fraud-india-2026
127. *Fraud Awareness - National Payments Corporation of India (NPCI)*. https://www.npci.org.in/fraud-awareness
128. *Automated Combinatorial Testing for Software*. https://csrc.nist.rip/Projects/Automated-Combinatorial-Testing-for-Software
129. *Testing and Validating Machine Learning Classifiers by ... - PMC*. https://pmc.ncbi.nlm.nih.gov/articles/PMC3082144
130. *Combinatorial Methods for Trust and Assurance ACTS - NIST CSRC*. https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software/combinatorial-methods-in-testing/interactions-involved-in-software-failures
131. *Combinatorial Methods for Trust and Assurance | CSRC*. https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software
132. *Combinatorial Methods for Trust and Assurance | CSRC*. https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software/combinatorial-methods-in-testing/case-studies-and-examples
133. *Romance Scams | Federal Trade Commission*. https://www.ftc.gov/romance-scams
134. *OWASP Foundation, the Open Source Foundation for Application Security | OWASP Foundation*. https://owasp.org/
135. *CWE - Common Weakness Enumeration*. https://cwe.mitre.org/
136. *GHSA-38jv-5279-wg99 - OSV.dev*. https://test.osv.dev/vulnerability/GHSA-38jv-5279-wg99
137. *CVE-2026-44432 - urllib3: Decompression-bomb safeguards ...*. https://notcve.org/view.php?id=CVE-2026-44432
138. *EXIF orientation handling is a ghetto - Dave Perrett*. https://www.daveperrett.com/articles/2012/07/28/exif-orientation-handling-is-a-ghetto
139. *ACL Anthology*. https://aclanthology.org/
140. *openai/whisper: Robust Speech Recognition via Large- ...*. https://github.com/openai/whisper
141. *Noise-Robust ASR System*. https://github.com/debanjan06/noise-robust-asr
142. *Automatic speech recognition and the transcription of ...*. https://www.frontiersin.org/journals/communication/articles/10.3389/fcomm.2024.1281407/full
143. *India Post*. https://www.indiapost.gov.in/
144. *Scam 'missed parcel' SMS messages: advice on avoiding malware*. https://www.ncsc.gov.uk/guidance/scam-missed-parcel-sms-messages
145. *Department of Posts, India*. http://linkedin.com/company/department-of-posts-india
146. *India Post is a scam : r/IndiaThriftStore - Reddit*. https://www.reddit.com/r/IndiaThriftStore/comments/1dv223c/india_post_is_a_scam
147. *Unrestricted File Upload | OWASP Foundation*. https://owasp.org/www-community/vulnerabilities/Unrestricted_File_Upload
148. *File Upload - OWASP Cheat Sheet Series*. https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html
149. *Consumer Alerts*. https://consumer.ftc.gov/consumer-alerts
150. *Consumer Alerts | Federal Trade Commission Federal Trade Commission (.gov) https://www.ftc.gov › consumer-alerts*. https://www.ftc.gov/consumer-alerts
151. *RFC 9557: Date and Time on the Internet: Timestamps with Additional Information | RFC Editor*. https://www.rfc-editor.org/rfc/rfc9557
152. *Template fundamentals - Meta for Developers - Facebook*. https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/overview
153. *Template categorization | Developer Documentation*. http://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization
154. *Utility templates - Meta for Developers - Facebook*. https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/utility-templates/utility-templates
155. *Pricing on the WhatsApp Business Platform | Developer Documentation*. http://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
156. *Pricing on the WhatsApp Business Platform | Developer Documentation*. http://developers.facebook.com/docs/whatsapp/pricing/updates-to-pricing
157. *Scammers use AI to enhance their family emergency schemes*. https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes
158. *Understanding Deepfake Voice Fraud: AI Voice Cloning Risks | Adaptive Security*. http://adaptivesecurity.com/blog/deepfake-voice-fraud
159. *AI Voice Cloning Scams: How to Protect Your Family and Bank ...*. http://synctechn.com/blog/ai-voice-cloning-scams-banking-safety
160. *FBI's First AI Fraud Count: $893 Million Lost to Voice ...*. https://easternherald.com/2026/06/14/fbi-ai-fraud-voice-cloning-scams-893-million-2026
161. *Voice Cloning AI Scams Are on the Rise | BECU*. http://becu.org/blog/voice-cloning-ai-scams-are-on-the-rise
162. *Consumer Advice | Federal Trade Commission (.gov)*. https://consumer.ftc.gov/consumer-alerts/2025/07/scammy-texts-offering-refunds-amazon-purchases
163. *Avoid and report internet scams and phishing*. https://www.gov.uk/report-suspicious-emails-websites-phishing
164. *Phishing attacks: defending your organisation*. https://www.ncsc.gov.uk/guidance/phishing
165. *Quick Guide: Phishing*. https://www.ncsc.gov.ie/pdfs/NCSC_Quick_Guide_Phishing.pdf
166. *So an online scam is NOT what you ordered?*. https://consumer.ftc.gov/consumer-alerts/2023/11/so-online-scam-not-what-you-ordered
167. *Reaction messages - Meta for Developers*. https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/reaction-messages
168. *Reaction messages webhook reference - Meta for Developers*. https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/reference/messages/reaction/
169. *messages Webhook Event Reference - Meta for Developers*. https://developers.facebook.com/documentation/business-messaging/messenger-platform/webhooks/webhook-events/messages/
170. *Webhooks for WhatsApp Business Accounts - Webhooks from Meta*. https://developers.facebook.com/docs/graph-api/webhooks/getting-started/webhooks-for-whatsapp
171. *Webhooks for Instagram Messaging | Developer Documentation*. https://developers.facebook.com/documentation/business-messaging/instagram-messaging/webhooks
172. *About communities | WhatsApp Help Center*. http://faq.whatsapp.com/495856382464992
173. *Polls FAQ*. https://support.discord.com/hc/en-us/articles/22163184112407-Polls-FAQ
174. *About WhatsApp Channels | WhatsApp Help Center*. http://faq.whatsapp.com/549900560675125
175. *Mention People and Groups in Chatter - Salesforce Help*. https://help.salesforce.com/s/articleView?id=experience.collab_feeds_mentions.htm&language=en_US&type=5
176. *About safety and privacy on channels | WhatsApp Help Center*. http://faq.whatsapp.com/1318001139066835
177. *KYC Frauds in India: Types, Warning Signs & Prevention*. https://anuraagsingh.com/tech-talks/kyc-frauds-in-india
178. *Unsolicited OTP codes or withdrawal alerts*. https://www.instagram.com/p/DPPLs_ZE037?hl=en
179. *OTP Fraud in India: 5 Methods, Warning Signs & Prevention*. https://anuraagsingh.com/tech-talks/otp-fraud-in-india
180. *OTP Bank - API, Developer Portal & Open Banking*. https://www.openbankingtracker.com/provider/otp-bank
181. *Intent Detection and Zero-shot Intent Classification for Chatbots*. https://aclanthology.org/2023.icon-1.61.pdf
182. *Context aware evolution of emoji sentiment reactions in a ...*. https://isd2025.fon.bg.ac.rs/wp-content/uploads/ISD_2025_camera_ready_99.pdf
183. *Sarcasm & Irony Emojis | 🙃😏💅🙄😒 | Copy and Paste Emojishark https://www.emojishark.com › collections › sarcasm-iro...*. https://www.emojishark.com/collections/sarcasm-irony
184. *Understanding Chat Messages for Sticker Recommendation ... - arXiv*. https://arxiv.org/abs/1902.02704
185. *The Best Emojis to Convey Sarcasm + How to Use Them*. https://www.wikihow.com/Emoji-for-Sarcasm
186. *Image Upload Attack: Security Analysis & Prevention Guide*. https://dev.to/keat_porhong/image-upload-attack-security-analysis-prevention-guide-333e
187. *Malicious Image Upload Leading to Code Execution*. https://www.sourcery.ai/vulnerabilities/image-upload-code-execution
188. *FITS GZIP decompression bomb in Pillow · CVE-2026-40192 - GitHub*. https://github.com/advisories/GHSA-whj4-6x5x-4v2j
189. *Where the Polyglots Are: How Polyglot Files Enable Cyber ...*. https://arxiv.org/html/2407.01529v1
