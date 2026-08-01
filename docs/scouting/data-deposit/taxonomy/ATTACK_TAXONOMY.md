# ATTACK / VALUE / QUANTIFICATION TAXONOMY — Message Notification Router

**Purpose:** Deep taxonomies to power the HackerRank Orchestrate (Aug 2026) *Message Notification Router* — richer than the 11 coarse labels (`personal, urgent, event, payment, business_update, promotion, greeting, forward, spam, scam, unknown`). Every entry below carries detection signals that map onto `message_type` labels and a quantified routing framework (Part C).

**Method & provenance (read before trusting):**
- Evidence gathered 2026-08-02 via the Parallel.ai search/extract API (4 rotating keys) + rivalsearch (multi-engine). ~112 unique queries, each run **one-per-request** for unambiguous query→result attribution (top-5 kept), plus 16 full-page extractions.
- **Canonical raw data:** `raw_search_corrected.jsonl` (112 queries × top-5, 0 failures). `raw_search_results.jsonl` / `raw_search2.jsonl` are superseded (batched requests returned results in an order that could not be reliably attributed to queries; kept for audit only). Deep-extracted page texts: `extracted/*.txt` (contents verified by full-page extraction).
- **`[E]` = evidence URL from the corrected search run** (or a deep-extracted page, or rivalsearch where noted). **`[SYN]` = synthesis/analysis by the author** (scripts, keywords, severity/frequency ratings) — grounded in the cited sources but not verbatim quotes. Nothing was fabricated; where only a title/snippet was seen, claims stay at the level the snippet supports.

---

# PART A — ATTACK / SCAM TAXONOMY (42 types, India-first, global coverage)

**Scoring conventions used below:**
- **Severity** = worst realistic impact if the victim complies: `F`=financial loss, `C`=credential/account takeover, `S`=physical/safety/emotional harm, each 1-10; **overall** = max, biased up for irreversibility (UPI/crypto transfers are near-irreversible).
- **Frequency** = relative prevalence of this scam in Indian WhatsApp/SMS traffic: VH=very high, H=high, M=medium, L=low, E=emerging. [SYN, grounded in cited sources where noted]
- **Cialdini** = influence principles exploited (Authority, Urgency, Scarcity, Social Proof, Liking, Reciprocity, Commitment/Consistency) + Fear (F) where dominant.
- **Unit 42** = mapping to the 2025 Unit 42 Global Incident Response Report: Social Engineering Edition: high-touch compromise, voice-based lures/deepfake voice, smishing, MFA bombing, help-desk manipulation, urgency + misplaced trust as enablers (>1/3 of IR cases began with social engineering). [E: https://unit42.paloaltonetworks.com/2025-unit-42-global-incident-response-report-social-engineering-edition/]

## A1. ACCOUNT TAKEOVER & CREDENTIAL THEFT

### 1. OTP / verification-code theft ("I sent you an OTP by mistake")
- **How it works [SYN]:** Caller or chat contact claims to be WhatsApp support, a friend, or a telecom rep and says a 6-digit code was "accidentally" sent to the victim's number; victim relays it. The code is the victim's *own* WhatsApp (or bank/UPI) login OTP → account/transaction takeover.
- **Triggers:** Authority, Urgency, Liking, F. **Detection signals:** "share/forward the OTP", "accidentally sent", "verify your account", 6-digit code context, unknown +91 numbers, WhatsApp "support" claims (WhatsApp never calls for OTPs), friend's account behaving oddly.
- **Severity:** F9 C10 S2 → **9**. **Frequency:** VH (most common WhatsApp ATO vector).
- **Cialdini:** Authority, Urgency, Liking. **Unit 42:** MFA-baiting / MFA-bombing family; high-touch compromise.
- **Evidence:** https://www.tribuneindia.com/news/india/whatsapp-scam-heres-how-fraudsters-hijack-accounts-using-otp-trick/ · https://ashishagrawalcyber.com/otp-scams-in-india/ · https://cyberscamcheck.com/whatsapp-scams-guide.html (extracted) · https://www.dmifinance.in/beware-of-otp-scamsters/ (extracted)

### 2. WhatsApp account hijack ("friend" asks for the code, then begs for money)
- **How it works:** Attacker takes over contact A's account (via #1 or malware), then messages A's whole contact list: "I'm in trouble / can you receive an OTP for me?" or straight money requests "as A". Trust in a known identity is the payload.
- **Triggers:** Liking, Authority, Urgency, F. **Signals:** known contact with out-of-character asks; "I lost my phone, this is my new number"; OTP relay requests; money request to a different UPI ID than usual; reply rate/style mismatch.
- **Severity:** F8 C10 S2 → **9**. **Frequency:** H–VH.
- **Cialdini:** Liking, Authority. **Unit 42:** impersonation of trusted identities; trust as the exploited control.
- **Evidence:** https://www.newindianexpress.com/lifestyle/tech/2025/Oct/08/whatsapp-scams-on-the-rise-how-hackers-exploit-trust-to-hijack-accounts (extracted) · https://cyberscamcheck.com/whatsapp-scams-guide.html (extracted) · https://www.police.gov.sg/Media-Hub/News/2026/03/20260312_police_advisory_involving_the_compromise_of_whatsapp_accounts (SPF advisory) · https://www.kaspersky.com/blog/whatsapp-account-hacked/53069/

### 3. SIM swap / SIM hijack
- **How it works:** Fraudster obtains victim's personal data (phished or bought), contacts the telco pretending to be the victim, gets a duplicate SIM, then intercepts OTPs to drain bank/UPI/wallet accounts; victim's phone suddenly loses signal.
- **Triggers:** F (victim discovers by shock), Authority (telco/employee), Urgency. **Signals (precursor messages):** phishing SMS harvesting Aadhaar/PAN/DOB; "your SIM is being upgraded" messages; followed by mass OTP bursts from banks.
- **Severity:** F10 C10 S3 → **10**. **Frequency:** M–H (police-tracked pattern).
- **Cialdini:** Authority, F. **Unit 42:** identity-system manipulation; high-touch compromise.
- **Evidence:** https://www.axis.bank.in/fraud-awareness/prevent-frauds/sim-swap-fraud · https://en.wikipedia.org/wiki/SIM_swap_attack · https://www.bbc.com/news/articles/c14g47vmkevo

### 4. Fake KYC / account-blocked phishing
- **How it works:** SMS/WhatsApp: "Your Aadhaar/bank KYC expires in 24 hours; account will be BLOCKED — update now: <link>". Link = credential-harvesting or malware page. Called "the single biggest banking scam in India today" by recovery trackers; RBI has repeatedly clarified no bank ever asks customers to update KYC via a link, app install, or call.
- **Triggers:** Authority, Urgency, F. **Signals:** "KYC expiry/blocked", sender IDs like `AD-SBIN` spoofed or plain +91 mobiles, short expiry deadlines, links ≠ bank domain, pressure to "verify" Aadhaar/PAN/OTP.
- **Severity:** F9 C10 S2 → **9**. **Frequency:** VH.
- **Cialdini:** Authority, Urgency. **Unit 42:** smishing; urgency as enabler; help-desk-style fast-track pressure.
- **Evidence:** https://righttoinformation.wiki/fake-kyc-update-scam-india (extracted) · https://scamalert.run/learn/kyc-scam · https://www.rbl.bank.in/prevention-of-kyc-fraud · https://munsifdaily.com/kyc-update-sms-what-rbi-wants-you-to-know/

### 5. Generic phishing link / smishing (bank, wallet, "refund")
- **How it works:** Bulk SMS/WhatsApp with a lookalike link ("your ₹4,999 refund failed", "claim cashback", "renew your policy") → fake login page harvests netbanking/UPI PIN, or installs malware.
- **Triggers:** Urgency, Authority, Greed (Scarcity of "limited offer"). **Signals:** URL typosquats (`sbi-update.in`, `paytm-verify.com`), shorteners, "login to claim", unsolicited sender, generic greetings, `http` links.
- **Severity:** F9 C9 S2 → **9**. **Frequency:** VH (bulk channel).
- **Cialdini:** Authority, Urgency, Scarcity. **Unit 42:** smishing + phishing as top delivery mechanism; SEO-poisoned lookalikes.
- **Evidence:** https://www.fcc.gov/avoid-temptation-smishing-scams (FCC) · https://www.softechalert.com/cyber-security-digital-safety/security-guides/articles/identify-suspicious-links-in-messages-whatsapp-sms-guide · https://www.ndtvprofit.com/personal-finance/upi-frauds-on-the-rise-in-india-types-of-scams-and-how-to-avoid-them (extracted)

### 6. Vishing (bank "employee" call/SMS callback)
- **How it works:** Call + follow-up SMS from "bank/RBI/telecom": card blocked, loan approved, reward points expiring → victim asked to share OTP/UPI PIN or install screen-sharing. RBI and Delhi Police publish dedicated warnings.
- **Triggers:** Authority, Urgency, F. **Signals:** callback requests, "bank employee" from mobile number, OTP/ PIN/ CVV asks, remote-app installs (AnyDesk/TeamViewer), reward-point expiry panic.
- **Severity:** F10 C9 S2 → **10**. **Frequency:** H.
- **Cialdini:** Authority, Urgency. **Unit 42:** voice-based lures; help-desk manipulation; high-touch compromise.
- **Evidence:** https://www.livemint.com/money/personal-finance/rbi-warns-against-fraud-calls-messages-emails-and-otp-scams-11648092776243.html (RBI warnings) · https://cyber.delhipolice.gov.in/vishing.html (Delhi Police) · https://www.group-ib.com/resources/knowledge-hub/vishing

## A2. PAYMENT & TRANSACTION FRAUD

### 7. UPI collect/request ("pay request") scam
- **How it works:** Fraudster sends a UPI *collect* request disguised as "refund/prize/salary credit" or a garbled `pay <amount>` request; victim approves believing they are *receiving* money — it actually debits.
- **Triggers:** Greed, Urgency, Confusion (authority of the payment UI itself). **Signals:** "collect request" / "pay request" notifications, amounts with odd decimals (₹9,999.99), "refund/prize/cashback" framing, unknown sender VPA.
- **Severity:** F9 C4 S1 → **9**. **Frequency:** H–VH.
- **Cialdini:** Authority, Scarcity. **Unit 42:** misuse of trusted platform flows (impersonating routine activity).
- **Evidence:** https://legalclarity.org/upi-collect-request-rules-risks-and-discontinuation · https://paytm.com/blog/bill-payments/upi-autopay/signs-fake-upi-collect-request-2/ · https://phishbowl.in/2026/04/11/upi-scam-collect-request-scam

### 8. QR code scam ("scan to receive payment")
- **How it works:** Victim asked to scan a QR to "receive" money/refund; QR is a payee code → money leaves victim's account. Common in fake customer-support and COD-return flows.
- **Triggers:** Greed, Authority, Urgency. **Signals:** "scan this QR to get refund/prize", QR images inside chats from unknown senders, customer-care contexts.
- **Severity:** F9 C3 S1 → **9**. **Frequency:** H.
- **Cialdini:** Authority, Greed. **Unit 42:** weaponized routine flows.
- **Evidence:** https://www.indiatoday.in/information/story/fake-qr-codes-how-to-spot-and-avoid-upi-payment-scams-2946105-2026-07-12 · https://consumer.ftc.gov/consumer-alerts/2023/12/scammers-hide-harmful-links-qr-codes-steal-your-information (FTC) · https://it.uic.edu/news-stories/security-and-qr-codes

### 9. Bank/brand impersonation (fake alerts from "SBI"/"HDFC"/"Amazon"/"Flipkart")
- **How it works:** SMS/WhatsApp using the bank's name or a spoofed sender ID: "transaction failed", "card blocked", "₹XX debited — dispute here" → link/phone number leads to phishing or a fake executive. SBI/HDFC run public warning campaigns.
- **Triggers:** Authority, Urgency, F. **Signals:** sender ID oddities, "customer care" mobile numbers, transaction amounts the user never made, links, urgent "dispute within 24h".
- **Severity:** F9 C8 S2 → **9**. **Frequency:** VH.
- **Cialdini:** Authority, Urgency. **Unit 42:** impersonation of trusted entities; urgency.
- **Evidence:** https://www.news18.com/business/hdfc-sbi-warn-customers-against-fake-sms-by-fraudsters-7362937.html · https://rmaindia.org/rbi-guidelines-for-upi-fraud-prevention-in-banks · https://www.angelone.in/news/beware-of-fake-rbi-calls-your-bank-account-is-not-about-to-be-blocked

### 10. Fake customer support / refund scam
- **How it works:** Victim googles "X customer care" or is DMed a support account; "executive" processes a "refund" by taking OTP, UPI PIN, or screen-share; or charges a "processing fee".
- **Triggers:** Authority, Urgency, Reciprocity (we owe you a refund). **Signals:** "refund", "we accidentally charged you", screen-share requests, OTP asks, verified-badge mismatch, number found outside official app.
- **Severity:** F9 C8 S2 → **9**. **Frequency:** H.
- **Cialdini:** Authority, Reciprocity. **Unit 42:** help-desk manipulation; high-touch compromise.
- **Evidence:** https://consumer.ftc.gov/consumer-alerts/2020/08/hang-fake-refund-calls (FTC) · https://indianexpress.com/article/technology/one-wrong-call-how-fake-helpline-numbers-are-scamming-people-out-of-their-money-10272641/ · https://the420.in/online-banking-fraud-phishing-upi-remote-access/ (extracted)

### 11. Courier / parcel-pending scam (FedEx/BlueDart/India Post "customs hold")
- **How it works:** "Your parcel is pending; pay ₹500 customs/delivery fee to release it" or "track here" → payment to fraudster or malware link. NCSC (UK) documents the malware variant; Indian variants add customs/NDRF framing; India Post impersonation documented by BusinessLine.
- **Triggers:** Urgency, Authority, F (parcel will be returned). **Signals:** "parcel pending/hold", "customs", small fee (₹99–₹1,999) to "release", tracking links to non-carrier domains, sender unknown.
- **Severity:** F7 C8 S1 → **8**. **Frequency:** VH (bulk SMS staple).
- **Cialdini:** Authority, Urgency. **Unit 42:** smishing; routine-activity mimicry.
- **Evidence:** https://righttoinformation.wiki/fedex-courier-scam-recovery · https://www.thehindubusinessline.com/portfolio/personal-finance/parcel-fraud-fake-courier-india-post-customs-scam-safety-tips/article70975246.ece · https://www.ncsc.gov.uk/guidance/scam-missed-parcel-sms-messages (extracted)

### 12. Cash-on-delivery (COD) fake-parcel / unsolicited parcel scam
- **How it works:** Unsolicited low-value parcel arrives COD, or SMS claims a COD order needs confirmation; victim pays "delivery/confirmation fee" or is charged for goods never ordered; variants collect address data.
- **Triggers:** Confusion, Authority (delivery company), Urgency. **Signals:** unsolicited COD, "confirm your order", delivery agents with no order history, calls right before delivery.
- **Severity:** F6 C4 S1 → **6**. **Frequency:** M–H.
- **Cialdini:** Authority, Commitment (order already placed). **Unit 42:** impersonation of logistics workflows.
- **Evidence:** https://the420.in/cod-parcel-delivery-scam-alert-fcrf/ · https://help.celcomdigi.com/en/support/solutions/articles/70000671990-cash-on-delivery-scam

### 13. Gold bar / "gift parcel" delivery-fee scam (WhatsApp Gold family)
- **How it works:** "You won a gold bar/iPhone/Diwali gift — pay ₹X courier/customs/insurance to receive it." Classic advance-fee. "WhatsApp Gold" invite variants (premium WhatsApp upgrade) are the same lure for account takeover.
- **Triggers:** Greed (Scarcity), Authority, Urgency. **Signals:** "gift/prize won", delivery fee for free items, gold/iPhone framing, "official" WhatsApp invite links.
- **Severity:** F7 C7 S1 → **7**. **Frequency:** M (resurgent; ~10-yr-old pattern).
- **Cialdini:** Scarcity, Authority. **Unit 42:** trust in official-looking lures.
- **Evidence:** https://whyy.org/articles/delaware-fraud-scam-gold-bars-older-adults (gold-bar advance-fee) · https://www.straitstimes.com/singapore/beware-of-scam-variants-involving-parcels-and-gold-bars · https://media.www.kent.ac.uk/se/54138/WhatsAppgoldscam.pdf (WhatsApp Gold) · https://www.infosecurity-magazine.com/news/dont-fall-for-the-whatsapp-gold/

### 14. Utility disconnection scams — electricity bill
- **How it works:** SMS/WhatsApp: "Your electricity will be disconnected in 2 hours — pay ₹2,400 here: <link>" or fake "smart meter" updates. India's fake power-bill wave documented by The Hindu; global utilities (e.g., Duke Energy) publish matching fraud pages.
- **Triggers:** Authority, Urgency, F. **Signals:** disconnection threats, power-company name without registered sender ID, payment links, odd amounts, "pay immediately".
- **Severity:** F7 C6 S1 → **7**. **Frequency:** H–VH.
- **Cialdini:** Authority, Urgency. **Unit 42:** smishing + urgency.
- **Evidence:** https://scamdekho.in/blog/fake-electricity-bill-scam-india · https://www.duke-energy.com/customer-service/report-fraud-and-scams · https://www.ndtvprofit.com/personal-finance/upi-frauds-on-the-rise-in-india-types-of-scams-and-how-to-avoid-them (extracted; refund-lure variants)

### 15. Gas cylinder (LPG) booking & delivery scams
- **How it works:** Fake "Immediate delivery" ads / messages asking for advance or app install; fake delivery agents collecting "cylinder advance" via UPI; police alerts issued in Kerala; LPG providers warn against fake delivery messages.
- **Triggers:** Urgency (empty cylinder = household crisis), Authority. **Signals:** "immediate delivery", advance payment asks, unofficial booking links/APKs, agent demanding UPI.
- **Severity:** F6 C5 S1 → **6**. **Frequency:** M–H (regional spikes).
- **Cialdini:** Authority, Urgency. **Unit 42:** routine-activity mimicry (booking workflows).
- **Evidence:** https://www.thehindu.com/news/national/kerala/police-issue-alert-against-gas-cylinder-booking-scam/article70772293.ece · https://www.goodreturns.in/personal-finance/gas-cylinder-booking-rules-how-to-avoid-lpg-scams-for-indane-gas-bharat-gas-hp-gas-latest-advisory-1520707.html · https://www.outlookmoney.com/news/beware-of-fake-lpg-delivery-messages-lpg-providers-advise-caution-on-otp-use

### 16. FASTag / toll recharge scam
- **How it works:** "Your FASTag is deactivated/low balance — recharge to avoid penalty" → phishing link or fake recharge; NHAI warns against fake FASTag websites/QR codes; FTC flags the identical US toll-text variant.
- **Triggers:** Authority, Urgency, F. **Signals:** "FASTag deactivated", toll penalty threats, links to non-NHAI domains, unknown sender.
- **Severity:** F6 C6 S1 → **6**. **Frequency:** H.
- **Cialdini:** Authority, Urgency. **Unit 42:** smishing.
- **Evidence:** https://financialnewsindia.com/news/fastag-scam-alert-nhai-warns-against-fake-websites-and-qr-codes · https://www.indiaherald.com/Politics/Read/994885662/-FASTag-Scam-Alert-Dont-Let-Fake-Links-Drain-Your-Money · https://consumer.ftc.gov/consumer-alerts/2025/01/got-text-about-unpaid-tolls-its-probably-scam (FTC)

### 17. Utility meter "cashback" / refund scams
- **How it works:** "You are due a ₹1,500 meter refund — click to claim" (variant of #5/#14 with a payout lure). [SYN — pattern from KYC/refund evidence]
- **Triggers:** Greed, Authority. **Signals:** unsolicited refund/claim notices, links, "processing fee" for refunds.
- **Severity:** F7 C6 S1 → **7**. **Frequency:** M.
- **Cialdini:** Scarcity, Reciprocity. **Unit 42:** phishing lures.
- **Evidence:** https://www.ndtvprofit.com/personal-finance/upi-frauds-on-the-rise-in-india-types-of-scams-and-how-to-avoid-them (extracted; refund-lure types) · https://consumer.ftc.gov/consumer-alerts/2020/08/hang-fake-refund-calls (FTC refund-call pattern)

## A3. INVESTMENT, EMPLOYMENT & RELATIONSHIP FRAUD

### 18. Stock-tip / share-trading WhatsApp & Telegram groups
- **How it works:** Victim added to "SEBI-registered" group; fake profits screenshotted; victim invests via app or direct UPI to "broker"; group goes dark. Documented ₹1.3-crore losses in Indian press; I4C (Centre's cybercrime unit) warns against investment scams on WhatsApp/Telegram; US SEC's Investor.gov publishes matching alerts.
- **Triggers:** Greed, Social Proof (fake profit screenshots), Authority ("SEBI/analyst"). **Signals:** unsolicited group adds, profit screenshots, "100% returns", app installs outside stores, UPI to personal VPAs, pressure to act fast.
- **Severity:** F10 C6 S2 → **10**. **Frequency:** H–VH (I4C-flagged).
- **Cialdini:** Social Proof, Authority, Scarcity. **Unit 42:** social-proof-driven high-touch compromise.
- **Evidence:** https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/gateway-to-investment-scams (SEC) · https://www.cnbctv18.com/technology/inside-the-world-of-investment-scams-share-trading-frauds-targeting-india-how-to-stay-safe-19437093.htm · https://www.newindianexpress.com/india/2026/Jul/07/centres-i4c-warns-against-investment-scams-on-whatsapp-telegram (I4C)

### 19. Crypto / "US stock" investment scam (incl. Morgan Stanley impersonation)
- **How it works:** Same group playbook with crypto/"foreign" broker apps; withdrawals blocked until "tax/fee" paid. Cyberabad police busted a transnational ring impersonating Morgan Stanley; Business Standard documents a ₹79-lakh crypto scam via WhatsApp.
- **Triggers:** Greed, Authority, Scarcity ("limited seats"). **Signals:** fake broker apps, US/international return claims, "withdrawal tax" asks, English-perfect but offshore teams.
- **Severity:** F10 C6 S2 → **10**. **Frequency:** H.
- **Cialdini:** Scarcity, Authority, Social Proof. **Unit 42:** brand impersonation; high-touch.
- **Evidence:** https://www.thehindu.com/news/cities/Hyderabad/transnational-crypto-scam-fraudsters-impersonating-morgan-stanley-busted-by-cyberabad-police/article69244520.ece/ · https://www.business-standard.com/finance/personal-finance/79-lakh-crypto-scam-immigration-officer-duped-via-whatsapp-trading-group-126022000245_1.html

### 20. Task / click-farming scam ("earn ₹800-1,200/task, like videos, rate hotels")
- **How it works:** Real small payments first (trust-building), then "deposit to unlock higher tiers / withdraw earnings"; deposit never returns. FTC/BBB track median losses >$2,000; FTC published dedicated alerts.
- **Triggers:** Greed, Reciprocity (early payouts), Commitment (sunk time). **Signals:** "like/subscribe/rate" tasks, Telegram migration, escalating deposit requirements, crypto deposits, screenshots of "earnings".
- **Severity:** F9 C6 S2 → **9**. **Frequency:** VH (fastest-growing SMS/WhatsApp scam family, 2024-26).
- **Cialdini:** Reciprocity, Commitment, Social Proof. **Unit 42:** trust-building lures; high-touch.
- **Evidence:** https://consumer.ftc.gov/consumer-alerts/2025/08/how-spot-avoid-task-scams (extracted; FTC) · https://scamwise.com/scam-trends/task-job-scams (extracted) · https://consumer.ftc.gov/consumer-alerts/2024/11/task-scams-create-illusion-making-money (FTC)

### 21. Fake job offer / recruitment scam
- **How it works:** "HR Manager at Amazon/TCS" offers work-from-home at ₹35–45k; asks registration/security-deposit/equipment fee; or "interview" that harvests Aadhaar/PAN/bank details. Real message examples documented by Scamcheck.
- **Triggers:** Greed, Authority, Scarcity ("limited seats"). **Signals:** unsolicited offers, fees before hiring, no interview, too-good salary, brand-name typos, Aadhaar/PAN asks pre-offer.
- **Severity:** F8 C8 S2 → **8**. **Frequency:** H–VH.
- **Cialdini:** Authority, Scarcity, Liking. **Unit 42:** employment-themed high-touch compromise.
- **Evidence:** https://scamcheck.tech/scams/job-scam-india (extracted; real message samples) · https://complaintadda.com/en/blog/how-to-report-fake-job-scam-india · https://www.scamradar.in/blog/whatsapp-job-scam-india-2026

### 22. Mule-account recruitment ("part-time job = receive & forward money")
- **How it works:** Recruits ("walkers") hired via Telegram to receive stolen money and forward it, laundering funds; recruits face bank freezes and police cases. Documented by Tribune India and international reporting on Telegram mule recruitment.
- **Triggers:** Greed, Authority ("bank job"). **Signals:** "earn by receiving money", "no work needed", Telegram recruiters, asks for bank details.
- **Severity:** F8 C7 S4 (legal exposure) → **8**. **Frequency:** H (syndicate-scale).
- **Cialdini:** Authority, Greed. **Unit 42:** recruitment-as-infrastructure; laundering via human workflows.
- **Evidence:** https://www.tribuneindia.com/news/business/fraudsters-increasingly-using-india-based-mule-accounts-to-move-stolen-money-report · https://www.straitstimes.com/singapore/courts-crime/money-mules-scam-syndicates-use-telegram-to-recruit-young-people-for-bank-and-singpass-accounts

### 23. Pig-butchering (long-con investment/romance hybrid)
- **How it works:** Weeks-months of grooming via dating/messaging; fake platform shows profits; victim "invests" life savings; platform vanishes. US Secret Service and FBI treat it as a top fraud.
- **Triggers:** Love (Liking), Greed, Commitment. **Signals:** long chat arcs, "guaranteed" platforms, withdrawal excuses, off-app migration, crypto.
- **Severity:** F10 C5 S5 (psychological devastation) → **10**. **Frequency:** M–H globally; E-H in India.
- **Cialdini:** Liking, Commitment, Social Proof. **Unit 42:** highest-touch compromise model.
- **Evidence:** https://www.secretservice.gov/investigations/investmentfraud-pigbutchering (US Secret Service) · https://www.chainalysis.com/glossary/pig-butchering · https://www.propublica.org/article/whats-a-pig-butchering-scam-heres-how-to-avoid-falling-victim-to-one

### 24. Romance scam (dating app → WhatsApp)
- **How it works:** Fake profile builds a relationship, then needs money for "emergency/visa/hospital"; long con or short con. FTC and FBI maintain dedicated pages.
- **Triggers:** Love, Urgency, Reciprocity. **Signals:** refuses video calls, quick "I love you", asks to move to WhatsApp, money for "flights/visa/medical", gift-card/UPI asks.
- **Severity:** F9 C4 S5 → **9**. **Frequency:** M–H.
- **Cialdini:** Liking, Reciprocity, Commitment. **Unit 42:** high-touch; trust exploitation.
- **Evidence:** https://consumer.ftc.gov/articles/what-know-about-romance-scams (extracted; FTC) · https://consumer.ftc.gov/consumer-alerts/2023/02/did-your-dating-app-match-just-ask-you-money (FTC)

### 25. Matrimonial-site scam
- **How it works:** Fake groom/bride profile on matrimonial sites; after chats move to WhatsApp, requests money for "visa/registration/property"; sometimes sextortion bait (RTI Wiki documents a dedicated matrimonial-blackmail scam family in India). [SYN — pattern from romance-scam evidence + RTI matrimonial coverage]
- **Triggers:** Love, Authority, Urgency. **Signals:** profile won't meet, quick shift to WhatsApp, money asks before meeting, foreign-returned persona.
- **Severity:** F8 C5 S5 → **8**. **Frequency:** M.
- **Cialdini:** Liking, Authority. **Unit 42:** high-touch.
- **Evidence:** https://righttoinformation.wiki/matrimonial-blackmail-scam-india · https://consumer.ftc.gov/articles/what-know-about-romance-scams (extracted; shared playbook)

### 26. Lottery / KBC / prize-winner scam
- **How it works:** "You won ₹25 lakh in KBC lottery" → pay processing/tax/verification fees to release the prize; or "click to claim". Perennial Indian favorite; Delhi Police and fact-checkers publish dedicated pages.
- **Triggers:** Greed, Scarcity, Authority (TV brand). **Signals:** unsolicited "winner" messages, prize fees, KBC/Big Billion Day brands, WhatsApp forward chains.
- **Severity:** F7 C6 S2 → **7**. **Frequency:** VH (classic bulk message).
- **Cialdini:** Scarcity, Authority. **Unit 42:** brand impersonation + greed lure.
- **Evidence:** https://factly.in/messages-offering-25-lakh-rupees-lottery-prize-from-kbc-are-fraudulent (Factly fact-check) · https://cyber.delhipolice.gov.in/KBClottery.html (Delhi Police)

### 27. Instant loan app scam ("loan approved in 5 minutes")
- **How it works:** Predatory/rogue apps harvest contacts & photos; after borrowing, they extort with morphed nudes and abusive recovery calls; RBI has cautioned against unauthorized apps; BBC documented the blackmail machinery.
- **Triggers:** Urgency (cash need), F (post-borrowing terror). **Signals:** unsolicited loan offers, app sideloads, "no CIBIL check", upfront "processing fee", contact-permission demands.
- **Severity:** F9 C8 S9 (extortion, self-harm documented) → **10**. **Frequency:** H (RBI-flagged).
- **Cialdini:** Scarcity, Authority, F. **Unit 42:** coercive high-touch; data-harvesting apps.
- **Evidence:** https://www.bbc.com/news/world-asia-india-66964510 (extracted; BBC investigation) · https://www.hindustantimes.com/business-news/instant-loan-app-scam-don-t-fall-prey-to-unauthorised-mobile-apps-cautions-rbi/story-CMeKwbBeC3SQIajOEO4CZL.html · https://www.oneindia.com/india/instant-loan-apps-in-india-don-t-fall-prey-to-scams-important-points-to-consider-before-taking-loa-3416706.html

## A4. FEAR, AUTHORITY & COERCION

### 28. Digital arrest scam
- **How it works:** Caller posing as police/CBI/customs on video call (uniformed, fake station backdrop) places victim under "digital arrest" over a "parcel with drugs/passport found"; demands continuous video presence and money to "clear" the case; victims have lost crores and some died by suicide. Frontline documents it as India's most feared scam; Wikipedia has a dedicated entry.
- **Triggers:** Authority, F, Isolation, Urgency. **Signals:** police/CBI/customs claims, video-call demands, "don't tell anyone", Skype/WhatsApp video, money via UPI "for investigation", refusal to visit a station.
- **Severity:** F10 C7 S9 → **10**. **Frequency:** H (MHA/I4C-flagged).
- **Cialdini:** Authority, F, Scarcity (only way out). **Unit 42:** voice/video-based high-touch coercion; help-desk-grade manipulation of fear.
- **Evidence:** https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece (Frontline) · https://en.wikipedia.org/wiki/Digital_arrest_scam · https://sukhi.in/operations/digital-arrest

### 29. Deepfake voice / AI voice-clone family scam
- **How it works:** 3-30 seconds of a relative's voice cloned from social audio; call: "Mama, I've been arrested — send ₹50,000 to this UPI ID"; exact-sounding family panic.
- **Triggers:** F, Love, Urgency, Authority. **Signals:** panicked relative voice, money to unknown UPI, "police will release me", caller ID unknown, background noise loops, refusal to re-verify.
- **Severity:** F9 C3 S6 → **9**. **Frequency:** E–M (rising, AI-driven).
- **Cialdini:** F, Liking, Authority. **Unit 42:** voice-based lures; generative-AI personalization (explicitly tracked).
- **Evidence:** https://righttoinformation.wiki/ai-voice-scam-recovery (extracted; script + recovery guide) · https://www.thehindu.com/news/national/tamil-nadu/tn-cyber-crime-police-issue-advisory-on-new-scam-involving-ai-voice-cloning/article68113216.ece/amp · https://www.quickheal.co.in/knowledge-centre/deepfake-scam-how-to-spot-ai-video-call-fraud-before-it-costs-you-money

### 30. Family emergency / "relative in trouble" scam (text)
- **How it works:** SMS/WhatsApp from a "new number": "Dad, I broke my phone — this is my new number, transfer ₹X to <VPA> for an emergency/medical bill." Exploits the same love+urgency as #29 without voice.
- **Triggers:** F, Love, Urgency. **Signals:** "new number, old phone broken", urgent medical/legal asks, UPI to unknown VPA, avoid voice calls.
- **Severity:** F8 C3 S5 → **8**. **Frequency:** H (global pattern).
- **Cialdini:** F, Liking. **Unit 42:** identity impersonation; urgency.
- **Evidence:** https://consumer.ftc.gov/consumer-alerts/2018/07/scammers-create-fake-emergencies-get-your-money (FTC) · https://consumer.ftc.gov/articles/scammers-use-fake-emergencies-steal-your-money (FTC)

### 31. Grandparent / elder emergency scam
- **How it works:** Caller poses as grandchild/relative (or "lawyer/doctor" on their behalf): accident, arrest, hospital — send cash/gift cards/UPI now; elders are the target. FBI documents it as a named pattern.
- **Triggers:** Love, F, Authority. **Signals:** "grandson in trouble", intermediary "lawyer/officer", secrecy asks, cash/gift-card/UPI urgency, landline calls.
- **Severity:** F9 C3 S6 → **9**. **Frequency:** M–H (elder-targeted variants rising).
- **Cialdini:** F, Liking, Authority. **Unit 42:** high-touch impersonation.
- **Evidence:** https://www.fbi.gov/news/stories/the-grandparent-scam (FBI) · https://portal.ct.gov/AG/Consumer-Issues/Hot-Scams/The-Grandparents-Scam

### 32. Sextortion / nude video-call blackmail
- **How it works:** Stranger (often "dating app" or wrong-number opener) escalates to video call, records victim, then blackmails with the recording for money/gift cards; Indian syndicates run video-call traps; also weaponized by loan apps (#27). FBI maintains a dedicated sextortion page.
- **Triggers:** F, Shame, Urgency. **Signals:** unsolicited sexy opens, video-call escalation fast, "I have your video", deadline to pay, gift-card/crypto asks, social-media contact list threats.
- **Severity:** F8 C5 S9 → **10**. **Frequency:** H.
- **Cialdini:** F, Scarcity (deadline). **Unit 42:** high-touch; shame-as-leverage campaigns.
- **Evidence:** https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/sextortion (FBI) · https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/sextortion/financially-motivated-sextortion (FBI)

### 33. Fake police / CBI / customs arrest warrant (non-video)
- **How it works:** SMS/WhatsApp/email: "Warrant issued / parcel seized / you are under investigation — call this number"; callers then extract money or OTPs. Precursor to and sibling of digital arrest (#28).
- **Triggers:** Authority, F, Urgency. **Signals:** "warrant/arrest/summons" in text, law-enforcement claims from mobile numbers, "pay fine now".
- **Severity:** F9 C6 S7 → **9**. **Frequency:** H.
- **Cialdini:** Authority, F. **Unit 42:** authority impersonation.
- **Evidence:** https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece (Frontline; arrest-warrant smishing covered in the same survey) · https://cyber.delhipolice.gov.in/KBClottery.html (Delhi Police; official scam pages) · [SYN note: pattern generalized from digital-arrest + vishing evidence above]

### 34. Tech-support scam ("your device is infected / refund from Microsoft")
- **How it works:** Popup/SMS/call claims virus or "renewal fee charged"; victim installs remote-access tool (AnyDesk/TeamViewer) or pays "support"; attacker drains accounts.
- **Triggers:** Authority, F, Urgency. **Signals:** unsolicited "virus detected", remote-tool installs, "Microsoft/Apple support" from unknown numbers, payment to "fix" issues.
- **Severity:** F9 C9 S2 → **9**. **Frequency:** M.
- **Cialdini:** Authority, F. **Unit 42:** help-desk manipulation; remote-access lures.
- **Evidence:** https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/tech-support-scams (FBI) · https://www.bitdefender.com/consumer/support/answer/106621/ · https://the420.in/online-banking-fraud-phishing-upi-remote-access/ (extracted)

### 35. Insurance policy surrender / lapsed-policy scam
- **How it works:** Call/SMS offering "high-value surrender of your lapsed policy" or "policy renewal discount" → collects policy number, then OTP/UPI; or fake agents redirect payouts. [SYN — pattern from bank-impersonation + vishing evidence]
- **Triggers:** Greed, Authority, Urgency. **Signals:** unsolicited policy offers, "surrender value" claims, OTP asks, agent mobile numbers.
- **Severity:** F8 C7 S2 → **8**. **Frequency:** L–M.
- **Cialdini:** Authority, Scarcity. **Unit 42:** financial-brand impersonation.
- **Evidence:** https://www.myinsuranceclub.com/insurance-news/beware-of-fraud-calls-for-your-life-insurance-policy-revival · https://www.insurancesamadhan.com/blog/how-to-avoid-being-tricked-by-callers-claiming-money-in-lapsed-policy/

## A5. MALWARE & CHAIN MANIPULATION

### 36. Malware APK / malicious link delivery (banking trojans, spyware)
- **How it works:** "Track your parcel / get the app / see this photo / update your phone" → sideloaded APK steals SMS-OTPs, credentials, contacts; NCSC's missed-parcel guidance is the canonical write-up; Indian variants masquerade as gas-booking, loan, and delivery apps; banking-trojan families (e.g., Sturnus) tracked by Malpedia.
- **Triggers:** Urgency, Curiosity, Authority. **Signals:** `.apk` links/files, "install to track", unknown sender with file, requests for accessibility/SMS permissions, links to non-store URLs.
- **Severity:** F10 C10 S3 → **10**. **Frequency:** H.
- **Cialdini:** Authority, Urgency. **Unit 42:** malware + smishing convergence.
- **Evidence:** https://www.ncsc.gov.uk/guidance/scam-missed-parcel-sms-messages (extracted) · https://malpedia.caad.fkie.fraunhofer.de/details/apk.sturnus (Malpedia/Fraunhofer) · https://kaval.chat/scams/fake-apk-install-scam/

### 37. WhatsApp Gold / premium-invite hoax
- **How it works:** "Get WhatsApp Gold with new features — install via link" → account takeover or malware. Resurfaces cyclically; university/security advisories document it.
- **Triggers:** Greed, Social Proof, Authority. **Signals:** "official" invite links, premium-feature claims, install prompts outside app stores.
- **Severity:** F7 C8 S2 → **8**. **Frequency:** L (cyclical spikes).
- **Cialdini:** Scarcity, Authority. **Unit 42:** brand-impersonation lures.
- **Evidence:** https://media.www.kent.ac.uk/se/54138/WhatsAppgoldscam.pdf (Univ. of Kent advisory) · https://www.infosecurity-magazine.com/news/dont-fall-for-the-whatsapp-gold/

### 38. Chain messages / fake warnings / "verified" forwards
- **How it works:** "Forward to 10 groups or your account will be deleted / WhatsApp is now paid / this girl was kidnapped" — engagement farming, misinformation, sometimes a lure to scam sites; pollutes the forward channel and conditions users to forward without reading.
- **Triggers:** F, Social Proof, Reciprocity. **Signals:** "forward to N groups", threat/sob framing, no verifiable sender, images with text overlays.
- **Severity:** F2 C2 S3 (disinformation) → **3**. **Frequency:** VH (top bulk-forward category).
- **Cialdini:** F, Social Proof. **Unit 42:** misinformation as social-engineering substrate.
- **Evidence:** https://www.bitdefender.com/en-us/blog/hotforsecurity/whatsapp-scams (extracted; hoax/fake-message category)

### 39. Fake shopping site / "deal" link (flash-sale phishing)
- **How it works:** WhatsApp/SMS pushes a too-good sale ("iPhone 99% off") → fake storefront collects card/UPI; consumer bodies and telecom help desks document WhatsApp-circulated fake shop links.
- **Triggers:** Greed, Scarcity, Urgency. **Signals:** deep-discount links, unknown domains, card/UPI asks, "today only".
- **Severity:** F8 C7 S2 → **8**. **Frequency:** M–H.
- **Cialdini:** Scarcity, Urgency. **Unit 42:** SEO/URL poisoning & lookalike sites.
- **Evidence:** https://www.which.co.uk/consumer-rights/advice/how-to-spot-a-fake-fraudulent-or-scam-website-aUBir8j8C3kZ (Which?) · https://www.lawyer-philippines.com/articles/reporting-a-whatsapp-based-e-commerce-scam-using-a-known-brands-name

### 40. Visa / work-permit / "free UK visa" scam
- **How it works:** "Free work visa in UK — message this number / pay processing fee" → advance-fee fraud + document harvesting; Indian outlets and Malwarebytes warn about the WhatsApp variant.
- **Triggers:** Greed, Authority, Urgency. **Signals:** unsolicited visa/job promises, "processing fee", passport copies asked, official-looking embassy names.
- **Severity:** F8 C7 S3 → **8**. **Frequency:** M.
- **Cialdini:** Authority, Scarcity. **Unit 42:** employment/immigration-themed lures.
- **Evidence:** https://tech.hindustantimes.com/amp/tech/news/got-a-whatsapp-message-promising-free-visa-job-in-uk-beware-this-is-a-scam-71657091135489.html · https://www.malwarebytes.com/blog/news/2022/07/free-uk-visa-offers-on-whatsapp-are-fakes

### 41. Crypto recovery / double-victim scam
- **How it works:** After a crypto loss, victim is contacted by "recovery experts/lawyers" who charge fees to recover funds — and vanish; CFTC and Canadian regulators publish dedicated re-victimization warnings.
- **Triggers:** F, Hope, Authority. **Signals:** "we can recover your funds", upfront fees, law-firm claims, urgency to act before "statute of limitations".
- **Severity:** F8 C5 S3 → **8**. **Frequency:** M (growing).
- **Cialdini:** Authority, Reciprocity (we'll help you). **Unit 42:** victim re-targeting; high-touch.
- **Evidence:** https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/RecoveryFrauds.html (CFTC) · https://fcnb.ca/en/news-alerts/fraud-alert-cryptocurrency-scams-dont-be-scammed-twice-0

### 42. "Wrong number" / accidental-text opener (fraud seed)
- **How it works:** "Hi, sorry wrong number 😊" — grooming opener that seeds #23/#24/#20 (pig butchering, romance, task). Harmless alone; dangerous in sequence.
- **Triggers:** Liking, Curiosity. **Signals:** unsolicited friendly texts from unknown numbers, rapid personalization, push to Telegram.
- **Severity:** F7 C3 S4 → **7** (as sequence starter). **Frequency:** VH (universal opener).
- **Cialdini:** Liking. **Unit 42:** high-touch compromise entry.
- **Evidence:** https://consumer.ftc.gov/articles/what-know-about-romance-scams (extracted; relationship-grooming playbook) · https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/sextortion (FBI; wrong-number sextortion openers)

---

**Cross-family observations [SYN]:**
- **The urgency paradox:** nearly every scam fakes urgency (deadlines, disconnections, arrests). Urgency is therefore a *scam signal*, not a value signal — Part C gates it behind trust and attack scoring.
- **India-specific vectors:** UPI collect/QR, KYC, digital arrest, LPG/gas, KBC lottery, instant-loan extortion. Global vectors: parcel, romance, pig-butchering, sextortion, task scams, grandparent, tech support.
- **Chain of escalation:** wrong-number → WhatsApp → Telegram (less moderated) → app/UPI/crypto. Migration to Telegram is a strong scam indicator.
- **Sender traits:** unknown +91 mobiles, brand-name-adjacent handles, business accounts with new creation dates, verified-badge mismatches, sender IDs spoofing bank shortcodes.

---

# PART B — VALUE / URGENCY TAXONOMY (20 types a user WANTS now)

Conventions: **Urgency** = how fast the user must act (1-10). **Impact if missed** = cost of late/no action. Sender = typical legitimate sender. These map to `notify` (≥7), `digest` (4-6.9), and coexist with Part A scoring (a genuine bank alert and a fake bank alert look identical in text — trust signals + history decide).

| # | Message type | Why it matters | Typical sender | Urg | Impact if missed |
|---|---|---|---|---|---|
| V1 | **Medical emergency (self/family)** — "dad collapsed, meet at hospital" | Life-critical; minutes matter | Family, close contacts | 10 | Health/safety harm; death in worst case [E: critical-value notification practice: https://pmc.ncbi.nlm.nih.gov/articles/PMC7518196/] |
| V2 | **Family safety check-in / child pickup** — school pickup, child unwell | Caregiver duty; child unattended | Spouse, parents, school | 9 | Child safety; missed pickup cascades [E: school notification systems: https://www.dialmycalls.com/school-notification · https://www.k12alerts.com/] |
| V3 | **School emergency alert** — lockdown, shooting, evacuation | Physical safety of child | School district/alerting service | 10 | Parent unaware during active threat [E: https://www.ed.gov/teaching-and-administration/safe-learning-environments/school-safety-and-security/preventing-targeted-violence-and-threat-assessment-resources/active-school-shooter · https://www.pa.gov/agencies/education/resources/policies-acts-and-laws/basic-education-circulars-becs/pa-code/notification-weapons-incidents] |
| V4 | **Work incident / on-call escalation** — P1 outage, prod down, SEV alert | Revenue/ops loss per minute; escalation duty | PagerDuty-style alerters, manager | 8 | SLA breach, data loss, escalation to higher authority [E: https://www.pagerduty.com/platform/incident-management/on-call-management/ · https://oneuptime.com/product/on-call · https://www.oncall.net/sms-escalation] |
| V5 | **Time-critical logistics — flight delay/cancellation** | Missed rebooking window; stranding | Airline (SMS/WhatsApp official) | 7 | Missed alternate flight; US law requires notifying passengers of known delays/cancellations [E: https://www.law.cornell.edu/cfr/text/14/259.8 · https://www.transportation.gov/airconsumer/airline-cancellation-delay-dashboard] |
| V6 | **Time-critical logistics — pickup/delivery window** | Package left unattended/returned | Courier (official sender ID) | 6 | Missed pickup; delivery returned; also the #1 phishing mimic — trust-gated [E: https://cxtsoftware.com/news/sms-courier-communication/ · https://www.businesstoday.in/tech-today/trending/story/theres-a-new-scam-in-the-name-of-fedex-blue-dart-zerodha-ceo-nithin-kamath-warns-users-against-this-online-fraud-in-india-386942-2023-06-24 · https://www.ncsc.gov.uk/guidance/scam-missed-parcel-sms-messages (extracted; official guidance distinguishing legit delivery messages)] |
| V7 | **Payment confirmation / debit alert** — large or unexpected | Fraud detection; user must act in minutes | Bank official shortcode | 8 | Unnoticed unauthorized debit → loss; dispute windows [E: bank SMS-alert practice: https://centralbank.bank.in/sites/default/files/Register_SMS_alerts_electronic_Banking_transactions.pdf · https://www.sc.bank.in/bank-with-us/mobile-alerts] |
| V8 | **Legitimate OTP / 2FA code** | Unlocks login/payment the user is doing *now* | Bank/app official shortcode | 7 | Transaction/login fails; user stalls — but OTP texts are also the #1 phishing prop (trust-gated) [E: https://d7networks.com/blog/sms-otp-verification-banking/ · https://www.m800.com/sms-verification] |
| V9 | **Legal / court notice** — eCourts SMS case info, summons | Court dates missed = adverse orders; eCourts SMS-pull is an official service; SC of India allows summons service via WhatsApp | eCourts (district court / SC e-committee) | 8 | Ex-parte judgment, penalty, arrest warrant [E: https://ecommitteesci.gov.in/service/sms-pull/ · https://districts.ecourts.gov.in/sites/default/files/Notification%20Process%20Server.pdf · https://rampurialawcollege.org.in/supreme-court-allows-service-of-summons-and-legal-notices-via-whatsapp-email-and-fax/] |
| V10 | **Medical appointment / test-result notification** | Health follow-up; no-shows waste slots; reminders measurably cut no-shows | Clinic/hospital/lab | 5 | Missed diagnosis follow-up; reschedule delays [E: https://www.relatient.com/resources/blog/text-appointment-reminders/ · https://pmc.ncbi.nlm.nih.gov/articles/PMC3188816/] |
| V11 | **Disaster / weather / evacuation alert** | Physical safety | Government alerting, emergency management | 10 | Injury/death in flood/cyclone/gas leak [E: https://www.tamu.edu/emergency/emergency-procedures/fire-haz-mat/gas-leak.html · https://prepare.utk.edu/be-ready/natural-gas-leak/] |
| V12 | **Elder/caregiver status** — parent not answering, care worker update | Vulnerable-person safety | Family, caregivers | 8 | Delayed intervention for fall/illness [E: hospital→family notification rules: https://www.hhs.gov/hipaa/for-professionals/faq/3006/when-does-hipaa-allow-doctor-notify-individuals-family-friends-caregivers-that-patient-overdosed/index.html] |
| V13 | **Urgent client/customer message** — "production issue", contract signing window | Revenue/relationship critical | Known clients (address book) | 7 | Lost deal, angry client, SLA breach [E: https://www.pagerduty.com/platform/incident-management/on-call-management/ (escalation practice)] |
| V14 | **Deadline reminder** — filing, payment due today, renewal | Financial/legal penalty | Banks, govt portals, known businesses | 6 | Late fees, policy lapse, compliance fine [E: SMS alert best practice: https://www.text-em-all.com/blog/sms-financial-services-building-trust-text-alerts-reminders] |
| V15 | **Job interview / offer confirmation** — "interview at 4pm today" | Career-critical, same-day | Recruiters, HR (known) | 6 | Missed interview/offer window — also #21's mimic surface (trust-gated) [E: https://scamcheck.tech/scams/job-scam-india (extracted; fake-vs-real job message markers)] |
| V16 | **Family group coordination** — hospital visit, funeral, airport pickup | Emotional/life logistics | Family group chats | 6 | Family stranded/misrouted; relational cost [E: HIPAA family-communication allowance: https://www.hhs.gov/hipaa/for-professionals/faq/3006/when-does-hipaa-allow-doctor-notify-individuals-family-friends-caregivers-that-patient-overdosed/index.html] |
| V17 | **Money received / salary / refund credit** | User-initiated expectation; reconcile | Bank, employer | 4 | Confusion only; usually visible in app (digest default) [E: https://www.celitix.com/tutorial/how-banks-use-bulk-sms-for-secure-customer-notifications] |
| V18 | **Service outage / downtime notice** — bank down, internet outage, gas outage | User impact + workaround info | Utility/ISP official | 5 | User wastes time retrying; unaware of ETA [E: customer-notification practice: https://www.upperinc.com/customer-notification/for-courier-delivery/] |
| V19 | **Security/breach notification** — "your account may be compromised, reset now" | Credential safety; window to act | Service provider (verified) | 8 | Account takeover if ignored — high phishing-mimic surface [E: https://www.newindianexpress.com/lifestyle/tech/2025/Oct/08/whatsapp-scams-on-the-rise-how-hackers-exploit-trust-to-hijack-accounts (extracted) · https://www.police.gov.sg/Media-Hub/News/2026/03/20260312_police_advisory_involving_the_compromise_of_whatsapp_accounts] |
| V20 | **Government / civic notifications** — court case info, official scheme alerts | Legal/civic deadlines; official gov→citizen SMS channel | eCourts, govt portals | 5 | Missed vote/deadline/court date [E: https://ecommitteesci.gov.in/service/sms-pull/ · https://bengaluru.dcourts.gov.in/e-summons-service/] |

**Value-side design principle [SYN]:** value messages share scam-mimicry surfaces (V5/V6/V7/V8/V15/V19 are the exact texts scammers fake). Therefore Part B's urgency cannot be trusted alone — Part C's trust score (sender verification + history) is the gate that separates V7 from scam #9 and V6 from scam #11.

---

# PART C — QUANTIFICATION FRAMEWORK

## C1. Interruption & attention science basis (evidence)
- **Gloria Mark et al., CHI 2008 ("The Cost of Interrupted Work: More Speed and Stress"):** lab study — people compensate for interruptions by working *faster*, at the cost of *more stress, frustration, time pressure and effort*; interruption context matters less than the fact of interruption. Implication: every notification has a measurable psychological tax; the router should spend its interruption budget only on high-V messages. [E: https://ics.uci.edu/~gmark/chi08-mark.pdf (extracted) · https://dl.acm.org/doi/abs/10.1145/1357054.1357072]
- **Pielot et al., CHI 2014 ("Didn't You See My Message? Predicting Attentiveness to Mobile Instant Messages"):** only ~half of messages are seen within minutes; attention is scarce and predictable — supports routing by predicted value. [E: https://pielot.org/pubs/Pielot2014-CHI-AttPred.pdf · https://dl.acm.org/doi/10.1145/2628363.2628364]
- **Notification interruption studies:** notifications from communication apps measurably disrupt ongoing work; interruptions during software tasks carry measurable resumption costs. [E: https://academic.oup.com/joh/article/65/1/e12408/7479297 · https://par.nsf.gov/servlets/purl/10578001 (Breaking the Flow) · https://www.microsoft.com/en-us/research/publication/notification-disruption-and-memory-effects-of-messaging-interruptions-on-memory-and-performance]
- **Alert fatigue:** documented in both healthcare and security operations — over-notification erodes response; supports *digest* batching over firehose notify. [E: https://pmc.ncbi.nlm.nih.gov/articles/PMC11845892/ · https://dl.acm.org/doi/10.1145/3723158]
- **Security-side grounding:** CVSS v4.0 defines the industry severity bands we mirror for attack scores (None <0.1, Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9, Critical 9.0–10.0) [E: https://www.first.org/cvss/specification-document · https://nvd.nist.gov/general/news/cvss-v4-0-official-support]. Unit 42: >1/3 of IR cases began with social engineering, enabled by *urgency + misplaced trust* — the two quantities we score explicitly. [E: https://unit42.paloaltonetworks.com/2025-unit-42-global-incident-response-report-social-engineering-edition/ (extracted)]
- **Persuasion-principles research:** comparative studies confirm Cialdini's principles (authority, urgency, scarcity, social proof) are the levers phishing/smishing campaigns pull — the same levers our detection signals enumerate. [E: https://www.thinkmind.org/articles/securware_2025_1_180_30071.pdf · https://link.springer.com/chapter/10.1007/978-3-319-20376-8_4]

## C2. Urgency scale U (0–10) — how fast must the user act, assuming message is genuine
| U | Anchor | Example |
|---|---|---|
| 10 | Immediate physical danger | "fire in building", school lockdown, medical collapse |
| 9 | Safety/legal window of minutes | digital-arrest style coercion (genuine analog: police/family emergency), active account compromise |
| 8 | Money/security window of minutes–1h | unexpected large debit, breach reset, legal hearing today |
| 7 | Action required today, window < few hours | flight rebooking, interview today, urgent client |
| 6 | Action required today, flexible | pickup window, deadline today, appointment today |
| 5 | Useful today | delivery ETA, outage ETA, meeting moved |
| 4 | Useful this week | appointment reminders, bill due in days, test results |
| 3 | Ambient interest | event invites, offers, team chatter |
| 2 | Low-value routine | promotional, greeting waves |
| 1 | Noise | chain forwards, mass broadcasts |
| 0 | Nothing actionable | empty/OTP-spam junk |

## C3. Attack severity scale S (0–10) — worst credible harm if victim complies (CVSS-band-aligned)
| S | Band (CVSS-style) | Anchor |
|---|---|---|
| 9–10 | Critical | Irreversible loss ≥ lakhs; account takeover; physical/psychological harm; extortion (digital arrest, sextortion, pig butchering, SIM swap, malware APK, instant-loan extortion, UPI collect, crypto groups) |
| 7–8.9 | High | Reversible-but-large financial loss; credential harvest; elder/family fraud (KYC, OTP relay, vishing, parcel+malware link, job-scam fees, gift-delivery fee) |
| 4–6.9 | Medium | Small-fee theft, data harvesting, disinformation (COD fee, utility fee scams, chain messages) |
| 0.1–3.9 | Low | Nuisance spam, unwanted marketing, benign forwards |
| 0 | None | Clean messages (scored but not "attack") |

## C4. Trust scale T (0–10) — how verifiably legitimate the sender+message is
| T | Anchor |
|---|---|
| 10 | Verified business sender (official WhatsApp Business badge, bank shortcode sender ID) AND matches user history |
| 8–9 | Known contact (address book, chat history, mutual groups) with consistent style; business account with long history |
| 6–7 | Known-ish: business account, no badge, but consistent past behavior; contact with slight anomalies |
| 4–5 | Unknown number, but content matches an active user context (e.g., user just ordered — delivery SMS) |
| 2–3 | Unknown sender, generic/urgent content, link present, mismatched brand |
| 0–1 | Spoofed sender ID lookalike, freshly-created account, known-bad pattern (APK, OTP relay, arrest threats) |

## C5. Combination formula (proposed [SYN])
Two independent axes — **legitimacy** (trust-gated value) and **threat** (attack score) — computed separately, because scammers maximize U:

```
V  = U * (T / 10)                # trust-discounted urgency   (0–10)
S  = attack severity             # 0 if no attack indicators  (0–10)

if S >= 7  →  action = mute (label=scam, confidence ∝ S − T/10 + indicator_count)
              # NEVER notify: highest-urgency texts are the most dangerous fakes
if S >= 4  →  action = mute/digest with warning; route to digest only if T >= 6
              (possible "watch" state: don't interrupt, log for review)

else (clean / low-S):
    if V >= 5.5  → notify
    if 3.0 <= V < 5.5 → digest
    if V < 3.0   → mute (or digest at user preference)
```

**Confidence (0–1):** start 0.5; +0.1 per independent signal agreeing (link-domain check, sender-ID check, history match, keyword family match, Cialdini-pattern count for scams, T-anchor reached via ≥2 signals); −0.1 per contradicting signal; cap 0.95. Report `confidence` in output.csv directly; `evidence_message_ids` = the history/context rows that produced the T and S signals.

**Weighting rationale [SYN]:**
- T is multiplicative on U (not additive) because a high-urgency message from an unverifiable sender is *more* likely a scam, not half-valuable (Unit 42: urgency + misplaced trust is the enabler).
- S gates everything: irreversibility of UPI/crypto loss and the coercion family justify hard mute at S≥7 even when the text screams urgency (scam paradox).
- Interruption budget: default to digest-not-notify for V<5.5 (Gloria Mark: interruptions cost stress/time-pressure even when contextually "fine"; Pielot: attention is scarce).

**Worked examples [SYN]:**
1. "Your KYC expires in 24h — update: sbi-verify.xyz" → U=8 (deadline), T=1 (unknown sender+link+spoof), S=9 (KYC/credential) → S≥7 ⇒ **mute**, confidence high.
2. "Dad collapsed, at Apollo ER, come now" from contact "Dad's phone" → U=10, T=9 (known contact, consistent), S=0 → V=9 ⇒ **notify**.
3. "Your Flipkart order #4821 out for delivery" from official business account, user ordered yesterday → U=6, T=8 (badge+history), S=0 → V=4.8 ⇒ **digest** (or notify at user's preference).
4. "Win ₹25 lakh KBC lottery, pay ₹4,999 fee" → U=7, T=1, S=8 ⇒ **mute** as scam.
5. "Meeting moved to 4pm today" from known colleague → U=6, T=9 → V=5.4 ⇒ **digest/notify boundary**, confidence from history match.

---

# APPENDIX — EVIDENCE INDEX (canonical: raw_search_corrected.jsonl; extracted pages noted)

**Authoritative/gov:** https://www.fcc.gov/avoid-temptation-smishing-scams · https://consumer.ftc.gov/articles/what-know-about-romance-scams (extracted) · https://consumer.ftc.gov/consumer-alerts/2025/08/how-spot-avoid-task-scams (extracted) · https://consumer.ftc.gov/consumer-alerts/2024/11/task-scams-create-illusion-making-money · https://consumer.ftc.gov/consumer-alerts/2020/08/hang-fake-refund-calls · https://consumer.ftc.gov/consumer-alerts/2018/07/scammers-create-fake-emergencies-get-your-money · https://consumer.ftc.gov/articles/scammers-use-fake-emergencies-steal-your-money · https://consumer.ftc.gov/consumer-alerts/2023/12/scammers-hide-harmful-links-qr-codes-steal-your-information · https://consumer.ftc.gov/consumer-alerts/2025/01/got-text-about-unpaid-tolls-its-probably-scam · https://consumer.ftc.gov/consumer-alerts/2023/02/did-your-dating-app-match-just-ask-you-money · https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/sextortion · https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/sextortion/financially-motivated-sextortion · https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/tech-support-scams · https://www.fbi.gov/news/stories/the-grandparent-scam · https://www.secretservice.gov/investigations/investmentfraud-pigbutchering · https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/RecoveryFrauds.html · https://www.ncsc.gov.uk/guidance/scam-missed-parcel-sms-messages (extracted) · https://cyber.delhipolice.gov.in/vishing.html · https://cyber.delhipolice.gov.in/KBClottery.html · https://www.police.gov.sg/Media-Hub/News/2026/03/20260312_police_advisory_involving_the_compromise_of_whatsapp_accounts · https://ecommitteesci.gov.in/service/sms-pull/ · https://districts.ecourts.gov.in/sites/default/files/Notification%20Process%20Server.pdf · https://bengaluru.dcourts.gov.in/e-summons-service/ · https://www.law.cornell.edu/cfr/text/14/259.8 · https://www.transportation.gov/airconsumer/airline-cancellation-delay-dashboard · https://www.ed.gov/teaching-and-administration/safe-learning-environments/school-safety-and-security/preventing-targeted-violence-and-threat-assessment-resources/active-school-shooter · https://www.pa.gov/agencies/education/resources/policies-acts-and-laws/basic-education-circulars-becs/pa-code/notification-weapons-incidents · https://tea.texas.gov/texas-schools/health-safety-discipline/safe-and-supportive-schools/guidance-on-model-standards-for-parental-notification.pdf · https://www.hhs.gov/hipaa/for-professionals/faq/3006/when-does-hipaa-allow-doctor-notify-individuals-family-friends-caregivers-that-patient-overdosed/index.html

**India press/police:** https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece · https://www.thehindu.com/news/national/kerala/police-issue-alert-against-gas-cylinder-booking-scam/article70772293.ece · https://www.thehindu.com/news/cities/Hyderabad/transnational-crypto-scam-fraudsters-impersonating-morgan-stanley-busted-by-cyberabad-police/article69244520.ece/ · https://www.thehindu.com/news/national/tamil-nadu/tn-cyber-crime-police-issue-advisory-on-new-scam-involving-ai-voice-cloning/article68113216.ece/amp · https://www.thehindubusinessline.com/portfolio/personal-finance/parcel-fraud-fake-courier-india-post-customs-scam-safety-tips/article70975246.ece · https://www.newindianexpress.com/lifestyle/tech/2025/Oct/08/whatsapp-scams-on-the-rise-how-hackers-exploit-trust-to-hijack-accounts (extracted) · https://www.newindianexpress.com/india/2026/Jul/07/centres-i4c-warns-against-investment-scams-on-whatsapp-telegram · https://www.cnbctv18.com/technology/inside-the-world-of-investment-scams-share-trading-frauds-targeting-india-how-to-stay-safe-19437093.htm · https://www.news18.com/business/hdfc-sbi-warn-customers-against-fake-sms-by-fraudsters-7362937.html · https://www.hindustantimes.com/business-news/instant-loan-app-scam-don-t-fall-prey-to-unauthorised-mobile-apps-cautions-rbi/story-CMeKwbBeC3SQIajOEO4CZL.html · https://tech.hindustantimes.com/amp/tech/news/got-a-whatsapp-message-promising-free-visa-job-in-uk-beware-this-is-a-scam-71657091135489.html · https://www.livemint.com/money/personal-finance/rbi-warns-against-fraud-calls-messages-emails-and-otp-scams-11648092776243.html · https://www.bbc.com/news/world-asia-india-66964510 (extracted) · https://www.business-standard.com/finance/personal-finance/79-lakh-crypto-scam-immigration-officer-duped-via-whatsapp-trading-group-126022000245_1.html · https://www.tribuneindia.com/news/india/whatsapp-scam-heres-how-fraudsters-hijack-accounts-using-otp-trick/ · https://www.tribuneindia.com/news/business/fraudsters-increasingly-using-india-based-mule-accounts-to-move-stolen-money-report · https://indianexpress.com/article/technology/one-wrong-call-how-fake-helpline-numbers-are-scamming-people-out-of-their-money-10272641/ · https://www.indiatoday.in/information/story/fake-qr-codes-how-to-spot-and-avoid-upi-payment-scams-2946105-2026-07-12 · https://www.indiaherald.com/Politics/Read/994885662/-FASTag-Scam-Alert-Dont-Let-Fake-Links-Drain-Your-Money · https://financialnewsindia.com/news/fastag-scam-alert-nhai-warns-against-fake-websites-and-qr-codes · https://factly.in/messages-offering-25-lakh-rupees-lottery-prize-from-kbc-are-fraudulent · https://www.outlookmoney.com/news/beware-of-fake-lpg-delivery-messages-lpg-providers-advise-caution-on-otp-use · https://www.oneindia.com/india/instant-loan-apps-in-india-don-t-fall-prey-to-scams-important-points-to-consider-before-taking-loa-3416706.html · https://www.goodreturns.in/personal-finance/gas-cylinder-booking-rules-how-to-avoid-lpg-scams-for-indane-gas-bharat-gas-hp-gas-latest-advisory-1520707.html

**Analyst/industry:** https://www.bitdefender.com/en-us/blog/hotforsecurity/whatsapp-scams (extracted) · https://www.bitdefender.com/consumer/support/answer/106621/ · https://www.group-ib.com/resources/knowledge-hub/vishing · https://scamcheck.tech/scams/job-scam-india (extracted) · https://scamwise.com/scam-trends/task-job-scams (extracted) · https://cyberscamcheck.com/whatsapp-scams-guide.html (extracted) · https://righttoinformation.wiki/fake-kyc-update-scam-india (extracted) · https://righttoinformation.wiki/ai-voice-scam-recovery (extracted) · https://righttoinformation.wiki/fedex-courier-scam-recovery · https://righttoinformation.wiki/matrimonial-blackmail-scam-india · https://scamalert.run/learn/kyc-scam · https://scamdekho.in/blog/fake-electricity-bill-scam-india · https://the420.in/online-banking-fraud-phishing-upi-remote-access/ (extracted) · https://the420.in/cod-parcel-delivery-scam-alert-fcrf/ · https://www.dmifinance.in/beware-of-otp-scamsters/ (extracted) · https://www.axis.bank.in/fraud-awareness/prevent-frauds/sim-swap-fraud · https://www.rbl.bank.in/prevention-of-kyc-fraud · https://rmaindia.org/rbi-guidelines-for-upi-fraud-prevention-in-banks · https://www.angelone.in/news/beware-of-fake-rbi-calls-your-bank-account-is-not-about-to-be-blocked · https://legalclarity.org/upi-collect-request-rules-risks-and-discontinuation · https://paytm.com/blog/bill-payments/upi-autopay/signs-fake-upi-collect-request-2/ · https://phishbowl.in/2026/04/11/upi-scam-collect-request-scam · https://www.softechalert.com/cyber-security-digital-safety/security-guides/articles/identify-suspicious-links-in-messages-whatsapp-sms-guide · https://www.kaspersky.com/blog/whatsapp-account-hacked/53069/ · https://www.malwarebytes.com/blog/news/2022/07/free-uk-visa-offers-on-whatsapp-are-fakes · https://www.chainalysis.com/glossary/pig-butchering · https://www.propublica.org/article/whats-a-pig-butchering-scam-heres-how-to-avoid-falling-victim-to-one · https://www.straitstimes.com/singapore/courts-crime/money-mules-scam-syndicates-use-telegram-to-recruit-young-people-for-bank-and-singpass-accounts · https://www.straitstimes.com/singapore/beware-of-scam-variants-involving-parcels-and-gold-bars · https://whyy.org/articles/delaware-fraud-scam-gold-bars-older-adults · https://media.www.kent.ac.uk/se/54138/WhatsAppgoldscam.pdf · https://www.infosecurity-magazine.com/news/dont-fall-for-the-whatsapp-gold/ · https://malpedia.caad.fkie.fraunhofer.de/details/apk.sturnus · https://kaval.chat/scams/fake-apk-install-scam/ · https://en.wikipedia.org/wiki/Digital_arrest_scam · https://en.wikipedia.org/wiki/SIM_swap_attack · https://www.bbc.com/news/articles/c14g47vmkevo · https://www.which.co.uk/consumer-rights/advice/how-to-spot-a-fake-fraudulent-or-scam-website-aUBir8j8C3kZ · https://www.lawyer-philippines.com/articles/reporting-a-whatsapp-based-e-commerce-scam-using-a-known-brands-name · https://help.celcomdigi.com/en/support/solutions/articles/70000671990-cash-on-delivery-scam · https://www.myinsuranceclub.com/insurance-news/beware-of-fraud-calls-for-your-life-insurance-policy-revival · https://www.insurancesamadhan.com/blog/how-to-avoid-being-tricked-by-callers-claiming-money-in-lapsed-policy/ · https://fcnb.ca/en/news-alerts/fraud-alert-cryptocurrency-scams-dont-be-scammed-twice-0 · https://sukhi.in/operations/digital-arrest · https://www.quickheal.co.in/knowledge-centre/deepfake-scam-how-to-spot-ai-video-call-fraud-before-it-costs-you-money · https://complaintadda.com/en/blog/how-to-report-fake-job-scam-india · https://www.scamradar.in/blog/whatsapp-job-scam-india-2026

**Interruption science & scoring:** https://ics.uci.edu/~gmark/chi08-mark.pdf (extracted) · https://dl.acm.org/doi/abs/10.1145/1357054.1357072 · https://pielot.org/pubs/Pielot2014-CHI-AttPred.pdf · https://dl.acm.org/doi/10.1145/2628363.2628364 · https://academic.oup.com/joh/article/65/1/e12408/7479297 · https://par.nsf.gov/servlets/purl/10578001 · https://www.microsoft.com/en-us/research/publication/notification-disruption-and-memory-effects-of-messaging-interruptions-on-memory-and-performance · https://pmc.ncbi.nlm.nih.gov/articles/PMC11845892/ · https://dl.acm.org/doi/10.1145/3723158 · https://www.first.org/cvss/specification-document · https://nvd.nist.gov/general/news/cvss-v4-0-official-support · https://unit42.paloaltonetworks.com/2025-unit-42-global-incident-response-report-social-engineering-edition/ (extracted; rivalsearch-sourced URL) · https://www.paloaltonetworks.com/blog/2025/07/social-engineering-rise-new-unit-42-report/ (rivalsearch) · https://www.thinkmind.org/articles/securware_2025_1_180_30071.pdf · https://link.springer.com/chapter/10.1007/978-3-319-20376-8_4

**Value-side:** https://www.relatient.com/resources/blog/text-appointment-reminders/ · https://pmc.ncbi.nlm.nih.gov/articles/PMC3188816/ · https://pmc.ncbi.nlm.nih.gov/articles/PMC7518196/ · https://www.pagerduty.com/platform/incident-management/on-call-management/ · https://oneuptime.com/product/on-call · https://www.oncall.net/sms-escalation · https://www.dialmycalls.com/school-notification · https://www.k12alerts.com/ · https://www.tamu.edu/emergency/emergency-procedures/fire-haz-mat/gas-leak.html · https://prepare.utk.edu/be-ready/natural-gas-leak/ · https://centralbank.bank.in/sites/default/files/Register_SMS_alerts_electronic_Banking_transactions.pdf · https://www.sc.bank.in/bank-with-us/mobile-alerts · https://www.celitix.com/tutorial/how-banks-use-bulk-sms-for-secure-customer-notifications · https://d7networks.com/blog/sms-otp-verification-banking/ · https://www.m800.com/sms-verification · https://cxtsoftware.com/news/sms-courier-communication/ · https://www.upperinc.com/customer-notification/for-courier-delivery/ · https://www.text-em-all.com/blog/sms-financial-services-building-trust-text-alerts-reminders · https://rampurialawcollege.org.in/supreme-court-allows-service-of-summons-and-legal-notices-via-whatsapp-email-and-fax/
