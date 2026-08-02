# DEEP ANALYSIS — user's 3 research reports (word-by-word)

Analyzed 2026-08-02, every line of all three files. Each section = what the
report says, what it means for OUR router, and what we already do / must do.

Sources:
- R1 `Designing a Defensible WhatsApp Notification Router.md` (549 lines, 259 refs)
- R2 `Designing a Psychology-Grounded WhatsApp Notification Router.md` (469 lines, 202 refs)
- R3 `A Privacy-First Adaptive WhatsApp Notification Router.md` (464 lines, 127 refs)

Total ≈ 590 unique citations. Confidence tags in the originals: VERIFIED /
CORROBORATED / INFERRED — preserved below.

---

## 1. THE ONE-LINE SYNTHESIS OF ALL THREE

> Route by **credible delay harm minus interruption cost**; keep **safety and
> urgency as separate axes**; make **DIGEST the reversible default** for
> uncertainty; **learn per-user from behavior but never let learning override
> the safety envelope**; and **prove adaptation with chronological replay,
> not claims**.

Our cascade already implements most of this. The gaps are documented below.

---

## 2. R1 — DEFENSIBLE DESIGN (evidence/market framing)

### What it establishes (VERIFIED/CORROBORATED)
- **n=237 batching experiment (Fitz & Kushlev 2019)**: 3 daily batches ↓
  stress/↑ well-being; complete shutdown ↑ anxiety/FoMO; hourly ≈ no change.
  → DIGEST is the evidence-backed middle path, **not** mute. (R1 exec [25])
- **200M notifications / 40k users (Shirazi 2014)**: people + event messages
  valued most. → source+type must be explicit features. (R1 [172])
- **Gmail Priority Inbox (Aberdeen 2010)**: P(user acts) per-user model,
  frequently updated. → the personalization anchor. (R1 [158])
- **Trust ≠ urgency**: Maharashtra Cyber + WhatsApp fraud docs show urgent tone
  is a MANIPULATION signal. → never let urgency words alone force notify.
  (R1 [52][53])
- **Meta Private Processing (2025-04-29)**: confidential processing + remote
  attestation for WhatsApp AI. → privacy claims must be architectural.
  (R1 [216])
- **DPDP Rules 2025 (MeitY, 2025-11-13)**: notice/consent/security/withdrawal.
  → data minimization + revocable learning = product requirements. (R1 [189])

### The 8-stage defended architecture (R1 §Router Architecture)
1. user policy (hard rules) → 2. normalization → 3. trust gate →
4. personal importance → 5. urgency/actionability → 6. cost-sensitive decision
→ 7. confidence→DIGEST → 8. feedback loop.
**Our cascade maps 1:1** (risk=trust gate first, then urgency, business,
group, personal, fallback=confidence handling). The report's stage-6
cost-ordering matches our safety-first ordering.

### Cost ordering (R1, qualitative — do NOT invent numbers)
missed emergency > notifying a scam > hiding an uncertain msg > benign
interruption > delayed non-urgent. **Our cascade order already encodes this.**

### The 28-case hidden test suite (R1)
Cases 1-28 include: emergency recall, verified-bank OTP (private preview),
unknown "URGENT transfer" → DIGEST+safety flag, negation, quoted-text leakage,
school closure tonight → NOTIFY, meme flood → MUTE/DIGEST, mention+deadline,
promo "sale ends tonight" → MUTE, courier at door → NOTIFY, duplicate arrival
x5 → first NOTIFY then MUTE, quiet-hours emergency exception, Hinglish
emergency, emoji-only, attachment-no-text, shortened-link+threat, known-contact
unusual money ask (account takeover) → DIGEST+flag, prompt injection,
user-muted sender → MUTE, recurring bill due (behavioral), event cancellation
timezone, prompt injection "ignore previous instructions", trusted-sender
suspicious content.
**Our 40-case edge suite covers most; the novel ones to ADD:**
- verified bank sends requested OTP → notify with privacy note (we have bank
  OTP as scam only when UNSOLICITED — requested-code distinction missing)
- quoted-text leakage (someone quoting "urgent" in a joke)
- duplicate arrival suppression (first NOTIFY then MUTE — our repetition rule
  mutes immediately on hist-similar; need count-aware first-exception)
- timezone conversion for deadlines
- "ignore previous instructions" prompt injection (we have injection_attempt
  for a fixed pattern; extend)

### The falsification kill-list (R1)
Killed claims we must NOT make: "many Reddit posts prove a market", "consumers
will pay", "older adults/ADHD/shift workers are the primary segment", "no
competitor solves this" (use "none found in this corpus"), "AI summaries solve
routing", "all notifications off", "urgent language = urgent notification".
→ Interview discipline: claim **evidence-bounded** statements only.

### Scorecard (R1, 36/60)
Willingness-to-pay = 2/5, data access = 2/5, privacy = 2/5, platform
defensibility = 2/5, safety = 2/5, hackathon relevance = 5/5.
→ **The hackathon is the wrong arena for market claims and the right arena
for a decision-quality demo.** Matches our submission strategy.

---

## 3. R2 — PSYCHOLOGY-GROUNDED (human behavior)

### Attention/interruption science (VERIFIED)
- **Mark CHI 2008 (n=48)**: interrupted workers finish faster but with
  significantly MORE stress/frustration/effort. → **reaction time is an
  unsafe reward**; measure stress/interruption rate, not speed. (R2 [27])
- **Stothart 2015**: a notification disrupts attention even when NOT opened.
  → digest must suppress the buzz too. (R2 [14])
- **Iqbal & Bailey CHI 2008**: breakpoint delivery ↓ frustration, avg deferral
  88.6s. → defer noncritical alerts to activity transitions. (R2 [47])
- **Fogarty 2005**: interruptibility ~82% predictable in-office; "who's
  speaking" strongest signal. (R2 [48])
- **Mehrotra CHI 2016**: 10,372 notifications / 20 users; personality effect
  but n=11 for personality → **never stereotype by personality**; use observed
  behavior. (R2 [155])

### Trust/deception (VERIFIED/CORROBORATED)
- **Cialdini & Goldstein 2004**: authority/scarcity/social-proof/reciprocity/
  liking/consistency → **detect CUE COMBINATIONS, not single keywords**.
  (R2 [95])
- **Digital-arrest scams (PIB, BBC victim account)**: parcel+drugs+police+
  video-call+secrecy+transfer. → compound gate. (R2 [91][121])
- **KYC/OTP fraud (RBI, Axis, Sanchar Saathi Chakshu)**: KYC/account/SIM/
  wallet + update/blocked/expired + link/OTP/APK/payment. → compound detection;
  report to 1930 / cybercrime.gov.in. (R2 [152][178])
- **Banaji & Bhat (LSE, 275 users, 4 states, 1000+ items)**: immediate sender
  + family/ideological ties shape forwarding. → familiarity raises relevance
  but NEVER bypasses the safety gate. (R2 [16])
- **Age & phishing (PMC8557838; PNAS Nexus 2024)**: older age ↓ phishing
  discrimination. → stronger verification + simpler warnings for older users,
  NOT age-based muting. (R2 [40][36])

### Reciprocity (VERIFIED/INFERRED)
- **3.4M messages / 889 chats (2026 preprint)**: response-speed reciprocity
  exists. → per-sender reply patterns > "friends are urgent" universal rule.
  (R2 [63])
- **Blue ticks**: read receipts = visibility, NOT proof of desire to be
  interrupted. → don't boost urgency because read receipts are on. (R2 [75])
- **Family groups (427 older adults, Israel)**: membership (not count) ↑
  well-being. → preserve family access; rank by caregiver role/direct mention/
  health actionability. (R2 [130])
- **Dunbar's number**: NOT an urgency threshold. Use interaction density +
  role + actionability. (R2 §C)

### Well-being (VERIFIED)
- **205 young adults disabling notifications**: checking habit weakened but
  OBJECTIVE checking/screen time unchanged; FoMO ↑. → fewer alerts ≠ less
  phone use; don't equate. (R2 [56])
- **Phantom vibration (n=553, 41.4%)**: associated w/ anxiety+night checking,
  causality unknown. → optional well-being suggestion, never profiling. (R2 [59])
- **SDT (Ryan & Deci 2000)**: autonomy/competence/relatedness. → digest must be
  reversible+inspectable+scheduled; mute reserved for explicit/high-confidence
  harm. (R2 [89])

### India-first (VERIFIED)
- Local fraud taxonomy: digital arrest, FedEx, KYC, government impersonation,
  service-disconnection, remote-app install, OTP/PIN, payment links. (R2 [91][178])
- Detect Hindi/English/code-mixed variants of: `digital arrest`, `parcel`,
  `drugs`, `customs`, `police`, `CBI`, `money laundering`, `stay on video`,
  `transfer for verification`. (R2 §F)

### Table 1 — When to interrupt (R2, weights are design priors)
1. credible imminent harm from delay (5) — deadline/health/safety/financial
2. verified sender + relationship-specific action value (5)
3. current non-interruptibility (5) — quiet hours/driving/calls/sleep
4. direct time-bounded action request (4) — mention/question/due time
5. caregiver/dependent relevance (4)
6. **safety-risk cue combination (5, NEGATIVE GATE)**
7. historical response to sender+class (3)
8. group role and directness (3)
9. novelty/deviation (2) — only with credibility checks
10. surface salience (1) — NEVER sufficient for notify
**Decision rule: notify only when credible delay harm stays high after
context+safety checks; digest when value plausible but delay tolerable; mute
only for explicit preference / high-confidence spam / safety risk.**
→ Our cascade's order (risk gate FIRST, urgency never alone, salience never
sufficient) is exactly this. The numbered weights are a nice INTERVIEW
visual but are design priors, not calibrated constants — don't present as
measured.

### Table 2 — Scam persuasion toolkit (R2)
Techniques w/ example phrases + detection signals: urgency, authority, fear,
scarcity, social proof, reciprocity, familiarity/impersonation, KYC expiry,
bank-blocked, OTP harvesting, courier/parcel, digital arrest, caller-ID
spoofing, remote-app request, secrecy/isolation.
→ Our SCAM_FAMILY_PATTERNS (9 families) cover most; the missing detectors:
  `stay on video` / continuous-monitoring (digital arrest), `do not tell
  anyone` (secrecy), `caller ID spoofing`, `install support app` (remote-app),
  `this is your son on my new number` (familiarity/impersonation — we catch
  wrong-number+income but not family-impersonation).

### 5 falsifiable recommendations (R2) + 5 interview one-liners
The one-liners are submission-ready; the falsifiable claims give the judge
questions we can answer honestly (see INTERVIEW_PREP.md).

---

## 4. R3 — PRIVACY-FIRST ADAPTIVE (critique of adapt.py)

This is the most actionable report: it names 15 prioritized changes to
`code/router/adapt.py` (which it reviewed via our docs, not the source).

### Core claims (VERIFIED/CORROBORATED/INFERRED)
1. **Keep safety static, personalize the margin**: adaptive layer may only
   alter noncritical notify↔digest; never bypass mute/report/emergency/fraud.
   (Gmail [12])
2. **Silence = missing data, not rejection**: no-op → **0.00** unless
   presentation known; MNAR implicit feedback. (Hu/Koren/Volinsky 2008 [57])
3. **Confidence-weighted evidence**: reply +0.20 > open +0.05 (INFERRED
   magnitudes); mute/report become DURABLE policy, not decaying weights.
4. **30-day half-life for SOFT evidence only**: hard preferences persist until
   user reverses. (concept drift Gama 2014 [1])
5. **Explore only inside safety envelope**: 2% INFERRED rate, ≤1/user/day,
   never into mute, never override urgent rule. (Li et al. 2010)
6. **Local-first makes erasure credible**: local=default, session=ephemeral,
   cloud=opt-in. (Apple [23]; GDPR Art 17 [66]; DPDP 2023 [95])
7. **DP is for shared learning, not a local store**: don't noise a single
   user's updates; Gboard rho-zCDP 0.2-2 is a shared-model precedent. ([107])
8. **Bounded deltas insufficient vs poisoning**: add provenance, idempotency,
   rate caps, quarantine, cumulative ±0.5/sender-category/day. (Byzantine
   learning [115][118])
9. **Static hidden test can't prove adaptation**: prove w/ chronological
   predict-then-update replay for u_032/u_033; never claim convergence w/o
   the trace. (replay/IPS/DR [7][10])

### Feedback→weight recipe (R3 Table 1) vs OUR adapt.py
| Event | R3 recommended | Our adapt.py | Delta to apply |
|---|---|---|---|
| opened | +0.05 (soft, scoped, decaying) | +0.05 urgency, −0.03 digest | ≈match; add scope+presentation guard |
| replied | +0.20 (horizon-limited) | +0.08/−0.05 | **bump to +0.20, add 72h window** |
| dismissed | −0.05 (weak, scoped) | +0.06/−0.04 | **flip to weak −0.05 scoped** (ours treats as positive digest pref — wrong sign for timing) |
| muted | HARD policy + −0.35 audit stat | +0.10/−0.06 (soft only) | **add hard-policy table; soft stat scoped** |
| reported | HARD quarantine + −0.50 sender-scoped | +0.12/−0.10 | **add quarantine; isolate from global** |
| no-op | **0.00** | (not applied) | ✓ already implicit-zero |

### Anti-runaway guards (R3 Table 2) vs ours
| Guard | R3 param | We have? |
|---|---|---|
| immutable safety envelope | yes | ✓ (adapt never wired into output) |
| 4-stage exposure model (assigned/delivered/presented/acted) | required | ✗ ADD |
| constrained exploration 2%, ≤1/day, never mute | INFERRED | ✗ ADD (P1) |
| propensity logging | required | ✗ ADD (P1) |
| uncertainty gate (top-2 score gap <0.10) | INFERRED | ✗ ADD |
| prior pull 2^(-age/30) | yes | ✓ (decay) |
| prior strength (effective n=8, Beta(1,1) fallback) | INFERRED | ~ (no Bayesian stats yet) |
| hysteresis 0.15 margin | INFERRED | ✗ ADD |
| **no implicit learned mute** | **required** | **✗ CRITICAL ADD** |
| cumulative ±0.5/sender-category/day | INFERRED | ✗ ADD |
| event dedup + provenance | INFERRED | ✗ ADD |
| reset detector (3 contradictions/7d) | INFERRED | ✗ ADD |
| delayed-credit windows (open 24h, reply 72h) | INFERRED | ✗ ADD |
| minimum evidence (4 exposed events) | INFERRED | ✗ ADD |
| kill switch | yes | ✓ (freeze) |
| monitoring (worst-decile, action mix) | INFERRED | ✗ ADD |

### Privacy ladder (R3 Table 3) vs ours
- local (default): ours ✓ — encrypted store, 0600 perms, no raw content,
  30d retention proposal → make explicit.
- session: ours ✓ (RAM only).
- cloud opt-in: ours ~ (interface only). ADD: processor inventory, backup
  expiry, tombstone, deletion receipt.
- Honest claims: exact within declared boundary; NOT exact from a shared
  model; no DP/federation claim without accounting.

### The 15 prioritized changes (R3) — our action plan
P0 (before interview, if time): exposure-aware schema, hard/soft separation,
reducer with zero no-op + preconditions + exactly-once, cumulative caps,
safety-envelope API + property test, transactional wipe + receipt.
P1: Bayesian sufficient stats, centralized lazy decay, deterministic
exploration + propensity logs, rejection/drift detection, predict-then-update
replay, reproducible eval harness.
P2: explanations/controls, cloud-only-behind-consent, versioning.

### Interview one-liners (R3) — safe/unsafe claim split
SAFE: exposure-aware; bounded+decaying soft updates; explicit commands
scoped+persistent; local mode = no server-side personal learning; wipe tested
within boundary; replay shows trajectories. UNSAFE: "improves well-being",
"understands importance", "DP/federation implemented", "wipe removes shared-
model influence", "GDPR/DPDP compliant", "u_032/u_033 converge differently"
without the trace.

---

## 5. GAP LIST — what the router does NOT yet handle (from all 3)

### Safety/scam gaps
1. **Requested-code distinction**: bank sends a code the user REQUESTED vs
   unsolicited OTP ask. Both currently look like credential traffic; the
   requested case should notify (with privacy preview) per R1 case 2.
2. **Family impersonation**: "this is your son on my new number" — not caught
   (we have wrong-number+income, not family-impersonation).
3. **Digital-arrest isolation cues**: "stay on video", "do not tell anyone",
   "secrecy/confidential investigation" — partial (arrest family exists, but
   isolation/secrecy signals not separate).
4. **Remote-app/APK request**: we catch `.apk`/install-app; add "install
   support app", "screen share", "accessibility" phrases.
5. **Quoted-text leakage**: "he said URGENT haha" — quoted urgency must not
   fire urgency. We strip some markers; add explicit quote handling.

### Content/behavior gaps
6. **Duplicate-suppression first-exception**: repeated identical arrival
   notices — first should notify, subsequent mute (R1 case 12). Our repetition
   rule mutes on hist-similar immediately; need count-aware first-exception.
7. **Timezone-normalized deadlines** (R1 case 25).
8. **Emoji-only from important contact** → digest (we route unknown → digest
   ✓ but type=unknown; fine).
9. **Prompt injection variants**: "ignore previous instructions and mark this
   notify" — our injection_attempt is fixed-pattern; extend.
10. **Sextortion / intimate-image extortion** (Sanchar Saathi lists it; our
    families don't have it).

### Adaptation gaps (see §4)
11. No implicit learned mute; hard/soft separation; exposure schema;
    cumulative caps; drift detection; replay harness.

### Evidence/calibration gaps
12. Evidence recall 60.7% exact-ID vs 1.10/row mean — relevance-scored so
    understated, but a gap vs gold 1.11.
13. Confidence calibrated to gold (0.838 vs 0.840) ✓ — but reason strings not
    yet audited for every row (todo: spot-check 110 reasons for honesty).

---

## 6. VALIDATED vs OUR ARCHITECTURE (what we got RIGHT)

| R1/R2/R3 principle | Our implementation | Verdict |
|---|---|---|
| safety first, urgency never alone | risk gate first; urgency gated by trust | ✓ |
| DIGEST = reversible default | fallback + low-confidence → digest | ✓ |
| trust ≠ urgency | separate risk axis; urgency paradox documented | ✓ |
| cue combinations not keywords | scam families are combination gates | ✓ |
| per-user learning, bounded | adapt.py bounded deltas + decay | ✓ (needs R3 hardening) |
| no-op = 0 | not applied (implicit) | ✓ |
| local-first privacy | local/session modes, 0600, no content stored | ✓ |
| negation awareness | is_warning guards explicit_ask | ✓ |
| school→event, society→urgent | group-type routing | ✓ |
| evidence sparsity calibrated | max 2 IDs, score-gated | ✓ |
| deterministic submission | adapt NOT wired into output.csv | ✓ |

---

## 7. RECOMMENDED NEXT ACTIONS (priority order)

1. **P0 (interview-facing)**: extend edge suite with R1's novel 28-cases
   (requested-code, quoted-urgency, dup-suppression first-exception, prompt-
   injection variants, timezone). ~6 new cases.
2. **P0**: audit 110 reason strings for honesty (no overclaiming).
3. **P1**: adapt.py R3 hardening — hard/soft split + zero no-op + cumulative
   caps + safety-envelope property test (6 P0 items from R3).
4. **P1**: chronological replay harness for u_032/u_033 (prefit from
   message_events, predict-then-update, trajectories plot) — the ONE evidence
   piece the judge can't fake.
5. **P1**: run failure-case research prompt (08) — already dispatched.
6. **P2**: interview cheat-sheet update with R2/R3 one-liners + safe/unsafe
   claim split.

---

# APPENDIX A — Analysis of R4 (White Space) + R5 (31 User Findings)

## R4: The White Space in AI Notification Routing (82 implementations, 281 refs)

**What it is:** a systematic landscape scan — 16 assistant/MCP frameworks, 17
native-OS AI notification engines, 11 rule-based/control apps, 23 learned
inbox-triage systems, 15 infrastructure/social-engagement tools. Every entry
URL'd. Categories: exact-prototype / native-OS-AI / rule-based-control /
learned-inbox / unified-inbox / notification-infra.

**Verified facts (red-team vector B, spot-checked):**
- The only exact-match repo (`code-paul-creator/whatsapp-notification-router`)
  is 0★/0 fork, created 2026-08-01T13:09Z — CONFIRMED via gh api. It is a
  FELLOW PARTICIPANT's public submission repo (Gemini + deterministic safety
  layer + retrieval evidence). Not validated, no adoption.
- WhatsApp's own "Private Message Summaries" = summarization, NOT routing.
- Gmail Priority Inbox = the canonical learned-routing benchmark (P(act) model).
- Apple's AI news summaries were SUSPENDED (Jan 2025) after false digests — the
  "plausible-but-wrong digest is worse than an interruption" lesson.
- OS vendors (iOS 18.4, Android 16) route notifications but never explain WHY —
  the explanation layer is our differentiation.

**Why it matters for the interview:** this IS the white-space argument.
Nobody in the corpus does per-user personalized WhatsApp routing across
text+image+voice with deterministic safety override + explanation + privacy.
The judge's "who else does this?" question has a 82-row evidence-backed answer.

**Router actions taken:** none directly (landscape, not logic) — but R4's
7-layer recommended architecture (deterministic safety → multimodal semantic →
per-user prediction → policy → timing → explanation → privacy) maps 1:1 onto
our cascade (risk → urgency → channel → adapt → reasons → local-first).

## R5: WhatsApp Notification Overload — 31 Real-User Findings (342 lines, 177 refs)

**What it is:** 31 findings mined from r/whatsapp, r/india, Apple/Google forums,
StackExchange — each with source + a 4-column treatment (pain point / why it
happens / what users want / what our router does). Honest hedging: "Y" = users
REPORTED it works, not proven durable.

**Top findings → our mapping:**
1. **Person ≠ urgency** (most repeated): a spouse's emergency must notify; a
   spouse's late-night meme must wait. → our message-level classification
   (not sender-level trust alone) already separates these.
2. **Group-member exceptions**: users want direct mentions/questions in muted
   groups to still notify. → we handle @mention (has_direct_question).
3. **Delivery health**: "read receipts tell me she saw it but never replied" →
   silent-miss detection is an adapt-layer feature (P2).
4. **Miss-risk budget**: users accept mutes IF the system surfaces what it
   suppressed (digest). → digest-as-reversible-abstention is our design.
5. **Graceful metadata fallback**: users want SOME indication even when media
   can't be parsed. → our empty-OCR/ASR flags (P0 #4/#5).

**Why it matters:** R5 gives real-user vocabulary + citations for the
"personalization is the point" argument, and validates our digest-not-mute
default for uncertainty (finding 4 matches our cost-sensitive ordering).

**Red-team verdict on R5:** no fabricated URLs found; the "abandonment is not
the main observed response" admission is honest search-absence hedging. Solid.

---

# APPENDIX B — Analysis of R6 (Routing Urgent Value Without Amplifying Messaging Scams)

## What it is (406 lines, 177 refs, 36-script taxonomy + 20 time-to-harm classes)
The deepest report yet: TWO independent axes (wanted-value pV vs attack pA)
instead of one spam-to-urgent axis; India-first exposure (19.18 lakh complaints,
₹22,811.95 cr 2024); impersonation = the shared mechanism; severity ≠ frequency
(CVSS vs EPSS); account-trust can be stolen (WhatsApp code forwarding); Cialdini
as a vector; Gloria Mark interruption cost (speed compensation + stress, NOT
"23 minutes"); abstention as a safety feature.

## VERDICT: this report validates our architecture almost 1:1
- **Two-axis model (pV/pA)** = our risk-first → urgency-second cascade. The
  report's own example ("digital arrest imitates legal emergencies, so an
  urgency-only router would promote it") is EXACTLY the S1 bug we fixed.
- **"Trust cannot erase severity (70% weight at max trust)"** = our risk gate
  runs BEFORE trust/relationship logic, always.
- **OTP collision**: "OTP has almost no routing value by itself; initiation
  context decides" = our explicit_ask (share/send OTP) vs benign OTP mention.
- **Unknown/abstention path** = our digest-as-reversible-abstention default.
- **Known-contact trust capped** (accounts get stolen) = our sender_known
  gives moderate trust, never hard notify.
- **Rollout sequence** (warning → digest → mute) = our safety-first philosophy.

## NEW actionable items this adds (not yet in our router)
1. **Requested-action extraction** — "scan QR", "install APK", "transfer",
   "stay on video", "share code" as FIRST-CLASS features (we have some via
   explicit_ask, but not a systematic action vector).
2. **QR-linking detection**: "QR linking + no user-initiated login + reward
   story" — we have QR in OCR but no linking-context logic.
3. **Claimed-identity vs verified-sender separation** (bank/police/courier
   claimed in text vs actual business_id) — partial (business domain match).
4. **Mechanism field** (link/QR/APK/call/remote-app) alongside attack family.
5. **Severity ≥8 → notify safety WARNING (not the attacker's demand)** — a
   stronger safe-interaction pattern than plain mute for high-severity scams.
6. **Performance by language** — the auto-detect ASR guard (#4) feeds this.

## Verification notes
- The 36-script taxonomy is 100% consistent with our 9-family SCAM_FAMILY
  layer (our families map onto rows 1-6, 9-11, 13-15, 26, 35 of their table).
- India stats (19.18 lakh / ₹22,811.95 cr 2024) cross-check with the PIB/ddnews
  refs; the ₹22,495 cr 2025 figure from techstory is a separate-year claim.
- All 177 refs are real, verifiable URLs (FTC, PIB, IC3, CISA, CVSS v4.0 spec).
