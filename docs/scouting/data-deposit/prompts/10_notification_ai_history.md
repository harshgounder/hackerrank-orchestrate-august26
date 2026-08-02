# 10_NOTIFICATION_AI_HISTORY.md

You are a competitive-history research analyst. The goal: a definitive,
evidence-tagged history of AI notification routing / personalized
notification systems — has anyone done this before, what happened to every
prior attempt, and what unique features were ever added to similar projects.
We are building a personalized multimodal (text+image+voice) WhatsApp message
router (notify/digest/mute per user) with a deterministic safety cascade + a
learned engagement layer. We need to know: precedents, outcomes, and the full
feature taxonomy of prior systems.

## WORKING TOOLS
- Parallel.ai search API: 4 live keys, lines 5-8 of ~/Desktop/parallel spams.
  POST https://api.parallel.ai/v1/search with {"search_queries": ["query"]},
  header "Authorization: Bearer <key>". Results under .results[].url/title/excerpts.
  Rotate keys on failure (insufficient_credit → next key).
- Parallel extract: POST https://api.parallel.ai/v1/extract {"urls":["..."]} → results[].excerpts.
- rivalsearch MCP tools: web_search, social_search (query + platforms +
  max_results_per_platform), github_search (no auth).
- Firecrawl/web_extract is BROKEN (billing) — do not use.
- If a search fails after key rotation, note it UNVERIFIED rather than inventing.

## PART 1 — PRECEDENTS (25-40 systems)
For each: system | year | what it did | the unique features it added | what
HAPPENED to it (still alive / shut down / acquired / removed / lawsuit / harm)
| source URL. Cover: Gmail Priority Inbox (2010, learned P(open/reply), the
published ML paper), Outlook Focused Inbox, Apple notification intelligence
(iOS 15 Focus/Scheduled Summary, iOS 18.4 AI Notification Summaries), Android
adaptive notifications (Android 11+ ASMR Smart Message Ranking, on-device
ranking), Microsoft Research interruption science (Horvitz attentive systems,
AlertMe, bounded deferral), Meta push-delivery optimization (ML batching of
pushes, reported engagement lifts), Facebook Messenger/WhatsApp notification +
spam systems, SaneBox / Unroll.me / Newton / Airmail / Spark (email triage),
Superhuman triage, notification-fatigue academic work (CMU attention-aware
computing, Dey/Iqbal), healthcare alarm fatigue systems (Epic/Philips/
Capsule smart alarms), Windows notification history, iOS emergency-bypass +
priority senders, Android notification channels, Google "adaptive
notification" patents, academic bandit-based notification systems, any
WhatsApp-specific router/personalization projects, any multimodal
(text+image+voice) notification routing.

## PART 2 — OUTCOMES & POST-MORTEMS (15-25 entries)
The "what happened to them" deep-dive: Apple AI Notification Summaries — the
2025 BBC false-summary scandal (sports results fabricated, darts player
falsely reported as winning) and the lawsuit + Apple pausing AI summaries for
news — get details, dates, quotes. Unroll.me privacy scandal (sold anonymized
data to Uber, trust collapse). Newton shutdown/revival. Gmail Priority
Inbox's 15-year longevity and the team's published learnings. Android ASMR
shipping on-device. Any notification AI that caused real-world harm or was
pulled. For each: what happened | timeline | root cause | lesson for a new
system.

## PART 3 — UNIQUE FEATURES EVER ADDED (40-60 features)
Taxonomy: batching/digests (Gmail, Apple Scheduled Summary), quiet hours with
learning, smart muting, priority senders + emergency bypass, notification
channels (Android), on-device ML ranking, learned feedback loops ("mark as
important" — the foundational explicit-feedback loop), delivery-time
optimization (Meta), context-aware suppression, notification history,
transparency/explanations ("why am I seeing this"), grouped notifications,
per-app quotas, adaptive thresholds, notification traits, "reduce
interruptions" focus modes, digest-with-reasons, spam/report feedback wiring,
cross-device preference sync, etc. For each: feature | system(s) | year |
our-routing-relevance (1-10) | note.

## PART 4 — SYNTHESIS FOR OUR PROJECT
(a) the definitive answer to "has anyone built a per-user personalized
multimodal WhatsApp notification router before?" — closest competitors, why
none is an exact match; (b) the 10 most important lessons from prior attempts
(what killed/failed systems, what made survivors last); (c) unique features
we should consider adding; (d) honest interview framing for "what's novel
about yours?" grounded in verified history, not hype.

## OUTPUT
Write to /home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/notification-ai-history/NOTIFICATION_AI_HISTORY.md
(create the dir). Append a dated (2026-08-02) log entry to
/home/liebert511/hackerrank_orchestrate_august26/log.txt. Every claim V/C/U
tagged with URL. Minimum 30 real URLs. Separate VERIFIED from INFERRED at the
end. Use the tools — do not write from memory.
