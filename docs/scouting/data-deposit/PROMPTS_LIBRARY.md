# PROMPTS LIBRARY — one-shot research prompts for every stream

Each file is a self-contained, single-pass prompt: paste into any capable AI
assistant as ONE message, get a complete report back. No multi-turn needed.

## Index

| # | Stream | File | Status |
|---|--------|------|--------|
| 1 | Master research brief — notification-router problem space (signal pools, players, evidence ladder, falsification, interview) | `MASTER_RESEARCH_BRIEF.md` | ✅ written |
| 2 | Humanities & psychology layer (interruption science, trust/deception, reciprocity, personality, FOMO, India culture) | `psychology/PSYCH_RESEARCH_PROMPT.md` | ✅ written |
| 3 | Adaptive personalization & privacy (online learning, bandits, exposure problem, differential privacy, unlearning, evaluation) | `adaptive/ADAPTIVE_RESEARCH_PROMPT.md` | ✅ written |
| 4 | Social platforms & forums (Reddit/Quora/HN/X — how people actually solved notification overload) | `PROMPT_PLATFORMS.md` | ⬅️ this file |
| 5 | Existing products & open-source repos (SaaS/apps/OSS implementing notification routing) | `PROMPT_PRODUCTS.md` | ⬅️ this file |
| 6 | Attack & value taxonomy + quantification (every scam type, every urgent-message type, urgency/severity scales) | `PROMPT_TAXONOMY.md` | ⬅️ this file |

---

# 4. PROMPT_PLATFORMS — social platforms & forums

You are a research analyst. A team is building an AI "message notification
router" for WhatsApp that decides notify/digest/mute per message, personalized
per user. Hundreds of millions of people face notification overload daily.
Research how REAL PEOPLE on social platforms and forums have experienced this
problem and what they did about it.

Cover: Reddit (r/whatsapp, r/Android, r/iphone, r/productivity,
r/digitalminimalism, r/india, r/technology), Quora, Hacker News, X/Twitter
threads, Apple Community forums, Android forums, Medium personal essays,
IndieHackers, personal blogs.

Questions to answer:
1. How do people describe the pain? (exact quotes)
2. What SOLUTIONS did they find: (a) in-app settings (mute, archive,
   custom notifications), (b) third-party apps, (c) behavioral workflows
   (checking schedules, DND rituals), (d) OS-level tools (notification
   scheduling, focus modes), (e) abandonment (quitting WhatsApp / moving
   to Telegram/Signal)?
3. What did they say is MISSING that an AI router could solve? (e.g.
   "I want to mute everything except my wife and my boss")
4. Did any solution work long-term? What broke?

Output: 20-35 findings, each with platform | thread/title | what they said |
their solution | worked? (Y/N/partial) | source URL. End with a "pain points an
AI router should solve" list.

# 5. PROMPT_PRODUCTS — existing products & open-source repos

You are a competitive-intelligence analyst. Context: we are building an AI
notification router for WhatsApp (notify/digest/mute, per-user personalized,
multimodal, privacy-first). Find EVERY existing implementation of this idea —
direct or adjacent.

Search: "WhatsApp notification filter", "notification router github",
"whatsapp spam filter open source", "notification priority app",
"whatsapp message classifier", "inbox zero whatsapp", "AI notification
assistant", "message triage", "notification summarizer", "spam detection
whatsapp github", "notification management startup", Product Hunt launches,
YC companies, Tracxn startup lists, Google Play notification manager apps,
Apple notification summary, Google Pixel notification organizer, email
triage (SaneBox, Inbox Zero, Superhuman, Gmail priority inbox).

For each: name | type (SaaS/app/OSS/repo/OS feature) | what it does | how it
decides (rules / ML / heuristic / none) | platform | business model | URL |
GAP vs a personalized AI router (what it does NOT do). Flag which do per-user
LEARNING vs static rules. Build a comparison table. 25-40 real entries with
URLs. For GitHub repos, note stars/activity if visible.

# 6. PROMPT_TAXONOMY — attack & value taxonomy + quantification

You are a security-research + product analyst. Context: an AI message router
classifies WhatsApp messages into notify/digest/mute with coarse labels
(personal, urgent, event, payment, business_update, promotion, greeting,
forward, spam, scam, unknown). We need an EXHAUSTIVE internal taxonomy:

(A) ATTACK/SCAM side — every type of scam/attack/attempt via WhatsApp/SMS
(India-first + global): OTP fraud, courier scam, KYC fraud, digital arrest,
job offer scam, investment/pump-and-dump, romance scam, lottery/prize, fake
support, bank impersonation, UPI redirect, malware APK, family-emergency
scam, charity scam, sextortion, loan-app scam, phishing links, crypto scam,
parcel pending, electricity/bill scam, gold-plated items, WhatsApp hacked
message. For each: name | script (how it pitches) | psychological trigger
(urgency/authority/fear/scarcity/love/reciprocity) | detection signals
(keywords, patterns, sender traits) | severity 1-10 (financial/safety/
credential impact) | frequency. Map each to Cialdini principles.

(B) VALUE side — every type of message a user WANTS now: medical emergency,
family safety, work escalation, time-critical logistics (pickup/bus/flight),
payment confirmation, legal notice, school safety, verification codes (real).
For each: message_type | why it matters | typical sender | urgency 1-10 |
impact if missed.

(C) QUANTIFICATION — propose anchored scales: urgency 0-10 (with concrete
anchors), attack severity 0-10 (anchors), trust 0-10 (anchors), and a
weighting formula combining them into action + confidence. Ground in
interruption science (Gloria Mark) and security prioritization research.

Output: 25-40 scam types + 15-25 value types with evidence URLs, then the
scales + formula.
