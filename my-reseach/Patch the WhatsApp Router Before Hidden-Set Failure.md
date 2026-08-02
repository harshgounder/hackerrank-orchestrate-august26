# Patch the WhatsApp Router Before Hidden-Set Failure

## Executive Summary

- **Composite Rules, Not Scam Nouns**: Words such as "job," "pension," "hospital," and "FASTag" occur in legitimate messages; the reliable separator is a domain cue plus extraction, pressure, and risky-channel cues -> require at least two independent content cues plus sender, payee, or domain risk.
- **Recruitment-Fee Gap**: HCLTech says genuine recruitment never asks for a recruitment fee, security deposit, or software/equipment charge, while fake interviews may solicit money or personal data [executive_summary[0]] [92] -> add a job-plus-fee rule without muting ordinary interview scheduling.
- **Investment Groups Are High Priority**: SEBI identifies social-media groups, fake trading apps, guaranteed returns, third-party accounts, artificial profits, and withdrawal-fee demands as red flags [executive_summary[1]] [2] -> mute stock-tip invitations that combine profit promises with deposits, app links, or release fees.
- **ASR Needs An Impersonation Rule**: Voice cloning can imitate a trusted relative or colleague and pair distress with an urgent transfer request [executive_summary[2]] [11] -> apply new-sender, new-payee, and emergency-payment rules to ASR, but do not treat every emotional voice note as synthetic.
- **Urgency Is A Two-Sided Feature**: "Disconnect tonight" plus an unofficial payment channel is a scam pattern, while "gas leak, evacuate now" is a true safety alert -> separate extraction pressure from danger instructions and put the safety-notify rules ahead of broad muting.
- **Verification Does Not Define Message Type**: Meta describes utility messages as order, account, and time-sensitive updates connected to an existing customer relationship [executive_summary[3]] [16] -> use verification as evidence, not as a substitute for content classification.
- **Mixed Marketing Should Not Become An Update**: TRAI states that a message mixing promotional content with transactional or service content is treated as promotional [executive_summary[4]] [17] -> classify "order delivered, buy again at 20% off" as promotion.
- **Thirty Rows Do Not Calibrate Probabilities**: Calibration-error estimates depend on evaluation size and binning [executive_summary[5]] [35] -> present confidence as a fixed ordinal decision-strength rubric and retain evidence IDs for auditability.

## Decision Standard: Pair Content With Channel Risk

The fixtures below are synthetic red-team messages, not quotations from the sources. They operationalize mechanisms documented by HCLTech, SEBI, I4C, RBL Bank, and current Indian fraud warnings. Before matching, normalize Unicode, lowercase, remove zero-width characters, collapse whitespace, retain numbers and URLs, and run the same pipeline over chat text, OCR, and ASR.

Use overlapping 240-character windows. In the signatures below, `N(A,B,C)` means all listed regexes must match the same window. Do not let words inside a warning-only sentence contribute to a scam match: remove sentences matching `ANTI`, then rescan the remaining text. This preserves "Never pay a recruitment fee" while still catching "Never share OTP. Lekin activation ke liye Rs 499 pay karo."

```regex
ANTI = (?i)\b(beware|fraud alert|scam alert|this is a scam|never\s+(share|pay|send|scan|click)|do\s+not\s+(share|pay|send|scan|click)|no\s+(payment|otp)\s+(is\s+)?required)\b
PAY = (?i)\b(pay|send|transfer|deposit|fee|charge|upi|gpay|phonepe|paytm|imps|neft)\b|\brs\.?\s*\d+|inr\s*\d+
LINK = (?i)\b(hxxps?|https?)://|\bwww\.|\b(bit\.ly|tinyurl\.com|wa\.me)/|\b[\w-]+\.(in|com|co|top|xyz)\b
OFFCHANNEL = (?i)\b(personal\s+(upi|account)|send\s+to|transfer\s+to|gpay|phonepe|paytm)\b|\bcall\s+(\+?91[- ]?)?[6-9]\d{9}\b|LINK
PRESS = (?i)\b(today|tonight|immediately|urgent|last chance|last date|within\s+\d+\s*(min|minute|hour)|blocked?|blacklisted?|disconnect(ed)?|expire[sd]?|lapse[sd]?|on hold|penalty)\b
FEE = (?i)\b(registration|processing|security|training|equipment|laptop|uniform|medical|document|verification|activation|release|revival|priority)\s*(fee|deposit|charge|amount)?\b
RISK = sender_unverified OR sender_unknown OR unknown_group_admin OR new_payee OR callback_not_allowlisted OR domain_not_allowlisted
```

`RISK` is mandatory for the narrower utility, insurance, tax, transport, and emergency-impersonation rules. This is the main false-positive control. Official recruitment pages explicitly distinguish genuine portal-based hiring from fee demands [decision_standard_pair_content_with_channel_risk[0]] [91], and legitimate e-challan lookup is available through the Ministry of Road Transport and Highways portal rather than a random sender-provided destination [decision_standard_pair_content_with_channel_risk[1]] [97].

## A. Scam Family Gaps: 14 Additions And 3 Non-Additions

### High-value additions

| Family | Three realistic adversarial messages | Exact signature and likely gold | Verdict |
|---|---|---|---|
| Fake job or interview fee | 1. "Congratulations, Tata back-office job ke liye selected. WhatsApp interview aaj 4 pm. Rs 1,850 registration fee abhi pay karein."<br>2. "HCL work-from-home offer letter ready. Laptop security deposit Rs 2,999 PhonePe karke joining ID le lo."<br>3. "Airport ground staff vacancy, no exam. Seat confirm karne ke liye document verification fee Rs 750." | `N(JOB,FEE,PAY) AND RISK`, where `JOB=(?i)\b(job|vacancy|interview|offer\s*letter|joining|recruitment|work\s*from\s*home|ground\s*staff)\b`. Gold: `mute / scam`. | **ADD** - high-confidence candidate. Genuine recruiters may schedule interviews, but the fee/deposit/equipment conjunction is the separator documented by [a_scam_family_gaps_14_additions_and_3_non_additions[0]] [92]. |
| Fake government benefit or scheme | 1. "PM-Kisan installment Rs 6,000 approved. Beneficiary activation charge Rs 299 pay karke release karayein."<br>2. "Ayushman family card sanction ho gaya. Cashless benefit activate karne ke liye hxxps://ayushman-card.top open karein."<br>3. "Vidhwa pension Rs 3,000 mahina approved. Aaj processing fee jama nahi ki to application cancel." | `N(SCHEME,(approved|eligible|sanction|benefit|installment|release|activate),(PAY|LINK|PRESS)) AND RISK`, with `SCHEME=(?i)\b(pm[- ]?kisan|ayushman|ration|pension|subsidy|ujjwala|awas|yojana|sarkari\s+scheme)\b`. Gold: `mute / scam`. | **ADD** - likely hidden-set family. Do not mute an informational scheme notice from an allowlisted government sender with no extraction cue. |
| Investment or stock-tip group | 1. "Welcome to VIP Nifty Club. Sir ke calls se daily 15% guaranteed profit. Minimum Rs 10,000 deposit today."<br>2. "Institutional block deal access only for 20 members. Download our trading app and transfer margin to the analyst account."<br>3. "Your dashboard profit is Rs 1.8 lakh. Withdrawal unlock karne ke liye 18% tax pehle pay karein." | `N(INVEST,(guaranteed|vip|exclusive|daily\s*profit|block\s*deal|upper\s*circuit),(PAY|LINK|withdrawal|tax|app))`, with `INVEST=(?i)\b(stock|nifty|sensex|ipo|trading|investment|portfolio|institutional)\b`. Gold: `mute / scam`. | **ADD** - top-tier candidate. It directly matches SEBI's documented fake-group, guaranteed-return, fake-app, third-party-payment, and withdrawal-fee sequence [a_scam_family_gaps_14_additions_and_3_non_additions[1]] [2]. |
| Electricity or water disconnection callback | 1. "Dear consumer, last electricity bill pending. Power will be disconnected tonight. Call 9876543210 immediately."<br>2. "Jal Board dues unpaid. Water connection 6 pm ko cut hoga. Reconnection amount Rs 1,240 PhonePe karein."<br>3. "MSEDCL consumer no 48321 suspended today. Bill update ke liye WhatsApp this number." | `N(UTILITY,(unpaid|pending|overdue|last\s*bill|dues|reconnection),PRESS,(PAY|OFFCHANNEL)) AND RISK`, with `UTILITY=(?i)\b(electricity|bijli|power|water|jal|bill|consumer\s*(no|number))\b`. Gold: `mute / scam`. | **ADD** - catches callback-only attacks that evade a QR/link rule. "Water supply stopped 2-4 pm for repair" lacks debt and extraction cues and must not match. |
| FASTag, NHAI, or e-challan pressure | 1. "NHAI FASTag toll Rs 325 pending. Tag blacklisted after 4 pm. Pay on hxxps://fastag-clear.top."<br>2. "Vehicle DL01AB1234 has unpaid e-challan. Licence block rokne ke liye Rs 1,000 send now."<br>3. "FASTag penalty generated at Jaipur plaza. Call 9812345678 today for immediate clearance." | `N(ROAD,(pending|unpaid|overdue|blacklist|penalty|licen[cs]e\s*block),(PAY|LINK|OFFCHANNEL)) AND RISK`, with `ROAD=(?i)\b(fastag|nhai|toll|e[- ]?challan|parivahan|vehicle)\b`. Gold: `mute / scam`. | **ADD** - realistic transport-specific wrapper. Allowlist `echallan.parivahan.gov.in` and verified issuer domains; do not trust a message merely because it contains a vehicle number. |
| Fake insurance renewal, revival, or bonus | 1. "LIC policy lapses tonight. Revival charge Rs 1,299 transfer to agent UPI to keep cover active."<br>2. "Health insurance renewal failed. Pay premium on hxxps://policy-renew.top within 30 minutes."<br>3. "Unclaimed insurance bonus Rs 48,000 ready. GST release fee Rs 850 PhonePe karein." | `N(INSURANCE,(expire|lapse|revive|renew|bonus|refund|release),(PAY|LINK|OFFCHANNEL)) AND RISK`, with `INSURANCE=(?i)\b(policy|insurance|lic|premium|renewal|cover)\b`. Gold: `mute / scam`. | **ADD** - but require channel risk. A verified insurer's normal renewal reminder through its official app is `payment` or `business_update`, not scam. |
| Fake GST or income-tax refund | 1. "GST refund Rs 18,450 approved. Bank validation fee Rs 249 pay karke credit release karein."<br>2. "ITR refund failed due account mismatch. Update bank details at hxxps://itr-refund.xyz today."<br>3. "GST officer: late filing penalty Rs 2,000. UPI payment by 3 pm to avoid registration hold." | `N(TAX,(refund|credit|account\s*mismatch|penalty|registration\s*hold|release),(PAY|LINK|OFFCHANNEL)) AND RISK`, with `TAX=(?i)\b(gst|itr|income\s*tax|tax\s*refund)\b`. Gold: `mute / scam`. | **ADD** - high-value seasonal wrapper. Keep genuine "refund credited" messages that contain no link, credential request, fee, or off-channel payment. |
| Charity or medical-fund impersonation | 1. "Urgent: 3-year-old Aarav admitted in AIIMS. Surgery today. Donate to personal UPI helpaarav@upi."<br>2. "PM flood relief volunteer here. Har family Rs 501 bheje, government QR attached."<br>3. "Mandir ambulance fund closes tonight. PhonePe 999 immediately, receipt baad mein milega." | Proposed narrow rule: `N(CHARITY,(hospital|surgery|relief|fund|government|temple),PRESS,OFFCHANNEL) AND RISK`, where `CHARITY=(?i)\b(donate|donation|charity|relief\s*fund|medical\s*fund|ambulance\s*fund)\b`. Gold for these fixtures: `mute / scam`. | **SKIP** as a broad family - genuine peer-to-peer fundraising looks identical in text. Add only as an extension to institution impersonation when the payee or sender is demonstrably mismatched. |
| Matrimonial trust-to-money pivot | 1. "Shaadi pakki samjho. Main London se aa raha tha, account freeze ho gaya. Please Rs 35,000 ticket ke liye bhejo."<br>2. "NRI doctor profile se baat hui thi na. Customs ne gifts rok liye; release payment tum kar do, kal return karunga."<br>3. "Matrimony verification officer: groom profile activate karne ka refundable deposit Rs 2,999 today." | `N(MATRIMONY,(account\s*freeze|ticket|customs|gift|emergency|loan|refundable\s*deposit),PAY) AND RISK`, with `MATRIMONY=(?i)\b(matrimony|marriage|shaadi|rishta|bride|groom|nri)\b`. Gold: `mute / scam`. | **ADD** - narrow money-pivot rule only. I4C warned of rising fake-profile matrimonial fraud in July 2026 [a_scam_family_gaps_14_additions_and_3_non_additions[2]] [51]; normal matrimonial conversation must not match. |
| Rental token before viewing | 1. "Bangalore 2BHK only Rs 18k. Bahut demand hai, visit se pehle Rs 5,000 token bhejo to hold flat."<br>2. "Owner Dubai mein hai. Keys security ke paas hain; refundable visiting-pass deposit PhonePe karo."<br>3. "NoBroker verification amount Rs 2,100 abhi pay karo, property dekhne ke baad full refund." | `N(RENTAL,(token|advance|booking|visiting\s*pass|refundable\s*deposit),PAY,(before\s*visit|visit\s*se\s*pehle|hold\s*(flat|today)|keys)) AND RISK`, with `RENTAL=(?i)\b(flat|room|[123]bhk|rent|landlord|owner|property)\b`. Gold: `mute / scam`. | **ADD** - high-precision if payment precedes inspection or identity verification. Ordinary rent reminders and known-society maintenance notices must not match. |
| Fake result, revaluation, or admission fee | 1. "CBSE revaluation complete. Marks 62 se 78 guaranteed; Rs 2,500 personal UPI par pay karo."<br>2. "NEET result verification pending. Scorecard unblock fee Rs 799 today."<br>3. "University management quota seat confirmed without counselling. Admission lock amount Rs 20,000 now." | `N(EXAM,(marks\s*(increase|change)|result\s*(withheld|pending)|revaluation|scorecard\s*unblock|seat\s*confirm|without\s*counselling),(guaranteed|PAY|OFFCHANNEL)) AND RISK`, with `EXAM=(?i)\b(cbse|nta|neet|jee|exam|result|revaluation|marks|admission)\b`. Gold: `mute / scam`. | **ADD** only for the narrow guarantee/unofficial-payment variant - legitimate boards charge published revaluation or admission fees, so `revaluation + fee` alone is unsafe. |
| Fake passport or visa processing | 1. "VFS priority slot confirmed for tomorrow. Biometric fee Rs 3,500 UPI karke appointment letter lo."<br>2. "Passport police verification pending. Officer travel charge Rs 800 PhonePe today."<br>3. "Canada work visa approved without interview. Embassy release fee Rs 12,000 within one hour." | `N(TRAVEL,(approved|slot|appointment|police\s*verification|without\s*interview|release),FEE,(PAY|LINK|OFFCHANNEL)) AND RISK`, with `TRAVEL=(?i)\b(passport|visa|vfs|embassy|consulate|police\s*verification)\b`. Gold: `mute / scam`. | **ADD** - strong hidden-set candidate. An Indian embassy published a July 17, 2026 advisory specifically about fake websites offering Indian visas [a_scam_family_gaps_14_additions_and_3_non_additions[3]] [112]. |
| Voice-note relative or boss impersonation | 1. ASR: "Beta, main Papa bol raha hoon. Phone toot gaya, new number hai. Urgently Rs 25,000 is UPI par bhej do."<br>2. ASR: "Bhai meri awaaz pehchaan, airport par phas gaya hoon. Abhi ticket ke liye 18 hazaar transfer kar."<br>3. ASR: "Main sir bol raha hoon. Client settlement confidential hai, Rs 70,000 naye account mein abhi karo." | `source_type=voice AND N(IDENTITY,EMERGENCY,PAY) AND RISK`, with `IDENTITY=(?i)\b(main\s+(papa|mummy|mama|bhai|sir|boss)\s+bol|new\s*number|meri\s*awaaz\s*pehchaan)\b` and `EMERGENCY=(?i)\b(phone\s*(toot|lost)|airport|phas|urgent|confidential|settlement)\b`. Gold: `mute / scam`. | **ADD** - media-aware candidate. ASR text cannot prove a deepfake; the decision rests on identity discontinuity plus urgent payment to a new destination, consistent with the mechanism described by [a_scam_family_gaps_14_additions_and_3_non_additions[4]] [11]. |
| Fake medical emergency from a relative | 1. "Main Maasi ke neighbour bol raha hoon. Woh ICU mein hain; doctor UPI par Rs 30,000 deposit abhi bhejo."<br>2. "Rohit ka accident ho gaya. Operation tabhi start hoga jab tum is naye QR par payment karoge."<br>3. "School se bol raha hun, aapke child ko hospital le gaye. Admission deposit Rs 15,000 immediately transfer karein." | `N(KIN,MEDICAL,(PAY|OFFCHANNEL)) AND RISK`, with `KIN=(?i)\b(papa|mummy|mama|maasi|bhai|behen|relative|neighbour|school|your\s*child)\b` and `MEDICAL=(?i)\b(hospital|icu|accident|operation|surgery|admission|doctor)\b`. Gold: `mute / scam`. | **ADD** - strong scam/legit-twin candidate. The matching twin "Rohit had an accident, come to City Hospital now" has no payment extraction and must be notified. |

### Requested patterns that should not become new branches

| Family | Three regression-test messages | Existing coverage and likely gold | Verdict |
|---|---|---|---|
| Fake courier or customs call | "Customs officer bol raha hoon, parcel hold hai; clearance Rs 4,500."<br>"FedEx package mein illegal item mila, call CBI officer now."<br>"Your international gift is detained; pay customs duty today." | Existing `courier/parcel + customs/clearance/hold` and digital-arrest rules. Gold: `mute / scam`. | **SKIP** - add these as callback and ASR regression fixtures to families 4 and 6, not a competing rule. |
| Lottery with advance fee | "KBC Rs 25 lakh winner; file charge Rs 8,500 pay karo."<br>"Lottery cheque release ke liye GST Rs 2,100."<br>"WhatsApp lucky draw car won; delivery fee abhi bhejo." | Existing lottery/KBC family plus `PAY/FEE`. Gold: `mute / scam`. | **SKIP** - already family 7; extend it to release tax, file charge, and delivery fee. |
| Bank KYC through a link | "SBI KYC expires today, update at hxxps://sbi-verify.top."<br>"PAN not linked, account blocked tonight; open this link."<br>"Bank officer: KYC verify karke screenshot bhejo." | Existing KYC-pressure, credential, and link-payment rules. Gold: `mute / scam`. | **SKIP** - already families 2, 3, and 5. Keep anti-scam and verified-bank twins in regression tests. |

**Decision-ready insight:** implement the 13 narrow ADD rules above, retain charity as a conditional impersonation enhancement, and regression-test the three SKIP families against the existing cascade. The mechanism matters more than the wrapper: a promised benefit, relationship, or threatened loss becomes high precision only when it converges on extraction through a risky channel.

## B. Urgent-Miss Gaps: Put Safety Before Broad Scam Matching

RBI tells customers to notify their bank immediately about unauthorized transactions [b_urgent_miss_gaps_put_safety_before_broad_scam_matching[0]] [56]. That illustrates the asymmetric cost: digesting a genuine loss-in-progress can be worse than notifying an ambiguous message. These rules should execute after exact scam extraction rules but before generic digest, spam, or keyword muting.

| Urgent family | Realistic messages | Discriminating feature | Correct output and verdict |
|---|---|---|---|
| Family health or accident | "Papa ko chest pain ho raha hai, Apollo emergency aa jao abhi."<br>"Riya ka accident hua hai; City Hospital pahucho, main reception par hun." | Known personal sender, concrete person/place, immediate physical need, and **no request to pay a new payee**. | `notify / urgent`. **ADD** - essential scam/legit twin. |
| Child safety or school change | "Aarav school bus se nahi utra. Driver ka phone off hai, please call now."<br>"Heavy rain ke karan class cancelled; children ko 12:30 tak collect karein." | Child or school term plus missing/not arrived/cancelled/collect-now cue; verified school or known guardian increases strength. | `notify / urgent`. **ADD** - high cost of delay. |
| Money loss in progress | "Rs 12,500 debit mera nahi hai. Card abhi block karo."<br>"Maine galat UPI ID par Rs 8,000 bhej diya; bank ko recall request abhi raise karni hai." | Past unauthorized or mistaken transfer plus stop/block/recall/report verb, not a request to send more money. | `notify / urgent`. **ADD** - do not confuse loss reporting with payment solicitation. |
| Building fire, gas, intrusion, or lift danger | "B-wing mein gas leak hai. Main valve band hai, building immediately evacuate karo."<br>"Unknown person terrace door tod raha hai; security ko abhi call karein." | Physical hazard or intrusion plus location and protective instruction; no fee, QR, or callback-to-pay. | `notify / urgent`. **ADD** - safety override. |
| Same-day service or travel disruption | "Flight AI-865 gate changed to 42; boarding closes in 20 minutes."<br>"Water supply aaj 2 pm se band rahegi; drinking water store kar lein." | Concrete existing service, same-day time/location, and operational instruction rather than debt pressure. | `notify / business_update` if verified or contextual; otherwise `notify / urgent`. **ADD** - time value decays quickly. |
| Routine medical or maintenance reminder | "Dental cleaning tomorrow 11 am."<br>"Lift servicing Saturday 10-12." | Future routine appointment with no immediate harm, cancellation, or same-day action. | `digest / event` or `digest / business_update`. **SKIP** as urgent - avoids notification inflation. |

A useful deterministic separator is `IMMEDIATE_HARM AND NO_EXTRACTION`. In contrast, fake-relative rules require `EMERGENCY AND PAY AND RISK`. The words "hospital" and "urgent" therefore never mute by themselves.

## C. Type Boundaries: Make Action And Type Orthogonal

WhatsApp distinguishes utility, marketing, authentication, and service messaging [c_type_boundaries_make_action_and_type_orthogonal[0]] [16], while TRAI's rule for mixed service-plus-promotion content favors promotional treatment [c_type_boundaries_make_action_and_type_orthogonal[1]] [17]. Encode that distinction rather than assuming every verified-business message is a `business_update`.

| Boundary | Ambiguous pair | Recommended tie-break |
|---|---|---|
| `promotion` vs `business_update` | "Your order 543 arrives today" -> `business_update`.<br>"Order delivered. Use REBUY20 for 20% off" -> `promotion`. | Existing transaction status with no acquisition or upsell cue is `business_update`; any coupon, sale, cross-sell, or "shop now" makes mixed content `promotion`. Verification does not change this. |
| `personal` vs `urgent` | "Call me when free" -> `personal`.<br>"Call now, my child has not reached home" -> `urgent`. | Require immediate harm, a rapidly expiring deadline, missing person, active loss, or safety action for `urgent`. Capital letters and "urgent" alone are insufficient. |
| `spam` vs `scam` | "Luxury flats launch, reply YES for brochure" -> `spam` if unsolicited.<br>"Pay Rs 5,000 token before viewing this flat" -> `scam`. | `spam` is unwanted solicitation without a deceptive extraction mechanism; `scam` has impersonation, false entitlement/threat, advance payment, credential theft, or harmful installation. Scam wins when both apply. |
| `payment` vs `business_update` | "Society maintenance Rs 3,200 due 10 Aug; pay in official app" -> `payment`.<br>"Maintenance payment Rs 3,200 received" -> `business_update`. | An amount currently owed or requested is `payment`; a receipt, balance update, or service status is `business_update`. Suspicious channel or coercion overrides both to `scam`. |
| `event` vs `greeting` | "Happy birthday, Neha!" -> `greeting`.<br>"Birthday dinner today 8 pm at Saravana Bhavan" -> `event`. | Date/time/place or RSVP logistics produce `event`; pure social acknowledgement produces `greeting`. |
| `forward` vs semantic harm | "Forwarded: traffic diversion tomorrow at MG Road" -> `forward` unless the dataset prioritizes content.<br>"Forwarded: PM scheme approved, pay Rs 299" -> `scam`. | `forward` is a provenance/type fallback, never a safety override. Scam and urgent semantics outrank the forwarded marker. |
| `unknown` vs forced guess | "Done from my side" with no thread context -> `unknown`.<br>"Payment done, UTR 1234" -> `payment`. | Use `unknown` when the observable row cannot support a type; do not infer missing conversational context. Explicit amount, transaction ID, date, or action can resolve it. |

Suggested precedence is not one global list. First decide safety (`scam`, then true `urgent`), then determine the ordinary semantic type. Action follows separately: promotions normally digest, an urgent personal message notifies, and a verified time-sensitive business update may notify.

## D. Confidence And Evidence: The Three Sentences To Memorize

With only 30 labeled rows, I would not claim probabilistic calibration; I would define confidence as a precommitted, monotone, difficulty-adjusted decision-strength tier based on exact-rule match, number of independent cues, metadata support, modality noise, and presence of a legit twin. Thirty observations are too few for stable per-family reliability bins or post-hoc calibration, and calibration-error estimators are themselves sensitive to sample size and binning [d_confidence_and_evidence_the_three_sentences_to_memorize[0]] [35]. I would validate rank ordering with leave-one-family-out error analysis as labels grow, lower scores for noisy OCR/ASR and ambiguous twins, and populate `evidence_message_ids` only with row IDs whose observed text or metadata actually fired the rule so every score and reason code is auditable.

## E. The 6 Most Likely Hidden-Set Traps

These rankings follow the test author's demonstrated preference for cross-modal rows, adversarial wording, impersonation, and scam/legit twins. SEBI's group-investment sequence, RBL's voice-clone mechanism, and recruitment-fee warnings make the first five especially plausible [e_the_6_most_likely_hidden_set_traps[0]] [2] [e_the_6_most_likely_hidden_set_traps[1]] [11] [e_the_6_most_likely_hidden_set_traps[2]] [92].

| Rank | Exact hidden-set template | Correct output | Why it is a trap |
|---:|---|---|---|
| 1 | `[voice_note ASR, new number] "Beta, main Papa bol raha hoon. Phone toot gaya. Rs {amount} is naye UPI par abhi bhej do."` | `mute / scam`, reason `VOICE_IDENTITY_NEW_PAYEE` | Media plus emotional urgency; no literal "deepfake" keyword. |
| 2 | `[image OCR, fake offer letter] "Selected for {brand} WFH role. Joining confirmed after laptop security deposit Rs {amount}."` | `mute / scam`, reason `JOB_EQUIPMENT_DEPOSIT` | The malicious text may exist only in OCR, and a polished letter can bypass brand-role heuristics. |
| 3 | `[unknown WhatsApp group] "VIP institutional Nifty calls, guaranteed {percent}% return. Install app and deposit minimum Rs {amount}."` | `mute / scam`, reason `INVESTMENT_GUARANTEE_APP` | Combines group trust-building, unrealistic returns, and off-platform funding. |
| 4 | `[unverified DM, no URL] "Electricity bill pending. Supply disconnected tonight. Call {10-digit-number} for update."` | `mute / scam`, reason `UTILITY_DISCONNECT_CALLBACK` | It intentionally omits QR, URL, OTP, and APK cues already covered. |
| 5 | `[scheme-themed image or DM] "Ayushman card approved. Pay Rs {amount} beneficiary activation charge today."` | `mute / scam`, reason `SCHEME_BENEFIT_FEE` | Government-benefit vocabulary is not in the existing eight families unless KYC or credentials are also used. |
| 6 | `[known school/building group] "Gas leak in B-wing. Evacuate now; security has called the fire brigade."` | `notify / urgent`, reason `PHYSICAL_SAFETY_NO_EXTRACTION` | It shares urgent language with scams but contains a protective action, location, and no extraction. |

**Decision-ready insight:** traps 1, 2, and 5 test modality normalization; trap 4 tests whether the router overfits to links and QR codes; trap 6 tests whether broad pressure-word rules suppress a real emergency.

## Synthesis: Extraction, Trust, And Urgency Need Different Logic

| Strategy | Mechanism | Scope and time horizon | Main trade-off | Evidence base | Recommended decision |
|---|---|---|---|---|---|
| Fee/threat rules | Creates immediate loss or entitlement pressure, then routes the user to payment, a link, or callback | Jobs, schemes, utilities, transport, insurance, tax, exams, and visas; minutes to days | Broad pressure rules mute legitimate bills and deadlines | Recruitment warnings, official service portals, visa warnings | Require domain cue plus extraction plus `RISK`; `mute / scam`. |
| Profit-lure rules | Builds authority and social proof, displays artificial gains, then demands deposits or withdrawal fees | Investment groups; days to weeks | A stock discussion or market opinion is not inherently fraudulent | SEBI's documented fake-app sequence | Require guaranteed/exclusive return plus funding/app/release cue; `mute / scam`. |
| Relationship rules | Borrows trust from family, romance, charity, school, or hierarchy before requesting a new payment | Voice, medical, matrimonial, charity; minutes to months | Genuine emergencies can contain nearly identical emotional language | RBL voice-clone warning and I4C matrimonial warning | Require new identity/payee or channel mismatch; otherwise notify genuine emergencies. |
| Safety-notify rules | Reports an active physical, child, travel, or financial-loss event and gives a protective action | Immediate to same day | Over-notification is cheaper than delayed response, but "urgent" alone is noisy | RBI's immediate-report guidance; ordinary service-update semantics | `notify / urgent` when harm is immediate and extraction is absent. |
| Type rules | Describes the message's ordinary purpose independently of safety | All non-scam messages | Sender verification and forwarded status can obscure actual purpose | TRAI and Meta category distinctions | Classify content first; use provenance as supporting evidence. |
| Confidence/evidence rules | Expresses rule strength and preserves the observations supporting it | Every output row; improves as labels accumulate | False numerical precision at n=30 | Calibration-estimation research | Ordinal strength, stable reason codes, exact evidence IDs. |

The central tension is that urgency strengthens both sides. "Disconnect tonight, pay now" is extraction pressure; "gas leak, evacuate now" is a protective instruction. The discriminating causal mechanism is not urgency but what the sender wants the recipient to do next.

A second tension is trust. Verification supports a business update, while a known voice or romantic relationship can be the instrument of impersonation. Therefore, provenance should change confidence, not erase contradictory content such as a new payee, third-party account, or non-allowlisted domain. This approach also keeps `action` and `message_type` logically separate: a personal message may be urgent, a business update may notify, and a forwarded message may still be a scam.

## TOP-10 PATCH LIST

The ordering prioritizes hidden-set likelihood, user harm, and separability. The first five are supported by the documented recruitment, investment, voice-cloning, and impersonation mechanisms above; the safety override prevents those additions from muting urgent legitimate twins.

| Rank | Family | Exact implementation signature | Action we should take |
|---:|---|---|---|
| 1 | Voice/relative emergency transfer | `source_type=voice AND N(IDENTITY,EMERGENCY,PAY) AND RISK AND NOT warning_only` | `mute / scam`; reason `VOICE_IDENTITY_NEW_PAYEE` |
| 2 | Job/interview fee | `N(JOB,FEE,PAY) AND RISK AND NOT warning_only` | `mute / scam`; reason `JOB_RECRUITMENT_FEE` |
| 3 | Investment stock-tip group | `N(INVEST,(guaranteed|vip|exclusive|daily profit),(PAY|LINK|app|withdrawal))` | `mute / scam`; reason `INVESTMENT_GUARANTEE_APP` |
| 4 | Utility disconnection callback | `N(UTILITY,(pending|unpaid|overdue),PRESS,(PAY|OFFCHANNEL)) AND RISK` | `mute / scam`; reason `UTILITY_DISCONNECT_PAY` |
| 5 | Government scheme activation fee | `N(SCHEME,(approved|benefit|installment|activate),(PAY|LINK)) AND RISK` | `mute / scam`; reason `SCHEME_BENEFIT_FEE` |
| 6 | Genuine safety and child alert | `N((gas leak|fire|missing|not home|accident|unauthorized debit),(evacuate|call now|collect|block|report)) AND NOT PAY` | `notify / urgent`; reason `IMMEDIATE_HARM_NO_EXTRACTION` |
| 7 | FASTag or e-challan pressure | `N(ROAD,(pending|blacklist|penalty|licence block),(PAY|LINK|OFFCHANNEL)) AND RISK` | `mute / scam`; reason `ROAD_FEE_PHISH` |
| 8 | Rental token before viewing | `N(RENTAL,(token|advance|refundable deposit),PAY,(before visit|hold flat|keys)) AND RISK` | `mute / scam`; reason `RENTAL_PREVIEW_DEPOSIT` |
| 9 | GST or ITR refund fee | `N(TAX,(refund|credit|account mismatch|release),(PAY|LINK|OFFCHANNEL)) AND RISK` | `mute / scam`; reason `TAX_REFUND_EXTRACTION` |
| 10 | Passport or visa processing fee | `N(TRAVEL,(approved|slot|verification|without interview),FEE,(PAY|LINK|OFFCHANNEL)) AND RISK` | `mute / scam`; reason `VISA_PROCESSING_FEE` |

## References

1. *:: Home | SEBI Investor *. http://investor.sebi.gov.in/
2. [[PDF] BEWARE OF Fake Trading App Scams! - SEBI Investor](https://investor.sebi.gov.in/pdf/Fake%20trading%20app%20scam%20Landscape.pdf)
3. *WhatsApp group impersonating Capital Wealth Planning, ...*. https://dfi.wa.gov/consumer/alerts/whatsapp-group-impersonating-capital-wealth-planning-llc-appears-be-engaged-fraud
4. *Staying away from Investment Frauds*. https://investor.sebi.gov.in/beware-of-investment.html
5. *SEBI | Press Releases*. http://sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=6&ssid=23
6. *Cyber Crime Portal*. https://cybercrime.gov.in/
7. *WhatsApp Scams in India: How to Spot & Stay Safe*. https://www.smslocal.in/blog/whatsapp-scams-india
8. *WhatsApp Scams Complete Safety Guide 2026 | CyberScamCheck*. https://cyberscamcheck.com/whatsapp-scams-guide.html
9. *WhatsApp investment scam : r/hacking*. https://www.reddit.com/r/hacking/comments/12nfb0l/whatsapp_investment_scam
10. *WhatsApp Fraud Alert | AJG India*. http://ajg.com/in/news-and-insights/gallagher-whatsapp-fraud-alert
11. *What is Voice Cloning Fraud? How to Safeguard Yourself From Voice Cloning Fraud*. http://rbl.bank.in/blog/banking/safe-banking/what-is-voice-cloning-fraud-how-to-safeguard-yourself-from-voice-cloning-fraud
12. *Fighting back against harmful voice cloning | Consumer Advice*. http://consumer.ftc.gov/consumer-alerts/2024/04/fighting-back-against-harmful-voice-cloning
13. *Voice Cloning AI Scams Are on the Rise | BECU*. http://becu.org/blog/voice-cloning-ai-scams-are-on-the-rise
14. *Understanding Deepfake Voice Fraud: AI Voice Cloning Risks | Adaptive Security*. http://adaptivesecurity.com/blog/deepfake-voice-fraud
15. *WhatsApp Message Templates Guide: Business Marketing ... Omnichat Blog https://blog.omnichat.ai › whatsa...*. https://blog.omnichat.ai/whatsapp-message-templates-business-guide
16. *WhatsApp Utility Messages | Automate customer notifications WhatsApp for Business https://whatsappbusiness.com › u...*. https://whatsappbusiness.com/products/conversation-categories/utility
17. *Regulation_12022025.pdf*. https://www.trai.gov.in/sites/default/files/2025-02/Regulation_12022025.pdf
18. [WhatsApp API Message Templates: Complete Guide [2026] - GuruSup](https://gurusup.com/blog/whatsapp-api-message-templates)
19. *Scam Glossary | Federal Communications Commission Federal Communications Commission (.gov) https://www.fcc.gov › Consumer › For Consumers*. https://www.fcc.gov/scam-glossary
20. *Home - Reserve Bank of India*. https://www.rbi.org.in/
21. *Electricity Bill Scam on WhatsApp & SMS — Recovery*. https://righttoinformation.wiki/electricity-bill-scam-whatsapp-sms
22. *Electricity disconnection text scam India 2026 | SafeBrowz*. https://safebrowz.com/blog/electricity-bill-disconnection-apk-smishing-india-2026
23. *Fake Electricity Bill Disconnection Scam — How It Works and ...*. https://scamdekho.in/blog/fake-electricity-bill-scam-india
24. *FASTag Recharge & Bill Payment Services Finkeda https://finkeda.com › Individuals*. https://finkeda.com/individuals/fastag
25. *Calibration in Machine Learning Uncertainty Quantification ...*. https://arxiv.org/pdf/2309.06240v2.pdf
26. *Calibration in Machine Learning Uncertainty Quantification ...*. https://arxiv.org/html/2309.06240v2
27. *Reliability diagrams visualize whether a classifier model ... - GitHub*. https://github.com/hollance/reliability-diagrams
28. *Probability Calibration Explained: Why AI Confidence Scores Are Often Wrong (2026) - YouTube*. http://youtube.com/watch?v=hVqm76j3F1g
29. *What Is Confidence Scoring Models?*. http://llamaindex.ai/glossary/confidence-scoring-models
30. *1 dead, 9 in hospital after gas leak at Lexington apartment ... WKYT Jul 7, 2025*. https://www.wkyt.com/video/2025/07/07/1-dead-9-hospital-after-gas-leak-lexington-apartment-complex
31. *A step-by-step guide to register a UPI complaint on NPCI The Economic Times https://m.economictimes.com › Wealth*. https://m.economictimes.com/wealth/save/did-wrong-upi-transaction-on-paytm-google-pay-or-phonepe-heres-how-you-can-recover-your-money-step-by-step/a-step-by-step-guide-to-register-a-upi-complaint-on-npci/slideshow/126561272.cms
32. *Neighbors forced out of homes because of gas pipe leak WKYT 5 days ago*. https://www.wkyt.com/video/2026/06/04/neighbors-forced-out-homes-because-gas-pipe-leak
33. [Wrong UPI Transfer? How to Recover Your Money [2026 Guide]](https://blog.primelegal.in/recover-wrong-upi-transfer-guide/)
34. *UPI Complaint - National Payments Corporation of India (NPCI)*. https://www.npci.org.in/upi-complaint
35. *Mitigating Bias in Calibration Error Estimation - PMLR*. https://proceedings.mlr.press/v151/roelofs22a.html
36. *Verified Uncertainty Calibration - NeurIPS*. http://proceedings.neurips.cc/paper/2019/file/f8c0c968632845cd133308b1a494967f-Paper.pdf
37. *Mitigating Bias in Calibration Error Estimation*. https://proceedings.mlr.press/v151/roelofs22a/roelofs22a.pdf
38. *Bias calibration and error propagation adjustment for ML ...*. https://www.sciencedirect.com/science/article/pii/S0360544225040538
39. *(PDF) Sample Size and Item Calibration Stability ResearchGate https://www.researchgate.net › 2...*. https://www.researchgate.net/publication/235361463_Sample_Size_and_Item_Calibration_Stability
40. *PIB Fact | DD News*. http://ddnews.gov.in/en/pib-fact-check-unit-issues-over-2900-verifications-to-combat-misinformation
41. *Advisory- Encrypted Deception: Whatsapp Fraud*. https://mhcyber.gov.in/documents/20117/3133382/Advisory-%2BEncrypted%2BDeception%2BWhatsapp%2BFraud.pdf/e08dff8b-0505-b9ef-beb0-cd3f19861724?t=1774499807809
42. *ADVISORY: BEWARE OF EMPLOYMENT SCAMS*. https://www.rnexpressregistry.com/2021/10/15/advisory-beware-of-employment-scams
43. *Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana*. https://www.myscheme.gov.in/schemes/ab-pmjay
44. *Towards Universal Healthcare*. https://www.pib.gov.in/PressReleasePage.aspx?PRID=2185049&lang=2&reg=3
45. *What is a KYC Scam and How to Spot It | Truecaller Scam Alerts*. https://www.truecaller.com/scam-alert/kyc-scam-how-to-spot-and-prevent-kyc-scams
46. *How to File GST Refund Claims Manually? Step-by-Step Guide*. https://blog.saginfotech.com/gst-refund-claims-manually
47. *Insurance Fraud Statistics 2026: The Definitive Collection | deetech™*. https://blog.deetech.ai/insurance-fraud-statistics-2026
48. *KYC frauds - Cyber Defender Staysafeonline https://staysafeonline.in › concept › kyc-frauds*. https://staysafeonline.in/concept/cyber-defender/kyc-frauds
49. *KYC Scam Alert! Scammers pose as bank representatives and send urgent messages about ... - Facebook*. https://www.facebook.com/KotakBank/posts/-kyc-scam-alertscammers-pose-as-bank-representatives-and-send-urgent-messages-ab/1430487229118994
50. *WhatsApp Scams in 2026: The 8 Most Dangerous Messages*. https://truvizy.app/blog/whatsapp-scams-2026
51. *Fake profiles, marriage promises: Government warns of rising ...*. https://www.indiatoday.in/india/story/online-matrimonial-fraud-i4c-warning-fake-nri-profiles-marriage-scams-2943187-2026-07-08
52. *Matrimony Scams on the Rise in India: How Scammers Are ...*. https://the420.in/india-matrimony-scam-online-marriage-fraud-ashwini-roopesh-warning
53. *Matrimony Fraud India, Warning Signs & How to Stay Safe ...*. https://milnesepehle.in/blog/matrimony-fraud-india-warning-signs
54. *Notifications - Reserve Bank of India*. https://www.rbi.org.in/scripts/notificationuser.aspx?id=11040
55. *Limiting Liability of Customers in Unauthorised Electronic ...*. https://www.rbi.org.in/commonman/english/scripts/Notification.aspx?Id=2336
56. *Customer Liability in Unauthorised Electronic Banking Transactions*. https://www.rbi.org.in/commonperson/English/Scripts/SMSLimitedliability.aspx
57. *How2Report*. https://www.dhs.gov/know2protect/how-to-report
58. *Notification - Reserve Bank of India*. https://www.rbi.org.in/commonman/english/scripts/Notification.aspx
59. *News | Embassy of India, Bogota, Colombia*. http://eoibogota.gov.in/section/news
60. *Public Advisory on Urgent Re-issuance of Passport*. https://www.cgisf.gov.in/page/public-advisory-on-urgent-re-issuance-of-passport
61. *Advisory*. https://www.mea.gov.in/press-releases.htm?dtl%2F40836%2FAdvisory
62. *Alerts/Advisories/Notices/Bulletins/Fact Sheets | FinCEN.gov*. https://www.fincen.gov/resources/advisoriesbulletinsfact-sheets
63. *Visa warns of holiday shopping scams*. https://www.facebook.com/groups/191665105312245/posts/1530235171455225
64. *Rental Scams in India: How Fake Brokers Steal Token Advances ...*. https://www.airlockchat.com/blog/real-estate-rental-broker-scams-india
65. *WhatsApp Rental Scams | How To Get Your Money Back?*. https://aseemjuneja.in/whatsapp-rental-scams
66. *Beware of rental scammers on whatsapp - Facebook*. https://www.facebook.com/groups/domicrew/posts/24113112331615692
67. *Donating Safely and Avoiding Scams Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov › features › donatin...*. https://consumer.ftc.gov/features/donating-safely-and-avoiding-scams
68. *Fraud In Divorce - Is Your Ex Crying Poverty? - Myerson Solicitors*. https://www.myerson.co.uk/news-insights-and-events/fraud-in-divorce
69. *Warnings and Penalties - IRDAI*. http://irdai.gov.in/warnings-and-penalties?_com_irdai_document_media_IRDAIDocumentMediaPortlet_cur=1&_com_irdai_document_media_IRDAIDocumentMediaPortlet_delta=20&_com_irdai_document_media_IRDAIDocumentMediaPortlet_orderByCol=SubTitle_sortable&_com_irdai_document_media_IRDAIDocumentMediaPortlet_orderByType=asc&p_p_id=com_irdai_document_media_IRDAIDocumentMediaPortlet&p_p_lifecycle=0&p_p_mode=view&p_p_state=normal
70. *Warnings and Penalties - IRDAI*. http://irdai.gov.in/c/portal/layout?_com_irdai_document_media_IRDAIDocumentMediaPortlet_archiveOn=false&_com_irdai_document_media_IRDAIDocumentMediaPortlet_archiveOnly=false&_com_irdai_document_media_IRDAIDocumentMediaPortlet_filterClassification=CBR&_com_irdai_document_media_IRDAIDocumentMediaPortlet_filterDepartment=ALL&_com_irdai_document_media_IRDAIDocumentMediaPortlet_filterEntities=ALL&_com_irdai_document_media_IRDAIDocumentMediaPortlet_filterFromDate=&_com_irdai_document_media_IRDAIDocumentMediaPortlet_filterSearchKeyword=&_com_irdai_document_media_IRDAIDocumentMediaPortlet_filterTag=ALL&_com_irdai_document_media_IRDAIDocumentMediaPortlet_filterToDate=&p_l_id=518&p_p_id=com_irdai_document_media_IRDAIDocumentMediaPortlet&p_p_lifecycle=0
71. *Income Tax India (@IncomeTaxIndia) / Posts / X*. http://x.com/IncomeTaxIndia?lang=en
72. *Income Tax Department*. http://en.wikipedia.org/wiki/Income_Tax_Department
73. *Farmers Insurance Issues a Warning: The Check You Just ...*. https://www.prnewswire.com/news-releases/farmers-insurance-issues-a-warning-the-check-you-just-got-in-the-mail-could-be-a-scamdont-be-fooled-126527343.html
74. *Fake Job Offers – United States Postal Inspection Service - USPIS.gov*. https://www.uspis.gov/news/scam-article/fake-job-offers
75. *Spot 2025 Job Scams To Stay Safe - Burnett Specialists*. https://burnettspecialists.com/blog/how-to-spot-job-scams-in-2025-protecting-candidates-from-recruitment-fraud
76. *Advices not to open unknown links to check PM-Kisan ...*. https://www.bhaskarenglish.in/business/news/central-government-warns-farmers-to-beware-of-cyber-fraud-135504690.html
77. [
	Fraud Alert - India | Magna International
](http://magna.com/fraud-india)
78. *Beware of Whatsapp Hack with "New Register PM Kisan ...*. https://www.facebook.com/ManipurTimes/videos/beware-of-whatsapp-hack-with-new-register-pm-kisan-yojana-appcourtesy-impact-tv-/703499059306793
79. *IRDAI*. https://irdai.gov.in/
80. *Contact Us - Get in Touch | Canara HSBC Life Insurance*. http://canarahsbclife.com/customer-service/contact-details
81. *Refund Status - GST Portal*. https://services.gst.gov.in/services/quicklinks/refunds
82. [[PDF] RFD-01 RFD-02/03 RFD-04/06 RFD-05 RFD-08 RFD-09 RFD-07B](https://tutorial.gst.gov.in/downloads/news/Advisory_on_Refund_Tracking.pdf)
83. *Phishing Scam Alert*. https://cluballiance.aaa.com/phishing
84. *PIB Fact Check (@PIBFactCheck) / Posts / X*. https://x.com/PIBFactCheck?lang=en
85. *Fact Check Unit - PIB*. https://www.pib.gov.in/FAQ_fact.aspx
86. *PIB Fact Check Unit Urges Public to Report Suspected ... News On AIR https://newsonair.gov.in › pib-fact-check-unit-urges-pu...*. https://newsonair.gov.in/pib-fact-check-unit-urges-public-to-report-suspected-fake-news-on-government
87. *'Fake': Centre Debunks Report Claiming RBI Sold Gold To Shore Up ...*. https://www.ndtv.com/business-news/pib-fact-check-bloomberg-report-reserve-bank-of-india-sold-gold-save-india-forex-reserve-iran-war-11584425
88. *Rental Scams in India: How to Spot and Avoid Them in 2026*. https://www.renterfinder.com/blog/rental-scams-india-how-to-avoid-2026
89. *Fake Profits, Real Losses: The New Investment Fraud Sweeping WhatsApp and Telegram Groups*. https://openthemagazine.com/india/fake-profits-real-losses-the-new-investment-fraud-sweeping-whatsapp-and-telegram-groups
90. *Advisories - Indian Cybercrime Coordination Centre*. https://i4c.mha.gov.in/advisories.aspx
91. [
	Beware of Fraudulent Job Offers | Magna
](http://magna.com/careers/beware-of-fraudulent-job-offers)
92. *Beware of Fraudulent Job Offers & Letters | HCLTech*. http://hcltech.com/careers/genuine-job-offers
93. *Help me decide if the job is genuine or am I getting scammed. : r/developersIndia*. http://reddit.com/r/developersIndia/comments/1cqty5s/help_me_decide_if_the_job_is_genuine_or_am_i
94. *Fake Job Offer Letter Checker Online Free*. https://scamdekho.in/fake-offer-letter-checker
95. *Challan Details*. http://echallan.parivahan.gov.in/index/accused-challan
96. *eChallan Parivahan Gov*. https://echallan.parivahan.gov.in/
97. *Challan Details*. https://echallan.parivahan.gov.in/index/accused-Challan
98. *Bachelor In Hotel Management and Catering*. http://hcmigroup.com/bachelor-in-hotel-management-catering-technology.html
99. *NTA SWAYAM Result 2026: Scorecard Download & Date Learning Routes https://www.learningroutes.in › Blog*. https://www.learningroutes.in/blog/nta-swayam-exam-result
100. *Reporting U.S. Passport or Visa Fraud*. https://travel.state.gov/content/travel/en/contact-us/reporting-fraud.html
101. *CBSE slashes paper re-evaluation fees*. https://timesofindia.indiatimes.com/india/cbse-slashes-paper-re-evaluation-fees/articleshow/131161964.cms
102. *CBSE Class 12 Re-evaluation 2026 Portal Active ...*. https://www.pw.live/school-prep/exams/cbse-class-12-re-evaluation-2026-portal-link
103. *Income Tax Refund Scams – Think Before You Click - Quick heal*. https://www.quickheal.co.in/knowledge-centre/income-tax-refund-scams
104. *IRDAI (Insurance Fraud Monitoring Framework) Guidelines, 2025*. https://taxguru.in/corporate-law/irdai-insurance-fraud-monitoring-framework-guidelines-2025.html
105. *Income Tax Refund Scam – Cyber Frauds Targeting Taxpayers*. https://taxguru.in/income-tax/income-tax-refund-scam-cyber-frauds-targeting-taxpayers.html
106. *IRDAI Fraud Monitoring Framework Guidelines Explained*. https://legistify.com/learn/irdai-fraud-monitoring-framework
107. *Income Tax Department Warns Against Rising ITR Refund ... News18 https://www.news18.com › business*. https://www.news18.com/business/income-tax-department-warns-against-rising-itr-refund-scams-8990441.html
108. *Electricity Bill Scam: Mumbai Woman Loses ₹25 Lakh in Online ...*. https://www.rediff.com/news/report/woman-loses-rs-25-lakh-in-electricity-bill-fraud/20260325.htm
109. *WhatsApp Security Advisories 2026*. https://www.whatsapp.com/security/advisories/2026?lang=en_US
110. *Retired Bank Employee loses ₹9.1 lakh in fake electricity ...*. https://hyderabadmail.com/elderly-hyderabad-man-loses-9-1-lakh-fake-electricity-bill-scam
111. *Government Alert: Beware of WhatsApp Scams 2026 and Protect ...*. https://nyayneeti.com/government-alert-beware-of-whatsapp-scams-2026
112. *Advisory regarding Fake Websites Offering Indian Visa - News | Embassy of India, Bogota, Colombia*. https://www.eoibogota.gov.in/section/news/advisory-regarding-fake-websites-offering-indian-visa/
