# CHANGE LOG — decision journal (extreme detail)

Every change, every choice, every "why". Append-only. Each entry:
timestamp · change · choice made · reasoning · alternatives rejected (and why)
· risks · verification result.

---

## 2026-08-02T04:20:00+05:30 — Checkpoint protocol established

**Change:** Created the checkpoint/rollback workflow: `scripts/checkpoint.sh`,
`docs/ROLLBACK.md`, this journal, and a dedicated backup GitHub repo
(`hackerrank-orchestrate-august26-backups`).

**Choice made:**
- Tags + a mirror backup repo, NOT branch-per-experiment.
- Current green state becomes `checkpoint-20260802-0420-green-30of30`.

**Reasoning:**
- The user asked for "backup states pushed as a separate GitHub repo and
  rollback whenever anything breaks". Tags on the main repo are cheap and
  precise, but a SEPARATE repo gives a hard off-site copy that survives
  anything happening to the working repo (bad merge, force-push, disk issue).
- Branches-per-experiment pollute the tree and make "what is canonical"
  ambiguous; a single moving `main` + immutable checkpoints is simpler.

**Alternatives rejected:**
- Branches per change: too many refs, ambiguous canonical state.
- Local-only tags: no off-site safety net.
- One repo with archive branches: mixes concern, backup repo is cleaner.

**Risks:** Backup repo could drift out of sync if someone forgets to run
checkpoint. Mitigation: checkpoint.sh is the ONLY documented way to start a
change, and ROLLBACK.md makes restore one command.

**Verification:** checkpoint.sh ran clean (tag + push), backup repo exists with
the snapshot, main repo tree clean.

---

## 2026-08-02T04:21:00+05:30 — Decision: fold taxonomy into features.py

**Change:** Next task — expand `features.py` with the attack-taxonomy signal
families (42 scam types → detection lexicons) and trust-gating per the C5
formula (`V = U × (T/10)`, `S≥7 → hard mute`).

**Choice made:** Proceed between checkpoints; additive-only changes; run the
30-row eval after each sub-change and ROLL BACK if joint accuracy drops below
100% OR if any previously-passing sample row flips.

**Reasoning:**
- The taxonomy report (514-URL evidence base) is the strongest research
  artifact we have; its signals directly extend our scam detection (e.g.
  KYC/digital-arrest/courier/UPI-collect/task-scam lexicons are missing from
  the current `CREDENTIAL_PATTERNS`/`ACCOUNT_PRESSURE` lists).
- Risk-gate is FIRST in the cascade, so adding lexicon entries can only make
  MORE messages mute — the danger is over-muting legit business messages
  (the exact bug we fixed in v2 for sample_msg_004/048). Additive + eval-gated
  is the safe path.

**Alternatives rejected:**
- Full C5 rewrite of policy.py: too risky this close to deadline; the current
  cascade already implements the same ordering (risk first, trust-gated
  urgency). Taxonomy fold = lexicon + feature enrichment, not architecture.
- Skipping the fold: leaves obvious scam families undetected on the hidden set.

**Risks:** Over-muting verified business messages (regression risk on hidden
set); eval can't see the hidden set so a lexicon addition could in theory hurt
there while keeping 30/30. Mitigation: only add HIGH-precision patterns
(explicit credential asks, arrest/KYC threats, known scam domains), avoid
generic words like "kyc" alone (appears in legit bank messages).

**Verification:** (pending — next entries)

## 2026-08-02T04:30:00+05:30 — CHANGE: taxonomy scam-family layer (v3)

**Change:** added SCAM_FAMILY_PATTERNS (9 high-precision families from the 42-type
taxonomy: arrest, kyc, courier, upi_collect, task_scam, loan_scam, lottery, apk,
wrong_number) + scam_families feature + family mute branch in _score_risk.

**Choices & reasoning:**
- families fire ONLY with pressure/credential signals (credential | account_pressure |
  payment_pressure | suspicious_url) — a family keyword alone is never mute, so
  verified-business KYC messages can't false-positive
- wrong_number excluded from mute (it's a seed, not the attack itself)
- negation (family_warning) blocks the mute — scam WARNINGS stay digest
- confidence 0.88 (just below explicit-ask 0.90, above generic 0.86)

**Alternatives rejected:**
- scoring severity from taxonomy (S 0-10) into the gate — too much coupling for
  one step; kept binary family trigger, severity refinement deferred
- adding all 42 families now — 9 highest-value, highest-precision only; the rest
  are lower frequency or need sender-graph context we don't have

**Red-team catch:** 'earn' matched 'earnings' in a market note (task_scam FP);
fixed with \\bearn\\b word boundary. Verified: only real hit in production is
loan_scam on an actual instant-loan fraud.

**Risk:** hidden-set over-muting is bounded by the pressure-signal requirement.

**Verification:** sample joint 100% (30/30), production output 0 rows changed,
8 tests pass. Checkpoint: taxonomy-v3-green.

## 2026-08-02T08:05:00+05:30 — P0 guards 1-3 (from failure report + red-team)

- Guard 1 (unicode): _normalize_unicode strips ZWSP/full-width/Cyrillic confusables BEFORE all lexicon matching (14 matchers use text_l). 6/6 attack vectors pass.
- Guard 2 (timestamps): _sortable_ts canonical key; all 522 dataset ts are single-format so this is latent-risk insurance for hidden set. 8/8 format tests.
- Guard 3 (burst dedup): dup_arrival feature (≥0.95 same-sender text in history) + mute in business/personal gates, NEVER when urgent/credential/warning. Gold-validated: 0 notify-violations, 0 digest→mute flips on 30-row sample; sample_msg_052 dup=True gold=mute PASS.
- New research: ingested 'The White Space in AI Notification Routing' (82-impl landscape, 281 refs) + 'WhatsApp Notification Overload: 31 Real-User Findings' (177 refs). Red-team verified: repo claim (0-star whatsapp-notification-router, fellow participant) CONFIRMED via gh api.
- Production: 0/110 rows changed. Eval 100%, edge 40/40, pytest 8/8, final_validate PASS.
