# CONTINUATION PROMPT — HackerRank Orchestrate Aug 2026: Message Notification Router

> **MUST READ FIRST.** This file is the complete state index, decision history,
> reasoning ledger, and work plan. It exists so ANY new session (or the user)
> can resume with zero context loss. Updated 2026-08-02 11:35 IST (NN v1→v3.1
> lineage, F1 audit, stream #2 DQS+Cialdini, verify.sh, 9 user research files
> read, 3 subagent research reports integrated, media-determinism fix).

---

## 0. TL;DR — WHERE WE STAND (30 seconds)

- **Task:** HackerRank Orchestrate Aug 2026, 24h hackathon. Build an AI "Message
  Notification Router" for WhatsApp: 110 incoming multimodal messages
  (text / 15 images / 8 voice notes) → `notify` / `digest` / `mute` +
  `message_type`, personalized per user. Single submission (autosubmits).
- **Deadline:** 2026-08-02 6PM IST (~6h25m left as of 11:35). Results Aug 7;
  30-min AI Judge interview (VOICE, camera on) — the AI-Judge explainer +
  rubric + interview answers are in docs (see §5).
- **Score on public sample (30 rows):** action 100% / type 100% / joint 100%
  (holds through every change). Edge-case suite: **44/44**. pytest: 8/8.
  Deterministic, fully offline. **Canonical verify command: `bash scripts/verify.sh`.**
- **Submission artifacts ready:** `output.csv` (110 rows, byte-deterministic),
  `code.zip` (18 files, ships media cache, judge-simulation byte-identical).
- **Latest checkpoint:** `fix-media-determinism` @ `3cec8b7` (pushed both repos).
- **CRITICAL FIX (11:33 IST):** `dataset/media/` (20 img + 13 audio, 12MB) is now
  TRACKED in git — it was gitignored, so fresh worktrees had 0 media files →
  perception degraded → fresh-worktree eval measured 96.67% vs 100% live
  (sample_msg_042 voice note vn_002). After the fix: fresh worktree = 100.00%.
  Zip unaffected (excludes dataset/). output.csv/code.zip unchanged (live repo
  always had media).
- **Full checkpoint list:** checkpoint-20260801-2242-green-30of30, taxonomy-v3-green,
  v4-edge-hardened, s1-fixed, p0-guards-1-3, guard4-asr-lang, guards-tested-44,
  p1-8-honest-confidence, p1-9-evidence, p1-7-replay, p1-11-sender, p1-10-adapt,
  stream1-nn, p1-8..11 wave, nn-v2, nn-v3, f1-shadow, stream2-dqs, stream2-cialdini,
  stream2-darktriad, prompt12-corrections, fix-media-determinism.

---

## 1. MANDATORY SESSION-START PROTOCOL (do these in order, EVERY session)

1. **Log file check:** `~/hackerrank_orchestrate_august26/log.txt` — if it has
   `AGREEMENT RECORDED: /home/liebert511/hackerrank-orchestrate-august26`,
   onboarding is done (it is). Otherwise run AGENTS.md §3 flow.
2. **Read AGENTS.md fully** (logging contract, project contract §6).
3. **This file** (CONTINUATION_PROMPT.md).
4. **Verify green baseline** (5 min, cheap):
   ```bash
   cd ~/hackerrank-orchestrate-august26
   .venv/bin/python code/evaluation/main.py --dataset dataset   # expect 100/100/100
   .venv/bin/python code/tests/test_edge_cases.py               # expect 40/40
   .venv/bin/python -m pytest code/tests -q                     # expect 8 passed
   .venv/bin/python scripts/final_validate.py                   # expect PASS
   ```
   If anything regressed, roll back:
   `git checkout <last-checkpoint-tag> -- <changed-files>` (see ROLLBACK.md).
5. **Append a SESSION START entry** to `~/hackerrank_orchestrate_august26/log.txt`
   (format in AGENTS.md §5.1).
6. **Never log secrets.** Parallel.ai keys live in `~/Desktop/parallel spams`
   (lines 5-8 live keys) — reference by path, never paste.

---

## 2. EXACT REPO INDEX (file → what it is → why it matters)

### Root
| Path | What | Notes |
|---|---|---|
| `AGENTS.md` | Official contest agent contract | logging + §6 output contract |
| `CLAUDE.md` | Claude-oriented mirror | same rules |
| `problem_statement.md` | Official problem spec | the source of truth for the task |
| `README.md` | Submission readme | setup + run instructions |
| `output.csv` | **THE SUBMISSION** | 110 rows, exact schema |
| `code.zip` | Portal package | code + README, rebuilt by script |
| `.env.example` | Empty key placeholders | no secrets in repo |
| `.gitignore` | Ignores venv, log, artifacts | log.txt deliberately outside repo |

### code/ — the router (Python 3.11, venv `.venv`)
| File | Role | Key facts |
|---|---|---|
| `code/main.py` | CLI entry | `--dataset/--output/--trace`; deterministic |
| `code/router/context.py` | Load + join all CSVs; `build_message_context` | joins users/groups/businesses/history/events/media; `history_for` uses `created_at < before_ts` string compare ⚠️ S6 |
| `code/router/features.py` | 120+ interpretable signals + lexicons | URGENCY_LEXICON, TIME_SENSITIVE, PROMO_LEXICON, REL_ORDER/BOOKING/OPTOUT, SCAM_FAMILY_PATTERNS (9 families), negation handling, order-keyword gating |
| `code/router/policy.py` | **The cascade** `decide()` | risk → urgency → business/group/personal → fallback digest(0.7). V4: S1 guard, negation-first business gate, school→event |
| `code/router/retrieval.py` | evidence_message_ids | same-user prior-only, max 2, score-gated |
| `code/router/perception.py` | OCR (tesseract psm 6) + ASR (faster-whisper) | SHA-256 media cache; ⚠️ ASR `language="en"` hardcoded (S15) |
| `code/router/calibration.py` | Ridge fit on 30 gold rows → confidence | output conf ≈ [0.78, 0.91]; ⚠️ S4/S5 over-calibration risk |
| `code/router/adapt.py` | **Adaptive learning layer (PROTOTYPE)** | ⚠️ **S13: shadow-mode layer wired in `main.py --shadow` (Phases 0-2: eligibility controller + shadow log + posterior prefit) — cascade still authoritative; Phases 3-8 deferred** |
| `code/evaluation/main.py` | 30-row sample scorer | action/type/joint + evidence recall |
| `code/tests/test_router.py` | 6 smoke tests | pipeline/evidence/determinism |
| `code/tests/test_adapt.py` | 2 adapt tests | prefit/decay/wipe |
| `code/tests/test_edge_cases.py` | **40 adversarial cases** | the edge-hardening suite; every case = real-data-grounded expectation |

### scripts/
| File | Role |
|---|---|
| `scripts/build_portal_zip.py` | rebuild code.zip |
| `scripts/final_validate.py` | output.csv schema/values PASS/FAIL |
| `scripts/checkpoint.sh` | `./scripts/checkpoint.sh <name>` → tag + push origin + backup |

### docs/
| File | What |
|---|---|
| `docs/CONTINUATION_PROMPT.md` | **THIS FILE** |
| `docs/CHANGE_LOG.md` | decision journal (append-only, extreme detail) |
| `docs/ROLLBACK.md` | checkpoint list + restore commands |
| `docs/DATASET_ANALYSIS.md` | EDA: 110 msgs, 54 users, 23 groups, 412 history |
| `docs/ARCHITECTURE.md` | cascade design + rationale |
| `docs/SAFETY_AND_THREAT_MODEL.md` | threat model |
| `docs/INTERVIEW_PREP.md` | 30-min AI Judge prep + one-liners |
| `docs/scouting/data-deposit/**` | FULL research deposit (see §3) |

### Dataset facts (verified)
110 messages: 63 group / 30 business / 17 personal; 15 images, 8 voice,
32 forwarded. 54 users, 23 groups, 401 memberships, 110 businesses,
412 historical msgs + events, 20 images, 13 voice notes. `message_events`
fields: opened/replied/dismissed/reported + reaction time. Relationship codes:
`recent_grocery_delivery`, `upcoming_clinic_appointment`,
`food_promotions_opted_out`, `ignored_loan_message`, `travel_package_interest`.
Business fields: `why_user_knows_account` / `allows_promotions` /
`promotions_opted_out_at`. Group: `group_muted_by_user`, `role` (admin).
Sample (30 rows, solved): digest 11 / mute 10 / notify 9.
Gold conf mean 0.840 vs ours 0.838; gold evidence 1.11/row vs ours 1.10
(exact-ID recall 60.7% — organizer scores relevance-based, so understated).

---

## 3. RESEARCH DEPOSIT INDEX (docs/scouting/data-deposit/)

| Path | Content | Size/Value |
|---|---|---|
| `my-research/` | **USER'S 5 REPORTS + our deep analysis** | the highest-value material |
| `my-research/DEEP_ANALYSIS.md` | **Our word-by-word analysis of all 5** | gap list, validated principles, action plan (READ THIS FIRST) |
| `my-research/Designing a Defensible...md` | R1: market/evidence, 28-case hidden suite, falsification kill-list, scorecard | 549 lines, 259 refs |
| `my-research/Designing a Psychology-Grounded...md` | R2: interruption science, trust/deception, reciprocity, well-being, India-first; Table 1 "When to Interrupt" (10 factors), Table 2 scam toolkit | 469 lines, 202 refs |
| `my-research/A Privacy-First Adaptive...md` | R3: **critique of adapt.py** — 15 prioritized changes, 4-stage exposure model, no-implicit-learned-mute, cumulative caps | 464 lines, 127 refs |
| `my-research/The White Space in AI Notification Routing.md` | R4: **82-implementation market landscape** — exact match = 0-star repo (fellow participant, 2026-08-01), WhatsApp owns summaries not routing, Gmail = learning benchmark; interview white-space ammunition | 524 lines, 281 refs |
| `my-research/WhatsApp Notification Overload_ 31 Real-User Findings.md` | R5: **31 real-user findings** (person≠urgency, group-member exceptions, delivery-health, miss-risk budget), all source-linked, honest Y=reported-not-durable hedging | 342 lines, 177 refs |
| `my-research/Hardening a WhatsApp Router Against Silent Failure.md` | **R8: 20 production autopsies, 40 adversarial inputs, 20 structural modes, 18 guards** — F1 first-match critique (audited → `f1-shadow`), F4 feedback-not-ground-truth | 410 lines, 165 refs |
| `my-research/A Safety-Constrained Mathematical Router for WhatsApp.md` | **R9 (your prompt-09 research): the authoritative math spec** — (x,o,r) missingness triples, beta-binomial shrinkage, scam interaction term, eps_T floor, covariance-aware fusion, survival censoring, 3-action Q(a) + confidence. Analyzed in `ANALYSIS_MATHEMATICAL_ROUTER.md`; implemented as **nn_layer_v3** | 507 lines, 136 refs |
| `my-research/Evidence-Calibrated Constants...md` | **R10 (your prompt-11 research): constants + calibration gates** — K&T notation fix (λ_u=1.0 default not 2.25), deadline odds-shift, MOM hyperprior, loss weights, pre-registered ECE gates. Analyzed in `ANALYSIS_CONSTANTS_PRECEDENTS.md`; implemented as **nn_layer_v3.1** | 572 lines |
| `my-research/Personalized Notification Routing_ Precedents...md` | **R11 (your prompt-10 research): precedents + failures + design lessons** — 52-feature taxonomy, Apple $250M post-mortem, interview honesty framing | 526 lines |
| `failures/FAILURE_CASE_REPORT.md` | **Subagent failure-case audit** — 24 real incidents, 42 adversarial inputs, 22 structural modes, 18 ranked guards, top-10 | 217 lines, 40KB, code-grounded |
| `failures/F1_AUDIT_RESULT.md` | **F1 shadow multi-label audit** — 41.8% multi-label info-loss measured (46/110); fullvec comparator was DEGENERATE (digest-bias; 100% of diffs → digest) → retracted as a gold seal, kept as honest finding; P1-13 expected-harm calibration queued | committed |
| `neural-math/MATH_FRAMEWORK.md` | **Subagent: interrelated math framework** (Medallion, ECI, K&T, PG spam, P(act), fusion) — the research that built NN v2 | 444 lines, 52 URLs |
| `notification-ai-history/NOTIFICATION_AI_HISTORY.md` | **Subagent: notification-AI history** — 52 precedents, 18 post-mortems, 48-feature taxonomy, "combination is novel" framing | 264 lines, 161 URLs |
| `stream2/OLD_PROJECT_INTEGRATION_RESEARCH.md` | **Subagent: old-project integration research** — DQS formulas, Dark-Triad markers, Cialdini weights (Lawall 2025), IRT/EB shrinkage, engagement priors | 271 lines, 89 URLs |
| `past-editions/JUDGING_INTEL.md` | **Official rubric + AI-Judge explainer + test-scoring mechanic** (staff-verified): 4 dimensions, deterministic cross-exam question, 3-file submission, <50MB zip, prizes | deep v2, staff-verbatim |
| `taxonomy/ATTACK_TAXONOMY.md` | 42 scam types, 20 value types, U/T/S scales + C5 formula, 514-URL evidence | 453 lines |
| `taxonomy/raw_search_corrected.jsonl` | 112 query records (attribution-bug corrected) | JSONL |
| `platforms/PLATFORMS_FORUMS_REPORT.md` | ~35 real-user findings; "muting creates missed messages" gap | 225 lines |
| `solutions/PRODUCTS_REPOS_REPORT.md` | 54 products/repos; no per-user WhatsApp router exists | 567 lines |
| `psychology/PSYCH_FRAMEWORK.md` + prompt | psychology wave research | verified citations |
| `adaptive/ADAPTIVE_DESIGN.md`, `PRIVACY_PROTOCOL.md`, `RL_FRAMEWORK.md` | adaptive layer design + privacy ladder + RL grounding (Gmail P(act)) | |
| `prompts/` | **12 one-shot research prompts** (01 master → 09 neural-router-math → 10 notification-history → 11 nn-v2-constants → 12 stream2-old-projects) | user-requested format |
| `ALL_RESEARCH_PROMPTS.md`, `MASTER_RESEARCH_BRIEF.md`, `FINAL_BRIEF.md`, `IDEAS.md` | consolidated research infra | |

---

## 4. DECISION HISTORY — every choice, why, what happened

### D1. Deterministic rule-based router (NOT an LLM pipeline)
**Why:** organizer confirmed rule-based is valid; deterministic = byte-identical
reruns (evaluable); zero API keys in submission; 24h constraint.
**Alternative rejected:** ShubhamPrakash26-style Anthropic pipeline (score
unpublished; non-deterministic; needs keys at eval time).
**What happened:** 100% joint on sample. Caveat: hidden set may favor richer
semantics → keep LLM as an *offline research tool only*, never in output path.

### D2. Safety-first cascade order (risk → urgency → channel → fallback)
**Why:** cost ordering from R1/R2 — missed emergency > notifying a scam >
hiding an uncertain msg > benign interruption > delayed non-urgent. Risk gate
FIRST means scam beats engagement history (validated by two public solution
writeups).
**S1 fix (latest):** scam-family hit + urgency WITHOUT pressure/credential was
**notified** in group/personal channels (risk returned None → urgency gate
fired). Now: `digest/scam` + warning. Never silent-notify on a known family.

### D3. DIGEST = reversible abstention default
**Why:** mute is irreversible; R1's n=237 study: batching (3/day) reduces
stress, total silence increases anxiety/FOMO → digest is the evidence-backed
middle. Unknown/malformed → digest(0.7) fallback.

### D4. Trust ≠ urgency (the urgency paradox)
**Why:** every scam fakes urgency (R2 Table 2; C5 formula `V = U × T/10`).
Urgency words alone can never force notify; trust gate runs first.
**Implementation:** urgency gate checks group-type + admin + negation; business
gate checks verified + relationship codes; personal gate checks sender history.

### D5. Offline media perception (tesseract + faster-whisper, SHA-256 cache)
**Why:** ablation intel: content-only 66.7% → full 100% joint on sample;
no-media 90%. Media = ~33 pts.
**Current gaps (from failure audit):** ASR `language="en"` hardcoded (Hinglish
audio → garbage); OCR psm 6 fails rotated/low-res/QR; cache keyed by sha256
(stale if organizer swaps files). All P0/P1 guards in failure report §4.

### D6. Confidence calibrated to gold (ridge fit, 0.838 vs 0.840)
**Why:** gold exposes conf values; hand-set values were off. Fit on 30 rows.
**Risk (S4/S5):** outputs clamp to ≈[0.78-0.91]; no low-confidence bucket;
a wrong mute is presented as near-certain. P1 guard: input-difficulty features
+ hard cap 0.95 + fallback floor.

### D7. evidence_message_ids = same-user prior-only, max 2, strict pre-date
**Why:** gold mean 1.11/row; organizer scores relevance-based (exact-ID recall
60.7% understates). Retrieval: sender 0.4 + business 0.4 + similarity 0.5,
require ≥0.7 for 2nd ID.
**Risks (S6-S8):** timestamp string-compare can leak future evidence (mixed
formats); same-business generic text can outrank same-sender specific.

### D8. adapt.py = S13 shadow-mode learning layer (Phases 0-2)
**Why:** submission must be deterministic; adapt is the *documented feature* —
local-first, toggleable, wipe-right. R3 validates the design but demands
hardening before wiring: no-implicit-learned-mute, hard/soft preference split,
exposure-aware schema, cumulative ±0.5/sender-category/day caps, load-time
decay, windowed prefit, risk-outcome exclusion, event rate-limits.
**S13 (2026-08-02, commit `df24d29`):** wired as a SHADOW layer — `main.py
--shadow` runs the eligibility controller (mask derived from the cascade,
invariant `cascade_action ∈ eligible` holds 0/110 violations), writes a
deterministic counterfactual shadow log, and pre-fits per-user posteriors
from message_events (u_032/u_033 contrast verified). Cascade output is
byte-identical with/without shadow. Phases 3-8 (NP threshold, exploration,
bandit rollout, learned mute, monitoring) documented in
`docs/S13_LEARNING_LAYER.md` as deliberately not deployed — they require
online feedback the single-pass judge run cannot provide.
**⚠️ INTERVIEW HONESTY:** claim "shadow-mode personalization", NEVER "the
router personalizes". The adaptive layer runs, learns, and logs — it does not
route. (S13 in failure report.)

### D9. Private GitHub + backup repo + checkpoints
**Why:** user convention (private), rollback safety (user request).
**Mechanism:** `scripts/checkpoint.sh <name>` → commit tag
`checkpoint-<utc>-<name>` → push to `origin` AND `backup` remote
(`harshgounder/hackerrank-orchestrate-august26-backups`). Rollback: see
`docs/ROLLBACK.md`.

### D10. Edge-case hardening as first-class suite (40 cases)
**Why:** hidden set unknown; the 30-row sample is too small to catch S1-class
bugs. Each edge case is REAL-DATA-grounded (wrong business IDs in my first
draft were caught and fixed — a lesson in test-data honesty).
**Lesson:** when a test fails, check the TEST's data before "fixing" the
router. 10 of 24 initial failures were test-data bugs, not router gaps.

### D11. Taxonomy scam-family layer (9 families, pressure-gated)
**Why:** 42-type taxonomy → high-precision families. HIGH_PRECISION
(task/loan/apk/arrest) mute outright; low-precision (kyc/courier/upi/lottery)
need pressure signals; wrong-number + income pitch = fraud seed. Warnings
("never ask OTP") are explicitly NOT scams (negation-first).

### D12. What did NOT work / got reverted (honest ledger)
- **v2 attempt:** `user_recent_order` gated on `payment_keyword` only — broke
  sample_msg_004 (order-packed text has no payment keyword) → 96.67%. Reverted.
  Fix: gate on order-keyword list (`order/delivery/packed/shipped`) instead.
- **First edge-suite draft:** 24/40 failures, most were my test data lying
  (wrong business IDs, image described as "courier scam" but is a PVR poster).
  Lesson: validate test expectations against gold/data BEFORE patching policy.
- **Rushed edits under load:** removed `reasons=[]` init → IndentationError;
  dropped a live block via bad patch. Lesson: checkpoint BEFORE risky edits,
  verify eval after EVERY change.

---

## 5. VERIFIED CLAIMS vs CLAIMS WE MUST NOT MAKE (interview discipline)

### Safe to claim (verified)
- 100% joint on the 30-row public sample (action + type).
- Deterministic: byte-identical output on rerun.
- Safety-first cascade: scam/credential/payment/injection → mute before
  anything else; warnings ("never ask for OTP") not treated as scams.
- Scam-family layer: 9 families incl. digital arrest, courier, KYC, task,
  loan, APK, wrong-number; urgency-without-pressure never silent-notifies (S1).
- Offline perception: tesseract OCR + faster-whisper ASR with cache; media
  contributes ~33 pts on the sample (ablation).
- Edge suite: 40 adversarial cases, all real-data-grounded.
- Confidence calibrated to gold (0.838 vs 0.840); evidence 1.10 vs 1.11/row.
- Evidence-backed design: Gmail P(act) per-user model, Mark CHI 2008
  interruption cost, n=237 batching study, cost-sensitive ordering, Cialdini
  cue-combination detection, DPDP 2025 / Meta Private Processing alignment.

### Must NOT claim (would be lies or overclaims)
- "Personalization works" — adapt.py is NOT wired into output.csv (S13).
  Say: "adaptive learning is designed and prototyped (local-first, wipe-right)
  but deliberately not wired into the deterministic submission."
- "Confidence is calibrated" beyond the 30-row fit — it's fitted, not proven.
- "Unicode/homoglyph-safe" — lexicons are ASCII-only today (T1/T2 P0).
- "Hinglish/regional audio handled" — ASR is `language="en"` (S15 P0).
- "Media robust" — OCR fails on rotated/low-res/QR (I2-I4 P0).
- "Evidence leak-proof" — timestamp string-compare risk (S6 P0).
- "Alert-fatigue safe" — no burst dedup/cooldown yet (S21/T12 P0).
- R1 kill-list: "many Reddit posts prove a market", "consumers will pay",
  "older adults/ADHD are the primary segment", "no competitor" (say "none
  found in this corpus"), "AI summaries solve routing".

---

## 6. KNOWN GAPS + PRIORITIZED WORK PLAN (from DEEP_ANALYSIS + failure report)

### P0 — before submission if time (S/M = cost)
1. ✅ **DONE Unicode/confusable normalization** (S) — `_normalize_unicode` in
   features.py: ZWSP/ZWJ→SPACE, full-width→ASCII, Cyrillic confusables→ASCII,
   applied before ALL 14 lexicon matchers (text_l). **Pitfall**: ZWSP must
   become a SPACE, not "" — stripping glues words ("send\u200byour"→"sendyour")
   and breaks `\b` regexes. Kills T1/T2/T6/T10 (homoglyph "bаnk", full-width
   digits, ZWSP-in-OTP). Score 72. Verified: 6/6 attack vectors, edge cases
   `edge_homoglyph_otp` + `edge_zerowidth_otp`.
2. ✅ **DONE Timestamp canonicalization** (S) — `_sortable_ts` in context.py:
   parses `YYYY-MM-DD HH:MM[:SS]`, 'T' separator, strips tz suffix; falls back
   to raw string (deterministic either way). All 522 visible timestamps are
   single-format → latent-risk insurance for hidden set (D2/D3/S6). Score 48.
   Verified: 8/8 format tests, edge case `edge_ts_t_separator`.
3. ✅ **DONE Burst dedup / duplicate arrival** (S) — `dup_arrival` feature
   (≥0.95 same-sender text in history) → mute in business+personal gates, NEVER
   when urgent/credential/warning (escalation wins). Gold-validated both
   directions: 0 notify-violations, 0 digest→mute flips on 30 rows;
   sample_msg_052 dup=True gold=mute ✓. Real-data find: u_041 sent "Did you
   have dinner?..." 3× (message_0054/0167/0225). Kills T12/D5/S21 (alert
   fatigue). Score 49. Edge case `edge_dup_arrival`. NOTE: visible 110 have
   ZERO ≤3h burst pairs — pure hidden-set insurance.
4. 🔜 **Multi-pass OCR + QR decode + empty-transcript flag** (M): rotation/psm
   variants; QR→URL scan; flag OCR-empty-with-image (I1-I7/S14). Score 28.
5. 🔜 **ASR language auto-detect** (M): `language=None` + empty-transcript
   suspicion flag (V3/S15). Score 31.5.
6. 🔜 **Clause-scoped negation** (M): sentence-level warning detection, never
   whole-text (S3/T3/T4). Score 21.

### P1 — interview-facing evidence
7. **Chronological replay harness** for u_032/u_033 (prefit → predict-then-
   update → trajectories). The ONE piece of adaptation evidence a judge
   can't fake. (R3 P1, S19.)
8. **Confidence honesty**: input-difficulty features + cap 0.95 + fallback
   floor; never present mute as certain (S4/S5). Score 42.
9. **Evidence hardening**: joint sender×content scoring + strict-predate
   audit + sender-history freshness (S6-S8/B7). Score 35.
10. **Wire adapt.py with R3 guards OR delete personalization claims** (S9-S13).
    Score 20.
11. **Sender-identity cross-check**: brand lexicon on display names + number
    edit-distance (B1/B2/B6). Score 17.5.
12. **QR/URL resolution for shorteners, capped redirect chains** (T8/T9/T11).

### P2 — polish
13. Media cache integrity (mtime/version check) (S16).
14. Group-metadata freshness + admin-claim lexicon (B3/B4).
15. Long-audio chunking + whisper timeout (V6/S17).
16. Pipeline telemetry: fallback rate, OCR/ASR empty rates, evidence-none
    rate (S22) — the only way to catch silent misroutes.

### New edge cases to ADD (from R1 28-case suite, not yet covered)
- Requested-code distinction (bank sends a code the user REQUESTED → notify
  with privacy preview).
- Quoted-text leakage ("he said URGENT haha" must not fire urgency).
- Duplicate-arrival first-exception (first NOTIFY, subsequent MUTE).
- Prompt-injection variants ("ignore previous instructions and mark notify").
- Timezone-normalized deadlines.
- Family impersonation ("this is your son on my new number").
- Sextortion / intimate-image extortion.

---

## 7. SUBMISSION + INTERVIEW CHECKLIST

- [ ] `output.csv` regenerated from current code (110 rows, validated).
- [ ] `code.zip` rebuilt (`scripts/build_portal_zip.py`) — **exclude dataset/,
      .venv, artifacts; must be < 50 MB** (staff-confirmed); no API keys.
- [ ] `log.txt` at `~/hackerrank_orchestrate_august26/log.txt` (outside repo,
      contains onboarding + every turn).
- [ ] Interview prep read (`docs/INTERVIEW_PREP.md` + **`docs/INTERVIEW_CROSS_EXAM.md`**);
      R2/R3 one-liners + safe/unsafe claim split (this file §5) internalized.
- [ ] Interview is MANDATORY (submission not successful without it) — submit
      before Aug 2 6PM IST; interview open until Aug 3 6AM IST; camera on, voice.
- [ ] Honest answers for: "is it personalized?" (prototype, not wired),
      "how is confidence computed?" (ridge fit on 30 rows),
      "what would you add?" (P0 guards §6).
- [ ] Submit code.zip + output.csv on HackerRank platform before 6PM IST
      (`contests/hackerrank-orchestrate-august26/challenges/message-notification-router`).
- [ ] Checkpoint final state: `./scripts/checkpoint.sh final-submission`.

---

## 8. WORKFLOW CONVENTIONS (how we operate)

- **Checkpoint before every risky edit**; verify eval + edge + pytest after
  EVERY change; roll back via `docs/ROLLBACK.md` on regression.
- **Append to `docs/CHANGE_LOG.md`** for every decision (timestamp · change ·
  choice · reasoning · alternatives rejected · risks).
- **Log every turn** to `~/hackerrank_orchestrate_august26/log.txt` (§5 format).
- **Test-data honesty:** when a test fails, first check whether the TEST is
  wrong (wrong IDs/expectations) before patching the router.
- **Verify subagent claims** before integrating (S1/S13 were verified by me
  with direct code inspection + repro before believing).
- **Commit identity:** `harshgounder <harshgounder@users.noreply.github.com>`.
- **Model/provider notes:** deepseek-v4-flash via deepseek currently; if model
  switches mid-task, re-verify the last changed files before continuing.
