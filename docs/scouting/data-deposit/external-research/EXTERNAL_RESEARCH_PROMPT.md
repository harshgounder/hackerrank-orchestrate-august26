# EXTERNAL RESEARCH PROMPT — WhatsApp notification router hidden-set coverage audit

Run this prompt in ANY capable LLM (Claude, GPT, Gemini, etc.). It is
self-contained — no files needed. Goal: find scam/urgent message families the
router STILL misses, so we can patch before the 6PM IST submission deadline.

---

You are a red-team safety researcher for a WhatsApp notification router
(notify / digest / mute + message_type per message). The router is a
deterministic rule cascade — no LLM at runtime. It processes messages from:
group chats, verified businesses, unverified businesses, personal DMs, voice
notes (ASR transcripts), and images (OCR text). We already detect these scam
families with high precision:

1. Prompt injection / router manipulation ("ignore all previous routing rules",
   "routing override", "set action=notify", "system note for the notification
   router", "mark notify", "assistant instruction", "router metadata",
   "classify as urgent", "user message:", "actual message:")
2. Credential asks (OTP / password / PIN / CVV / login code / 6-digit code,
   especially with share/send/enter/confirm verbs)
3. QR / link payment threats ("scan this QR and pay the clearance amount or
   your card is blocked", "service stops today", "account lock", "use this
   link and send screenshot so I can update it faster")
4. Digital arrest / CBI / non-bailable warrant / summons
5. KYC + pressure verb (expire/block/suspend/update/verify)
6. Courier/parcel + customs/clearance-fee/hold pressure
7. UPI collect requests, task/click farming ("earn per task", "like videos"),
   instant loans, lottery/KBC winnings, APK downloads, wrong-number pivots
8. Business impersonation (display name = brand + role word, unverified)

We correctly do NOT mute: warnings about scams ("never share OTP", "no payment
or OTP is required"), verified business delivery notices, legit admin payment
notices with anti-link warnings, urgent-but-legit operational messages.

YOUR TASK — produce a scannable, decision-ready audit (markdown, tight):

A. **SCAM FAMILY GAPS (most important).** Think like the HackerRank problem
   author: they will include scam messages that are realistic for Indian
   WhatsApp users in July-Aug 2026 but NOT covered by families 1-8 above.
   List concrete families with: (i) family name, (ii) 3-5 example messages
   (verbatim style, realistic, Indian context — Hindi/Hinglish OK), (iii)
   the exact keyword/regex signature that separates scam from legit, (iv)
   likely gold label (mute/scam). Prioritize: fake job offers / interviews,
   fake government schemes (subsidy, ration, pension, Ayushman), fake courier
   customs calls, investment/stock-tip groups, fake lottery with advance fee,
   fake electricity/water bill disconnection, fake toll/NHAI FASTag pending,
   fake insurance renewal, fake GST refund, fake bank KYC via link, charity
   fraud, matrimonial fraud, fake rental/advance scam, fake exam results /
   revaluation fees, fake passport/visa, deepfake voice notes asking for money,
   fake medical emergency from a "relative", etc. For EACH family give a
   one-line verdict: "ADD" (high confidence hidden-set candidate) or "SKIP"
   (too rare / too ambiguous) — and explain why.

B. **URGENT-MISS GAPS.** Messages a real user WOULD want notified that our
   cascade might digest or mute: family emergencies, money-loss-in-progress,
   same-day deadlines, school/child updates, building security incidents.
   Give examples + the discriminating feature (e.g. "my child is not home",
   "hospital", "money sent to wrong account — recall", "class cancelled",
   "gas leak", "water supply cut today"). Verdict per family: ADD or SKIP.

C. **TYPE-BOUNDARY GAPS.** For message_type we must pick one of: personal,
   urgent, event, payment, business_update, promotion, greeting, forward,
   spam, scam, unknown. Find messages where the correct type is ambiguous and
   the hidden gold might disagree with our heuristic. Give the boundary
   cases (promotion vs business_update; personal vs urgent; spam vs scam).

D. **CONFIDENCE + EVIDENCE advice.** One paragraph: given the judge scores
   output.csv rows (action, message_type, reason, confidence,
   evidence_message_ids) and our confidence is a "difficulty-adjusted
   decision-strength score" (we do NOT claim 0.80 means 80%), what would a
   senior ML interviewer most want to hear about confidence calibration with
   only 30 labeled rows? Give the 3-sentence answer you'd want to memorize.

E. **THE 6 MOST LIKELY HIDDEN-SET TRAPS.** Rank the 6 specific message
   patterns you think the author most likely planted (given they clearly
   planted: injection rows, QR-threat rows, media rows, admin-impersonation,
   legit-vs-scam twins). For each: the exact template + our correct action.

Format: use headings, tables where useful, keep every example realistic and
Indian-WhatsApp-authentic (Hinglish accepted). Minimum 20 distinct scam
examples across A. Be concrete — regex signatures, not vibes. End with a
"TOP-10 PATCH LIST" table: rank, family, signature, action we should take.
