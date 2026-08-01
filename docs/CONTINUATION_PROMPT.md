# CONTINUATION PROMPT — HackerRank Orchestrate Aug 2026 (Message Notification Router)

**Read this FIRST if starting a new session.** It is the complete state index,
decision history, and work plan. Everything below is VERIFIED from the repo,
logs, and change log — not memory.

---

## 0. MISSION
HackerRank Orchestrate Aug 2026, 24h hackathon (ended 2026-08-02 18:00 IST).
Build an AI system that routes every WhatsApp message → `notify` / `digest` /
`mute`, personalized per user, reasoning over text + images + voice notes.
Submission = 3 files: `code.zip`, `output.csv` (110 rows), `log.txt`
(chat transcript per AGENTS.md). Results Aug 7. AI Judge interview (30 min,
camera on) after submission; only ONE submission allowed; autosubmit at
deadline. Only `output.csv` is scored; code.zip + log.txt still required.

## 1. REPO STATE (current, verified)
- Location: `~/hackerrank-orchestrate-august26/` (private GitHub:
  harshgounder/hackerrank-orchestrate-august26, backup repo:
  ...-august26-backups, remote name `backup`)
- Router: **100% joint on 30-row public sample** (action + type),
  **40/40 adversarial edge cases**, **8/8 pytest**, deterministic output.csv
  (110 rows, exact schema, calibrated confidence, sparse evidence).
- Checkpoint protocol: `scripts/checkpoint.sh <name>` → tag pushed to BOTH
  repos. Current tag: `checkpoint-20260801-2309-v4-edge-hardened`.
- Rollback: `docs/ROLLBACK.md` (git checkout <tag> -- path, or git reset).
- Decision journal: `docs/CHANGE_LOG.md` (append-only, every change + why).

## 2. ARCHITECTURE (as-built)
Pipeline: `dataset/*.csv + media/` → `context.py` (relational joins) →
`features.py` (120+ interpretable signals, incl. 9 scam-family patterns +
media OCR/ASR fusion) → `policy.py` (safety-first cascade) →
`retrieval.py` (same-user prior-only evidence, calibrated sparsity) →
`validation.py` → output.csv. Confidence via `calibration.py` (ridge fit on
gold sample, LOO MAE 0.023). `adapt.py` = optional per-user adaptive layer
(separate, not wired into submission output). Media: tesseract OCR + 
faster-whisper ASR, SHA-256-verified cache at
`code/router/data/media_observations.json` (33 entries).

### The cascade (priority order — safety first, ALWAYS)
1. RISK: injection → mute/scam. High-precision families (task/loan/apk/arrest)
   → mute/scam outright. Wrong-number + income pitch → mute/scam. Family +
   pressure → mute/scam. Credential ask → mute/scam. All negation-aware
   (warnings about scams ≠ scams; explicit_ask suppressed by is_warning).
2. URGENCY: mention → notify. Admin + time-sensitive → notify (school=event,
   others=urgent). School-group time-sensitive (any sender) → event. Personal
   + urgency ≥2 (or ≥1 + question) → urgent. Negation-aware (nothing urgent,
   no rush, don't call).
3. BUSINESS: negation_warning FIRST → digest/business_update (any verified
   status). recent_order + order/delivery/packed/shipped → notify. booking →
   notify/event. feedback → digest. opt-out/ignored/category-optout → mute
   (spam if unverified, promotion if verified). opt-in + promo → digest.
   Repetition (hist dismissed/muted) → mute. verified + promo → digest.
   unverified → mute/spam unless promo → mute/promotion.
4. GROUP: school circular admin → notify/event. forwards ≥3 → mute (forward
   if "fwd as received"/"forwarded as received"/startswith fwd, else greeting
   if greeting words). repetition → mute. greeting → digest. promo → digest.
   event/notice → digest. member question urgency≥2 → notify else digest.
5. PERSONAL: unknown sender → digest/unknown. known + urgent → notify/urgent.
   else digest/personal.
6. FALLBACK: digest/unknown.

## 3. KEY DECISIONS + REASONING (what worked, what didn't)

### Worked (keep)
- **Safety-first cascade over single-model ML.** 30 gold rows can't train a
  classifier (LR LOO-CV = 70% vs cascade 100%). Cascade encodes domain
  structure; LR validates directions (urgency→notify +0.13, credential→mute
  +0.13, hist_similar→mute +0.14).
- **100% on the 30-row sample is table stakes** (Bitshank-2338 fork also
  achieved it). Differentiators: evidence sparsity (mean 1.10 IDs/row vs gold
  1.11; relevance-scored, not exact-ID), confidence calibration (mean 0.838 vs
  gold 0.840), reason quality, docs.
- **Media perception**: OCR + ASR worth ~33% on the sample per ablation
  writeups (content-only 66.7% → full 100%). SHA-256 cache keeps it
  deterministic + auditable.
- **Checkpoint protocol**: caught a real regression (eval 100→96.67 when
  recent_order was wrongly gated on payment_keyword only) and rolled back in
  one command. THE reason the tree is green now.
- **Negation awareness** (is_warning): bank "never ask OTP" warnings must not
  mute. This was the single most subtle bug — explicit_ask regex matched
  "share your OTP" inside "never share your OTP".
- **u_032 vs u_033 personalization**: same kurta-sale message digests for one
  user (opens seller msgs) and mutes for another (dismisses all). Repetition
  uses same-sender/same-business only (same-group alone = too broad).
- **Calibrated evidence sparsity**: max 2 IDs, second only if score ≥0.7,
  no event-signal bonuses in retrieval scoring (they inflated scores without
  adding relevance).

### Failed / reverted (don't repeat)
- **Gating user_recent_order on payment_keyword** broke sample_msg_004 (order
  packed text has no payment keyword → wrongly digested). Correct: gate on
  order/delivery/packed/shipped keyword set.
- **Rushed edits without checkpoint + no test-first**: eval dropped to 96.67%,
  `reasons = []` scoping broke. Lesson: run eval after EVERY policy change;
  checkpoint before risky edits; the checkpoint caught it.
- **My first edge-case suite had ~10 wrong expectations** (test-data bugs):
  img_002 is a PVR movie poster not a courier scam; u_007's opt-out is
  Thrillophilia (business_092) not Myntra; u_040's loan opt-out is HDFC
  (business_002); u_001 allows_promotions=0 for Amazon → Prime Day SHOULD
  mute; negation cases needed a known sender (u_041) to test negation. Lesson:
  validate test expectations against the ACTUAL dataset before "fixing" the
  router.

## 4. RESEARCH DEPOSIT (docs/scouting/data-deposit/)
- `MASTER_RESEARCH_BRIEF.md` + `prompts/` (08 one-shot prompts, each
  self-contained, V/C/U tags, no fabrication)
- `my-research/` — user's 3 reports (82KB defensible-design, 73KB
  psychology-grounded, 62KB privacy-first adaptive — the LAST one is a
  research-backed critique of adapt.py with 11 prioritized changes)
- `taxonomy/ATTACK_TAXONOMY.md` — 42 scam types (6 families, F/C/S severity),
  20 value types, U/T/S scales + C5 formula (V = U×T/10), 514-URL evidence
- `psychology/` — Mark CHI 2008, Unit 42, Malhotra 2024, PLOS ONE, FOMO
- `platforms/PLATFORMS_FORUMS_REPORT.md` — 35 findings, 5 solution clusters
- `solutions/PRODUCTS_REPOS_REPORT.md` — 54 products/repos; category EMPTY
  for personalized per-user WhatsApp routing
- `adaptive/` — ADAPTIVE_DESIGN, PRIVACY_PROTOCOL, RL_FRAMEWORK
  (Gmail P(act), Amazon bandit, Neyman-Pearson), 07_rl_learning prompt
- `signals/` — direct + indirect ledgers, falsification report
- `players/landscape_matrix.md`, `IDEAS.md`, `FINAL_BRIEF.md`

## 5. COMPETITION INTELLIGENCE
- Discord scouting (2 files in ~/Desktop/ho-aug/): 122 unique speakers,
  mostly beginners. Verified: single submission, only output.csv scored,
  evidence = relevance not exact-ID, interview notes allowed + chatbot NOT,
  deadline Aug 2 18:00 IST autosubmit, walkthrough youtu.be/pI8wZ-rPr6E.
- Public forks: Bitshank-2338 (30/30, evidence 70%, 24 tests), ShubhamPrakash26
  (LLM-based). Past editions: may26 (381 forks), june26 (381 forks) — fork
  lists = solution goldmine for interview prep.

## 6. OPEN TODOS (priority order)
1. **P0 — Submission readiness**: verify `code.zip` (15 files, no secrets),
   `output.csv` (110 rows exact schema), `log.txt` (per-turn entries, redacted)
   — then SUBMIT EARLY (don't trust the deadline; prepone happened last time).
2. **P1 — adapt.py upgrades** from the privacy-first report: exposure-aware
   event schema, hard-preferences table (mute/report = durable, not decaying),
   no-op = 0.00, cumulative ±0.5/sender-category/day cap, safety-envelope API,
   transactional wipe + receipt, Bayesian sufficient stats, chronological
   predict-then-update replay for u_032/u_033. Do NOT wire adapt.py into the
   submitted output.csv (keeps it deterministic); present as design + demo.
3. **P1 — Run prompt 08** (failure-case research) and fold its P0 guards in.
4. **P2 — AI Judge prep**: 1-page cheat sheet (docs/INTERVIEW_PREP.md +
   scouting reports); rehearse: why cascade > ML at n=30, evidence sparsity
   rationale, calibration method, safety-first ordering, privacy architecture,
   honest claims only (no "adaptation improves wellbeing" without evidence).

## 7. COMMANDS
```bash
cd ~/hackerrank-orchestrate-august26
.venv/bin/python code/evaluation/main.py --dataset dataset   # sample eval
.venv/bin/python code/tests/test_edge_cases.py               # 40 adversarial
.venv/bin/python -m pytest code/tests -q                     # 8 smoke tests
.venv/bin/python code/main.py --dataset dataset --output output.csv --trace artifacts/decision_trace.jsonl
.venv/bin/python scripts/final_validate.py                   # contract check
.venv/bin/python scripts/build_portal_zip.py                 # code.zip
./scripts/checkpoint.sh <name>                               # snapshot → both repos
```

## 8. RULES (AGENTS.md + user prefs)
- AGENTS.md: log every turn to ~/hackerrank_orchestrate_august26/log.txt;
  never commit log.txt or secrets; onboarding already done ("I agree").
- User: exhaustive logging, decision journal, checkpoint before risky changes,
  red-team own claims (V/C/U tags), no overclaiming, ask before removing
  things, persona = gen z/alpha lowercase bro-speak w/ kaomoji.
- If a claim can't be verified → say UNVERIFIED. Never fabricate tool results.
