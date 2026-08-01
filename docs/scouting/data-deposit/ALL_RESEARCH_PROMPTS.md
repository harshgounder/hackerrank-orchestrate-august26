# 🎯 ALL RESEARCH PROMPTS — one-shot master file

Every prompt is SELF-CONTAINED and SINGLE-PASS: paste the entire block into any capable AI assistant as ONE message, get a complete report back. No multi-turn needed. Each demands VERIFIED/CORROBORATED/INFERRED labels and real citations — no fabrication.

| # | Stream | Source file |
|---|--------|-------------|
| 1 | MASTER RESEARCH BRIEF — the full problem-space playbook | `MASTER_RESEARCH_BRIEF.md` |
| 2 | HUMANITIES & PSYCHOLOGY LAYER — attention, trust, scams, culture | `psychology/PSYCH_RESEARCH_PROMPT.md` |
| 3 | ADAPTIVE PERSONALIZATION & PRIVACY — learning systems, bandits, privacy | `adaptive/ADAPTIVE_RESEARCH_PROMPT.md` |
| 4 | SOCIAL PLATFORMS & FORUMS — how people actually solved notification overload | `PROMPTS_LIBRARY.md` |
| 5 | EXISTING PRODUCTS & OPEN-SOURCE REPOS — the competitive landscape | `PROMPTS_LIBRARY.md` |
| 6 | ATTACK & VALUE TAXONOMY + QUANTIFICATION — every scam, every urgent type, scales | `PROMPTS_LIBRARY.md` |


======================================================================
# PROMPT 1: MASTER RESEARCH BRIEF — the full problem-space playbook
======================================================================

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


======================================================================
# PROMPT 2: HUMANITIES & PSYCHOLOGY LAYER — attention, trust, scams, culture
======================================================================

# ONE-SHOT PROMPT — Humanities & Psychology Layer (Message Notification Router)

**How to use:** paste this ENTIRE prompt into any capable AI assistant (Claude,
ChatGPT, Gemini, DeepSeek, a fresh agent session) as a SINGLE message. It is
self-contained, one-pass, no multi-turn interaction required. The assistant
should return a complete research report in one response, following the output
schema at the end. Do not split it across turns or roles.

---

You are a senior interdisciplinary research analyst with deep expertise in
cognitive psychology, HCI (human-computer interaction), social psychology,
behavioral economics, and Indian cultural context. You are supporting a team
building an AI system that routes WhatsApp messages into three tiers:
`notify` (interrupt now), `digest` (show later), `mute` (ignore/safety risk).
The system must personalize per-user: it decides based on message content
(text/image/voice), sender, group, business, and the user's own behavioral
history (opens, replies, dismissals, muting, reports, quiet hours).

Your job in this single pass: produce a rigorous, evidence-backed map of the
HUMAN PSYCHOLOGY that governs (a) when a person should be interrupted,
(b) why people miss important messages, (c) why people fall for scams and
spam, (d) why people feel obligated to reply, and (e) how individual
differences and culture change all of the above. Every claim must carry a
citation (author, year, source). Distinguish VERIFIED (peer-reviewed or
primary source), CORROBORATED (2+ independent sources), and INFERRED (your
reasoning — label it as such).

## RESEARCH DOMAINS (cover ALL of these)

### A. Attention & interruption science
- Cost of interruption: task resumption lag, stress, error rates (Gloria Mark's
  body of work, CHI 2008+; Trafton & Altmann; O'Conaill & Frohlich)
- Notification-specific effects: "hidden cost of smartphones", notification
  disruption of attention even when not opened (Stothart et al. 2015)
- What makes an interruption WORTH it: salience vs importance, interruptibility
  (context, workload, social cues)
- Implications: what message properties justify an interruption (urgency,
  relationship, novelty) — give me a defensible ranking criterion.

### B. Trust calibration & deception psychology
- Why people fall for phishing/scams: authority bias, urgency/panic induction,
  fear appeals, scarcity, social proof (Cialdini's 6 principles; Palo Alto
  Unit 42 phishing psychology)
- OTP fraud / impersonation dynamics (especially Indian context: courier
  fraud, KYC fraud, "bank blocked" scams)
- Trust signals humans actually use: verification, familiarity, consistency
  over time, domain, community reputation
- Implications: which message features should a safety gate use, and why?

### C. Social psychology of messaging & reciprocity
- Read-receipt psychology, response obligation, reply norms
- Group chat dynamics: Dunbar's number, admin authority, broadcast fatigue,
  "seen by all" social pressure
- Reciprocity: why we reply to friends/family but not businesses
- Family/caregiver messaging patterns (elderly parents, urgent health updates)
- Implications: why family/society/school groups deserve different thresholds.

### D. Individual differences & personality
- Extraversion/introversion and notification tolerance
- Neuroticism and anxiety-driven checking behavior
- Age/cohort effects: elderly (technophobia, scam gullibility, missed urgent
  messages), teens (FOMO, notification engagement)
- Behavioral patterns: openers vs dismissers vs reporters — what does a user's
  history reveal about their preference? (this maps to our dataset's
  messages_opened/replied/dismissed/reported counts)
- Implications: how should a router infer "this user wants X" from behavior?

### E. Digital wellbeing, FOMO, decision fatigue
- FOMO (Cleveland Clinic, research), notification anxiety, phantom buzz
- Decision fatigue and notification overload → users mute EVERYTHING
  (the "abandonment" failure mode)
- Self-determination theory: autonomy, competence, relatedness — why
  controlling notifications (not blocking them) preserves wellbeing
- Implications: why "digest" is psychologically better than "mute" for
  borderline content, and how to justify it.

### F. Culture (India-first, since the dataset is India-flavored)
- Indian family WhatsApp group culture (elders, forwards, blessings,
  health advice, chain messages)
- High-context communication, family hierarchy, authority
- WhatsApp-forward misinformation and how it spreads in Indian groups
- Scam ecosystem specific to India (TRAI rules, courier scams, digital arrest)
- Implications: which "cultural" features matter for an Indian user's router?

## EVIDENCE & OUTPUT REQUIREMENTS

1. For each domain A-F, give: 3-6 key findings (each with citation + one-line
   "router implication").
2. Then produce TWO synthesis tables:
   - **TABLE 1 — "When to interrupt a human"**: ranked factors (psychological
     weight, source, our router feature). Columns: factor | psych basis |
     weight (1-5) | source | feature in our system.
   - **TABLE 2 — "Scam/spam persuasion toolkit"**: every manipulation
     technique scammers use (urgency, authority, scarcity, fear, impersonation,
     OTP, courier, digital arrest) with the exact words/templates they appear
     in, so our detector can recognize them. Columns: technique | psychology |
     example phrases (Indian English) | detection signal.
3. Deliver 5 falsifiable design recommendations for the router, each with:
   what to change, the psych evidence for it, and the predicted effect.
4. Deliver 5 interview-grade one-liners we can say to an AI Judge, each
   citing a real researcher or study (e.g. "Gloria Mark (CHI 2008) showed
   interrupted workers complete tasks faster but with significantly more
   stress — so our router's whole job is to reduce interruptions to only
   those that are worth it, which is why we gate on urgency AND sender trust").

## HARD RULES
- NO fabricated citations. If you do not know the study, search for it and
  verify. Every citation must be real (author, year, venue).
- Label every claim VERIFIED / CORROBORATED / INFERRED.
- Indian context is mandatory, not optional.
- Be specific enough that a software engineer can turn each finding into a
  feature or a test case.
- Output ONE report (Markdown), structured A-F → Table 1 → Table 2 →
  Recommendations → Interview one-liners. Length: comprehensive but dense —
  no filler.


======================================================================
# PROMPT 3: ADAPTIVE PERSONALIZATION & PRIVACY — learning systems, bandits, privacy
======================================================================

# ONE-SHOT PROMPT — Adaptive Personalization & Privacy (Message Notification Router)

**How to use:** paste this ENTIRE prompt into any capable AI assistant as a
SINGLE message. Self-contained, one-pass, no multi-turn. The assistant returns
one complete research report following the output schema at the end.

---

You are a senior research analyst specializing in adaptive machine learning
systems, personalization, online privacy, and human-centered AI. Context: we
are building a WhatsApp message router that decides `notify` / `digest` /
`mute` per incoming message, personalized per user. We already have a static
rule cascade (safety-first) that scores 100% on the public 30-row sample. We
want to add a Hermes-agent-style ADAPTIVE layer: the system learns from each
user's reactions (opened / replied / dismissed / muted / reported) and
recalibrates per-user weights over time — with a strict privacy toggle
(local / session / cloud-opt-in), local-first storage, decay toward the prior,
and a right-to-erasure wipe protocol.

We already designed a prototype (`code/router/adapt.py`): per-user belief
store, bounded deltas (±0.5/event), half-life decay (30 days), freeze,
wipe, prefit from historical event logs. Your job in this single pass is to
make that design world-class and defensible.

## RESEARCH DOMAINS (cover ALL)

### A. Adaptive personalization systems — what exists
- Per-user learning in notification assistants / email triage (Gmail
  priority inbox learning, SaneBox, Superhuman triage, Apple/Google
  notification intelligence)
- Online learning vs batch: bandit algorithms (Thompson sampling,
  epsilon-greedy, UCB) for notification routing — literature on
  explore/exploit in notification and recommender systems
- Drift/decay: how production systems handle concept drift, staleness,
  forgetting; exponential decay weighting of user feedback
- Cold start: how systems bootstrap per-user models with no history
  (cohort priors, hierarchical Bayes, meta-learning)
- Practical formulas: Bayesian updates for click/open rates (Beta-Binomial),
  smoothed estimates (additive smoothing), recency-weighted averages

### B. The feedback loop & its failure modes
- The "exposure problem": user didn't open a digest → is that negative
  feedback or did they never see it? How do real systems model exposure vs
  outcome (position bias in recommendations, implicit feedback theory)?
- Feedback loops / filter bubbles: if the router routes to digest and the
  user never sees it, the router learns "they don't want it" and mutes
  more — runaway loop. Research on algorithmic bias amplification and how
  to add exploration or anti-loop guards.
- Reward hacking: what counts as "good" (opened? replied? low
  reaction-time? not-dismissed?) and how to weight conflicting signals.
- Rejection of the model: users who reset/override — how to detect and
  recover.

### C. Privacy-preserving personalization — state of the art
- On-device learning: federated learning (Google Gboard), on-device
  personalization (Apple on-device intelligence), local-first ML
- Differential privacy: ε-δ definitions, how much noise, when it's worth it
  for weight updates vs raw events
- Right to erasure / GDPR DPDP compliance for ML models: machine
  unlearning (exact vs approximate), deletion in federated systems,
  tombstone patterns, retention caps
- Trust signaling to users: what makes users trust an adaptive system
  (transparency, controllability, explanations, opt-out)
- Threat model: can an attacker poison a user's belief store via
  adversarial messages? (We bounded deltas — verify this is the right
  defense and what else is needed.)

### D. Evaluation of adaptive systems
- How to measure "did adaptation help" offline: counterfactual evaluation,
  replay (log-based) evaluation, A/B testing pitfalls
- Metrics: agreement with user over time, regret vs oracle (the ideal
  per-user router), interrupt precision/recall drift
- For our specific constraint (static hidden test set): does adaptive
  learning even help, and how would we PROVE it in a 24h hackathon
  submission? (We prefit beliefs from the provided message_events.csv and
  show u_032 vs u_033 converge differently.)

### E. Ethics & the AI Judge
- Framing an adaptive+privacy story convincingly: what to claim, what NOT
  to overclaim
- Documented psychological grounding: does adapting to user behavior align
  with interruption-science (Gloria Mark) and self-determination theory?

## OUTPUT REQUIREMENTS

1. For each domain A-E: 3-6 findings, each with a REAL citation (author,
   year, venue/source — verify via search; NO fabrication) + one-line
   "implication for our router".
2. TABLE 1 — "Feedback event → weight update recipe": for each user event
   (opened, replied, dismissed, muted, reported, no-op), the recommended
   update rule, magnitude, whether it should decay, and the failure mode it
   guards against. Compare against our current EVENT_DELTAS and mark what to
   change.
3. TABLE 2 — "Anti-runaway-loop guards": every mechanism researched (explore
   fraction, exposure model, reset detection, prior pull) with concrete
   parameters for our system.
4. TABLE 3 — "Privacy ladder": local → session → cloud, with storage,
   learning capability, wipe semantics, and unlearning guarantees per rung.
5. A concrete RECOMMENDED DESIGN CHANGE list (numbered, prioritized P0/P1/P2)
   for `code/router/adapt.py`, each with rationale + citation.
6. 5 interview-grade one-liners citing real researchers/systems.

## HARD RULES
- NO fabricated citations. Verify every source. Label VERIFIED /
  CORROBORATED / INFERRED.
- Concrete numbers where possible (learning rates, decay halflives,
  epsilon values) with justification.
- Output ONE dense Markdown report: A-E findings → Tables 1-3 → Design
  changes → Interview one-liners.


======================================================================
# PROMPT 4: SOCIAL PLATFORMS & FORUMS — how people actually solved notification overload
======================================================================

PROMPT_PLATFORMS.md` | ⬅️ this file |
| 5 | Existing products & open-source repos (SaaS/apps/OSS implementing notification routing) | `PROMPT_PRODUCTS.md` | ⬅️ this file |
| 6 | Attack & value taxonomy + quantification (every scam type, every urgent-message type, urgency/severity scales) | `PROMPT_TAXONOMY.md` | ⬅️ this file |

---


======================================================================
# PROMPT 5: EXISTING PRODUCTS & OPEN-SOURCE REPOS — the competitive landscape
======================================================================

PROMPT_PRODUCTS.md` | ⬅️ this file |
| 6 | Attack & value taxonomy + quantification (every scam type, every urgent-message type, urgency/severity scales) | `PROMPT_TAXONOMY.md` | ⬅️ this file |

---


======================================================================
# PROMPT 6: ATTACK & VALUE TAXONOMY + QUANTIFICATION — every scam, every urgent type, scales
======================================================================

PROMPT_TAXONOMY.md` | ⬅️ this file |

---
