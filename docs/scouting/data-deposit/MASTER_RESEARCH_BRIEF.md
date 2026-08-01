# MASTER RESEARCH BRIEF — Message Notification Router (HackerRank Orchestrate Aug 2026)

**Purpose:** Deep, evidence-led research into the problem space of the hackathon —
personalized AI routing of WhatsApp messages (notify / digest / mute) — to find
who suffers, who solved it, how, what remains unsolved, and what indirectly
affects the problem. Every claim must carry evidence. No vibes.

**Methodology source:** `The Product Opportunity Intelligence Field Manual`
(wheretolook/) — 50-surface radar, 12 indirect tactics, 8-level evidence ladder,
12-criteria scorecard, 9 falsification tests. Adapted below.

---

## 0. MISSION & NON-NEGOTIABLES

**Mission:** Map the real-world problem behind "notification overload on WhatsApp"
and the competitive/solution landscape around it, so we can (a) build a better
router, (b) defend every design decision in the AI Judge interview, and (c) spot
gaps the hidden test-set likely probes.

**Rules:**
1. EVERY finding needs a source URL + date. No source = not a finding.
2. Distinguish VERIFIED (primary source / official), CORROBORATED (2+ independent
   mentions), UNVERIFIED (single claim / speculation) — tag every row.
3. Evidence ladder (adapted): 1=complaint → 2=repetition/pattern → 3=workaround
   artifact → 4=spending/commitment (funding, paid product) → 5=measured outcome
   (study, telemetry, published numbers).
4. Search with VERBS and ARTIFACTS, not just nouns. ("moderating junk senders"
   > "notification problem").
5. After every pool, run the 9 FALSIFICATION TESTS on your top claims.
6. Log everything to the deposit folder. Raw data in `raw/`, synthesis in
   `signals/`, players in `players/`.

---

## 1. ROLES (multi-agent team — assign one agent per role, or run sequentially)

### ROLE A — THE ARCHIVIST (signal mining)
Hunt direct evidence of the problem: complaints, rants, feature requests,
workarounds. Output: a signal ledger with URLs, dates, and evidence-ladder tiers.
Go wide first (50 surfaces), then deep on the top 10 signals.

### ROLE B — THE SOLUTION SCOUT (competitive landscape)
Find every existing product/startup/feature that solves notification routing or
any slice of it (email, SMS, push, WhatsApp). For each: what they do, how they
decide (rules? ML?), pricing/funding (spending evidence), and — critically —
WHAT THEY DO NOT SOLVE. Output: `players/` table.

### ROLE C — THE SHERLOCK (indirect & adjacent)
Find indirect angles: research papers, patents, regulations, platform changes,
adjacent-industry solutions (email triage, call screening, spam law, digital
wellbeing), and people who assembled homebrew versions. Output: `signals/indirect/`.

### ROLE D — THE DEBATER (adversarial)
Take each promising finding and attack it: is this real demand or noise? Does
the hackathon's hidden test likely reward this? Apply the 9 falsification tests.
Output: kill-list of weak claims + survivors with reasons.

### ROLE E — THE SYNTHESIZER (final report)
Merge A-D into: (1) problem map with evidence tiers, (2) solution landscape
matrix, (3) unsolved gaps, (4) implications for OUR router (features to add,
decisions to defend, tests to write). This is the ONLY role that writes the
final brief.

---

## 2. THE SIGNAL POOLS (direct — Role A)

For each pool: find ≥5 concrete examples, tag evidence tier, keep URLs.

| # | Pool | What to search (exact queries) |
|---|------|-------------------------------|
| 1 | Repeated complaints | "WhatsApp too many notifications", "WhatsApp notification fatigue", "group chat overwhelming reddit", "WhatsApp mute everything workaround" |
| 2 | Low-star reviews | site:play.google.com WhatsApp notification, "notification manager" app reviews, complaints on App Store |
| 3 | Feature-request graveyards | WhatsApp community "notification" feature requests, WABetaInfo notification features, Meta forum |
| 4 | Homemade workarounds | "notification rules android app", "automate whatsapp notifications tasker", "separate WhatsApp number work/personal", "DND schedule whatsapp" |
| 5 | Paid human services | "virtual assistant manage whatsapp messages", "inbox concierge service notifications", VA pricing for chat triage |
| 6 | Support/churn | businesses losing orders to missed WhatsApp messages, "WhatsApp business missed message", customer support complaint |
| 7 | Scam/fraud victims | "WhatsApp OTP scam", "WhatsApp account blocked scam", "delivery fraud whatsapp", RBI/cybercrime reports |
| 8 | Queues/coordination | group admin burnout, "WhatsApp group admin tools", society notice fatigue |
| 9 | Abandonment/non-consumption | "I left WhatsApp because", "disabled whatsapp notifications completely", WhatsApp alternatives quieter |
| 10 | Segmentation pain | elderly users overwhelmed, "WhatsApp for elderly too many messages", accessibility notification overload |

## 3. INDIRECT ANGLES (Role C)

| # | Angle | Why it matters | Search |
|---|-------|---------------|--------|
| 1 | Email triage analog | Gmail Priority Inbox, Superhuman, SaneBox, Inbox Zero — the SAME problem solved for email; their features predict ours | "email prioritization machine learning", "Superhuman triage how it works", "SaneBox funding" |
| 2 | Call/sms screening | Truecaller WhatsApp integration, Google call screening — same trust/risk engine | "Truecaller WhatsApp spam", "call screening ML" |
| 3 | OS-level notification AI | Apple notification summary + Focus, Android notification insights, Pixel notification organizer | "Apple notification summary AI", "Android 15 notification management" |
| 4 | Regulation (India) | TRAI commercial communication rules, DPDP consent, spam law — shapes what "legit business" means | "TRAI commercial messages rules WhatsApp", "DPDP act spam consent" |
| 5 | Research papers | interruption management, notification prioritization, alert fatigue (SOC), mobile attention | "notification prioritization machine learning paper", "mobile interruptibility research" |
| 6 | Patents | what companies patented = what they think matters | "notification routing patent", "message prioritization patent" |
| 7 | Platform change | WhatsApp Business API, chat filters, AI summaries, Meta AI — platform shifts create/destroy niches | "WhatsApp chat filters", "WhatsApp Business API updates 2025 2026" |
| 8 | Digital wellbeing | Do Not Disturb research, notification blocking apps, digital minimalism | "notification blocking app", "digital wellbeing notification research" |
| 9 | Enterprise comms | Slack/Teams notification fatigue, alert routing (PagerDuty) — enterprise version of same problem | "Slack notification fatigue", "alert routing prioritization PagerDuty" |
| 10 | Ecosystem white space | chat OS, unified inbox startups, "notification as a service" | "notification infrastructure startup", "chat OS unified inbox" |

## 4. EVIDENCE LEDGER FORMAT (every finding)

```
ID | DATE | CLAIM | SOURCE URL | TIER (1-5) | TAG (VERIFIED/CORROBORATED/UNVERIFIED) | WHY IT MATTERS FOR OUR ROUTER
```

## 5. THE 9 FALSIFICATION TESTS (Role D — run on every top claim)

1. **The Reddit test:** 10 posts about X ≠ demand for X. Is this one signal class or many?
2. **The Workaround test:** if people built a workaround, how expensive was it? (tier-3+ evidence)
3. **The Money test:** is anyone PAYING for this? (tier-4/5 only)
4. **The Existing-Solution test:** does a free built-in feature already do this? (e.g. WhatsApp mute/filters)
5. **The Platform-Risk test:** could WhatsApp/Meta ship this themselves tomorrow? (chat filters, AI summary)
6. **The Overfit test:** is this claim true only for the hackathon's 30 sample rows, or is it a real pattern?
7. **The Negation test:** does the evidence include people who say the opposite? (e.g. "notifications keep me safe")
8. **The Confound test:** is the pain really about notifications, or about relationships/sender trust?
9. **The Recency test:** is the evidence pre-2024? Platform/regulation changed → stale evidence dies.

## 6. ALREADY-FOUND SEED DATA (verified, use as starting points)

- Truecaller ships WhatsApp spam/blocking integration (Reuters 2024; blocked page — corroborate)
- Meta shipped Chat Filters: All/Unread/Groups (about.fb.com 2024-04-16, VERIFIED) — NO AI routing
- Apple: notification summaries + Focus / "reduce interruptions" (support.apple.com, VERIFIED)
- Google: Pixel notification organizer / insights (androidauthority, VERIFIED)
- Rutgers research: "moderating junk senders on WhatsApp" (comminfo.rutgers.edu — corroborate)
- ACM survey: "Alert Prioritisation in Security Operations Centres" (dl.acm.org/10.1145/3695462) — alert-priority criteria
- Patent US20140195620A1 — notification routing patent (patents.google.com)
- Daywise (Synapse Inc) — notification scheduling app (apkmirror)
- SaneBox, Inbox Zero — email triage SaaS (tracxn pages)
- TRAI "advice to senders" — India commercial-message regulation (trai.gov.in)
- The Hindu: WhatsApp OTP scam explainer (2024)
- LlamaLab Automate — notification-show block docs (user workaround tier-3)
- OpenClaw inbox-triage (llmbase.ai) — AI inbox triage experiment

## 7. DELIVERABLES (write to deposit folder)

1. `signals/direct_ledger.md` — Role A ledger (tiered, sourced)
2. `signals/indirect_ledger.md` — Role C ledger
3. `players/landscape_matrix.md` — Role B matrix: product | decision-method | funding | gaps
4. `players/unsolved_gaps.md` — what NOBODY solves (our opportunity)
5. `signals/falsification_report.md` — Role D kill-list + survivors
6. `FINAL_BRIEF.md` — Role E: problem map + implications for our router
   (new features, defended decisions, test cases for hidden set)

## 8. HOW TO RUN THIS

- **Option 1 (single agent):** run Roles A→E in order, 2-3 hours, logging as you go.
- **Option 2 (multi-agent):** spawn A+B+C in parallel (batch), then D attacks their
  output, then E synthesizes. Use rivalsearch + parallel.ai keys + browser.
- **Option 3 (manual):** use Section 2/3 tables as a checklist, fill the evidence
  ledger by hand. Keep every URL.
