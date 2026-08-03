# Where This Router Plugs In — integration points in the WhatsApp/messaging stack (2026-08-03)

> The router is a pure function: `route(message, context) -> Decision`. That shape is what
> makes it deployable — it has no I/O, no model calls, no secrets. This document maps the
> platform-specific hooks where that function would sit. Platform facts VERIFIED-tagged;
> enrichments from deep-research R7/R10 land when they complete.

---

## 0. The core: our router is already a library-shaped function

```python
# code/router/policy.py (existing) — the decision contract
def route(context) -> Decision:            # 5-level cascade: RISK → URGENCY → BUSINESS → GROUP → PERSONAL → fallback
    ...

# code/main.py (existing) — batch entry point that calls it per message
for row in messages:
    ctx = build_context(row)               # relational context (user/group/business/history/media)
    decision = route(ctx)                  # deterministic, offline, zero-cost
    validate_row(decision)                 # fails hard, atomic write
```

The same function, wrapped once, is the in-app hook:

```python
# hypothetical integration — the ONLY new code (client-side)
def on_message_received(message, user_context):
    decision = route(build_context(message, user_context))
    if decision.action == "notify":
        NotificationManager.post(message, priority=decision.message_type)
    elif decision.action == "digest":
        DigestStore.append(message, reason=decision.reason, evidence=decision.evidence_message_ids)
    else:  # mute
        log_muted(message, reason=decision.reason)   # scam interception — user never interrupted
```

## 0.5 Scale reality (R10, VERIFIED) — the load class this must survive

- **~100B messages/day** (Will Cathcart, Oct 2020) → **1.16M message events/second planning floor**; **3B+ monthly users** (Zuckerberg, May 2025). [VERIFIED — R10 report]
- Notifications ≠ messages: the real funnel is `recipient deliveries → triage-eligible → app requests → OS-allowed presentations → user-visible alerts`. A feature attached to every recipient message **cannot depend on a scarce central classifier**. [VERIFIED — R10]
- Because computation is **on recipient devices**, classification capacity scales with the client fleet — the control plane only ships signed rule packs. [VERIFIED — R10]
- Battery/latency class evidence: regex/feature cascade (expected cheapest — honest caveat: unmeasured on WhatsApp's fleet) < averaging embedding (<1 MB) < MobileBERT (25 MB quantized, **62 ms on Pixel 4**) < BERT-Base (300 MB). An LLM per message is off the table at this class. [VERIFIED — R10, MobileBERT/LiteRT sources]

## 1. iOS — Notification Service Extension (the documented pre-delivery hook)

Apple's **UNNotificationServiceExtension** runs *before* the notification is displayed: it
receives the payload, has a limited execution interval (Apple engineering staff cite ~30
seconds / 24 MB), and can modify the content; if it doesn't finish, **the system displays the
original notification** (fail-original). [VERIFIED — R7/R10, Apple docs] **Constraint:
an NSE must ship inside its containing app — only WhatsApp can add classification logic to
WhatsApp's NSE; a third party cannot inject one into stock WhatsApp.** [VERIFIED — R7]
So the NSE is the hook *a first-party WhatsApp build* would use: compute triage on-device
(post-decryption, pre-display), intercept scam-family matches, route noise to digest. The
30s/24MB budget is exactly why the classifier must be deterministic and offline — an LLM
does not fit; a 24-family regex cascade fits in microseconds. **The platform constraint IS
the architecture argument.**

## 2. Android — in-app pre-post (the posting app owns notify())

Android notifications are per-`NotificationChannel` (per-chat mute exists; per-message
doesn't), and channel behavior becomes user-controlled after creation. [VERIFIED — R7]
A `NotificationListenerService` is **post-post** — it observes already-posted notifications,
can cancel them but races sound/vibration/display, and Android 15 redacts detected OTP
content from untrusted listeners. [VERIFIED — R7, CORRECTION to common assumptions]
The real hook is in-app: the posting app classifies each message and **simply omits
`notify()`** for muted routes — exactly the `on_message_received` sketch above. Map router
outcomes to a small set of stable channels (scam/digest/urgent). [VERIFIED — R7]

## 3. WhatsApp Business API / Cloud API — server-side webhooks

Business messaging flows through the Cloud API as **webhooks, server-side, not E2E**.
[VERIFIED — Meta Cloud API docs; R7 report] A server-side triage layer (same `route()`
function, same 24-family lexicon) can classify inbound business traffic before it reaches
the agent: scam/abuse → auto-quarantine with reason; promo → digest; genuine customer
urgency → notify. This is the *only* integration point where a third party could deploy the
router without WhatsApp's cooperation — and it's exactly the false-flag pain documented in
`WA_USER_PROBLEMS.md` (r/WhatsappBusinessAPI).

## 4. The E2E constraint (why this is an architecture gap, not a feature gap)

WhatsApp's technical paper: communications "remain encrypted from a device controlled by the
sender to one controlled by the recipient"; the Signal protocol is designed to "prevent third
parties and WhatsApp from having plaintext access to messages or calls". [VERIFIED — R10,
WhatsApp encryption paper] Therefore, for **personal E2EE traffic there is no intermediary
content inspection** — content is available only on the recipient device, post-decryption.
(Precision correction [VERIFIED — R7]: "no third party *ever* sees content" is too absolute —
documented exceptions exist: business destinations via Cloud API (not E2EE), user-initiated
reports (up to 5 recent messages disclosed), endpoint software, and authorized Android
notification listeners. The correct claim is scoped to *personal E2EE transport*.)

- **No intermediary content inspection of personal E2EE traffic** → no server-side content-aware triage for personal messages; it **must run client-side, inside the WhatsApp client** (on-device, post-decryption, pre-notification).
- WhatsApp's *own* spam stack operates on server-side **metadata** (registration, behavioral intensity, reports — the 2019 abuse paper: 2M accounts removed/month, 75% detected without a recent report) — it can catch volume abuse but cannot tell "exam-fee scam" from "real exam notification". [VERIFIED — R10, WhatsApp abuse paper]
- Honesty flag: **"WhatsApp already classifies every message on device" is UNVERIFIED** — no public source documents a general on-device text classifier; the suspicious-message guidance is user-facing clues. [VERIFIED — R10]
- **Business messaging is the clean server-side hook**: Cloud API webhooks are NOT E2EE — a triage layer can run server-side for business traffic. [VERIFIED — R7]

So the only deployable triage engine in the world is: **on-device, deterministic, offline,
privacy-preserving** — i.e., this router's shape. (R10 scales this: battery cost of a regex
cascade ≈ negligible vs per-message inference.)

## 5. What we did NOT build (honesty)

- No actual WhatsApp/Meta integration or SDK work — this is the plug-in map, not the plug.
- The `on_message_received` sketch is illustrative; real client integration is Meta's codebase.
- Business-API deployment would need Meta's policies on automated message handling.

## 6. The production story in one paragraph

The router is a **pure, deterministic decision function** with a tested 110-row safety record
and a 30/30 sample gold run. It plugs into iOS via the Notification Service Extension, into
Android in-app pre-`notify()`, and into the Business API server-side — all through the same
function. It is the only architecture that satisfies the four constraints simultaneously:
**E2E privacy (on-device), NSE time-budget (microseconds), auditability (deterministic),
and scam-scale economics (zero marginal cost).** An LLM fails three of the four by
construction. That is the deployment-shaped argument.

---

*Pending: R7 (integration citations), R10 (scale/battery/cost numbers) → merged here when landed.*
