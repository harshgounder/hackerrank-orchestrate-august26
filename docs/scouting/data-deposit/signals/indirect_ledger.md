# Indirect Signal Ledger — adjacent domains, research, regulation

Evidence tiers 1-5 · Tags: V=verified, C=corroborated, U=unverified.

| ID | Date | Claim | Source | Tier | Tag | Transfer to our router |
|----|------|-------|--------|------|-----|------------------------|
| I1 | 2024-11 | Alert fatigue in SOCs: analysts overwhelmed, miss critical alerts; prioritisation criteria = risk score, analyst availability, tacit knowledge | dl.acm.org/doi/10.1145/3695462 | 5 | V | Our cascade (risk-first, user-behavior-aware) mirrors SOC priority research |
| I2 | 2022-23 | Mobile interruptibility research: notifications disrupt; context (time, location, activity) predicts receptivity | pubmed.ncbi.nlm.nih.gov/37280752; dl.acm.org/doi/10.1145/3544548.3581146 | 5 | V | Quiet-hours + time-sensitivity features are research-backed, not invented |
| I3 | 2014 | US20140195620A1 — user-preference notification routing (device activity → preference → route) | patents.google.com | 4 | V | The "personalized routing" concept is patented + 12y old — safe to build on |
| I4 | 2018+ | TRAI TCCCPR-2018: consent-based commercial messaging; principal entities must register; UCC framework | trai.gov.in/advice-to-senders | 5 | V | "Verified business + user opted-in" = legally-grounded trust model |
| I5 | 2024+ | India DPDP Act: consent for commercial comms; WhatsApp opt-in lawsuits | elplaw.in; scconline.com | 3 | C | Opt-out/consent fields in dataset mirror real compliance |
| I6 | 2024 | Gmail AI priority: ML sorts inbox by predicted importance (rewarx/howto, support.google.com) | support.google.com/mail/answer/16845247 | 5 | V | Email's "importance" model = our action classifier in another channel |
| I7 | 2024 | Superhuman/SaneBox email triage SaaS — paid, AI-driven prioritisation + digest | blog.superhuman.com; tracxn.com | 4 | C | Paid category exists for email; WhatsApp gap is open |
| I8 | 2025 | Inbox Zero — AI assistant: triage, auto-respond, digest, unsubscribe | getinboxzero.com | 4 | V | Feature set predicts what a WhatsApp router would need |
| I9 | 2024 | Apple notification summaries + Focus modes (OS-level AI digest of notifications) | support.apple.com | 5 | V | OS digest ≠ trust-aware routing; per-sender trust is our edge |
| I10 | 2024+ | Android notification insights / Pixel organizer — app-level grouping, not sender-level | androidauthority.com | 5 | C | Same: grouping ≠ personalization |
| I11 | 2025-26 | Enterprise alert routing (PagerDuty-style) — escalation policies, on-call routing | (domain knowledge; corroborate) | 3 | U | Enterprise analog: routing by urgency + ownership |
| I12 | 2026 | Agent-driven inbox triage experiments (OpenClaw) — AI agents routing messages | llmbase.ai/openclaw/inbox-triage | 3 | C | Timing: "agent triages your inbox" is emerging NOW |
| I13 | 2024+ | WhatsApp Business API: conversation categories (utility/marketing/auth) + opt-in | whatsappbusiness.com/products/conversation-categories | 5 | V | The dataset's business/relationship codes mirror real API categories |
| I14 | 2025+ | Digital wellbeing research: notification-blocking apps, DND effectiveness | (search corroborate) | 2 | C | Quiet-hours signal is wellbeing-research-backed |

## Key transfer insights
1. **Prioritisation is a solved research problem** (SOC surveys, interruptibility) —
   our feature set (urgency, time-sensitivity, sender trust, user behavior) maps
   to published criteria.
2. **Regulation gives us a defensible trust model**: TRAI/DPDP consent + verified
   business + opt-out = the exact signals in the dataset.
3. **Adjacent paid categories exist** (email triage, Truecaller, OS summaries)
   but none do cross-channel, per-user, multimodal trust routing — that's the gap.
