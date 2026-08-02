# Routing Urgent Value Without Amplifying Messaging Scams

## Executive Summary

- **Dual-Risk Routing**: Legitimate emergencies and scams both use urgency, authority, and payment language -> estimate wanted-value probability and attack probability independently instead of forcing messages onto one spam-to-urgent axis.
- **India-First Exposure**: India recorded more than **19.18 lakh cybercrime complaints and Rs 22,811.95 crore in reported losses in 2024**, while official warnings identify digital-arrest, FedEx, government-impersonation, and spoofed-call scripts -> maintain India-specific detectors for UPI, KYC, APK, courier, utility, and law-enforcement pretexts ([executive_summary[0]] [109], [executive_summary[1]] [57]).
- **Impersonation Is The Shared Mechanism**: Bank, police, employer, family, courier, school, and support scams borrow another entity's trust -> keep claimed identity separate from verified sender and conversation continuity.
- **Severity Is Not Frequency**: FBI data for 2024 show phishing/spoofing among the most-reported crimes, but cryptocurrency investment fraud produced more than **$6.5B** in reported losses -> store frequency, probability, and impact as different fields ([executive_summary[2]] [42]).
- **Account Trust Can Be Stolen**: WhatsApp verification-code and linked-device attacks can turn a known contact into a scam distributor -> known-contact status should raise trust only moderately unless the request matches prior context ([executive_summary[3]] [24], [executive_summary[4]] [176]).
- **Persuasion Is Multi-Label**: Authority, scarcity, social proof, reciprocity, liking, commitment, and unity commonly overlap -> represent Cialdini principles as a vector, not a single class (Cialdini Institute, [executive_summary[5]] [58]).
- **Interruptions Carry Measurable Cost**: Gloria Mark's experiment found interrupted workers compensated with speed but experienced greater stress, frustration, effort, and time pressure; phone notifications alone can disrupt attention -> reserve immediate alerts for messages whose time-to-harm exceeds the interruption cost ([executive_summary[6]] [64], [executive_summary[7]] [63]).
- **Likelihood And Impact Must Remain Separate**: CVSS measures severity while EPSS estimates exploitation probability -> likewise, keep message attack probability apart from attack severity, trust, and classifier confidence ([executive_summary[8]] [17], [executive_summary[9]] [16]).
- **Abstention Is A Safety Feature**: An ambiguous OTP, school alert, parcel notice, or hacked-contact request can be costly in either direction -> low-confidence collisions should go to `unknown` or a protected digest, never silent destructive filtering.

## Design Objective: Two Independent Axes Beat One Spam Score

The router should answer two questions: "How valuable is immediate attention if this is genuine?" and "How harmful is interaction if this is malicious?" These are not opposites. A bank fraud alert can be both urgent and suspicious; a compromised family account can be both personal and dangerous. The existing coarse labels should therefore be outputs layered on top of richer internal fields, not the internal taxonomy itself.

Use the following abbreviations in the attack tables: **A** = authority, **Sc** = scarcity, **SP** = social proof, **R** = reciprocity, **L** = liking, **C** = commitment/consistency, and **U** = unity. Fear, shame, greed, urgency, and love are emotional triggers, while Cialdini labels describe the compliance mechanism. Mapping is multi-label and analytical, not a claim that every instance uses every listed principle.

Frequency is an operational prior, not a population estimate: **VH** = very high-volume or repeatedly among leading complaint classes; **H** = widespread and recurring; **M** = established but less routinely encountered; **L** = niche; **E** = emerging or rapidly changing. Sources generally lack comparable denominators for each script, so fabricated percentages would be misleading. Meta's removal of more than **159M scam ads globally in 2025**, including more than **12.1M pieces of ad content in India**, illustrates ecosystem scale but not per-message prevalence ([design_objective_two_independent_axes_beat_one_spam_score[0]] [74]).

**Case study - digital arrest and real urgency.** India's Ministry of Home Affairs describes criminals using spoofed international calls and fake FedEx, police, CBI, NCB, RBI, and other identities in digital-arrest and blackmail schemes. The script deliberately looks like an urgent legal notice, so an urgency-only router would promote it. The distinguishing structure is the combination of remote "arrest," secrecy, prolonged video supervision, and instructions to transfer money to clear or verify the victim ([design_objective_two_independent_axes_beat_one_spam_score[1]] [57]).

The product implication is to detect requested actions and identity inconsistencies, not merely words such as "urgent," "police," or "account." Those words also occur in real public-safety alerts, school lockdown notices, and fraud warnings.

## India-First And Global Attack Taxonomy: 36 Distinct Scripts

Severity below is the proposed **attack-impact score**, not a probability that the message is fraudulent. Signals are probabilistic features. No single keyword, unfamiliar number, spelling error, URL, or foreign country code proves fraud.

| # | Name and typical script | Psychological trigger and Cialdini map | Detection signals: text, action, sender, context | Severity | Frequency | Evidence |
|---:|---|---|---|---:|---|---|
| 1 | **OTP or verification-code theft**: "I sent you a code by mistake" or "read the code to verify/cancel." | Urgency, helpfulness; R, A | Unsolicited code followed by a request to forward it; login not initiated by user; known contact suddenly asks for digits. | 9 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[0]] [83], [india_first_and_global_attack_taxonomy_36_distinct_scripts[1]] [24] |
| 2 | **KYC expiry or account re-verification**: "Update Aadhaar/PAN/KYC now or the account will freeze." | Fear, urgency; A, Sc | Short deadline; unofficial KYC link or APK; asks for PIN, OTP, card, or Aadhaar image; consumer mobile number posing as bank. | 8 | H, India | [india_first_and_global_attack_taxonomy_36_distinct_scripts[2]] [115], [india_first_and_global_attack_taxonomy_36_distinct_scripts[3]] [54] |
| 3 | **Bank impersonation or fake fraud alert**: "Suspicious debit detected; call or log in immediately." | Fear, authority; A, Sc | Unrecognized domain or callback number; asks to move money to a "safe" account, reveal credentials, or install support software. | 9 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[4]] [8], [india_first_and_global_attack_taxonomy_36_distinct_scripts[3]] [54] |
| 4 | **UPI collect, QR, refund, or payment redirect**: "Scan/approve to receive refund, cashback, or payment." | Greed, reciprocity, urgency; R, A | Receive-money claim requires UPI PIN; collect request disguised as credit; mismatched VPA/payee; screen-share request. | 9 | H, India | [india_first_and_global_attack_taxonomy_36_distinct_scripts[5]] [114], [india_first_and_global_attack_taxonomy_36_distinct_scripts[3]] [54] |
| 5 | **Remote-access payment support**: "Install AnyDesk/QuickSupport so support can fix the refund or account." | Authority, fear; A | Side-loaded remote-control app; accessibility or screen-share permission; request to open banking app while connected. | 10 | M-H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[4]] [8], [india_first_and_global_attack_taxonomy_36_distinct_scripts[6]] [92] |
| 6 | **Malicious APK or mobile malware**: "Install this bank, electricity, wedding, traffic, or courier app." | Curiosity, urgency, authority; A, Sc | `.apk` attachment or non-store download; requests SMS, accessibility, contacts, or notification access; executable renamed as bill or invitation. | 10 | H, India | CERT-In, [india_first_and_global_attack_taxonomy_36_distinct_scripts[6]] [92] |
| 7 | **SIM, eSIM, mobile-KYC, or number suspension**: "Your SIM will be blocked; update now." | Loss aversion, urgency; A, Sc | Threat of same-day disconnection; asks for OTP/eSIM QR, identity documents, porting code, or remote support. | 9 | M-H, India | [india_first_and_global_attack_taxonomy_36_distinct_scripts[3]] [54] |
| 8 | **Electricity, gas, or utility disconnection**: "Last bill unpaid; service ends tonight." | Fear, urgency; A, Sc | Personal mobile sender instead of registered sender ID; call-now demand; APK or non-utility link; unusual payee or UPI VPA. | 8 | H, India | [india_first_and_global_attack_taxonomy_36_distinct_scripts[7]] [44], [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169] |
| 9 | **Courier/customs drug-parcel scam**: "A FedEx parcel in your name contains drugs or illegal documents." | Fear, authority; A, Sc | Transfer to police/CBI/NCB on video; case number plus secrecy; Aadhaar misuse claim; money demanded for verification. | 10 | H, India | [india_first_and_global_attack_taxonomy_36_distinct_scripts[9]] [57] |
| 10 | **Parcel pending, address correction, or redelivery fee**: "Delivery failed; pay a small fee or update address." | Curiosity, urgency; A, Sc | Unexpected package; shortened or lookalike carrier URL; tiny card charge; asks for full credentials or address. | 7 | VH | [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169], [india_first_and_global_attack_taxonomy_36_distinct_scripts[6]] [92] |
| 11 | **Digital arrest or law-enforcement blackmail**: "You are implicated; stay on video and transfer funds to clear your name." | Extreme fear, isolation; A, Sc, C | Remote arrest, fake warrant/uniform, secrecy, continuous monitoring, "safe account," no independent callback. | 10 | H, India | [india_first_and_global_attack_taxonomy_36_distinct_scripts[9]] [57], [india_first_and_global_attack_taxonomy_36_distinct_scripts[10]] [11] |
| 12 | **Tax, government benefit, subsidy, fine, or document-expiry scam**: "Pay arrears" or "claim benefit before expiry." | Fear or greed; A, Sc, R | Unexpected government contact; gift card/crypto/UPI payment; unofficial domain; asks for fee before benefit. | 8 | M-H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[4]] [8], [india_first_and_global_attack_taxonomy_36_distinct_scripts[3]] [54] |
| 13 | **Fake loan or abusive loan-app scam**: "Pre-approved instant loan; pay processing fee or install app." | Need, hope, scarcity; Sc, R, A | Guaranteed approval; upfront fee; sideloaded app; excessive contact/photo permissions; later threats to contacts. | 9 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[11]] [90], [india_first_and_global_attack_taxonomy_36_distinct_scripts[10]] [11] |
| 14 | **Job-offer or recruitment-fee scam**: "You are hired; pay registration, training, equipment, or visa fee." | Hope, authority, scarcity; A, Sc, R | No interview; personal email/WhatsApp recruiter; fee before work; fake cheque; request to buy equipment from named vendor. | 8 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[12]] [170], [india_first_and_global_attack_taxonomy_36_distinct_scripts[13]] [74] |
| 15 | **Task, like-review, or optimization scam**: "Earn daily by liking videos or rating products." | Easy gain, reciprocity; R, C, SP | Small early payout; escalating prepaid tasks; group members display fake profits; withdrawal requires deposit or tax. | 8 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[14]] [47], [india_first_and_global_attack_taxonomy_36_distinct_scripts[13]] [74] |
| 16 | **Investment or fake trading-group scam**: "VIP analyst gives guaranteed options/forex profits." | Greed, expertise, FOMO; A, SP, Sc, C | Unsolicited group add; guaranteed return; fake app/dashboard; controlled testimonials; withdrawal requires more funds. | 10 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[15]] [42], [india_first_and_global_attack_taxonomy_36_distinct_scripts[16]] [158] |
| 17 | **Pump-and-dump stock tip**: "Buy this low-volume stock before the insider announcement." | FOMO, social proof; SP, Sc, A | Coordinated ticker promotion; insider claim; countdown; pressure not to sell; illiquid microcap; sudden group-wide hype. | 8 | M | [india_first_and_global_attack_taxonomy_36_distinct_scripts[16]] [158], [india_first_and_global_attack_taxonomy_36_distinct_scripts[17]] [161] |
| 18 | **Crypto investment or pig-butchering**: Friendship/romance shifts to a special exchange or wallet with exceptional returns. | Liking, unity, greed; L, U, C, SP | Long grooming; unknown platform; fabricated profit; coached transfers; withdrawal blocked by tax/fee. | 10 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[15]] [42], [india_first_and_global_attack_taxonomy_36_distinct_scripts[18]] [41] |
| 19 | **Romance scam**: Distant partner rapidly declares affection, then needs travel, surgery, customs, or investment money. | Love, empathy, unity; L, U, C, R | Avoids in-person meeting; inconsistent identity; rapid intimacy; repeated emergencies; irreversible payment. | 9 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[19]] [10], [india_first_and_global_attack_taxonomy_36_distinct_scripts[20]] [7] |
| 20 | **Family-emergency or "Hi Mum" scam**: "New number; phone lost; I am stranded/in hospital/in jail." | Love, fear; U, L, Sc | New number; refuses voice/video; requests secrecy; immediate transfer; story conflicts with known facts. | 9 | M-H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[4]] [8] |
| 21 | **Hacked-WhatsApp contact money request**: A genuine contact account suddenly requests funds, codes, or links. | Trust, reciprocity; U, R, L | Abrupt style change; unusual payee; same request sent broadly; cannot answer shared-history challenge; account-recovery clues. | 9 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[1]] [24], [india_first_and_global_attack_taxonomy_36_distinct_scripts[13]] [74] |
| 22 | **CEO, employee, vendor, or business-payment impersonation**: "I am in a meeting; urgently pay this invoice or buy gift cards." | Duty, authority, secrecy; A, U, Sc | New number/account; payment-detail change; bypasses approval; confidential request; tone differs from normal workflow. | 9 | M-H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[4]] [8], [india_first_and_global_attack_taxonomy_36_distinct_scripts[18]] [41] |
| 23 | **Fake technical, platform, or customer support**: "Your device/account is compromised; support must connect now." | Fear, authority; A, Sc | Unsolicited support; asks for screen sharing, remote app, code, crypto, gift card, or "safe account" transfer. | 9 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169], [india_first_and_global_attack_taxonomy_36_distinct_scripts[18]] [41] |
| 24 | **Generic phishing link or login reset**: "Unusual login; verify password now" using a credential-harvesting page. | Fear, urgency; A, Sc | Lookalike domain, shortened URL, mismatched brand, credential request, browser warning, unexpected reset. | 9 | VH | [india_first_and_global_attack_taxonomy_36_distinct_scripts[6]] [92], [india_first_and_global_attack_taxonomy_36_distinct_scripts[15]] [42] |
| 25 | **WhatsApp linked-device QR takeover**: "Scan this QR to vote, work, receive a reward, or verify WhatsApp." | Curiosity, reward, authority; R, A, SP | QR opens device-link flow; no user-initiated desktop login; work-from-home bait; new linked device appears. | 9 | E-H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[21]] [176], [india_first_and_global_attack_taxonomy_36_distinct_scripts[13]] [74] |
| 26 | **Lottery, prize, cashback, gift, or advance-fee scam**: "You won; pay tax/handling or share details to claim." | Greed, reciprocity, scarcity; R, Sc, A | User never entered; fee before prize; fake celebrity/government sponsor; gift card/crypto/UPI demand. | 7 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169], [india_first_and_global_attack_taxonomy_36_distinct_scripts[3]] [54] |
| 27 | **Charity, disaster-relief, or medical-donation scam**: Emotional appeal requests immediate donation to a personal account. | Empathy, reciprocity, unity; R, U, SP | New or unverifiable charity; stolen images; pressure not to research; personal VPA/wallet; vague beneficiary. | 7 | M-H after crises | FTC charity guidance, [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169] |
| 28 | **Sextortion or intimate-image blackmail**: "Pay or I send images/video to family, school, or employer." | Shame, fear, isolation; Sc, A | Threat plus countdown; demand for crypto/gift card; fabricated contact list; repeated escalation after payment. | 10 | M-H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[22]] [9], [india_first_and_global_attack_taxonomy_36_distinct_scripts[10]] [11] |
| 29 | **Marketplace buyer/seller, overpayment, or QR scam**: Fake buyer claims to pay, asks seller to scan QR; fake seller demands deposit. | Gain, reciprocity, scarcity; R, Sc | Payment screenshot instead of bank credit; overpayment/refund; off-platform contact; advance deposit; collect request. | 8 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169], [india_first_and_global_attack_taxonomy_36_distinct_scripts[5]] [114] |
| 30 | **Fake rental, ticket, event, or reservation**: "Pay deposit now; many others are interested." | Scarcity, social proof; Sc, SP | Price too low; no viewing or ownership proof; copied photos; off-platform payment; irreversible deposit. | 7 | M-H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169] |
| 31 | **Counterfeit or fake-gold goods, including "gold-plated items"**: Seller presents plated/brass goods as valuable gold or offers an implausible bargain. | Greed, scarcity; Sc, SP, A | Price far below market; no hallmark/assay; cash advance; unverifiable seller; stock images; refusal of inspection. | 6 | L-M | [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169] |
| 32 | **Health, insurance, pharmacy, or miracle-treatment scam**: "Coverage ends" or "limited medicine/cure available now." | Fear, hope, authority; A, Sc, SP | Guaranteed cure; payment before consultation; requests health ID/OTP; unlicensed seller; unofficial insurance link. | 8 | M | [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169] |
| 33 | **Admission, exam, scholarship, or education-fee scam**: "Seat/scholarship expires today; pay to confirm." | Hope, authority, scarcity; A, Sc | Unofficial institution number/domain; guaranteed admission or marks; personal account; fee before verification. | 7 | M, seasonal | [india_first_and_global_attack_taxonomy_36_distinct_scripts[10]] [11], [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169] |
| 34 | **Toll, parking, traffic-fine, or e-challan text**: "Small overdue charge; penalties begin tonight." | Fear, urgency; A, Sc | Unknown journey/vehicle; shortened URL; tiny initial fee; unrelated payment domain; APK attachment. | 7 | H, market-dependent | [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169], [india_first_and_global_attack_taxonomy_36_distinct_scripts[6]] [92] |
| 35 | **Wrong-number friendship grooming**: Polite wrong-number exchange becomes friendship, romance, job, or investment pitch. | Liking, reciprocity, unity; L, R, U, C | Unsolicited stranger persists after correction; glamorous identity; rapid migration to finance; scripted photos; investment pivot. | 9 | H | [india_first_and_global_attack_taxonomy_36_distinct_scripts[8]] [169], [india_first_and_global_attack_taxonomy_36_distinct_scripts[15]] [42] |
| 36 | **Recovery, refund, or anti-scam agent scam**: "We recovered your lost funds; pay release, legal, or tax fee." | Hope, authority, sunk cost; A, R, C | Knows prior loss; upfront recovery fee; impersonates police/IC3/law firm; promises guaranteed recovery; asks for wallet key. | 8 | M | [india_first_and_global_attack_taxonomy_36_distinct_scripts[18]] [41], [india_first_and_global_attack_taxonomy_36_distinct_scripts[23]] [134] |

**Taxonomy decision:** CBI, NCB, police, RBI, customs, and FedEx are pretexts within digital-arrest or courier fraud, not six separate attack families. Likewise, a link, QR code, APK, voice call, and remote-access app are delivery mechanisms that can appear across families. The router should store both `attack_family` and `mechanism`.

**Case study - account takeover as a trust inversion.** A victim receives a WhatsApp code and forwards it to someone claiming it was sent by mistake. The attacker registers or links the account and then requests money from the victim's established contacts. Every downstream message now has a known sender and conversation history, so address-book trust alone fails ([india_first_and_global_attack_taxonomy_36_distinct_scripts[1]] [24]).

Meta's newer device-linking warnings target the same structural weakness: an attractive task or reward can persuade a user to scan a QR code that authorizes an attacker-controlled device. The reusable detection feature is not "QR equals scam"; legitimate WhatsApp Web also uses QR linking. It is `QR linking + no user-initiated login + unrelated reward/work story` ([india_first_and_global_attack_taxonomy_36_distinct_scripts[21]] [176], [india_first_and_global_attack_taxonomy_36_distinct_scripts[13]] [74]).

## Wanted-Now Value Taxonomy: 20 Time-To-Harm Classes

Urgency measures how quickly harm grows if attention is delayed. Trust is scored separately: an urgent-looking message from an unverified sender can receive high semantic urgency but low trust and therefore a protected presentation.

| # | Message type | Why it matters | Typical sender | Urgency | Impact if missed | Useful legitimacy/context signals | Evidence |
|---:|---|---|---|---:|---|---|---|
| 1 | **Medical emergency or critical patient decision** | Consent, transport, medication, or bedside action may be needed immediately. | Hospital, clinician, ambulance, caregiver, family | 10 | Death, serious deterioration, delayed treatment, inability to reach patient. | Known facility/contact, patient or appointment context, independently callable number; never rely on payment demand alone. | [wanted_now_value_taxonomy_20_time_to_harm_classes[0]] [144] |
| 2 | **Family safety or distress check** | A dependent or close contact may be injured, stranded, threatened, or missing. | Family member, caregiver, police, hospital | 10 | Physical harm, missed rescue or transport, prolonged uncertainty. | Existing conversation continuity, live location, shared facts, voice callback; hacked-contact risk remains. | [wanted_now_value_taxonomy_20_time_to_harm_classes[1]] [8] |
| 3 | **Disaster, severe weather, evacuation, or civil warning** | Public instructions can be life-saving and location-specific. | Authorized public-alert authority | 10 | Injury, exposure, entrapment, failure to evacuate or shelter. | Authenticated alert channel, geolocation match, official instructions rather than payment. | [wanted_now_value_taxonomy_20_time_to_harm_classes[0]] [144] |
| 4 | **AMBER or endangered-child alert** | Rapid public awareness can assist recovery of an abducted or endangered child. | Police or official alert system | 10 | Lost search time and reduced chance of safe recovery. | Official alert format, vehicle/person details, official tip line. | [wanted_now_value_taxonomy_20_time_to_harm_classes[2]] [147] |
| 5 | **School lockdown, threat, emergency closure, or reunification** | Guardians need accurate instructions and must avoid obstructing responders. | School district, campus safety, police | 9 | Child-safety risk, missed pickup, travel into danger, misinformation. | Pre-enrolled sender, named campus, clear action, corroboration in school channel. | [wanted_now_value_taxonomy_20_time_to_harm_classes[3]] [94] |
| 6 | **Fire, gas, intrusion, panic, or home-safety alarm** | Immediate checking or emergency response may prevent injury or property loss. | Alarm system, sensor, security company, neighbor | 10 | Fire spread, burglary, gas exposure, property damage. | Known device/site, sensor zone, app corroboration, established monitoring number. | [wanted_now_value_taxonomy_20_time_to_harm_classes[0]] [144] |
| 7 | **Critical work incident or on-call escalation** | Production, security, safety, or customer systems may require a responder now. | Monitoring system, incident commander, manager | 9 | Outage growth, breach, safety event, SLA or revenue loss. | Known service, incident ID, affected asset, authenticated internal callback; no credential request in chat. | [wanted_now_value_taxonomy_20_time_to_harm_classes[4]] [105] |
| 8 | **Human work escalation or deadline blocker** | A decision, approval, or missing input can block people or a near-term deliverable. | Manager, teammate, client, vendor | 7-8 | Missed deadline, operational delay, contract or customer impact. | Existing project thread, named deliverable, normal workflow, no unexplained payment-route change. | [wanted_now_value_taxonomy_20_time_to_harm_classes[5]] [64] |
| 9 | **Real bank fraud or card-security alert** | Rapid confirmation can stop unauthorized transactions or account compromise. | Bank, card network, payment app | 9 | Additional debits, account lock, delayed fraud response. | Transaction amount/merchant context, official app corroboration, reply-only confirmation; never move money to a "safe" account. | [wanted_now_value_taxonomy_20_time_to_harm_classes[1]] [8] |
| 10 | **Real verification code for a user-initiated action** | The code may expire and be required to complete login, payment, recovery, or device setup. | Bank, platform, employer, government service | 8 | Failed transaction or access; possible security concern if unrequested. | User initiated the action, expected service and timing, code is entered only in the originating app and never shared. | [wanted_now_value_taxonomy_20_time_to_harm_classes[6]] [24], [wanted_now_value_taxonomy_20_time_to_harm_classes[7]] [83] |
| 11 | **Password, device, SIM, or account-change alert** | An unrecognized change can signal active takeover. | Platform, telecom operator, employer, bank | 9 if unrecognized; 5 if expected | Loss of account, identity, funds, or communications. | Official security center/app, device and location details, independent navigation instead of message link. | [wanted_now_value_taxonomy_20_time_to_harm_classes[8]] [123] |
| 12 | **Payment, debit, credit, or transfer confirmation** | Lets users verify that money moved as intended and spot fraud quickly. | Bank, UPI app, merchant, payroll system | 7 | Missed fraud, duplicate payment, failed purchase, reconciliation delay. | Amount, merchant/VPA, timestamp, expected transaction; informational message does not ask for PIN. | [wanted_now_value_taxonomy_20_time_to_harm_classes[9]] [169] |
| 13 | **Failed payment, low balance, mandate, or bill-due alert** | Same-day action may prevent service failure, penalty, or rejected essential payment. | Bank, biller, utility, subscription provider | 6-8 | Fee, failed rent/insurance/medicine payment, service interruption. | Known account, expected bill, official app confirmation; urgency depends on deadline and essentiality. | [wanted_now_value_taxonomy_20_time_to_harm_classes[9]] [169] |
| 14 | **Legal notice, hearing, filing, or compliance deadline** | Response windows may be short and rights may be lost through inaction. | Court, lawyer, regulator, employer compliance team | 8 | Default, missed hearing, fine, lost appeal or contractual right. | Case number, jurisdiction, official portal and address, independently verified counsel; legal urgency does not legitimize chat payment. | [wanted_now_value_taxonomy_20_time_to_harm_classes[1]] [8] |
| 15 | **Child, elder, patient, or dependent pickup/hand-off** | A responsible person may be waiting or a safeguarding hand-off may fail. | Family, caregiver, school, clinic, driver | 9 | Stranded or unsupervised dependent, missed care, safety incident. | Expected schedule, known contact, location continuity, pre-agreed pickup details. | [wanted_now_value_taxonomy_20_time_to_harm_classes[3]] [94] |
| 16 | **Cab, driver, food, or local pickup arrival** | The service has a narrow waiting window and requires immediate coordination. | Driver, delivery partner, merchant | 7 | Cancellation, fee, missed ride/meal, driver unable to locate user. | Active booking, matching vehicle/order, app status, nearby location; no off-platform prepayment change. | [wanted_now_value_taxonomy_20_time_to_harm_classes[10]] [68] |
| 17 | **Flight cancellation, gate change, boarding, or tight connection** | A few minutes can determine whether travel succeeds. | Airline, airport, travel agent | 8-9 | Missed flight or connection, rebooking cost, stranded traveler. | Matching flight/date, official app or airport corroboration, booking reference. | [wanted_now_value_taxonomy_20_time_to_harm_classes[11]] [100] |
| 18 | **Train or bus delay, platform, boarding, or last-service update** | Transit decisions are location- and time-bound. | Railway, transit authority, operator | 7-8 | Missed departure, unsafe wait, lost connection, late arrival. | Matching route and travel plan, official operator/app, station or stop context. | [wanted_now_value_taxonomy_20_time_to_harm_classes[10]] [68] |
| 19 | **Urgent delivery of medicine, food, documents, or high-value parcel** | Perishable, essential, or signature-required items have a short hand-off window. | Courier, pharmacy, merchant, building staff | 7-8 | Medicine delay, spoilage, theft, failed legal/business delivery. | Active order/tracking, expected address, official carrier app; payment-link changes reduce trust. | [wanted_now_value_taxonomy_20_time_to_harm_classes[10]] [68] |
| 20 | **Utility outage, restoration, planned shutdown, or genuine disconnection notice** | Users may need to protect equipment, obtain water/power, or make a deadline payment. | Registered utility, municipality, building manager | 7-9 | Safety risk, equipment damage, missed restoration planning, service loss. | Registered sender, account/meter context, official app/site corroboration, normal payment route. | [wanted_now_value_taxonomy_20_time_to_harm_classes[0]] [144], [wanted_now_value_taxonomy_20_time_to_harm_classes[9]] [169] |

**Case study - the OTP collision.** A real code is wanted immediately only when the user has just initiated the matching login, payment, recovery, or device setup. The same six digits become an account-takeover instrument when another person asks the user to forward them. The text token "OTP" therefore has almost no routing value by itself; initiation context and requested action decide the class ([wanted_now_value_taxonomy_20_time_to_harm_classes[7]] [83]).

A safe router can notify for both cases but change the interface. For an expected OTP, surface the code with "enter only in the app you opened." For an unexpected OTP or a follow-up request to share it, notify as a security warning, hide one-tap forwarding, and suggest checking active sessions. This preserves time value without helping the attacker.

## Detection Architecture: Script, Action, Identity, And Context

A production classifier should emit structured evidence rather than one opaque scam score.

| Feature family | Examples | Why it matters | Main failure case |
|---|---|---|---|
| **Claimed identity** | Bank, police, courier, family, CEO, school | Identifies the authority or relationship being borrowed. | Display names and profile photos are spoofable. |
| **Requested action** | Share OTP, scan QR, install APK, transfer, call, click, stay on video | Often discriminates more strongly than topic words. | Legitimate messages can contain links, QR codes, and calls to action. |
| **Payload** | Domain age/reputation, redirect chain, APK, executable, QR target | Detects technical compromise paths. | Link shorteners and new legitimate domains create ambiguity. |
| **Sender and channel** | Registered sender, verified business, new number, country mismatch | Contributes to trust. | SIM spoofing, account takeover, and compromised verified accounts. |
| **Conversation continuity** | Expected order, prior style, shared facts, user-initiated event | Separates genuine OTPs, deliveries, and payments from cold approaches. | Attackers can groom victims or inherit history from a hacked account. |
| **Persuasion vector** | Authority plus scarcity, liking plus commitment, social proof plus greed | Captures manipulation structure across languages. | Strong emotion also appears in genuine emergencies. |
| **Financial/action mismatch** | "Receive" requires PIN; refund requires deposit; police demand transfer | Exposes contradictions in the transaction model. | Product flows vary by market and can change. |
| **Model-quality evidence** | OCR quality, language coverage, URL resolution, missing context | Supports confidence and abstention. | Treating model certainty as sender trust. |

This architecture supports multi-label output such as `attack_family=digital_arrest`, `pretext=courier_drugs`, `mechanism=video_coercion+payment`, `triggers=fear+authority+scarcity`, and `requested_action=transfer`. It also supports a genuine message such as `value_type=school_safety`, `urgency=9`, `trust=8`, and `attack_probability=0.04`.

**Case study - legitimate bulk messaging versus smishing.** Delivery, payment, utility, and appointment systems legitimately send short automated messages with deadlines and links. A content-only model can overfit words such as "verify," "failed," and "urgent." Research on SMS filtering explicitly recognizes the changed environment created by legitimate bulk messaging, while current smishing studies still face dataset and generalization limitations ([detection_architecture_script_action_identity_and_context[0]] [125], [detection_architecture_script_action_identity_and_context[1]] [150]).

The recommendation is an ensemble with an `unknown` path, language-specific calibration, and adversarial monitoring. Hindi-English and other code-mixed messages, transliterated words, screenshots, voice notes, zero-width characters, and obfuscated URLs should lower confidence when the relevant modality is not analyzed. Since WhatsApp says end-to-end encryption keeps content inaccessible outside the chat, message-content classification should be on-device or otherwise preserve that security property ([detection_architecture_script_action_identity_and_context[2]] [123]).

## Anchored 0-10 Scales: One Number Must Not Do Four Jobs

The anchors combine product-design judgment with established security practice. CVSS provides a 0-10 severity convention and labels **0.1-3.9 Low, 4.0-6.9 Medium, 7.0-8.9 High, and 9.0-10.0 Critical**. EPSS demonstrates why probability should remain a different output: it estimates the chance that a vulnerability will be exploited in the next 30 days. OWASP likewise combines likelihood and impact rather than treating them as identical ([anchored_0_10_scales_one_number_must_not_do_four_jobs[0]] [17], [anchored_0_10_scales_one_number_must_not_do_four_jobs[1]] [16], [anchored_0_10_scales_one_number_must_not_do_four_jobs[2]] [105]).

| Score | Urgency `U`: time-to-harm | Attack severity `S`: harm if successful | Trust `T`: identity/context assurance | Model confidence `C`: evidence quality |
|---:|---|---|---|---|
| 0 | No time value; promotional noise. | Benign; no attack. | Confirmed malicious or fabricated identity. | No usable signal. |
| 1 | Months or no deadline. | Annoyance only. | Known abusive infrastructure or sender. | Almost no relevant evidence. |
| 2 | More than a week; easy recovery. | Low-grade spam or minor privacy exposure. | Strong identity conflict; malicious-link evidence. | Sparse evidence, major modality missing. |
| 3 | Three to seven days. | Small reversible charge or limited data request. | Unknown sender plus multiple anomalies. | Weak, mostly keyword-based evidence. |
| 4 | One to three days. | Moderate inconvenience or recoverable financial loss. | Unverified new sender; plausible claim. | Conflicting indicators; poor language/OCR coverage. |
| 5 | Same day but delay is tolerable. | Meaningful privacy or financial harm. | Neutral unknown; neither corroborated nor contradicted. | One reasonably informative modality; uncertain context. |
| 6 | Several hours; missed opportunity or fee. | Sensitive personal data or moderate account impact. | Some matching context, but identity not independently verified. | Multiple signals with some conflict. |
| 7 | Roughly one hour; material money, travel, or service impact. | Credential theft, account access, recurring loss. | Known contact or stable sender history, but compromise remains possible. | Multiple independent signals agree. |
| 8 | Roughly 15-30 minutes; major disruption or security loss. | Major account takeover, identity theft, or large financial loss. | Expected transaction plus independently matched organization/channel. | Strong cross-modal and contextual support. |
| 9 | Minutes; serious safety, legal, financial, or operational harm. | Severe coercion, high financial loss, malware control, or organizational compromise. | Strong authenticated channel and event continuity. | Near-deterministic evidence such as confirmed malicious artifact, with residual uncertainty. |
| 10 | Immediate life safety or irreversible harm. | Catastrophic financial/safety impact, life savings, physical danger, or severe sextortion risk. | Strong identity binding, expected event, and independent out-of-band verification. | Reserved for directly verified ground truth; do not let the model casually self-assign 10. |

Trust is not reputation alone. A long-lived contact should usually receive `T=7`, not 10, because accounts can be stolen. An authenticated bank sender with an expected transaction may reach 8 or 9, but a request to reveal a PIN still raises attack probability. Confidence is also not trust: a model can be highly confident that a low-trust message is malicious.

## Weighting Formula: Action Score Plus Calibrated Confidence

Let the model output two independently calibrated probabilities:

- `pA` = probability the message is an attack or scam.
- `pV` = probability the message has wanted-now value.

Normalize `u=U/10`, `s=S/10`, `t=T/10`, and `c=C/10`. Let `b` be optional interruption burden from 0 to 1, where 0 is normal availability and 1 is driving, sleeping, presenting, or deep focus.

```text
Attack risk:       A = pA * (0.70*s + 0.30*(1-t))
Raw value:         V = pV * (0.75*u + 0.25*t)
Adjusted value:    Vb = max(0, V - 0.20*b*(1-u))
Action priority:   P = 100 * (Vb - 0.60*A)
Action confidence: Q = c * max(pA,pV) * min(1, 0.25 + 1.25*abs(Vb-A))
```

The severity term retains **70% weight even at maximum trust**, preventing a hacked contact from neutralizing a high-impact attack. Interruption burden mainly suppresses low-urgency messages; because it is multiplied by `(1-u)`, it barely affects a life-safety alert. The formula is a transparent starting hypothesis, not an empirically validated universal optimum.

| Condition | Router action | User experience |
|---|---|---|
| `U >= 9` and `pV >= 0.40` | **Notify** under safety override. | If `A >= 0.45`, show a protective warning, disable live payment/login affordances, and offer independently verified callbacks. |
| `A >= 0.65`, `C >= 7`, and `S < 8` | **Mute/quarantine**, label `scam`. | Keep available in a review folder; explain signals. |
| `A >= 0.65` and `S >= 8` | **Notify a safety warning**, not the attacker's demand. | For digital arrest, sextortion, malware, or family danger, surface safe actions and crisis/reporting contacts. |
| Otherwise `P >= 45` | **Notify**. | Normal alert, with reason such as "expected flight changed." |
| Otherwise `10 <= P < 45` | **Digest**. | Queue for next breakpoint or scheduled digest. |
| Otherwise `P < 10` | **Mute**. | Silent archive unless user rule overrides. |
| `Q < 0.55` or `abs(Vb-A) < 0.15` | Override to **unknown/digest**. | Do not auto-delete, auto-reply, expose OTPs, or open links. |

**Worked cases:**

1. Expected OTP: `pV=.95, pA=.05, U=8, S=9, T=8, C=9, b=.2` gives high value and low risk -> notify with "never share this code."
2. Unexpected OTP followed by "send me the code": `pV=.15, pA=.96, U=7, S=9, T=4, C=9` gives high attack risk -> quarantine the request and notify a security warning.
3. New-number family emergency: `pV=.55, pA=.55, U=10, S=9, T=3, C=5` is a high-stakes collision -> notify protectively, suppress payment shortcuts, and recommend calling the old number or another relative.
4. Promotion: `pV=.10, pA=.05, U=1, S=1, T=6, C=8` -> mute.

Gloria Mark's results caution that users can compensate for interruptions by working faster while paying a stress cost; they do not justify a blanket claim that every interruption costs exactly 23 minutes. Separate research found that even an unattended phone notification can disrupt an attention-demanding task, while intelligent notification studies report lower resumption cost when non-urgent alerts are delivered at task breakpoints ([weighting_formula_action_score_plus_calibrated_confidence[0]] [64], [weighting_formula_action_score_plus_calibrated_confidence[1]] [63], [weighting_formula_action_score_plus_calibrated_confidence[2]] [65]). This supports breakpoint-aware digests, not suppression of genuinely urgent alerts.

## Operating Controls: Reduce Both Scam Exposure And Missed Value

**Safe interaction design.** A scam warning should not reproduce a clickable malicious link, QR code, phone number, or payment button. For claimed banks, couriers, utilities, schools, and government agencies, offer an independently sourced app or contact path. A suspicious high-severity message should trigger a safety notification rather than disappear, particularly for sextortion, malware, account takeover, or coercive digital-arrest scripts. India's Cyber Crime Portal lists **1930** for cybercrime reporting, while emergency and local-law-enforcement pathways should remain region-specific ([operating_controls_reduce_both_scam_exposure_and_missed_value[0]] [137]).

**Privacy and deployment.** Prefer on-device parsing, URL reputation lookups that minimize message disclosure, and derived-feature telemetry. WhatsApp states that end-to-end encrypted messages and calls remain between participants and cannot be read by outsiders, including WhatsApp. A router should not weaken that property merely to improve classification ([operating_controls_reduce_both_scam_exposure_and_missed_value[1]] [123]).

**Drift and multilingual coverage.** Measure performance separately for English, Hindi, Hinglish, and other supported languages, including transliteration and code mixing. Monitor images, QR codes, voice notes, attachments, shortened URLs, Unicode confusables, and zero-width characters. An adversary can change wording quickly; research on adversarial concept drift shows why static performance is not durable evidence of future robustness (adversarial concept-drift study).

**Evaluation dashboard:**

| Metric | Why it is decision-relevant |
|---|---|
| Recall for `S >= 8` attacks | Measures missed catastrophic scams, not just aggregate accuracy. |
| Precision of scam warnings | Excess false warnings train users to ignore the system. |
| Recall for `U >= 9` genuine messages | Measures missed medical, safety, and dependent-care events. |
| False-notify rate per user-day | Quantifies interruption burden. |
| Value-miss rate and delay-to-open | Shows whether digest/mute causes practical harm. |
| Calibration error and Brier score for `pA` and `pV` | Keeps probabilities meaningful for thresholds. |
| Abstention rate and resolved-unknown accuracy | Tests whether `unknown` is useful rather than a dumping ground. |
| Performance by language, sender class, and mechanism | Exposes coverage gaps hidden by averages. |
| User override and recovery rate | Reveals incorrect routing and supports personalized thresholds. |

Roll out warning-only first, then digesting, and only later automatic muting. Require stronger evidence for irreversible actions than for reversible presentation changes.

## Synthesis: Three Routing Strategies, Different Failure Costs

| Dimension | Verified wanted-now message | High-risk attack | Ambiguous high-stakes collision |
|---|---|---|---|
| **Primary mechanism** | Time-sensitive coordination or confirmation. | Impersonation plus manipulation toward money, credentials, access, or secrecy. | Genuine urgency cues combined with unverifiable identity or dangerous action. |
| **Evidence base** | Expected event, trusted channel, conversation continuity, independently matched details. | Contradictory transaction logic, malicious payload, identity mismatch, coercive script, reputation evidence. | Mixed indicators, missing context, known account with unusual behavior, or unsupported language/modality. |
| **Time horizon** | Minutes for safety/transport; hours for work/payment; days for lower-priority notices. | Immediate for malware, OTP, payment, sextortion, and digital arrest; slower for grooming. | Often immediate because either a genuine emergency or active scam could cause harm. |
| **Main trade-off** | Notification cost versus harm from delay. | Suppression versus the need to warn and preserve evidence. | False reassurance versus false blocking. |
| **Default action** | Notify when `Vb` is high; otherwise breakpoint digest. | Quarantine ordinary scams; notify a safe warning for severe threats. | `unknown`, protected notify, no direct link/payment action, and request out-of-band verification. |
| **Trust treatment** | Trust increases presentation priority. | Trust cannot erase severity because accounts are compromised. | Trust is provisional and should be challenged with context. |
| **Learning signal** | User opens, completes expected action, or marks timely. | User reports, blocks, or confirms malicious artifact. | User verifies through another channel; outcome becomes a high-value calibration example. |

The non-obvious tension is that the most urgent language deserves neither automatic promotion nor automatic suppression. Digital-arrest messages imitate legal emergencies; fake fraud alerts imitate bank protection; family impersonation imitates safety distress; malicious parcel texts imitate routine logistics. Conversely, genuine OTPs, bank alerts, school lockdown notices, and utility warnings contain many features that simplistic filters call suspicious.

The correct product architecture is therefore **two-axis, action-aware, and reversible**. Attack families explain what the adversary is attempting. Value types explain why a genuine message deserves attention. Severity estimates downside if the attack succeeds; urgency estimates the growth of harm if a genuine message waits; trust estimates identity/context assurance; confidence estimates whether the model has enough evidence to act. The formula turns these into a default, while safety overrides and abstention handle cases where a weighted average would hide asymmetric harm.

The recommended launch sequence is: enrich the internal schema; implement protected warnings and explanations; calibrate `pA` and `pV` by language and mechanism; add breakpoint-aware digests; then enable automatic muting only for high-confidence, low-severity, reversible cases. That sequence captures interruption benefits without making the router itself a source of safety or financial risk.

## References

1. *What's Transactional Messaging?*. https://www.braze.com/resources/articles/whats-transactional-messaging
2. *Transactional SMS Explained*. https://www.bloomreach.com/en/blog/transactional-sms
3. *Emergency Notifications*. http://gcccd.edu/public-safety/emergency/emergency-alerts.php
4. *Alerts - America First Credit Union*. https://www.americafirst.com/services/online-services/alerts.html
5. *Swipe Message*. http://swipemessage.net/a2p-messaging
6. *Romance Scams | Consumer Advice - Federal Trade Commission*. https://consumer.ftc.gov/romance-scams
7. *Romance Scams - FBI*. https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/romance-scams
8. *Impersonator Scams - FTC Consumer Advice*. https://consumer.ftc.gov/features/pass-it-on/impersonator-scams
9. *FBI Warns about an Increase in Sextortion Complaints*. https://www.ic3.gov/PSA/2021/PSA210902
10. *What To Know About Romance Scams | Consumer Advice*. https://consumer.ftc.gov/articles/what-know-about-romance-scams
11. *Cyber Crime Portal*. https://cybercrime.gov.in/
12. *How to Spot a Digital Arrest Scam in 2026 | Cybersecify*. https://cybersecify.com/blog/digital-arrest-scam-2026-india
13. *HNB Security Alert for Android users! Scammers may send ...*. http://facebook.com/HNBPLC/posts/hnb-security-alert-for-android-usersscammers-may-send-whatsapp-sms-or-telegram-m/1444406047727763
14. *South Indian Bank | Some things deserve an instant red ...*. http://instagram.com/p/DaxXYoBjBXg
15. *KYC Frauds in India: Types, Warning Signs & Prevention*. https://anuraagsingh.com/tech-talks/kyc-frauds-in-india
16. *Exploit Prediction Scoring System (EPSS) Special Interest ...*. https://www.first.org/epss
17. *CVSS v4.0 Specification Document*. https://www.first.org/cvss/v4.0/specification-document
18. *CVSS v4.0 Specification Document*. https://www.first.org/cvss/specification-document
19. *SP 800-30, Risk Management Guide for Information Technology ...*. https://csrc.nist.rip/pubs/sp/800/30/final
20. *Vulnerability Metrics - NVD*. https://nvd.nist.gov/vuln-metrics/cvss
21. *Account Takeover Fraud: Prevention and Detection*. http://entrust.com/blog/2024/11/account-takeover-fraud
22. *I4C Issues Advisory on WhatsApp Web Account Renting – A ...*. https://the420.in/i4c-warning-whatsapp-mule-account-scam-meta-ads-qr-linking
23. *WhatsApp scam. Gro.pro app*. https://www.reddit.com/r/Scams/comments/1exsx7o/whatsapp_scam_gropro_app
24. *Received verification code without requesting it WhatsApp Help Center https://faq.whatsapp.com › ...*. https://faq.whatsapp.com/479314433984258
25. *Whatsapp impersonation accounts removal - Check Point CheckMates*. https://community.checkpoint.com/t5/External-Risk-Management/Whatsapp-impersonation-accounts-removal/td-p/269717
26. *Cialdini's Principles of Persuasion: The Complete Guide*. https://www.psychologynoteshq.com/cialdini-persuasion-principles
27. *Cialdini's 7 Principles of Persuasion: Research & Practice*. https://www.cognitigence.com/blog/cialdini-7-principles-of-persuasion
28. *Cialdini's 6 Principles of Persuasion: A Complete Guide*. https://www.netreputation.com/cialdinis-6-principles-of-persuasion
29. *Cialdini's 7 principles of persuasion: each one explained*. http://suebehaviouraldesign.com/en/blog/cialdini-principles-of-persuasion
30. *Cialdini Institute - Harness the Power of Ethical Persuasion*. http://cialdini.com/
31. *The cost of interrupted work: More speed and stress*. https://www.researchgate.net/publication/221518077_The_cost_of_interrupted_work_More_speed_and_stress
32. *The Cost of Interrupted Work: More Speed and Stress*. https://www.ics.uci.edu/~gmark/chi08-mark.pdf
33. *Email Duration, Batching and Self-interruption: Patterns of ...*. https://www.microsoft.com/en-us/research/wp-content/uploads/2016/06/Email20Duration20Camera20Ready20submission3-1.pdf
34. *The Famous "23 Minutes 15 Seconds" Interruption Recovery Time ...*. https://biggo.com/news/202508240713_23_Minutes_Interruption_Recovery_Myth
35. *The attentional cost of receiving a cell phone notification*. http://pubmed.ncbi.nlm.nih.gov/26121498
36. *IC3 Report Reveals Surge In Cryptocurrency Investment ...*. https://www.forbes.com/sites/steveweisman/2026/04/12/ic3-report-reveals-surge-in-cryptocurrency-investment-scams
37. *India Loses ₹22,495 Crore to Cyber Crimes in 2025 as Cases ...*. https://techstory.in/india-loses-%E2%82%B922495-crore-to-cyber-crimes-in-2025-as-cases-surge-past-28-lakh
38. *10 key numbers from the 2024 FBI IC3 report | CyberScoop*. http://cyberscoop.com/fbi-ic3-cybercrime-report-2024-key-statistics-trends
39. *FBI Releases Annual Internet Crime Report*. https://www.fbi.gov/news/press-releases/fbi-releases-annual-internet-crime-report
40. *A Record-Breaking Year for Cybercrime: Key Findings from the FBI's 2024 IC3 Report | TRM Labs*. http://trmlabs.com/resources/blog/a-record-breaking-year-for-cybercrime-key-findings-from-the-fbis-2024-ic3-report
41. *Home Page - Internet Crime Complaint Center (IC3)*. https://www.ic3.gov/
42. *FBI Releases Annual Internet Crime Report — FBI*. http://fbi.gov/news/press-releases/fbi-releases-annual-internet-crime-report
43. *“Love Stinks” – when a scammer is involved*. https://www.ftc.gov/business-guidance/blog/2024/02/love-stinks-when-scammer-involved
44. *Electricity Bill Scam on WhatsApp & SMS — Recovery*. https://righttoinformation.wiki/electricity-bill-scam-whatsapp-sms
45. *Electricity Bill Scam: Mumbai Woman Loses ₹25 Lakh in Online ...*. https://www.rediff.com/news/report/woman-loses-rs-25-lakh-in-electricity-bill-fraud/20260325.htm
46. *Electricity disconnection text scam India 2026 | SafeBrowz*. https://safebrowz.com/blog/electricity-bill-disconnection-apk-smishing-india-2026
47. *Task scams create the illusion of making money*. https://consumer.ftc.gov/consumer-alerts/2024/11/task-scams-create-illusion-making-money
48. *Unmasking Task Scams to Prevent Financial Fallout From Fraud*. https://www.trendaisecurity.com/en-us/resources-insights/research/unmasking-task-scams-to-prevent-financial-fallout-from-fraud
49. *Exploit Prediction Scoring System (EPSS) - FIRST*. https://www.first.org/epss/articles/prob_percentile_bins
50. *The EPSS Model - FIRST*. https://www.first.org/epss/model
51. *Risk Assessment with NIST SP 800-30: Threats, Vulnerabilities ...*. https://controlhorizon.io/blog/nist-sp-800-30-risk-assessment
52. *Likelihood and Impact Analysis: Complete NIST SP 800-30 Guide*. https://www.securityscientist.net/blog/complete-guide-to-likelihood-and-impact-analysis-nist-sp-800-30
53. *Advisories - Cyber Crime Portal*. http://cybercrime.gov.in/Webform/Advisory.aspx
54. *Sanchar Saathi Suspected Fraud Communication Reporting Sanchar Saathi https://sancharsaathi.gov.in › sfc*. https://sancharsaathi.gov.in/sfc
55. *digital arrest scam - PIB*. http://pib.gov.in/PressReleasePage.aspx?PRID=2082761
56. *Chakshu - Report Suspected Fraud Communication सरकार.भारत https://www.इंडिया.सरकार.भारत › services › details*. https://www.xn--i1bj3fqcyde.xn--11b7cb3a6a.xn--h2brj9c/services/details/chakshu-report-suspected-fraud-communication
57. *DIGITAL ARREST SCAM - PIB*. https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=2082761
58. *On How Cialdini’s Persuasion Principles Influence Individuals ...*. https://dl.acm.org/doi/10.1007/978-981-96-0570-5_27
59. *Cialdini's 7 Principles of Persuasion: Research & Practice*. http://cognitigence.com/blog/cialdini-7-principles-of-persuasion
60. *Cialdini’s 6 Principles of Persuasion – Rhetoric and Persuasion*. https://ecampusontario.pressbooks.pub/persuasion/chapter/cialdini
61. *An interdisciplinary view of social engineering: A call to ...*. https://www.sciencedirect.com/science/article/pii/S2451958821000749
62. *PubMed - NIH*. https://pubmed.ncbi.nlm.nih.gov/
63. *The attentional cost of receiving a cell phone notification*. https://pubmed.ncbi.nlm.nih.gov/26121498
64. *The Cost of Interrupted Work: More Speed and Stress*. http://ics.uci.edu/~gmark/chi08-mark.pdf
65. *Effects of Intelligent Notification Management on Users and ...*. http://interruptions.net/literature/Iqbal-CHI08.pdf
66. *The Attentional Cost of Receiving a Cell Phone Notification*. https://www.researchgate.net/publication/279457726_The_Attentional_Cost_of_Receiving_a_Cell_Phone_Notification
67. *GSMA*. http://gsma.com/
68. *Docs: API Reference, Tutorials, and Integration | Twilio*. https://www.twilio.com/docs
69. *A2P SMS API Services*. https://v-connect.in/a2p-sms-api-services-india.php
70. *Twilio Messaging Policy*. https://www.twilio.com/en-us/legal/messaging-policy
71. *What is A2P messaging (application-to-person messaging)?*. https://www.techtarget.com/whatis/definition/A2P-messaging-application-to-person-messaging
72. *WhatsApp Account Takeover in 2026: How It Happens and What ...*. https://keepnetlabs.com/blog/whats-app-hack-threats-and-protection-strategies
73. *Why WhatsApp Account Takeovers Are a Growing ...*. https://sibermate.com/en/hrmi/why-whatsapp-account-takeovers-are-a-growing-cybersecurity-concern
74. *Meta Launches New Anti-Scam Tools, Deploys AI Technology to Fight Scammers and Protect People*. http://about.fb.com/news/2026/03/meta-launches-new-anti-scam-tools-deploys-ai-technology-to-fight-scammers-and-protect-people
75. *WhatsApp Account Takeovers and Hack Threats in 2026*. https://news.cybergates.org/en/articles/whatsapp-account-takeover-hack-threats-and-protection-2026
76. *WhatsApp has removed 9400 accounts linked to digital ...*. https://www.facebook.com/indianstartupnews/posts/whatsapp-has-removed-9400-accounts-linked-to-digital-arrest-scams-and-impersonat/1592558835837009
77. *OTP for Fintech: 2FA, KYC, and Transactions - StartMessaging Blog*. https://startmessaging.com/blog/otp-fintech-india
78. *Modus Operandi and Precautions to be taken against ... Vikaspedia https://socialwelfare.vikaspedia.in › be-aware-and-beware-*. https://socialwelfare.vikaspedia.in/viewcontent/social-welfare/financial-inclusion/be-aware-and-beware-/modus-operandi-and-precautions-to-be-taken-against-fraudulent-transactions-banks?lgn=en
79. *SMS OTP for Fintech in India 2026: RBI 2FA, DPDP, and DLT ...*. https://www.messagecentral.com/blog/sms-otp-fintech-india
80. *Combating Fraud Waste and Abuse FWA - Modus Operandi*. https://www.modusoperandi.com/solutions/combating-fraud-waste-and-abuse-fwa.html
81. *Frauds and Cybercrimes Modus Operandi societegenerale.asia https://www.societegenerale.asia › Information › F...*. https://www.societegenerale.asia/fileadmin/user_upload/Societe_Generale_websites/Asia/India/Regulatory_Information/Information/Frauds_and_Cybercrimes_Modus_Operandi.pdf
82. *Verification Code Scam: What It Is and How to Avoid It*. https://www.savisecurity.com/glossary/verification-code-scam
83. *What's a verification code and why would someone ask me ...*. https://consumer.ftc.gov/consumer-alerts/2024/03/whats-verification-code-why-would-someone-ask-me-it
84. *WhatsApp And Signal Accounts Are Under Attack—What ...*. https://www.forbes.com/sites/daveywinder/2026/03/10/new-signal-and-whatsapp-hack-attacks-confirmed-security-agency-warns
85. *WhatsApp Account Hacked? Expert Help & Prevention Guide*. https://www.justanswer.com/smartphones/sfdh4-account-hacked-whatsapp-someone-access-whatsapp.html
86. *WhatsApp hacked? How to detect, recover, and lock it down*. https://www.eset.com/blog/en/home-topics/privacy-and-identity-protection/whatsapp-hacked-what-to-do
87. *Public Advisory on Online Lending Companies*. https://cybercrime.doj.gov.ph/public-advisory-on-online-lending-companies
88. *How to avoid fraud and scams this holiday season*. http://atb.com/personal/good-advice/banking-and-security-tips/how-to-avoid-fraud-and-scams-this-holiday-season
89. *Consumer Alerts*. https://consumer.ftc.gov/consumer-alerts
90. *Can you spot a fake loan text scam?*. https://consumer.ftc.gov/consumer-alerts/2026/01/can-you-spot-fake-loan-text-scam
91. *How to avoid a side hustle scam Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov › consumer-alerts › 2026/02 › h...*. https://consumer.ftc.gov/consumer-alerts/2026/02/how-avoid-side-hustle-scam
92. *CISA, NSA, FBI, MS-ISAC Publish Guide on Preventing ...*. https://www.cisa.gov/news-events/news/cisa-nsa-fbi-ms-isac-publish-guide-preventing-phishing-intrusions
93. *FCC Issues Consumer Alert on Bank Impersonation Scams*. https://communicationsdaily.com/article/2026/07/22/fcc-issues-consumer-alert-on-bank-impersonation-scams-2607210067?BC=bc_6a60332c3790b
94. *Text Message Alerts*. https://www.usd232.org/family-resources/alerts/text-message-alerts
95. ***Alert** Officers are on scene in the area of Germantown ...*. http://facebook.com/Germantownpolice/posts/alertofficers-are-on-scene-in-the-area-of-germantown-middle-school-regarding-an-/945972714384185
96. *Emergency Contact Information | Pacific University*. http://pacificu.edu/directory/student-affairs/parent-family-support/emergency-contact-information
97. *SMS/Text Notifications*. https://www.ccpsva.org/parentsfamilies/smstext-notifications
98. *fema. gov/blog/ipaws-wireless-emergency-alerts-help- ...*. https://www.facebook.com/FEMA/posts/last-month-local-authorities-in-arizona-used-femas-integrated-public-alert-and-w/1438463814978135
99. *Tapvox | Utility Communications Orchestration*. http://tapvox.co.uk/resources
100. *Flight Status*. https://www.flyfrontier.com/manage-travel/flight-status?mobile=true
101. *IT Outage Notification Software | Planned and Unplanned*. https://www.snapcomms.com/solutions/it-outage-notification
102. *SMS Marketing Solutions for Banks & Financial Services*. https://www.infobip.com/sms/financial-services
103. *OTP in banking: Optimize Your Protection Against Fraud*. https://www.sopranodesign.com/learn/otp-in-banking-optimize-your-protection-against-online-banking-fraud
104. *The OWASP Risk Rating Methodology and SimpleRisk*. https://www.simplerisk.com/blog/owasp-risk-rating-methodology-and-simplerisk
105. *OWASP Risk Rating Methodology*. https://owasp.org/www-community/OWASP_Risk_Rating_Methodology
106. *OWASP Risk Rating Calculator*. https://risk.advercyber.com/
107. *OWASP Risk Rating Calculator - q2secassessment.github.io*. https://q2secassessment.github.io/owasp-risk-rating
108. *Digital Arrest Scams: India's Fastest-Growing Cybercrime Crisis*. https://frankonfraud.com/wp-content/uploads/2026/01/Digital-Arrest-Scams-Explained.pdf
109. *Cybercrime complaints cross 19 lakh in 2024; 97% drop in ...*. https://ddnews.gov.in/en/cybercrime-complaints-cross-19-lakh-in-2024-97-drop-in-spoofed-calls-post-new-measures
110. *Digital arrest scams, though still rampant, are diminishing. ...*. https://www.facebook.com/theprintindia/posts/digital-arrest-scams-though-still-rampant-are-diminishing-cases-of-digital-arres/960138336616381
111. *“Digital Arrest” Scams in India: Fear, Fraud, and the Collapse ...*. https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece
112. *UPI and QR Code Fraud in India 2026: Pay vs Receive*. https://cybersecify.com/blog/upi-qr-code-fraud-india-2026
113. *UPI Scam in India (2025) | ThreatLens AI*. https://threatlens.xyz/blogs/upi-scam-india
114. *UPI collect requests: The simple trick scammers use to take ...*. https://www.moneycontrol.com/news/business/personal-finance/upi-collect-requests-the-simple-trick-scammers-use-to-take-money-from-your-account-13864173.html
115. *KYC Frauds*. https://www.canarabank.bank.in/kyc-frauds
116. *Homoglyph attack detection in email phishing Stack Overflow 2 answers · 12 years ago*. https://stackoverflow.com/questions/22448369/homoglyph-attack-detection-in-email-phishing
117. *Homoglyph*. https://en.wikipedia.org/wiki/Homoglyph
118. *What is Smishing (SMS Phishing)?*. http://sentinelone.com/cybersecurity-101/cybersecurity/what-is-smishing
119. *Adversarial concept drift detection under poisoning attacks for ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC9162121
120. *Adversarial concept drift detection under poisoning attacks ...*. https://link.springer.com/article/10.1007/s10994-022-06177-w
121. *WhatsApp Developing Scam Alert to Detect Fraud Messages*. https://www.medianama.com/2026/06/223-whatsapp-scam-alert-feature
122. *Know If a Message Is a ScamBefore You Click*. http://protexo.ai/
123. *About end-to-end encryption | WhatsApp Help Center*. https://faq.whatsapp.com/820124435853543
124. *Phishing Alert - Beware of Fraudulent “WhatsApp Security Centre” Pages Hijacking Accounts*. https://www.hkcert.org/security-bulletin/phishing-alert-beware-of-fraudulent-whatsapp-security-centre-pages-hijacking-accounts_20260612
125. *Detecting SMS Spam in the Age of Legitimate Bulk Messaging*. https://dl.acm.org/doi/10.1145/2939918.2939937
126. *A comprehensive survey on social engineering attacks, countermeasures, case study, and research challenges - ScienceDirect*. http://sciencedirect.com/science/article/abs/pii/S0306457324002875
127. *Localized Phishing Simulations | Adaptive Security*. https://www.adaptivesecurity.com/blog/new-release-global-phishing-scenarios
128. *Spam filtering for short messages - ACM Digital Library*. https://dl.acm.org/doi/10.1145/1321440.1321486
129. *Phishing emails and messages are designed to trick you ...*. https://www.facebook.com/canarabank/posts/phishing-emails-and-messages-are-designed-to-trick-you-into-revealing-sensitive-/891642349857315
130. *Federal Trade Commission | Protecting America's Consumers*. http://ftc.gov/
131. *FTC Issues Annual Report to Congress on Agency's Actions to ...*. https://www.ftc.gov/news-events/news/press-releases/2025/12/ftc-issues-annual-report-congress-agencys-actions-protect-older-adults
132. *Consumer Sentinel Network | Federal Trade Commission*. https://www.ftc.gov/terms/consumer-sentinel-network
133. *Text Scams to be Aware of | Rally Credit Union Text Scams to be Aware of 📱*. http://rallycu.com/text-scams-to-be-aware-of
134. *Consumer Advice | Federal Trade Commission (.gov)*. https://consumer.ftc.gov/consumer-alerts/2025/07/scammy-texts-offering-refunds-amazon-purchases
135. *'Digital Arrest' Scam Duped Nearly 3 Lakh Indians, Cost Rs ...*. https://www.news18.com/india/digital-arrest-scam-duped-nearly-3-lakh-indians-cost-rs-4057-crore-since-2022-exclusive-ws-l-10192258.html
136. *Digital arrest scam*. https://en.wikipedia.org/wiki/Digital_arrest_scam
137. *Filing a Complaint on National Cyber Crime Reporting Portal*. https://cybercrime.gov.in/Webform/crmcondi.aspx
138. *Some jewelry is a scam. When I learned about "gold plated" or ...*. https://www.facebook.com/helloadorn/videos/handmade-jewelry-that-lasts-/24194112216876013
139. *How to Spot and Avoid WhatsApp Scams*. https://www.rbl.bank.in/blog/banking/safe-banking/common-whatsapp-scams-in-india
140. *Government Alert: Beware of WhatsApp Scams 2026 and ...*. https://nyayneeti.com/government-alert-beware-of-whatsapp-scams-2026
141. *A message that looks urgent could be a scam. Fraudsters ...*. https://www.instagram.com/p/DaQK_Nrjsrx
142. *ShreeHari: Premium Gold-Plated Jewellery Manufacturer and ...*. https://www.shreehari.co/
143. *Utility Customer SMS Notifications: Best Practices & Proven Tips*. https://www.dialmycalls.com/blog/inform-utilities-customers-sms-text-message
144. *Integrated Public Alert & Warning System*. http://fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system
145. *General Public*. https://www.fema.gov/emergency-managers/practitioners/integrated-public-alert-warning-system/public
146. *Amber Alerts*. https://www.azdps.gov/amber-alerts
147. *AMBER Alert: Home*. https://amberalert.ojp.gov/%3Cfront%3E
148. *How to Reduce False Positives Using Connected Intelligence*. https://cofense.com/Blog/How-to-Reduce-False-Positives-Using-Connected-Intelligence
149. *Smishing Detection Using Fine-Tuned BERT - IEEE Xplore*. https://ieeexplore.ieee.org/abstract/document/11268259
150. *Detecting Smishing Messages Using BERT and Advanced NLP ...*. https://link.springer.com/article/10.1007/s42979-024-03532-7
151. *Cybersecurity and Cyber-Enabled Fraud*. http://finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/cybersecurity
152. *How to Comply With CAN-SPAM - Privacy Policy Generator*. https://www.privacypolicygenerator.info/can-spam
153. [Press Releases [ Page 1 of 5 ] - Modus Operandi](https://www.modusoperandi.com/press-releases.html)
154. *Modus Operandi - Smarter Decisions. Delivered*. https://www.modusoperandi.com/
155. *OTP QR Generator*. https://www.deepnetsecurity.com/tools/otp-qr-generator
156. *Modus Operandi - Crunchbase Company Profile & Funding*. https://www.crunchbase.com/organization/modus-operandi
157. *Videos - Modus Operandi*. https://www.modusoperandi.com/videos.html
158. *Social Media and Stock Tip Scams – Investor Alert*. https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/social-media-stock-scams
159. *Investor Alert: Ramp-and-dump scams surge as fraudulent "investment groups" target unsuspecting investors*. http://finance.yahoo.com/markets/stocks/articles/investor-alert-ramp-dump-scams-150000985.html
160. *'Pump and dump' trading social media influencers charged ...*. https://www.semafor.com/article/12/14/2022/pump-and-dump-trading-social-media-influencers-charged-by-sec
161. *Pump and dump schemes*. https://www.fca.org.uk/investsmart/pump-and-dump-schemes
162. *'Pump and dump' scams create high alert for investors*. https://www.youtube.com/watch?v=Hudct9zBLIM
163. *Consumer Advice | Federal Trade Commission*. http://consumer.ftc.gov/
164. *Refund Programs: Frequently Asked Questions | Federal Trade ...*. https://www.ftc.gov/enforcement/recent-ftc-cases-resulting-refunds/refund-programs-frequently-asked-questions
165. *That overdue toll text could be fake 🚨 In 2025, the FTC ... Facebook · Ion Bank 1 month ago*. https://www.facebook.com/ionbank/videos/that-overdue-toll-text-could-be-fake-in-2025-the-ftc-received-more-than-1-millio/2447180116693292
166. *New trends in reports of imposter scams Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov › consumer-alerts › 2026/05 › n...*. https://consumer.ftc.gov/consumer-alerts/2026/05/new-trends-reports-imposter-scams
167. *Retired Bank Employee loses ₹9.1 lakh in fake electricity ...*. https://hyderabadmail.com/elderly-hyderabad-man-loses-9-1-lakh-fake-electricity-bill-scam
168. *Fake Electricity Bill Disconnection Scam — How It Works and ...*. https://scamdekho.in/blog/fake-electricity-bill-scam-india
169. *Consumer Advice | Federal Trade Commission Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov*. https://consumer.ftc.gov/
170. *Job Scams | Consumer Advice Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov › articles*. https://consumer.ftc.gov/articles/job-scams
171. *That “Loan Approved” Text Is a Scam—Here's What to Do Get Out of Debt Guy https://getoutofdebt.org › ... › Credit Repair Scam*. https://getoutofdebt.org/230277/ftc-fake-loan-text-scam-warning-2026
172. *Romance Scams | Federal Trade Commission*. https://www.ftc.gov/romance-scams
173. *QR code scam on social media hijacks WhatsApp accounts ... - MSN*. https://www.msn.com/en-in/money/news/qr-code-scam-on-social-media-hijacks-whatsapp-accounts-fake-work-from-home-offers-trigger-fraud/ar-AA1Vg8Ab
174. *WhatsApp users unknowingly link hackers’ devices | Cybernews*. https://cybernews.com/security/whatsapp-users-tricked-into-linking-hacker-devices
175. *How to link a device with QR code ...*. https://faq.whatsapp.com/878854700132604
176. *How to link a device with QR code - web and desktop - WhatsApp*. https://faq.whatsapp.com/887084088859510
177. *Never share your 6-digit WhatsApp code! That code is your ... Instagram · Get Social 22 May 2026*. https://www.instagram.com/reel/DYontZxtwUV
