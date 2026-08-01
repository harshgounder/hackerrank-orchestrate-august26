# Landscape Report: Existing Products & Repos for WhatsApp / Messaging Notification Routing, Prioritization & Filtering

**Context:** HackerRank Orchestrate Aug 2026 — "Message Notification Router": AI system that routes a user's WhatsApp messages into **notify / digest / mute**, personalized per user, detecting scams/promotions/urgency, reasoning over **text + images + voice notes**.

**Method:** 27 web searches via Parallel.ai search API (4 rotated keys) + rivalsearch multi-engine web search + rivalsearch GitHub repo search (unauthenticated GitHub API) + deep-page extraction of 10 key repos (Parallel extract API). All entries below come from what those searches returned (URLs, titles, READMEs, store listings, articles). Items marked *(context)* were provided in the task brief, not re-verified this run.

**Date of research:** 2026-08-02.

---

## Bottom line (read this first)

1. **There is NO existing product that does personalized, per-user, content-understanding routing of WhatsApp messages into notify/digest/mute across text + images + voice notes.** The space is fragmented into four camps, each missing at least one core capability of the challenge:
   - **Rule-based notification managers** (BuzzKill, FilterBox, NotiFlow, Daywise): powerful, but user must hand-craft every rule; zero content understanding; no per-user learning.
   - **OS-level AI organizers** (Pixel Notification Organizer, iOS 18.4 Priority Notifications, Apple summaries): on-device ML, but generic categories (Promotions/Social/News), *not* per-user trained, no WhatsApp-specific actions (can't archive/mute a chat), text-only.
   - **Spam/scam detectors** (taskBae, SafeTalk-AI, WAScamDisruptor, tg-spam): single binary spam/ham decision; no notify/digest/mute spectrum, no urgency detection, no media/voice reasoning (mostly), no per-user learning.
   - **Email triage** (SaneBox, Gmail Priority Inbox): closest to "personalized prioritization" conceptually, and *does* learn per-user — but email only, never WhatsApp.
2. **The only products with genuine personalized per-user learning are email products** (Gmail Priority Inbox, SaneBox, InboxVudu). The only messaging product that learns from user feedback is tg-spam (Telegram, chat-level).
3. **Huge volume of tiny, abandoned academic/hackathon repos** (~15 found) doing WhatsApp spam classification with Naive Bayes/LLMs — evidence of demand and cheap building blocks, but none shipped as a product.

---

## Section 1 — Consumer notification managers (Android/iOS, rule-based)

### 1. BuzzKill
- **Type:** Android app (SaaS, freemium)
- **What:** Notification manager: cooldown (no repeat buzzes from the same chat), custom alert rules, auto-dismiss, notification history, scheduling. Read notifications via NotificationListenerService; privacy-first, on-device.
- **How it decides:** User-authored rules: match notification by app, title, text, keyword, regex → action (mute, delay, cooldown, custom sound). Heuristic/templated rules; no ML, no learning.
- **Platform:** Android | **Business model:** Free + premium subscription
- **URL:** https://buzzkillapp.com/ · https://play.google.com/store/apps/details?id=com.samruston.buzzkill
- **Gap:** No content understanding or per-user learning — every rule hand-written by the user. Nothing WhatsApp-specific (treats WA like any app). Cannot classify a message as scam/urgent/promo by meaning.

### 2. Daywise
- **Type:** Android app *(context, URL verified)*
- **What:** Schedules/delays notifications (incl. WhatsApp) into digest "batches" delivered at chosen times; do-not-disturb scheduling; app timer.
- **How it decides:** Static user-set schedules per app; rule-based batching.
- **Platform:** Android | **Business model:** Freemium (Synapse Inc.)
- **URL:** https://www.getdaywise.com/ · https://play.google.com/store/apps/details?id=com.synapse.alarm.daywise
- **Gap:** Time-based only — no message content analysis, no priority classification, no per-user learning, no per-message routing (whole app gets batched).

### 3. FilterBox Notification Manager
- **Type:** Android app
- **What:** Filters, reorders and manages notifications (auto-dismiss, blocklist, quiet mode, summary card).
- **How it decides:** User-configured rules / patterns; heuristic.
- **Platform:** Android | **Business model:** Free (ad-supported/IAP)
- **URL:** https://play.google.com/store/apps/details?id=com.catchingnow.np
- **Gap:** No semantic understanding; per-app not per-message; static rules.

### 4. NotiSave
- **Type:** Android app
- **What:** Notification history/log manager; captures and restores dismissed notifications (works with WhatsApp).
- **How it decides:** None — capture & search only.
- **Platform:** Android | **Business model:** Freemium
- **URL:** via https://www.androidally.com/best-notification-apps/ (listed as #6 best notification app 2026)
- **Gap:** No routing or prioritization at all; pure log.

### 5. Pinnit
- **Type:** Android app (Product Hunt launch)
- **What:** Pin, track, and organize notifications in the notification panel.
- **How it decides:** Manual pinning; heuristic grouping.
- **Platform:** Android | **Business model:** Freemium
- **URL:** https://www.producthunt.com/products/pinnit-pin-track-notifications
- **Gap:** Manual organization only; no classification.

### 6. NotiAlarm
- **Type:** Android app (Product Hunt launch, 139 upvotes)
- **What:** "Smart notification app that ensures you never miss important alerts. Set keywords, and it will notify you with an alarm when key notifications arrive."
- **How it decides:** Keyword matching against incoming notification text.
- **Platform:** Android | **Business model:** Free/IAP
- **URL:** https://hunted.space/product/notialarm
- **Gap:** Keyword rules only — no intent detection, no negatives (can't learn "but not this kind"), no per-user learning.

### 7. NotiFlow
- **Type:** OSS repo (Kotlin/Android)
- **What:** "Smart Android notification manager using CRM-style automation rules" — NotificationListenerService + rule engine + Room DB + digest batching; suppress/modify/re-route notifications.
- **How it decides:** User-created rule engine (CRM-style if/action), digest batching. Static rules.
- **Platform:** Android (Kotlin) | **Business model:** MIT OSS
- **URL:** https://github.com/Pranavsankar-M/NotiFlow
- **Gap:** Rule engine only; no AI, no per-user learning; proof-of-concept (0 stars).

### 8. SNMS-V1 (Smart Notification Management System)
- **Type:** OSS repo (Android/Kotlin)
- **What:** "Intelligently filters, categorizes, and prioritizes notifications" — MVVM + Room + Notification Listener Service.
- **How it decides:** Rule/heuristic categorization (per README); 1 star, minimal docs.
- **Platform:** Android | **Business model:** OSS
- **URL:** https://github.com/yogahari-eng/SNMS-V1-app
- **Gap:** Prototype; no content ML, no personalization, no WhatsApp specifics.

### 9. Alertly (F-Droid)
- **Type:** OSS app (F-Droid)
- **What:** "Get notified only of important notifications."
- **How it decides:** Notification filtering rules (DND-aware); heuristic.
- **Platform:** Android (F-Droid) | **Business model:** Free OSS
- **URL:** https://f-droid.org/packages/com.example.notificationalerter
- **Gap:** Generic filter; no per-user learning, no semantic routing.

### 10. Lotus (macOS)
- **Type:** SaaS app (Mac)
- **What:** GitHub notifications triage app: Inbox, Screener (unknown repos land in a screener queue), work-hours separation (work vs personal repos), Focus Zone, bookmark-priority threads, reply-later, mute threads.
- **How it decides:** Rule-based by repo/subscription state + user actions; "unknown repo → screener first" is a genuinely smart default-routing idea.
- **Platform:** macOS | **Business model:** Freemium (14-day trial)
- **URL:** https://getlotus.app/
- **Gap:** GitHub notifications only; no message-content understanding; no learning (user explicitly decides mute/inbox).

---

## Section 2 — OS-level AI notification organizers (big-tech, on-device ML)

### 11. Google Pixel Notification Organizer
- **Type:** OS feature (Android/Pixel)
- **What:** Sorts notifications into categories — Promotions & News, Social, and less-important buckets — surfaced in a separate UI.
- **How it decides:** On-device ML model (Google's classifier); categorizes by app + content signals; user can adjust category assignment.
- **Platform:** Pixel phones (Android) | **Business model:** Free OS feature
- **URL:** https://support.google.com/pixelphone/answer/16691280
- **Gap:** Coarse fixed categories; text-only; **no per-user training** (same model for everyone, light user tweaks); cannot act inside WhatsApp (no mute/archive of a chat); no scam detection; no voice/image reasoning.

### 12. Apple Intelligence — Notification Summaries
- **Type:** OS feature (iOS) *(context, URL verified)*
- **What:** Summarizes stacks of notifications into a concise digest; "Reduce Interruptions" Focus mode.
- **How it decides:** On-device LLM summarization; priority/summary heuristics.
- **Platform:** iOS/macOS | **Business model:** Free OS feature
- **URL:** https://support.apple.com/guide/iphone/iph1fbe7d2b9/ios
- **Gap:** Summarizes but does not route/act; no per-user learning (no personal model of "what's urgent for me"); WhatsApp messages still arrive in the same channel.

### 13. iOS 18.4 AI Priority Notifications (Apple)
- **Type:** OS feature (iOS)
- **What:** AI sorts time-sensitive vs non-time-sensitive notifications; time-sensitive ones surface on the Lock Screen.
- **How it decides:** On-device ML urgency model.
- **Platform:** iOS | **Business model:** Free OS feature
- **URL:** https://www.theverge.com/news/634920/apple-ios-18-4-priority-notifications-release-candidate
- **Gap:** Binary urgency flag; no 3-way routing, no actions, no per-user training, text-only.

### 14. Android NotificationListenerService + Android 15 "Notification Cooldown"
- **Type:** Platform capability
- **What:** The OS hook every Android notification app is built on; Android 15 added Notification Cooldown (auto-silences repeat pings from the same app/chat) and notification priority tuning.
- **How it decides:** Heuristic (same-app burst detection); otherwise a developer API.
- **Platform:** Android | **Business model:** Platform
- **URL:** https://developer.android.com/reference/android/service/notification/NotificationListenerService
- **Gap:** Raw plumbing — exactly the API a WhatsApp router would build on; no routing logic itself.

---

## Section 3 — WhatsApp in-app features (Meta)

### 15. WhatsApp Chat Filters
- **Type:** In-app feature
- **What:** Top-of-inbox filter chips: All / Unread / Personal / Business.
- **How it decides:** Static, deterministic metadata (read-state, business-vs-personal sender type).
- **Platform:** WhatsApp (all) | **Business model:** Free
- **URL:** https://about.fb.com/news/2024/04/whatsapp-chat-filters/ · https://techcrunch.com/2024/04/16/whatsapp-is-adding-filters-to-easily-find-messages/
- **Gap:** Manual, coarse, no per-message content understanding, no auto-routing, no urgency/scam signals.

### 16. WhatsApp / Meta AI "Private Message Summaries"
- **Type:** In-app feature
- **What:** Meta AI summarizes unread messages so users can catch up; expanding to multi-chat summaries of unread chats.
- **How it decides:** Meta AI LLM (server-side, privacy-scoped).
- **Platform:** WhatsApp | **Business model:** Free
- **URL:** https://faq.whatsapp.com/876471037953289 · https://blog.whatsapp.com/catch-up-on-conversations-with-private-message-summaries
- **Gap:** Summarization only, on-demand — no routing, no prioritization, no mute/digest actions, no per-user personalization, no scam/urgency flags surfaced.

---

## Section 4 — AI notification summarizer apps

### 17. NotiSummary
- **Type:** OSS app (Android) + Play Store
- **What:** GPT-powered summarization of all smartphone notifications into concise sentences.
- **How it decides:** Generative AI (ChatGPT API) per notification batch; no routing, no learning.
- **Platform:** Android | **Business model:** MIT OSS + free app
- **URL:** https://github.com/noti-summary/NotiSummary · https://play.google.com/store/apps/details?id=org.muilab.noti.summary
- **Gap:** Summarizes everything; doesn't decide what matters or act on it; generic model, no per-user tuning.

### 18. dig3st
- **Type:** OSS repo (iOS jailbreak tweak, Objective-C)
- **What:** "Notification Summaries For Everyone" — brings AI notification summaries to jailbroken iOS 14–17 (reverse-engineered Apple Intelligence-style summaries).
- **How it decides:** On-device AI (LLM) summarization; AGPL-3.0, donations.
- **Platform:** iOS (jailbreak) | **Business model:** Free OSS (donations)
- **URL:** https://github.com/uncor3/dig3st
- **Gap:** Summarization only; no routing/priority; no per-user learning; niche platform.

### 19. AI Notifications (Play Store)
- **Type:** Android app
- **What:** "Too many chat notifications? Let AI summarize them" — quick summaries of message notifications (WhatsApp etc.).
- **How it decides:** LLM summarization of notification text.
- **Platform:** Android | **Business model:** Free/IAP
- **URL:** https://play.google.com/store/apps/details?id=cc.jamesturner.ai_notification_summaries
- **Gap:** Summarize-only, no routing or prioritization, no per-user learning.

### 20. Notie — AI Notification Tracker
- **Type:** Android app
- **What:** Push-notification management, organization, clutter-free inbox for notifications.
- **How it decides:** App-level organization heuristics + AI tracking.
- **Platform:** Android | **Business model:** Freemium
- **URL:** https://play.google.com/store/apps/details?id=com.notienotificationtracker.app
- **Gap:** Generic notification housekeeping; no semantic message routing.

### 21. Sum Up AI Notification Summary
- **Type:** App/project (Google Gemini API Developer Competition entry)
- **What:** AI notification summary app built on Gemini.
- **How it decides:** Gemini LLM summarization.
- **Platform:** Android | **Business model:** Competition project
- **URL:** https://ai.google.dev/competition/projects/sum-up-ai-notification-summary
- **Gap:** Prototype summarizer; no routing/personalization.

---

## Section 5 — WhatsApp spam / scam filters & message classifiers (OSS repos)

### 22. TaskBae
- **Type:** OSS repo (Node.js + Python/FastAPI)
- **What:** WhatsApp Web API server + AI spam-detection service; real-time message filtering; auto-archives spam chats; web UI.
- **How it decides:** LLM API call per incoming message (spam analysis via AI model; configurable API key/base URL); "detailed spam classification".
- **Platform:** Self-hosted (WhatsApp Web + browser) | **Business model:** OSS (1 star)
- **URL:** https://github.com/VamsiKrishnaCommits/taskBae
- **Gap:** Binary spam/not-spam; no urgency/priority spectrum; no media/voice; generic model (no per-user learning); uses unofficial WhatsApp Web integration.

### 23. SafeTalk-AI
- **Type:** OSS repo
- **What:** "Real-time WhatsApp Scam Detector powered by AI" — FastAPI backend + Node.js bot (whatsapp-web.js); proactive fraud prevention.
- **How it decides:** LLM + heuristics for scam patterns (per README: "Visionary Solution: Proactive fraud prevention").
- **Platform:** Self-hosted bot | **Business model:** OSS
- **URL:** https://github.com/cshillrj46/SafeTalk-AI
- **Gap:** Scam-only; no notify/digest/mute routing; no per-user learning; unofficial API.

### 24. WAScamDisruptor
- **Type:** OSS repo (Python)
- **What:** Lightweight script to "ethically disrupt scam operations on WhatsApp".
- **How it decides:** Heuristic/pattern-based disruption (lightweight script).
- **Platform:** CLI (Python) | **Business model:** OSS
- **URL:** https://github.com/Club-Michas/WAScamDisruptor
- **Gap:** Offensive/anti-scammer tool, not a personal router; no personalization.

### 25. WappExtractor
- **Type:** OSS repo (Chrome extension, Manifest V3)
- **What:** Scrapes, classifies, and alerts on WhatsApp Web **group** messages with a **3-layer AI filtering pipeline** (Gemini Flash); Discord webhook alerts; IndexedDB storage; dashboard.
- **How it decides:** 3-stage LLM pipeline (Gemini Flash) with configurable filters in `filters/`.
- **Platform:** Chrome (WhatsApp Web) | **Business model:** MIT OSS (1 star)
- **URL:** https://github.com/KetiakHitam/WappExtractor
- **Gap:** Closest OSS cousin on WhatsApp side — but group-chat alerting only (not personal routing), no voice/image reasoning, no per-user learning, single-LLM prompts.

### 26. Spam-WhatsApp-Chat-Detection-System / Spamdetector
- **Type:** OSS repo (Jupyter/ML)
- **What:** ML system detecting spam in WhatsApp chats: NLP preprocessing, feature extraction, supervised classifiers; "designed to support integration into chat-filtering or moderation tools".
- **How it decides:** Supervised ML (trained on a dataset; static model).
- **Platform:** Research/notebook | **Business model:** OSS
- **URL:** https://github.com/Spam-WhatsApp-Chat-Detection-System/Spamdetector
- **Gap:** Offline batch classification; no live routing; no per-user adaptation; no multi-modal.

### 27. Rumor-Detection (yoyogi009)
- **Type:** OSS repo (ML)
- **What:** ML rumor detection across WhatsApp/Twitter/Facebook (spam-detector-style pipeline).
- **How it decides:** Trained ML on rumor datasets.
- **Platform:** Research | **Business model:** OSS
- **URL:** https://github.com/yoyogi009/Rumor-Detection
- **Gap:** Research artifact; rumors ≠ personal urgency; no product.

### 28. Spam-Filter (rushabkarania)
- **Type:** OSS repo (ML pipeline)
- **What:** End-to-end ML pipeline detecting spam/phishing via WhatsApp + Gmail worker + Streamlit web app.
- **How it decides:** Trained classifiers + pipeline.
- **Platform:** Self-hosted web app | **Business model:** OSS
- **URL:** https://github.com/rushabkarania/Spam-Filter
- **Gap:** Batch pipeline, spam-only, no routing.

### 29. Spam-Filter-Integration-with-WhatsApp (jazibahmad147)
- **Type:** OSS repo (notebook)
- **What:** Classifies spam messages and **highlights chat heads** containing spam.
- **How it decides:** Comparative ML study (notebook).
- **Platform:** Research | **Business model:** OSS
- **URL:** https://github.com/jazibahmad147/Spam-Filter-Integration-with-WhatsApp_A-Comparative-Analysis
- **Gap:** Prototype UI idea; no product.

### 30. Message-Validator (abdul-rauf789)
- **Type:** OSS repo (Python)
- **What:** Pipeline on raw WhatsApp-style messages: (1) is it a job post? (2) real opportunity? (3) legit / scam-flavored / outdated.
- **How it decides:** LLM funnel with staged classification.
- **Platform:** CLI/script | **Business model:** OSS
- **URL:** https://github.com/abdul-rauf789/Message-Validator-Job-Post-Opportunity-Check-Legit-Scam-or-Outdated
- **Gap:** Single niche (job posts); no routing; no personalization; no media.

### 31. AI-Driven-Scam-Analysis (Sruwat)
- **Type:** OSS repo (Python)
- **What:** ML scam detection in real-time calls/messages — SMS, WhatsApp, email — with API integration and alerts.
- **How it decides:** Naive Bayes on categorized dataset.
- **Platform:** Research/service | **Business model:** OSS
- **URL:** https://github.com/Sruwat/AI-Driven-Scam-Analysis
- **Gap:** Scam-only, classic ML, no per-user learning, no multi-modal.

### 32. whatsapp-intent-classifier (Debra-IBK)
- **Type:** OSS repo (ML)
- **What:** ML model identifying intent behind WhatsApp **business** messages → actionable categories for AI business-advisory tools.
- **How it decides:** Trained ML classifier (intent categories).
- **Platform:** Research | **Business model:** OSS
- **URL:** https://github.com/Debra-IBK/whatsapp-intent-classifier
- **Gap:** Business-side intent taxonomy; not personal routing; static model.

### 33. whosapp (bricksdont)
- **Type:** OSS repo (ML)
- **What:** Classifiers trained on WhatsApp chat data (author/speaker attribution research).
- **How it decides:** Trained classifiers.
- **Platform:** Research | **Business model:** OSS
- **URL:** https://github.com/bricksdont/whosapp
- **Gap:** Not routing at all; research.

### 34. whatsapp-text-classifier-distilbert (Hugging Face)
- **Type:** OSS model (HF)
- **What:** Fine-tuned distilbert-multilingual for **intent classification of WhatsApp-style messages**.
- **How it decides:** Fine-tuned transformer.
- **Platform:** Model artifact | **Business model:** Free model
- **URL:** https://huggingface.co/titanabrian/whatsapp-text-classifier-distilbert
- **Gap:** Reusable building block (intent), not a router; no personalization, no media/voice.

### 35. Short-Messages-Spam-Filtering… (LeadingIndiaAI)
- **Type:** OSS repo (notebook)
- **What:** Spam/ham filtering for SMS (framed around WhatsApp-scale messaging) combining sentiment analysis + personality recognition.
- **How it decides:** Supervised ML (sentiment + personality features).
- **Platform:** Research | **Business model:** OSS
- **URL:** https://github.com/LeadingIndiaAI/Short-Messages-Spam-Filtering-Combining-Personality-Recognition-and-Sentiment-Analysis
- **Gap:** Spam-only research; no product.

### 36. tg-spam (umputun)
- **Type:** OSS repo (Go) — **438 stars, actively maintained**
- **What:** Self-hosted anti-spam bot for **Telegram** groups; deletes spam, bans senders; also a general-purpose anti-spam library/server. Multifaceted detection: text checks, heuristics, bayesian; **"gets smarter over time, learning from human guidance to catch new kinds of spam."**
- **How it decides:** Hybrid — rules + Bayesian + **human-feedback learning** (per-chat training on user corrections).
- **Platform:** Self-hosted (Docker, TG bot) | **Business model:** MIT OSS
- **URL:** https://github.com/umputun/tg-spam
- **Gap:** Telegram groups only (not WhatsApp personal inbox); binary spam/ham; no notify/digest/mute spectrum; no per-user urgency; no multi-modal. **Notable: the only messaging spam system with actual learning-from-feedback.**

### 37. WhatsApp Spam Filter (Rachni)
- **Type:** OSS repo (Android)
- **What:** Android NotificationListener app that **filters and silently handles WhatsApp notifications containing links from TikTok/Twitter-X** (cancels original, reissues silent).
- **How it decides:** Pattern rule: notification text contains known link domains.
- **Platform:** Android | **Business model:** MIT OSS (2 stars)
- **URL:** https://github.com/Rachni/Whatsapp-notification-filter
- **Gap:** Single hardcoded pattern; no ML, no personalization — but a clean proof that Android-level WA notification interception works.

### 38. Lead-Generation-Bot (momina02)
- **Type:** OSS repo (Python/Selenium)
- **What:** WhatsApp lead-gen bot that reads/replies to messages and **classifies leads as Hot / Warm / Cold** (MySQL storage).
- **How it decides:** Heuristic/keyword classification + manual rules.
- **Platform:** Self-hosted (Selenium) | **Business model:** OSS
- **URL:** https://github.com/momina02/Lead-Generation-Bot
- **Gap:** Business lead scoring, not personal routing; no learning; fragile automation.

---

## Section 6 — Email triage (adjacent, the *personalized* reference point)

### 39. Gmail Priority Inbox
- **Type:** SaaS feature
- **What:** Splits inbox into Important / Everything Else using per-user importance signals.
- **How it decides:** **Per-user ML** — learns from each user's read/reply/star/archive behavior (published: "The Learning Behind Gmail Priority Inbox", Aberdeen et al., Google).
- **Platform:** Web/mobile | **Business model:** Free (Google)
- **URL:** https://research.google/pubs/the-learning-behind-gmail-priority-inbox
- **Gap:** Email only; binary importance; no notify/digest/mute actions; no multi-modal; not real-time-messaging-shaped.

### 40. SaneBox
- **Type:** SaaS (email triage)
- **What:** Auto-sorts email into folders by importance (SaneLater for low-priority, SaneNews, SaneSnooze for deferral, digests).
- **How it decides:** **Learns user email habits** + rules; "algorithms learn your email habits and priorities".
- **Platform:** Web/email clients | **Business model:** Freemium subscription
- **URL:** https://www.sanebox.com/ · https://sanebox.zendesk.com/hc/en-us/articles/203095746
- **Gap:** Email only; folder-sorting rather than notification routing; no WhatsApp/messaging; deferral is time-based.

### 41. InboxVudu
- **Type:** SaaS app (iOS/Apple Watch, 2015 TechCrunch launch)
- **What:** AI-based email prioritizer app for iOS + Apple Watch.
- **How it decides:** ML prioritization + user feedback.
- **Platform:** iOS | **Business model:** App sales/subscription
- **URL:** https://techcrunch.com/2015/08/11/inboxvudu-the-ai-based-email-prioritizer-launches-an-app-for-ios-and-apple-watch
- **Gap:** Dead-ish category pioneer; email only.

### 42. Luva (furkanigsiz)
- **Type:** OSS repo (Gmail classifier)
- **What:** "AI-powered Gmail classifier that automatically categorizes and prioritizes emails."
- **How it decides:** LLM (Gemini) with prompts; no per-user training.
- **Platform:** Web/extension | **Business model:** OSS
- **URL:** https://github.com/furkanigsiz/Luva
- **Gap:** Email only; generic LLM; no actions beyond labels.

### 43. EPIC — Email-priority-classifier-chrome-extension (eric114610)
- **Type:** OSS repo (Chrome ext)
- **What:** Classifies Gmail emails' priority using Gemini; identifies what to prioritize vs wait.
- **How it decides:** LLM (Gemini) prompt; no per-user learning.
- **Platform:** Chrome | **Business model:** OSS
- **URL:** https://github.com/eric114610/Email-priority-classifier-chrome-extension
- **Gap:** Email only; static prompts; no personalization.

### 44. LocalLLMMailScreener (IngeniousIdiocy)
- **Type:** OSS repo (Node.js)
- **What:** Polls Gmail, sends each email to a **local OpenAI-compatible LLM**, forwards summarized mobile notifications **only if the LLM judges importance** (Twilio SMS / Pushover "emergency mode").
- **How it decides:** Local LLM importance assessment (per-email prompt); configurable.
- **Platform:** Self-hosted service | **Business model:** OSS (26 stars)
- **URL:** https://github.com/IngeniousIdiocy/LocalLLMMailScreener
- **Gap:** Email-only but architecturally the closest OSS analog to "LLM decides what's worth interrupting you" — no WhatsApp, no per-user learning, no multi-modal.

### 45. n8n-email-priority-agent (MatheusDSantossi)
- **Type:** OSS workflow (n8n)
- **What:** Automates email triage: categorize by priority, apply labels/notifications/tasks, Bright Data enrichment.
- **How it decides:** LLM classification inside an n8n workflow.
- **Platform:** n8n/self-hosted | **Business model:** OSS workflow template
- **URL:** https://github.com/MatheusDSantossi/n8n-email-priority-agent
- **Gap:** Email; workflow template; no per-user learning.

---

## Section 7 — WhatsApp business shared-inbox triage (SaaS, business side)

### 46. Periskope
- **Type:** SaaS (WhatsApp shared inbox)
- **What:** Shared WhatsApp inbox with "**Inbox Zero for WhatsApp Chats**" (Close Chats) launched as a feature.
- **How it decides:** Manual close/archive + routing/automation rules.
- **Platform:** Web/mobile | **Business model:** SaaS subscription
- **URL:** https://periskope.featurebase.app/en/changelog/launching-inbox-zero-for-whatsapp-chats-or-launch-week-6
- **Gap:** Team-inbox workflow, not personal AI routing; no content understanding; no per-user learning.

### 47. Cooby
- **Type:** SaaS (WhatsApp CRM)
- **What:** Inbox Zero methodology for WhatsApp; labels, prioritize, bulk archive; unread management.
- **How it decides:** Manual prioritization + rules; "The urgent burying of the important" positioning.
- **Platform:** Web/Chrome | **Business model:** SaaS subscription
- **URL:** https://www.cooby.co/en/post/inbox-zero
- **Gap:** Manual inbox hygiene; no AI routing or per-user learning.

### 48. TimelinesAI
- **Type:** SaaS (WhatsApp shared inbox/CRM)
- **What:** Shared inbox, automation, chatbots; publishes Inbox-Zero-for-WhatsApp how-tos (prioritize, archive, mute).
- **How it decides:** Rules/automations.
- **Platform:** Web | **Business model:** SaaS
- **URL:** https://timelines.ai/how-to-reach-inbox-zero-on-whatsapp/
- **Gap:** Business tooling; manual; no personal routing.

### 49. respond.io
- **Type:** SaaS (omnichannel business messaging)
- **What:** WhatsApp API + shared inbox with **routing, AI triage**, and CRM write-back.
- **How it decides:** Business-defined routing rules + AI triage of inbound conversations.
- **Platform:** Web/mobile | **Business model:** SaaS subscription
- **URL:** https://respond.io/blog/manage-whatsapp-api-call-chat-and-crm-in-one-platform
- **Gap:** Team/agent triage for businesses, not personal inbox routing; no per-user personalization.

### 50. Blueticks
- **Type:** SaaS (WhatsApp scheduler)
- **What:** WhatsApp Web scheduler + contact management + labels + "Inbox Zero" tools.
- **How it decides:** Manual labels/scheduling.
- **Platform:** Web | **Business model:** SaaS
- **URL:** https://blueticks.co/
- **Gap:** Manual; no AI.

### 51. Clawledge
- **Type:** SaaS (email automation via WhatsApp)
- **What:** Achieve email inbox zero entirely through WhatsApp messages (AI email cleanup agent + cron).
- **How it decides:** AI agent (LLM) with instructions; cron-scheduled.
- **Platform:** Web/WhatsApp | **Business model:** SaaS
- **URL:** https://www.clawledge.com/use-cases/inbox-zero-via-whatsapp
- **Gap:** Email-focused (WA is the control surface); not WhatsApp message routing.

---

## Section 8 — Adjacent notification infrastructure & startup landscape

### 52. Novu / Inbox by Novu
- **Type:** OSS notification infrastructure (SaaS)
- **What:** Multi-channel notification platform for developers; digest feature to batch non-urgent notifications; Product Hunt launch of "Inbox".
- **How it decides:** Developer-configured workflows/digests (rules).
- **Platform:** Web/API | **Business model:** OSS core + cloud SaaS
- **URL:** https://novu.co/digest/ · https://www.producthunt.com/posts/inbox-by-novu
- **Gap:** Developer infra for apps' own notifications — not a consumer router over WhatsApp; no content AI.

### 53. Knock / NotificationAPI / ntfy.sh
- **Type:** OSS infra
- **What:** Notification APIs with digest/alert templates (Knock "Alert digest" workflow; NotificationAPI digest docs; ntfy.sh push gateway).
- **How it decides:** Workflow rules.
- **Platform:** API | **Business model:** OSS/SaaS
- **URL:** https://knock.app/template-library/workflows/alert-digest · https://www.notificationapi.com/docs/features/digest · https://ntfy.sh/
- **Gap:** Plumbing, not routing intelligence.

### 54. Startup landscape (Tracxn/Product Hunt/YC scan)
- Tracxn lists **308 "Push Notification Software" startups** (no dedicated "personal WhatsApp notification router" category surfaced): https://tracxn.com/d/trending-business-models/startups-in-push-notification-software/.../companies
- Notifo (DE, event notification mgmt SaaS) — https://platform.tracxn.com/a/d/company/5f1d815d84e0a52f733d4253/notifo
- Notify.Events (push notification SaaS) — https://tracxn.com/d/companies/notify.events
- Notify (Paris, notification platform, seed 2016) — https://tracxn.com/d/companies/notify/__DVRd5QTu6O5sxQ4PmugkRJfXWnWkeDFBcmz1rBPE0XA
- Notifyz (Product Hunt launch, "create/subscribe/notify all in one") — https://www.producthunt.com/products/notifyz
- **Takeaway: the consumer "AI router for my WhatsApp" category is empty in startup databases** — all notification startups are push-infra (outbound, for businesses), not inbound personal triage.
- YC scan: no YC company found positioning as a personal WhatsApp notification router (YC AI-assistant lists surfaced generic assistants; e.g. https://www.ycombinator.com/companies/industry/ai-assistant).

---

## Comparison table

| # | Product | Type | Mechanism (rules / ML / heuristic) | Personalized per-user learning? | Gap vs personalized AI router |
|---|---------|------|-----------------------------------|-------------------------------|-------------------------------|
| 1 | BuzzKill | App | User rules (keywords/regex/cooldown) | ❌ Static rules | No content understanding, no WA-specific actions |
| 2 | Daywise | App | Time schedules | ❌ | No content analysis, batches whole apps |
| 3 | FilterBox | App | User rules | ❌ | Per-app, no semantics |
| 4 | NotiSave | App | None (log) | ❌ | No routing at all |
| 5 | Pinnit | App | Manual pin | ❌ | Manual only |
| 6 | NotiAlarm | App | Keyword alarms | ❌ | Keyword-only |
| 7 | NotiFlow | OSS | Rule engine | ❌ | Rules only, prototype |
| 8 | SNMS-V1 | OSS | Rules/heuristics | ❌ | Prototype |
| 9 | Alertly | OSS (F-Droid) | Rules | ❌ | Generic filter |
| 10 | Lotus | App (macOS) | Repo-state rules + user actions | ⚠️ Light (screener learning from user decisions) | GitHub-only, no message content |
| 11 | Pixel Notification Organizer | OS feature | On-device ML categories | ❌ Generic model (user tweaks only) | Coarse categories, no per-user training, no actions, text-only |
| 12 | Apple Notification Summaries | OS feature | On-device LLM summary | ❌ | Summarize-only, no routing |
| 13 | iOS 18.4 Priority Notifications | OS feature | On-device ML urgency | ❌ | Binary urgency, no actions |
| 14 | Android NLS + Cooldown | Platform | Heuristic bursts | ❌ | Plumbing only |
| 15 | WhatsApp Chat Filters | In-app | Static metadata chips | ❌ | Manual & coarse |
| 16 | WhatsApp Message Summaries | In-app | Meta AI LLM | ❌ | Summarize-only, on demand |
| 17 | NotiSummary | OSS app | ChatGPT summarization | ❌ | No routing, generic |
| 18 | dig3st | OSS tweak | On-device LLM summary | ❌ | iOS-jailbreak niche, no routing |
| 19 | AI Notifications | App | LLM summary | ❌ | Summarize-only |
| 20 | Notie | App | Heuristics + AI | ❌ | Housekeeping, no semantics |
| 21 | Sum Up AI | Project | Gemini summary | ❌ | Prototype |
| 22 | TaskBae | OSS | LLM spam analysis | ❌ | Spam-only, unofficial API |
| 23 | SafeTalk-AI | OSS | LLM scam detection | ❌ | Scam-only |
| 24 | WAScamDisruptor | OSS | Heuristic scripts | ❌ | Anti-scammer tool, not router |
| 25 | WappExtractor | OSS ext | 3-layer Gemini pipeline | ❌ Static prompts | Group alerts only, no per-user learning |
| 26 | Spamdetector | OSS | Supervised ML | ❌ Static model | Batch, spam-only |
| 27 | Rumor-Detection | OSS | Trained ML | ❌ | Research |
| 28 | Spam-Filter (rushabkarania) | OSS | ML pipeline | ❌ | Batch, spam-only |
| 29 | Spam-Filter-Integration-WA | OSS | ML study | ❌ | Research |
| 30 | Message-Validator | OSS | LLM funnel (job posts) | ❌ | Single niche |
| 31 | AI-Driven-Scam-Analysis | OSS | Naive Bayes | ❌ | Spam-only, classic ML |
| 32 | whatsapp-intent-classifier | OSS | Trained ML | ❌ | Business intents, static |
| 33 | whosapp | OSS | Trained ML | ❌ | Research |
| 34 | WA-text-classifier-distilbert | Model | Fine-tuned transformer | ❌ | Building block only |
| 35 | Short-Messages-Spam-Filtering | OSS | ML (sentiment+personality) | ❌ | Research |
| 36 | tg-spam | OSS (Go, 438★) | Hybrid rules+Baysian+**human feedback** | ✅ Per-chat learning from corrections | Telegram groups, spam-only, no urgency |
| 37 | WA Notification Filter (Rachni) | OSS | Link-pattern rule | ❌ | One hardcoded pattern |
| 38 | Lead-Generation-Bot | OSS | Heuristic lead scoring | ❌ | Business leads |
| 39 | Gmail Priority Inbox | SaaS feature | **Per-user ML** | ✅ Strong (behavior signals) | Email only, binary importance |
| 40 | SaneBox | SaaS | **Learns habits** + rules | ✅ Strong | Email only, folders not routing |
| 41 | InboxVudu | SaaS | ML + user feedback | ✅ | Email only, defunct-ish |
| 42 | Luva | OSS | LLM prompts | ❌ | Email only |
| 43 | EPIC | OSS ext | Gemini prompts | ❌ | Email only |
| 44 | LocalLLMMailScreener | OSS | Local LLM importance gate | ❌ | Email only; closest OSS LLM-routing analog |
| 45 | n8n-email-priority-agent | OSS | LLM workflow | ❌ | Email template |
| 46 | Periskope | SaaS | Manual + rules | ❌ | Team inbox, manual |
| 47 | Cooby | SaaS | Manual + labels | ❌ | Manual |
| 48 | TimelinesAI | SaaS | Rules/automation | ❌ | Business tooling |
| 49 | respond.io | SaaS | Business rules + AI triage | ❌ (team-level) | Agent triage, not personal |
| 50 | Blueticks | SaaS | Manual | ❌ | Manual |
| 51 | Clawledge | SaaS | LLM agent | ❌ | Email via WA control |
| 52 | Novu | OSS infra | Workflow digests | ❌ | Developer infra, outbound |
| 53 | Knock / NotificationAPI / ntfy | OSS infra | Workflow rules | ❌ | Plumbing |
| 54 | Push-notification startups (Tracxn, 308) | Landscape | — | — | Category empty for personal inbound router |

**Legend:** ✅ = genuine personalized per-user learning · ⚠️ = partial/light · ❌ = static rules / generic model

---

## Explicit answers to the two key questions

**Who does PERSONALIZED per-user learning?** Exactly three, all in email: **Gmail Priority Inbox** (per-user behavior ML), **SaneBox** (learns user email habits), **InboxVudu** (ML + feedback, moribund). In messaging: only **tg-spam** learns from human guidance (per-chat, Telegram). Everything else = static rules or generic one-model-fits-all ML/LLM.

**Who routes into notify/digest/mute for WhatsApp specifically?** **Nobody.** Closest partial overlaps:
- notify/digest/mute *by time*: Daywise, BuzzKill cooldown, NotiFlow digests (rules only).
- notify/digest *by category*: Pixel Notification Organizer, iOS Priority Notifications (generic, non-personal).
- *WA-specific* spam/mute: TaskBae, SafeTalk-AI, Rachni filter, WappExtractor (spam/alert only, no digest tier).
- *per-user*: email products only (Gmail, SaneBox) — no messaging equivalent exists.

## What this means for the challenge (gap synthesis)

A "Message Notification Router" that is (a) WhatsApp-native, (b) 3-tier (notify/digest/mute), (c) **per-user adaptive**, and (d) multi-modal (text + images + voice notes) is **uncontested** — no commercial product, OS feature, or OSS repo combines these. The most defensible differentiation levers, ranked by competitive whitespace:
1. **Per-user adaptation on WhatsApp data** (nobody does this; email products prove the model works).
2. **Multi-modal reasoning** (images/voice notes; even Meta's own summaries are text-first).
3. **Action-taking** (auto-archive/mute chats, digest delivery — OS features only categorize; apps only alert).
4. **Scam + urgency as first-class tiers**, not binary spam.
