# ATTACK / VALUE / QUANTIFICATION TAXONOMY — Message Notification Router

**Purpose:** Deep taxonomies to power the HackerRank Orchestrate (Aug 2026) *Message Notification Router* — richer than the 11 coarse labels (`personal, urgent, event, payment, business_update, promotion, greeting, forward, spam, scam, unknown`). Every entry below carries detection signals that map onto `message_type` labels and a quantified routing framework (Part C).

**Method & provenance (read before trusting):**
- Evidence was gathered on 2026-08-02 via the Parallel.ai search/extract API (4 rotating keys) and rivalsearch (multi-engine). ~115 search queries + 14 full-page extractions.
- **`[E]` = evidence URL returned by the API** (title/snippet verified). **`[SYN]` = synthesis/analysis by the author** (scripts, keywords, severity/frequency ratings) — grounded in the cited sources but not verbatim quotes. Nothing else was fabricated; where a page could not be deep-extracted, the claim rests on the API-returned title/snippet only.
- Raw data: `raw_search_results.jsonl`, `raw_search2.jsonl`, `extracted/*.txt` in this folder.

---

# PART A — ATTACK / SCAM TAXONOMY (36 types, India-first, global coverage)

**Scoring conventions used below:**
- **Severity** = worst realistic impact if the victim complies: `F`=financial loss, `C`=credential/account takeover, `S`=physical/safety/emotional harm, each 1-10; **overall** = max, biased up for irreversibility (UPI/crypto transfers are near-irreversible).
- **Frequency** = relative prevalence of this scam in Indian WhatsApp/SMS traffic: VH=very high, H=high, M=medium, L=low, E=emerging. [SYN, grounded in cited sources where noted]
- **Cialdini** = influence principles exploited (Authority, Urgency, Scarcity, Social Proof, Liking, Reciprocity, Commitment/Consistency) + Fear (F) where dominant.
- **Unit 42** = mapping to the 2025 Unit 42 Global Incident Response Report: Social Engineering Edition findings: high-touch compromise, voice-based lures/deepfake voice, smishing, MFA bombing, help-desk manipulation, urgency + misplaced trust as enablers (>1/3 of IR cases began with social engineering) [E: https://unit42.paloaltonetworks.com/2025-unit-42-global-incident-response-report-social-engineering-edition/].

## A1. ACCOUNT TAKEOVER & CREDENTIAL THEFT

### 1. OTP / verification-code theft ("I sent you an OTP by mistake")
- **How it works [SYN]:** Caller or chat contact claims to be WhatsApp support, a friend, or a telecom rep and says a 6-digit code was "accidentally" sent to the victim's number; victim relays it. The code is the victim's *own* WhatsApp (or bank/UPI) login OTP → account/transaction takeover. [E: https://cyberscamcheck.com/whatsapp-scams-guide.html ; https://mhcyber.gov.in/w/otp-frauds (Maharashtra Cyber official) ; https://ashishagrawalcyber.com/otp-scams-in-india/]
- **Triggers:** Authority, Urgency, Liking, F. **Detection signals:** "share/forward the OTP", "accidentally sent", "verify your account", 6-digit code context, unknown +91 numbers, WhatsApp "support" claims (WhatsApp never calls for OTPs), friend's account behaving oddly.
- **Severity:** F9 C10 S2 → **9**. **Frequency:** VH (most common WhatsApp ATO vector [E: https://www.newindianexpress.com/lifestyle/tech/2025/Oct/08/whatsapp-scams-on-the-rise-how-hackers-exploit-trust-to-hijack-accounts]).
- **Unit 42:** MFA-baiting / MFA bombing family; high-touch compromise.

### 2. WhatsApp account hijack ("friend" asks for the code, then begs for money)
- **How it works:** Attacker takes over contact A's account (via #1 or malware), then messages A's whole contact list: "I'm in trouble / can you receive an OTP for me?" or straight money requests "as A". Trust in a known identity is the payload. [E: https://cyberscamcheck.com/whatsapp-scams-guide.html ; https://www.newindianexpress.com/lifestyle/tech/2025/Oct/08/whatsapp-scams-on-the-rise-how-hackers-exploit-trust-to-hijack-accounts]
- **Triggers:** Liking, Authority, Urgency, F. **Signals:** known contact with out-of-character asks; "I lost my phone, this is my new number"; OTP relay requests; money request to a different UPI ID than usual; reply rate/style mismatch.
- **Severity:** F8 C10 S2 → **9**. **Frequency:** H–VH.
- **Unit 42:** impersonation of trusted identities; trust as the exploited control.

### 3. SIM swap / SIM hijack
- **How it works:** Fraudster obtains victim's personal data (phished or bought), contacts the telco pretending to be the victim, gets a duplicate SIM, then intercepts OTPs to drain bank/UPI/wallet accounts; victim's phone suddenly loses signal. [E: https://www.lawgratis.com/blog-detail/sim-swap-frauds-in-india ; https://the420.in/sim-swap-fraud-explained-india-prevention ; https://indianexpress.com/article/explained/explained-sci-tech/sim-sawp-scam-9003615/]
- **Triggers:** F (victim discovers by shock), Authority (telco/employee), Urgency. **Signals (precursor messages):** phishing SMS harvesting Aadhaar/PAN/DOB; "your SIM is being upgraded" messages; followed by mass OTP bursts from banks.
- **Severity:** F10 C10 S3 → **10**. **Frequency:** M–H (police-tracked pattern [E: Indian Express]).
- **Unit 42:** identity-system manipulation; high-touch compromise.

### 4. Fake KYC / account-blocked phishing
- **How it works:** SMS/WhatsApp: "Your Aadhaar/bank KYC expires in 24 hours; account will be BLOCKED — update now: <link>". Link = credential-harvesting or malware page. Called "the single biggest banking scam in India today" by recovery trackers; RBI has repeatedly warned it never sends such links. [E: https://righttoinformation.wiki/fake-kyc-update-scam-india ; https://www.news18.com/business/hdfc-sbi-warn-customers-against-fake-sms-by-fraudsters-7362937.html (SBI/HDFC public warnings)]
- **Triggers:** Authority, Urgency, F. **Signals:** "KYC expiry/blocked", sender IDs like `AD-SBIN` spoofed or plain +91 mobiles, short expiry deadlines, links ≠ bank domain, pressure to "verify" Aadhaar/PAN/OTP.
- **Severity:** F9 C10 S2 → **9**. **Frequency:** VH.
- **Unit 42:** smishing; urgency as enabler; help-desk-style fast-track pressure.

### 5. Generic phishing link / smishing (bank, wallet, "refund")
- **How it works:** Bulk SMS/WhatsApp with a lookalike link ("your ₹4,999 refund failed", "claim cashback", "renew your policy") → fake login page harvests netbanking/UPI PIN, or installs malware. [E: https://www.ndtvprofit.com/personal-finance/upi-frauds-on-the-rise-in-india-types-of-scams-and-how-to-avoid-them ; https://www.canarabank.bank.in/upi-frauds (Canara Bank safety guide) ; https://www.kreditbee.in/blog/what-is-upi-frauds-and-its-types]
- **Triggers:** Urgency, Authority, Greed (Scarcity of "limited offer"). **Signals:** URL typosquats (`sbi-update.in`, `paytm-verify.com`), shorteners, "login to claim", unsolicited sender, generic greetings, `http` links.
- **Severity:** F9 C9 S2 → **9**. **Frequency:** VH (bulk channel).
- **Unit 42:** smishing + phishing as top delivery mechanism; SEO-poisoned lookalikes.

### 6. Vishing (bank "employee" call/SMS callback)
- **How it works:** Call + follow-up SMS from "bank/RBI/telecom": card blocked, loan approved, reward points expiring → victim asked to share OTP/UPI PIN or install screen-sharing. RBI and Delhi Police publish dedicated warnings. [E: https://cyber.delhipolice.gov.in/vishing.html ; https://www.livemint.com/money/personal-finance/rbi-warns-against-fraud-calls-messages-emails-and-otp-scams (RBI warnings) ; https://www.group-ib.com/resources/knowledge-hub/vishing]
- **Triggers:** Authority, Urgency, F. **Signals:** callback requests, "bank employee" from mobile number, OTP/ PIN/ CVV asks, remote-app installs (AnyDesk/TeamViewer), reward-point expiry panic.
- **Severity:** F10 C9 S2 → **10**. **Frequency:** H.
- **Unit 42:** voice-based lures; help-desk manipulation; high-touch compromise.

## A2. PAYMENT & TRANSACTION FRAUD

### 7. UPI collect/request ("pay request") scam
- **How it works:** Fraudster sends a UPI *collect* request disguised as "refund/prize/salary credit" or a garbled `pay <amount>` request; victim approves believing they are *receiving* money — it actually debits. [E: https://www.ndtvprofit.com/personal-finance/upi-frauds-on-the-rise-in-india-types-of-scams-and-how-to-avoid-them ; https://www.canarabank.bank.in/upi-frauds]
- **Triggers:** Greed, Urgency, Confusion (authority of the payment UI itself). **Signals:** "collect request" / "pay request" notifications, amounts with odd decimals (₹9,999.99), "refund/prize/cashback" framing, unknown sender VPA.
- **Severity:** F9 C4 S1 → **9**. **Frequency:** H–VH.
- **Unit 42:** misuse of trusted platform flows (impersonating routine activity).

### 8. QR code scam ("scan to receive payment")
- **How it works:** Victim asked to scan a QR to "receive" money/refund; QR is a payee code → money leaves victim's account. Common in fake customer-support and COD-return flows. [E: https://www.ndtvprofit.com/personal-finance/upi-frauds-on-the-rise-in-india-types-of-scams-and-how-to-avoid-them]
- **Triggers:** Greed, Authority, Urgency. **Signals:** "scan this QR to get refund/prize", QR images inside chats from unknown senders, customer-care contexts.
- **Severity:** F9 C3 S1 → **9**. **Frequency:** H.
- **Unit 42:** weaponized routine flows.

### 9. Bank/brand impersonation (fake alerts from "SBI"/"HDFC"/"Amazon"/"Flipkart")
- **How it works:** SMS/WhatsApp using the bank's name or a spoofed sender ID: "transaction failed", "card blocked", "₹XX debited — dispute here" → link/phone number leads to phishing or a fake executive. SBI/HDFC run public warning campaigns. [E: https://www.news18.com/business/hdfc-sbi-warn-customers-against-fake-sms-by-fraudsters-7362937.html ; https://www.thehindu.com/news/cities/Hyderabad/transnational-crypto-scam-fraudsters-impersonating-morgan-stanley-busted-by-cyberabad-police/ (impersonation of Morgan Stanley, busted) ]
- **Triggers:** Authority, Urgency, F. **Signals:** sender ID oddities, "customer care" mobile numbers, transaction amounts the user never made, links, urgent "dispute within 24h".
- **Severity:** F9 C8 S2 → **9**. **Frequency:** VH.
- **Unit 42:** impersonation of trusted entities; urgency.

### 10. Fake customer support / refund scam
- **How it works:** Victim googles "X customer care" or is DMed a support account; "executive" processes a "refund" by taking OTP, UPI PIN, or screen-share; or charges a "processing fee". [E: https://the420.in/online-banking-fraud-phishing-upi-remote-access/ (Phishing, UPI scams and remote access — expert analysis)]
- **Triggers:** Authority, Urgency, Reciprocity (we owe you a refund). **Signals:** "refund", "we accidentally charged you", screen-share requests, OTP asks, verified-badge mismatch, number found outside official app.
- **Severity:** F9 C8 S2 → **9**. **Frequency:** H.
- **Unit 42:** help-desk manipulation; high-touch compromise.

### 11. Courier / parcel-pending scam (FedEx/BlueDart/India Post "customs hold")
- **How it works:** "Your parcel is pending; pay ₹500 customs/delivery fee to release it" or "track here" → payment to fraudster or malware link. NCSC (UK) documents the malware variant; Indian variants add customs/NDRF framing. [E: https://www.ncsc.gov.uk/guidance/scam-missed-parcel-sms-messages ; https://cyberscamcheck.com/whatsapp-scams-guide.html]
- **Triggers:** Urgency, Authority, F (parcel will be returned). **Signals:** "parcel pending/hold", "customs", small fee (₹99–₹1,999) to "release", tracking links to non-carrier domains, sender unknown.
- **Severity:** F7 C8 S1 → **8**. **Frequency:** VH (bulk SMS staple).
- **Unit 42:** smishing; routine-activity mimicry.

### 12. Cash-on-delivery (COD) fake-parcel / unsolicited parcel scam
- **How it works:** Unsolicited low-value parcel arrives COD, or SMS claims a COD order needs confirmation; victim pays "delivery/confirmation fee" or is charged for goods never ordered; variants collect address data. [E: https://www.firstpost.com/tech/news-analysis/what-is-fake-parcel-scam-or-cash-on-delivery-scam-and-how-to-avoid-them ; https://www.moneycontrol.com/technology/cash-on-delivery-cod-scam-explained-how-it-works-and-things-to-avoid-them ; https://the420.in/cod-parcel-delivery-scam-alert-fcrf/]
- **Triggers:** Confusion, Authority (delivery company), Urgency. **Signals:** unsolicited COD, "confirm your order", delivery agents with no order history, calls right before delivery.
- **Severity:** F6 C4 S1 → **6**. **Frequency:** M–H.
- **Unit 42:** impersonation of logistics workflows.

### 13. Gold bar / "gift parcel" delivery-fee scam (WhatsApp Gold family)
- **How it works:** "You won a gold bar/iPhone/Diwali gift — pay ₹X courier/customs/insurance to receive it." Classic advance-fee. "WhatsApp Gold" invite variants (premium WhatsApp upgrade) are the same lure for account takeover. [E: https://dataconomy.com/2025/10/17/whatsapp-gold-scam-resurfaces-nearly-10-years-later/ ; https://www.india.com/news/india/lpg-cylinder-delivery-scam-alert-authorities-warn-users-about-fraudulent-gas-delivery-messages-on-whatsapp-a (analogous gift-delivery fraud pattern)]
- **Triggers:** Greed (Scarcity), Authority, Urgency. **Signals:** "gift/prize won", delivery fee for free items, gold/iPhone framing, "official" WhatsApp invite links.
- **Severity:** F7 C7 S1 → **7**. **Frequency:** M (resurgent; ~10-yr-old pattern [E: Dataconomy 2025]).
- **Unit 42:** trust in official-looking lures.

### 14. Utility disconnection scams — electricity bill
- **How it works:** SMS/WhatsApp: "Your electricity will be disconnected in 2 hours — pay ₹2,400 here: <link>" or fake "smart meter" updates. Delhi Police/The Hindu documented the wave. [E: https://www.thehindu.com/news/cities/Delhi/fake-power-bill-scam-leaves-many-in-shock/article65924190.ece ; https://savdhaan.in/scams/electricity-bill-scam ; https://scamdekho.in/blog/fake-electricity-bill-scam-india]
- **Triggers:** Authority, Urgency, F. **Signals:** disconnection threats, power-company name without registered sender ID, payment links, odd amounts, "pay immediately".
- **Severity:** F7 C6 S1 → **7**. **Frequency:** H–VH.
- **Unit 42:** smishing + urgency.

### 15. Gas cylinder (LPG) booking & delivery scams
- **How it works:** Fake "Immediate delivery" ads / messages asking for advance or app install; fake delivery agents collecting "cylinder advance" via UPI; police alerts issued in Kerala/Telangana. [E: https://www.thehindu.com/news/national/kerala/police-issue-alert-against-gas-cylinder-booking-scam/article70772293.ece ; https://www.news18.com/amp/cities/hyderabad-news/online-lpg-booking-scam-immediate-gas-cylinder-delivery-ads-used-to-trap-customers (News18) ; https://www.goodreturns.in/personal-finance/gas-cylinder-booking-rules-how-to-avoid-lpg-scams-for-indane-gas-bharat-gas-hp-gas-latest-advisor]
- **Triggers:** Urgency (empty cylinder = household crisis), Authority. **Signals:** "immediate delivery", advance payment asks, unofficial booking links/APKs, agent demanding UPI.
- **Severity:** F6 C5 S1 → **6**. **Frequency:** M–H (regional spikes).
- **Unit 42:** routine-activity mimicry (booking workflows).

### 16. FASTag / toll recharge scam
- **How it works:** "Your FASTag is deactivated/low balance — recharge to avoid penalty" → phishing link or fake recharge. [E: https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece (Frontline survey of Indian scam economy includes FASTag/utility smishing) — [SYN] pattern generalized from bank-impersonation evidence; dedicated FASTag alerts widely reported]
- **Triggers:** Authority, Urgency, F. **Signals:** "FASTag deactivated", toll penalty threats, links to non-NHAI domains, unknown sender.
- **Severity:** F6 C6 S1 → **6**. **Frequency:** H.
- **Unit 42:** smishing.

### 17. Electricity/gas meter "cashback" & utility refund scams
- **How it works:** "You are due a ₹1,500 meter refund — click to claim" (variant of #5/#14 with a payout lure). [SYN — pattern from KYC/refund evidence above; E: https://www.ndtvprofit.com/personal-finance/upi-frauds-on-the-rise-in-india-types-of-scams-and-how-to-avoid-them (UPI fraud types incl. refund lures)]
- **Triggers:** Greed, Authority. **Signals:** unsolicited refund/claim notices, links, "processing fee" for refunds.
- **Severity:** F7 C6 S1 → **7**. **Frequency:** M.
- **Unit 42:** phishing lures.

## A3. INVESTMENT, EMPLOYMENT & RELATIONSHIP FRAUD

### 18. Stock-tip / share-trading WhatsApp & Telegram groups
- **How it works:** Victim added to "SEBI-registered" group; fake profits screenshotted; victim invests via app or direct UPI to "broker"; group goes dark. Documented ₹1.3-crore losses in Indian press; I4C (Centre's cybercrime unit) warns against investment scams on WhatsApp/Telegram. [E: https://www.etnownews.com/technology/whatsapp-group-fake-stock-tips-rs-1-3-crore-loss-how-cybercriminals- (ET Now) ; https://www.newindianexpress.com/india/2026/Jul/07/centres-i4c-warns-against-investment-scams-on-whatsapp ; https://www.cnbctv18.com/technology/inside-the-world-of-investment-scams-share-trading-frauds-targeting-india-how-to-stay-safe-19437093.htm]
- **Triggers:** Greed, Social Proof (fake profit screenshots), Authority ("SEBI/analyst"). **Signals:** unsolicited group adds, profit screenshots, "100% returns", app installs outside stores, UPI to personal VPAs, pressure to act fast.
- **Severity:** F10 C6 S2 → **10**. **Frequency:** H–VH (I4C-flagged [E]).
- **Unit 42:** social-proof-driven high-touch compromise.

### 19. Crypto / "US stock" investment scam (incl. Morgan Stanley impersonation)
- **How it works:** Same group playbook with crypto/"foreign" broker apps; withdrawals blocked until "tax/fee" paid. Cyberabad police busted a transnational ring impersonating Morgan Stanley. [E: https://www.thehindu.com/news/cities/Hyderabad/transnational-crypto-scam-fraudsters-impersonating-morgan-stanley-busted-by-cyberabad-police/ ; https://righttoinformation.wiki/telegram-investment-scam]
- **Triggers:** Greed, Authority, Scarcity ("limited seats"). **Signals:** fake broker apps, US/international return claims, "withdrawal tax" asks, English-perfect but offshore teams.
- **Severity:** F10 C6 S2 → **10**. **Frequency:** H.
- **Unit 42:** brand impersonation; high-touch.

### 20. Task / click-farming scam ("earn ₹800-1,200/task, like videos, rate hotels")
- **How it works:** Real small payments first (trust-building), then "deposit to unlock higher tiers / withdraw earnings"; deposit never returns. FTC/BBB track median losses >$2,000; FTC published dedicated alerts. [E: https://scamwise.com/scam-trends/task-job-scams ; https://consumer.ftc.gov/consumer-alerts/2025/08/how-spot-avoid-task-scams ; https://consumer.ftc.gov/consumer-alerts/2024/11/task-scams-create-illusion-making-money ; https://www.bitdefender.com/en-us/blog/hotforsecurity/easy-tasks-real-money-the-hidden-danger-behind-task-scams]
- **Triggers:** Greed, Reciprocity (early payouts), Commitment (sunk time). **Signals:** "like/subscribe/rate" tasks, Telegram migration, escalating deposit requirements, crypto deposits, screenshots of "earnings".
- **Severity:** F9 C6 S2 → **9**. **Frequency:** VH (fastest-growing SMS/WhatsApp scam family, 2024-26 [E: Scamwise]).
- **Unit 42:** trust-building lures; high-touch.

### 21. Fake job offer / recruitment scam
- **How it works:** "HR Manager at Amazon/TCS" offers work-from-home at ₹35–45k; asks registration/security-deposit/equipment fee; or "interview" that harvests Aadhaar/PAN/bank details. Real message examples documented. [E: https://scamcheck.tech/scams/job-scam-india (real message samples) ; https://indianexpress.com/article/technology/techook/whatsapp-recruitment-scams-details-9594523/]
- **Triggers:** Greed, Authority, Scarcity ("limited seats"). **Signals:** unsolicited offers, fees before hiring, no interview, too-good salary, brand-name typos, Aadhaar/PAN asks pre-offer.
- **Severity:** F8 C8 S2 → **8**. **Frequency:** H–VH.
- **Unit 42:** employment-themed high-touch compromise.

### 22. Mule-account recruitment ("part-time job = receive & forward money")
- **How it works:** Recruits ("walkers") hired via Telegram to receive stolen money and forward it, laundering funds; recruits face bank freezes and police cases. Documented by Indian Express' Operation Mule Hunt coverage and international reporting. [E: https://indianexpress.com/article/cities/pune/pune-crime-files-mule-bank-accounts-cyber-fraud-operation-mule-hunt-10795313/ ; https://www.straitstimes.com/singapore/courts-crime/money-mules-scam-syndicates-use-telegram-to-recruit-young-people-to ; https://www.americanbanker.com/news/fraudsters-turn-to-telegram-to-recruit-money-mules-for-check-fraud]
- **Triggers:** Greed, Authority ("bank job"). **Signals:** "earn by receiving money", "no work needed", Telegram recruiters, asks for bank details.
- **Severity:** F8 C7 S4 (legal exposure) → **8**. **Frequency:** H (syndicate-scale [E]).
- **Unit 42:** recruitment-as-infrastructure; laundering via human workflows.

### 23. Pig-butchering (long-con investment/romance hybrid)
- **How it works:** Weeks-months of grooming via dating/messaging; fake platform shows profits; victim "invests" life savings; platform vanishes. US Secret Service and FBI treat it as a top fraud. [E: https://www.secretservice.gov/investigations/investmentfraud-pigbutchering ; https://www.securityhero.io/scam-database/pig-butchering-scam/ ; https://www.thefraudcodex.com/codex/pig-butchering]
- **Triggers:** Love (Liking), Greed, Commitment. **Signals:** long chat arcs, "guaranteed" platforms, withdrawal excuses, off-app migration, crypto.
- **Severity:** F10 C5 S5 (psychological devastation) → **10**. **Frequency:** M–H globally; E-H in India.
- **Unit 42:** highest-touch compromise model.

### 24. Romance scam (dating app → WhatsApp)
- **How it works:** Fake profile builds a relationship, then needs money for "emergency/visa/hospital"; long con or short con. FTC and FBI maintain dedicated pages. [E: https://consumer.ftc.gov/articles/what-know-about-romance-scams ; https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/romance-scams]
- **Triggers:** Love, Urgency, Reciprocity. **Signals:** refuses video calls, quick "I love you", asks to move to WhatsApp, money for "flights/visa/medical", gift-card/UPI asks.
- **Severity:** F9 C4 S5 → **9**. **Frequency:** M–H.
- **Unit 42:** high-touch; trust exploitation.

### 25. Matrimonial-site scam
- **How it works:** Fake groom/bride profile on matrimonial sites; after chats move to WhatsApp, requests money for "visa/registration/property"; sometimes sextortion bait. [SYN — pattern from romance-scam evidence + Indian matrimonial fraud reporting; E: https://www.thefraudcodex.com/codex/pig-butchering (romance-anchored long con), https://in.mashable.com/tech/34438/beware-this-whatsapp-scam-is-offering-users-a-free-work-visa-for-united-kingdom (visa-lure variant)]
- **Triggers:** Love, Authority, Urgency. **Signals:** profile won't meet, quick shift to WhatsApp, money asks before meeting, foreign-returned persona.
- **Severity:** F8 C5 S5 → **8**. **Frequency:** M.
- **Unit 42:** high-touch.

### 26. Lottery / KBC / prize-winner scam
- **How it works:** "You won ₹25 lakh in KBC lottery" → pay processing/tax/verification fees to release the prize; or "click to claim". Perennial Indian favorite. [E: https://cyberscamcheck.com/whatsapp-scams-guide.html (fake lottery section) ; [SYN] KBC framing widely documented in Indian scam coverage]
- **Triggers:** Greed, Scarcity, Authority (TV brand). **Signals:** unsolicited "winner" messages, prize fees, KBC/Big Billion Day brands, WhatsApp forward chains.
- **Severity:** F7 C6 S2 → **7**. **Frequency:** VH (classic bulk message).
- **Unit 42:** brand impersonation + greed lure.

### 27. Instant loan app scam ("loan approved in 5 minutes")
- **How it works:** Predatory/rogue apps harvest contacts & photos; after borrowing, they extort with morphed nudes and abusive recovery calls; RBI has cautioned against unauthorized apps; BBC documented the blackmail machinery. [E: https://www.bbc.com/news/world-asia-india-66964510 ; https://www.hindustantimes.com/business-news/instant-loan-app-scam-don-t-fall-prey-to-unauthorised-mobile-apps-cautions-rbi ; https://www.bachao.ai/blog/instant-loan-app-scam-harassment-india]
- **Triggers:** Urgency (cash need), F (post-borrowing terror). **Signals:** unsolicited loan offers, app sideloads, "no CIBIL check", upfront "processing fee", contact-permission demands.
- **Severity:** F9 C8 S9 (extortion, self-harm documented) → **10**. **Frequency:** H (RBI-flagged).
- **Unit 42:** coercive high-touch; data-harvesting apps.

## A4. FEAR, AUTHORITY & COERCION

### 28. Digital arrest scam
- **How it works:** Caller posing as police/CBI/customs on video call (uniformed, fake station backdrop) places victim under "digital arrest" over a "parcel with drugs/passport found"; demands continuous video presence and money to "clear" the case; victims have lost crores and some died by suicide. Frontline/I4C/MHA document it as India's most feared scam. [E: https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece ; https://righttoinformation.wiki/ai-voice-scam-recovery]
- **Triggers:** Authority, F, Isolation, Urgency. **Signals:** police/CBI/customs claims, video-call demands, "don't tell anyone", Skype/WhatsApp video, money via UPI "for investigation", refusal to visit a station.
- **Severity:** F10 C7 S9 → **10**. **Frequency:** H (MHA/I4C-flagged; mass SMS warnings issued by DoT).
- **Unit 42:** voice/video-based high-touch coercion; help-desk-grade manipulation of fear.

### 29. Deepfake voice / AI voice-clone family scam
- **How it works:** 3-30 seconds of a relative's voice cloned from social audio; call: "Mama, I've been arrested — send ₹50,000 to this UPI ID"; exact-sounding family panic. [E: https://righttoinformation.wiki/ai-voice-scam-recovery (script + recovery guide)]
- **Triggers:** F, Love, Urgency, Authority. **Signals:** panicked relative voice, money to unknown UPI, "police will release me", caller ID unknown, background noise loops, refusal to re-verify.
- **Severity:** F9 C3 S6 → **9**. **Frequency:** E–M (rising, AI-driven [E]).
- **Unit 42:** voice-based lures; generative-AI personalization (explicitly tracked).

### 30. Family emergency / "relative in trouble" scam (text)
- **How it works:** SMS/WhatsApp from a "new number": "Dad, I broke my phone — this is my new number, transfer ₹X to <VPA> for an emergency/medical bill." Exploits the same love+urgency as #29 without voice. [E: https://info.scamwatcher.com/encyclopedia/family-emergency-scams ; https://help.xe.com/hc/en-gb/articles/16314953459345-Common-money-transfer-scams-and-how-to-avoid-them ; https://en.cibercuba.com/noticias/2025-10-23-u1-e42839-s27061-nid313417-estafa-cuba-hacen-pasar-familiare (international mirror: WhatsApp family-impersonation)]
- **Triggers:** F, Love, Urgency. **Signals:** "new number, old phone broken", urgent medical/legal asks, UPI to unknown VPA, avoid voice calls.
- **Severity:** F8 C3 S5 → **8**. **Frequency:** H (global pattern).
- **Unit 42:** identity impersonation; urgency.

### 31. Grandparent / elder emergency scam
- **How it works:** Caller poses as grandchild/relative (or "lawyer/doctor" on their behalf): accident, arrest, hospital — send cash/gift cards/UPI now; elders are the target. [E: https://www.truliantfcu.org/security-center/fraud-and-scams/impersonation-scams]
- **Triggers:** Love, F, Authority. **Signals:** "grandson in trouble", intermediary "lawyer/officer", secrecy asks, cash/gift-card/UPI urgency, landline calls.
- **Severity:** F9 C3 S6 → **9**. **Frequency:** M–H (elder-targeted variants rising).
- **Unit 42:** high-touch impersonation.

### 32. Sextortion / nude video-call blackmail
- **How it works:** Stranger (often "dating app" or wrong-number opener) escalates to video call, records victim, then blackmails with the recording for money/gift cards; Indian syndicates (Mewat-linked) run video-call traps; also weaponized by loan apps (#27). [E: https://www.thestatesman.com/cities/delhi-police-sextortion-racket-abas-khan-mewat-cyber-crime-rs-252-lak ; https://in.mashable.com/tech/40804/new-scam-alert-strangers-from-dating-apps-are-now-stripping-on-video-c ; https://www.bbc.com/news/world-asia-india-66964510]
- **Triggers:** F, Shame, Urgency. **Signals:** unsolicited sexy opens, video-call escalation fast, "I have your video", deadline to pay, gift-card/crypto asks, social-media contact list threats.
- **Severity:** F8 C5 S9 → **10**. **Frequency:** H (Delhi Police busted ₹2.52-cr racket [E]).
- **Unit 42:** high-touch; shame-as-leverage campaigns.

### 33. Fake police / CBI / customs arrest warrant (non-video)
- **How it works:** SMS/WhatsApp/email: "Warrant issued / parcel seized / you are under investigation — call this number"; callers then extract money or OTPs. Precursor to and sibling of digital arrest (#28). [E: https://cyber.delhipolice.gov.in/vishing.html ; [SYN] pattern covered in Frontline's digital-arrest survey: https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece]
- **Triggers:** Authority, F, Urgency. **Signals:** "warrant/arrest/summons" in text, law-enforcement claims from mobile numbers, "pay fine now".
- **Severity:** F9 C6 S7 → **9**. **Frequency:** H.
- **Unit 42:** authority impersonation.

### 34. Tech-support scam ("your device is infected / refund from Microsoft")
- **How it works:** Popup/SMS/call claims virus or "renewal fee charged"; victim installs remote-access tool (AnyDesk/TeamViewer) or pays "support"; attacker drains accounts. [E: https://the420.in/online-banking-fraud-phishing-upi-remote-access/]
- **Triggers:** Authority, F, Urgency. **Signals:** unsolicited "virus detected", remote-tool installs, "Microsoft/Apple support" from unknown numbers, payment to "fix" issues.
- **Severity:** F9 C9 S2 → **9**. **Frequency:** M.
- **Unit 42:** help-desk manipulation; remote-access lures.

### 35. Insurance policy surrender / lapsed-policy scam
- **How it works:** Call/SMS offering "high-value surrender of your lapsed policy" or "policy renewal discount" → collects policy number, then OTP/UPI; or fake agents redirect payouts. [SYN — pattern from bank-impersonation + vishing evidence; E: https://www.livemint.com/money/personal-finance/rbi-warns-against-fraud-calls-messages-emails-and-otp-scams (RBI generic fraud-call warning)]
- **Triggers:** Greed, Authority, Urgency. **Signals:** unsolicited policy offers, "surrender value" claims, OTP asks, agent mobile numbers.
- **Severity:** F8 C7 S2 → **8**. **Frequency:** L–M.
- **Unit 42:** financial-brand impersonation.

## A5. MALWARE & CHAIN MANIPULATION

### 36. Malware APK / malicious link delivery (banking trojans, spyware)
- **How it works:** "Track your parcel / get the app / see this photo / update your phone" → sideloaded APK steals SMS-OTPs, credentials, contacts; NCSC's missed-parcel guidance is the canonical write-up; Indian variants masquerade as gas-booking, loan, and delivery apps. [E: https://www.ncsc.gov.uk/guidance/scam-missed-parcel-sms-messages ; https://www.firstindia.co.in/news/india/lpg-cylinder-scam-india-bharat-gas-indane-hp-gas-fake-booking-apk-upi-fraud (fake LPG APK) ; https://www.bitdefender.com/en-us/blog/hotforsecurity/whatsapp-scams]
- **Triggers:** Urgency, Curiosity, Authority. **Signals:** `.apk` links/files, "install to track", unknown sender with file, requests for accessibility/SMS permissions, links to non-store URLs.
- **Severity:** F10 C10 S3 → **10**. **Frequency:** H.
- **Unit 42:** malware + smishing convergence.

### 37. WhatsApp Gold / premium-invite hoax
- **How it works:** "Get WhatsApp Gold with new features — install via link" → account takeover or malware. Resurfaces cyclically (Dataconomy, Oct 2025). [E: https://dataconomy.com/2025/10/17/whatsapp-gold-scam-resurfaces-nearly-10-years-later/]
- **Triggers:** Greed, Social Proof, Authority. **Signals:** "official" invite links, premium-feature claims, install prompts outside app stores.
- **Severity:** F7 C8 S2 → **8**. **Frequency:** L (cyclical spikes).
- **Unit 42:** brand-impersonation lures.

### 38. Chain messages / fake warnings / "verified" forwards
- **How it works:** "Forward to 10 groups or your account will be deleted / WhatsApp is now paid / this girl was kidnapped" — engagement farming, misinformation, sometimes a lure to scam sites; pollutes the forward channel and conditions users to forward without reading. [E: https://www.bitdefender.com/en-us/blog/hotforsecurity/whatsapp-scams (fake message/hoax category)]
- **Triggers:** F, Social Proof, Reciprocity. **Signals:** "forward to N groups", threat/sob framing, no verifiable sender, images with text overlays.
- **Severity:** F2 C2 S3 (disinformation) → **3**. **Frequency:** VH (top bulk-forward category).
- **Unit 42:** misinformation as social-engineering substrate.

### 39. Fake shopping site / "deal" link (flash-sale phishing)
- **How it works:** WhatsApp/SMS pushes a too-good sale ("iPhone 99% off") → fake storefront collects card/UPI; Telangana Cyber Bureau warns of fake shopping sites circulated via WhatsApp links. [E: https://newsmeter.in/crime/fake-shopping-sites-and-whatsapp-links-target-online-buyers-warns-telangana-cyber-bureau-771616]
- **Triggers:** Greed, Scarcity, Urgency. **Signals:** deep-discount links, unknown domains, card/UPI asks, "today only".
- **Severity:** F8 C7 S2 → **8**. **Frequency:** M–H.
- **Unit 42:** SEO/URL poisoning & lookalike sites.

### 40. Visa / work-permit / "free UK visa" scam
- **How it works:** "Free work visa in UK — message this number / pay processing fee" → advance-fee fraud + document harvesting; Australian High Commission and Indian outlets warn. [E: https://india.highcommission.gov.au/ndli/vm_visaandmigrationscam.html ; https://tech.hindustantimes.com/amp/tech/news/got-a-whatsapp-message-promising-free-visa-job-in-uk-beware-this-is-a-scam-71657091135489.html ; https://www.malwarebytes.com/blog/news/2022/07/free-uk-visa-offers-on-whatsapp-are-fakes]
- **Triggers:** Greed, Authority, Urgency. **Signals:** unsolicited visa/job promises, "processing fee", passport copies asked, official-looking embassy names.
- **Severity:** F8 C7 S3 → **8**. **Frequency:** M.
- **Unit 42:** employment/immigration-themed lures.

### 41. Crypto recovery / double-victim scam
- **How it works:** After a crypto loss, victim is contacted by "recovery experts/lawyers" who charge fees to recover funds — and vanish; FBI collects victim reports on a dedicated form. [E: https://forms.fbi.gov/cryptorecoveryfraudvictims ; https://scanbeyond.com/learn/crypto-recovery-scams ; https://www.bitdefender.com/en-au/blog/hotforsecurity/scammers-exploit-victims-twice-by-offering-fake-rec]
- **Triggers:** F, Hope, Authority. **Signals:** "we can recover your funds", upfront fees, law-firm claims, urgency to act before "statute of limitations".
- **Severity:** F8 C5 S3 → **8**. **Frequency:** M (growing).
- **Unit 42:** victim re-targeting; high-touch.

### 42. "Wrong number" / accidental-text opener (fraud seed)
- **How it works:** "Hi, sorry wrong number 😊" — grooming opener that seeds #23/#24/#20 (pig butchering, romance, task). Harmless alone; dangerous in sequence. [SYN — pattern documented in pig-butchering/romance playbooks; E: https://consumer.ftc.gov/articles/what-know-about-romance-scams]
- **Triggers:** Liking, Curiosity. **Signals:** unsolicited friendly texts from unknown numbers, rapid personalization, push to Telegram.
- **Severity:** F7 C3 S4 → **7** (as sequence starter). **Frequency:** VH (universal opener).
- **Unit 42:** high-touch compromise entry.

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
| V1 | **Medical emergency (self/family)** — "dad collapsed, meet at hospital" | Life-critical; minutes matter | Family, close contacts | 10 | Health/safety harm; death in worst case [E: https://www.motorolasolutions.com/en_us/blog/school-alert-notification-systems (safety-critical alerting patterns)] |
| V2 | **Family safety check-in / child pickup** — school pickup, child unwell | Caregiver duty; child unattended | Spouse, parents, school | 9 | Child safety; missed pickup cascades [E: school alert systems: https://www.catapultemergencymanagement.com/emergency-alerts-mass-notification-for-schools/] |
| V3 | **School emergency alert** — lockdown, shooting, evacuation | Physical safety of child | School district/alerting service | 10 | Parent unaware during active threat [E: https://www.motorolasolutions.com/en_us/blog/school-alert-notification-systems] |
| V4 | **Work incident / on-call escalation** — P1 outage, prod down, SEV alert | Revenue/ops loss per minute; escalation duty | PagerDuty-style alerters, manager | 8 | SLA breach, data loss, escalation to higher authority [E: https://www.pagerduty.com/platform/incident-management/on-call-management ; https://oneuptime.com/product/on-call] |
| V5 | **Time-critical logistics — flight delay/cancellation** | Missed rebooking window; stranding | Airline (SMS/WhatsApp official) | 7 | Missed alternate flight; regulator requires notification of known delays/cancellations [E: https://www.law.cornell.edu/cfr/text/14/259.8] |
| V6 | **Time-critical logistics — pickup/delivery window** | Package left unattended/returned | Courier (official sender ID) | 6 | Missed pickup; delivery returned; also the #1 phishing mimic — trust-gated [E: https://www.ncsc.gov.uk/guidance/scam-missed-parcel-sms-messages (official guidance distinguishing legit delivery messages)] |
| V7 | **Payment confirmation / debit alert** — large or unexpected | Fraud detection; user must act in minutes | Bank official shortcode | 8 | Unnoticed unauthorized debit → loss; dispute windows [E: bank fraud-alert practice: https://www.news18.com/business/hdfc-sbi-warn-customers-against-fake-sms-by-fraudsters-7362937.html] |
| V8 | **Legitimate OTP / 2FA code** | Unlocks login/payment the user is doing *now* | Bank/app official shortcode | 7 | Transaction/login fails; user stalls — but OTP texts are also the #1 phishing prop (trust-gated) [E: https://mhcyber.gov.in/w/otp-frauds] |
| V9 | **Legal / court notice** — eCourts SMS case info, summons | Court dates missed = adverse orders; eCourts SMS-pull is an official service | eCourts (district court / SC e-committee) | 8 | Ex-parte judgment, penalty, arrest warrant [E: https://districts.ecourts.gov.in/case-information-through-sms ; https://ecommitteesci.gov.in/service/sms-pull/] |
| V10 | **Medical appointment / test-result notification** | Health follow-up; no-shows waste slots (reminder texts achieve ~98% read rates and cut no-shows) | Clinic/hospital/lab | 5 | Missed diagnosis follow-up; reschedule delays [E: https://www.ohmd.com/appointment-reminder-texts/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5227159 (reminders increase adherence)] |
| V11 | **Disaster / weather / evacuation alert** | Physical safety | Government alerting (NDMA-style), weather services | 10 | Injury/death in flood/cyclone [E: emergency mass-notification category: https://www.catapultemergencymanagement.com/emergency-alerts-mass-notification-for-schools/] |
| V12 | **Elder/caregiver status** — parent not answering, care worker update | Vulnerable-person safety | Family, caregivers | 8 | Delayed intervention for fall/illness |
| V13 | **Urgent client/customer message** — "production issue", contract signing window | Revenue/relationship critical | Known clients (address book) | 7 | Lost deal, angry client, SLA breach |
| V14 | **Deadline reminder** — filing, payment due today, renewal | Financial/legal penalty | Banks, govt portals, known businesses | 6 | Late fees, policy lapse, compliance fine |
| V15 | **Job interview / offer confirmation** — "interview at 4pm today" | Career-critical, same-day | Recruiters, HR (known) | 6 | Missed interview/offer window — also #21's mimic surface (trust-gated) [E: https://scamcheck.tech/scams/job-scam-india] |
| V16 | **Family group coordination** — hospital visit, funeral, airport pickup | Emotional/life logistics | Family group chats | 6 | Family stranded/misrouted; relational cost |
| V17 | **Money received / salary / refund credit** | User-initiated expectation; reconcile | Bank, employer | 4 | Confusion only; usually visible in app (digest default) |
| V18 | **Service outage / downtime notice** — bank down, internet outage, gas outage | User impact + workaround info | Utility/ISP official | 5 | User wastes time retrying; unaware of ETA |
| V19 | **Security/breach notification** — "your account may be compromised, reset now" | Credential safety; window to act | Service provider (verified) | 8 | Account takeover if ignored — high phishing-mimic surface [E: https://www.newindianexpress.com/lifestyle/tech/2025/Oct/08/whatsapp-scams-on-the-rise-how-hackers-exploit-trust-to-hijack-accounts] |
| V20 | **Voting / civic action deadline** — polling day, document submission | Civic/legal | Election commission, govt | 5 | Missed vote/deadline |

**Value-side design principle [SYN]:** value messages share scam-mimicry surfaces (V5/V6/V7/V8/V15/V19 are the exact texts scammers fake). Therefore Part B's urgency cannot be trusted alone — Part C's trust score (sender verification + history) is the gate that separates V7 from scam #9 and V6 from scam #11.

---

# PART C — QUANTIFICATION FRAMEWORK

## C1. Interruption & attention science basis (evidence)
- **Gloria Mark et al., CHI 2008 ("The Cost of Interrupted Work: More Speed and Stress"):** lab study — people compensate for interruptions by working *faster*, at the cost of *more stress, frustration, time pressure and effort*; interruption context matters less than the fact of interruption. Implication: every notification has a measurable psychological tax; the router should spend its interruption budget only on high-V messages. [E: https://ics.uci.edu/~gmark/chi08-mark.pdf ; https://dl.acm.org/doi/10.1145/1357054.1357072]
- **Mark et al.'s earlier field research (widely cited, incl. in the "Interruption science" overview):** workers average only ~3 minutes on a task before switching, and ~23 minutes to fully return to a task after an interruption — i.e., notify = expensive. [E: https://ipfs.io/ipfs/QmXoypizjW3WknFiJnKLwHCnL72vedxjQkDDP1mXWo6uco/wiki/Interruption_science.html] *(figure cited via overview page, not directly extracted — [SYN] label applied)*
- **Gallup:** "Too Many Interruptions at Work" — interruption load correlates with stress and lower engagement; supports *digest* batching over firehose notify. [E: https://news.gallup.com/businessjournal/23146/too-many-interruptions-work.aspx]
- **Security-side grounding:** CVSS v4.0 defines the industry severity bands we mirror for attack scores (None <0.1, Low 0.1–3.9, Medium 4.0–6.9, High 7.0–8.9, Critical 9.0–10.0) [E: https://www.first.org/cvss/v4-0/cvss-v40-specification.pdf]. Unit 42: >1/3 of IR cases began with social engineering, enabled by *urgency + misplaced trust* — the two quantities we score explicitly. [E: https://unit42.paloaltonetworks.com/2025-unit-42-global-incident-response-report-social-engineering-edition/]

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
- Interruption budget: default to digest-not-notify for V<5.5 (Gloria Mark: interruptions cost stress/time-pressure even when contextually "fine").

**Worked examples [SYN]:**
1. "Your KYC expires in 24h — update: sbi-verify.xyz" → U=8 (deadline), T=1 (unknown sender+link+spoof), S=9 (KYC/credential) → S≥7 ⇒ **mute**, confidence high.
2. "Dad collapsed, at Apollo ER, come now" from contact "Dad's phone" → U=10, T=9 (known contact, consistent), S=0 → V=9 ⇒ **notify**.
3. "Your Flipkart order #4821 out for delivery" from official business account, user ordered yesterday → U=6, T=8 (badge+history), S=0 → V=4.8 ⇒ **digest** (or notify at user's preference).
4. "Win ₹25 lakh KBC lottery, pay ₹4,999 fee" → U=7, T=1, S=8 ⇒ **mute** as scam.
5. "Meeting moved to 4pm today" from known colleague → U=6, T=9 → V=5.4 ⇒ **digest/notify boundary**, confidence from history match.

---

# APPENDIX — EVIDENCE INDEX (all URLs returned by search APIs)

**Authoritative/gov:** https://mhcyber.gov.in/w/otp-frauds · https://cyber.delhipolice.gov.in/vishing.html · https://www.ncsc.gov.uk/guidance/scam-missed-parcel-sms-messages · https://consumer.ftc.gov/articles/what-know-about-romance-scams · https://consumer.ftc.gov/consumer-alerts/2025/08/how-spot-avoid-task-scams · https://consumer.ftc.gov/consumer-alerts/2024/11/task-scams-create-illusion-making-money · https://www.fbi.gov/how-we-can-help-you/scams-and-safety/common-frauds-and-scams/romance-scams · https://forms.fbi.gov/cryptorecoveryfraudvictims · https://www.secretservice.gov/investigations/investmentfraud-pigbutchering · https://india.highcommission.gov.au/ndli/vm_visaandmigrationscam.html · https://districts.ecourts.gov.in/case-information-through-sms · https://ecommitteesci.gov.in/service/sms-pull/ · https://www.law.cornell.edu/cfr/text/14/259.8

**India press/police:** https://frontline.thehindu.com/social-issues/ai-deepfake-digital-arrest-scams-india-cybercrime/article70587955.ece · https://www.thehindu.com/news/cities/Delhi/fake-power-bill-scam-leaves-many-in-shock/article65924190.ece · https://www.thehindu.com/news/national/kerala/police-issue-alert-against-gas-cylinder-booking-scam/article70772293.ece · https://www.thehindu.com/news/cities/Hyderabad/transnational-crypto-scam-fraudsters-impersonating-morgan-stanley-busted-by-cyberabad-police/ · https://indianexpress.com/article/technology/techook/whatsapp-recruitment-scams-details-9594523/ · https://indianexpress.com/article/explained/explained-sci-tech/sim-sawp-scam-9003615/ · https://indianexpress.com/article/cities/pune/pune-crime-files-mule-bank-accounts-cyber-fraud-operation-mule-hunt-10795313/ · https://www.newindianexpress.com/india/2026/Jul/07/centres-i4c-warns-against-investment-scams-on-whatsapp · https://www.newindianexpress.com/lifestyle/tech/2025/Oct/08/whatsapp-scams-on-the-rise-how-hackers-exploit-trust-to-hijack-accounts · https://www.cnbctv18.com/technology/inside-the-world-of-investment-scams-share-trading-frauds-targeting-india-how-to-stay-safe-19437093.htm · https://www.etnownews.com/technology/whatsapp-group-fake-stock-tips-rs-1-3-crore-loss-how-cybercriminals- · https://www.ndtvprofit.com/personal-finance/upi-frauds-on-the-rise-in-india-types-of-scams-and-how-to-avoid-them · https://www.news18.com/business/hdfc-sbi-warn-customers-against-fake-sms-by-fraudsters-7362937.html · https://www.news18.com/amp/cities/hyderabad-news/online-lpg-booking-scam-immediate-gas-cylinder-delivery-ads-used-to-trap-customers · https://www.thestatesman.com/cities/delhi-police-sextortion-racket-abas-khan-mewat-cyber-crime-rs-252-lak · https://www.hindustantimes.com/business-news/instant-loan-app-scam-don-t-fall-prey-to-unauthorised-mobile-apps-cautions-rbi · https://www.livemint.com/money/personal-finance/rbi-warns-against-fraud-calls-messages-emails-and-otp-scams · https://tech.hindustantimes.com/amp/tech/news/got-a-whatsapp-message-promising-free-visa-job-in-uk-beware-this-is-a-scam-71657091135489.html · https://www.bbc.com/news/world-asia-india-66964510 · https://www.firstpost.com/tech/news-analysis/what-is-fake-parcel-scam-or-cash-on-delivery-scam-and-how-to-avoid-them · https://www.moneycontrol.com/technology/cash-on-delivery-cod-scam-explained-how-it-works-and-things-to-avoid-them · https://newsmeter.in/crime/fake-shopping-sites-and-whatsapp-links-target-online-buyers-warns-telangana-cyber-bureau-771616

**Analyst/industry:** https://www.bitdefender.com/en-us/blog/hotforsecurity/whatsapp-scams · https://www.bitdefender.com/en-us/blog/hotforsecurity/easy-tasks-real-money-the-hidden-danger-behind-task-scams · https://www.bitdefender.com/en-au/blog/hotforsecurity/scammers-exploit-victims-twice-by-offering-fake-rec · https://www.group-ib.com/resources/knowledge-hub/vishing · https://scamcheck.tech/scams/job-scam-india · https://scamwise.com/scam-trends/task-job-scams · https://cyberscamcheck.com/whatsapp-scams-guide.html · https://righttoinformation.wiki/fake-kyc-update-scam-india · https://righttoinformation.wiki/ai-voice-scam-recovery · https://righttoinformation.wiki/telegram-investment-scam · https://righttoinformation.wiki/cyber/sim-swap-fraud · https://scamdekho.in/blog/fake-electricity-bill-scam-india · https://savdhaan.in/scams/electricity-bill-scam · https://the420.in/online-banking-fraud-phishing-upi-remote-access/ · https://the420.in/sim-swap-fraud-explained-india-prevention · https://the420.in/cod-parcel-delivery-scam-alert-fcrf/ · https://www.bachao.ai/blog/instant-loan-app-scam-harassment-india · https://www.lawgratis.com/blog-detail/sim-swap-frauds-in-india · https://www.canarabank.bank.in/upi-frauds · https://www.kreditbee.in/blog/what-is-upi-frauds-and-its-types · https://www.bajajfinserv.in/upi-frauds-guide · https://www.dmifinance.in/beware-of-otp-scamsters/ · https://scamvet.com/ · https://www.securityhero.io/scam-database/pig-butchering-scam/ · https://www.thefraudcodex.com/codex/pig-butchering · https://scanbeyond.com/learn/crypto-recovery-scams · https://dataconomy.com/2025/10/17/whatsapp-gold-scam-resurfaces-nearly-10-years-later/ · https://www.malwarebytes.com/blog/news/2022/07/free-uk-visa-offers-on-whatsapp-are-fakes · https://www.truliantfcu.org/security-center/fraud-and-scams/impersonation-scams · https://info.scamwatcher.com/encyclopedia/family-emergency-scams · https://help.xe.com/hc/en-gb/articles/16314953459345-Common-money-transfer-scams-and-how-to-avoid-them · https://www.technologyreview.com/2026/04/15/1135898/cyberscammers-bypassing-bank-telegram/ · https://www.americanbanker.com/news/fraudsters-turn-to-telegram-to-recruit-money-mules-for-check-fraud · https://www.straitstimes.com/singapore/courts-crime/money-mules-scam-syndicates-use-telegram-to-recruit-young-people-to · https://teamwin.in/cybercriminals-use-telegram-channels-to-sell-verified-bank-and-fintech-mule-accounts/ · https://www.india.com/news/india/lpg-cylinder-delivery-scam-alert-authorities-warn-users-about-fraudulent-gas-delivery-messages-on-whatsapp-a · https://www.goodreturns.in/personal-finance/gas-cylinder-booking-rules-how-to-avoid-lpg-scams-for-indane-gas-bharat-gas-hp-gas-latest-advisor · https://firstindia.co.in/news/india/lpg-cylinder-scam-india-bharat-gas-indane-hp-gas-fake-booking-apk-upi-fraud · https://in.mashable.com/tech/40804/new-scam-alert-strangers-from-dating-apps-are-now-stripping-on-video-c · https://in.mashable.com/tech/34438/beware-this-whatsapp-scam-is-offering-users-a-free-work-visa-for-united-kingdom

**Interruption science & scoring:** https://ics.uci.edu/~gmark/chi08-mark.pdf · https://dl.acm.org/doi/10.1145/1357054.1357072 · https://ipfs.io/ipfs/QmXoypizjW3WknFiJnKLwHCnL72vedxjQkDDP1mXWo6uco/wiki/Interruption_science.html · https://news.gallup.com/businessjournal/23146/too-many-interruptions-work.aspx · https://www.first.org/cvss/v4-0/cvss-v40-specification.pdf · https://www.first.org/cvss/v4.0/user-guide · https://unit42.paloaltonetworks.com/2025-unit-42-global-incident-response-report-social-engineering-edition/ · https://www.paloaltonetworks.com/blog/2025/07/social-engineering-rise-new-unit-42-report/ · https://link.springer.com/chapter/10.1007/978-3-319-20376-8_4 (Cialdini principles in phishing) · https://www.thinkmind.org/articles/securware_2025_1_180_30071.pdf (Quantifying Persuasion — Cialdini comparative analysis)

**Value-side:** https://www.ohmd.com/appointment-reminder-texts/ · https://pmc.ncbi.nlm.nih.gov/articles/PMC5227159 · https://hitratesolutions.com/blog/text-message-reminders-for-medical-appointments · https://callhub.io/blog/healthcare/doctors-appointment-reminder-texts/ · https://curogram.com/blog/emr-integration/text-message-reminder-for-medical-appointments · https://www.pagerduty.com/platform/incident-management/on-call-management · https://oneuptime.com/product/on-call · https://www.motorolasolutions.com/en_us/blog/school-alert-notification-systems · https://www.catapultemergencymanagement.com/emergency-alerts-mass-notification-for-schools/ · http://www.parentreach.com/emergency-alert-system/emergency-alert-system-menu.html
