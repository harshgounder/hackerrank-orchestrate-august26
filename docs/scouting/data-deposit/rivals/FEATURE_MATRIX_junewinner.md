# ENGINEERING MATRIX — OURS vs JUNE WINNER (srshriv/Sristee) — 2026-08-03

⚠️ **DOMAIN CAVEAT**: June task = multi-modal insurance evidence review (images + claim conversations + rulebook → supported/contradicted/not_enough_information, 14-col output). Aug task = WhatsApp text routing (notify/digest/mute). Features compared = ENGINEERING + BEST PRACTICES, domain-adapted. Winner facts (R1-verified): final 72.5/100 = Chat 6.5 + Interview 25.2 + Output 13.5 + Code 27.3.

| category | OURS (evidence) | June winner (evidence) | winner |
|---|---|---|---|
| **philosophy** | deterministic cascade; safety always overrides engagement | "the model only looks and describes; deterministic Python code enforces the rules" — deterministic gate AFTER LLM verdict | **tie** — identical worldview, both safety-first |
| **safety gate** | RISK-first 5-level, clause-scoped negation P1-18, 24 scam families, leet/zero-width | hard-block manipulation flags (can never support a claim), user-history-risk decided by CODE (not model guess, and over-flags DISCARDED), non_original_image nuanced rule w/ documented bug-fix narrative | **tie** — both excellent; theirs has a real bug-fix story, ours has negation depth |
| **determinism** | fully deterministic, offline, ZERO keys | LLM-dependent by task requirement (vision needs a model), but loop is bounded + deterministic caps | **OURS** (but not a fair knock — her task REQUIRED vision) |
| **agentic loop** | n/a — single-pass cascade (task didn't need tools) | bounded tool loop: MAX_ITERATIONS=4 (lowered from 6 AFTER MEASURING), MAX_INSPECT=2/claim, ONE schema-retry nudge, TPM/TPD handling, backstop at cap | **her** — genuinely disciplined agent engineering (code-zip gold) |
| **schema/output** | exact 6-col contract, coverage, allowed values, evidence hygiene, ATOMIC write | three-tier coercion (exact→substring→fuzzy→fallback) with anti-fallback-substring guard; field-level validation | **tie** — both excellent, different designs |
| **calibration** | ridge-fitted statistical on gold, cap 0.95, audit tests | none visible | **OURS** |
| **testing** | **79 tests / 11 files — VERIFIED pass** (adversarial/fuzz/stress/property/mutation) | **ZERO tests** | **OURS** by a mile |
| **evaluation practice** | SAFETY_BENCHMARK suite, calibration audit, replay harness | field-by-field accuracy (NOT blended — explicitly to catch "correct label + empty justification" failure mode judges flagged last cycle), Jaccard risk-flags, 100% justification-grounded, honest 55% published | **tie-ish** — her field-level reasoning is sharp; our suite is broader |
| **learning** | adapt.py per-user beliefs + shadow deterministic MLP | none | **OURS** |
| **docs** | exhaustive scouting + judge recon + custom README | elite README (design rationale, May-winner pattern referenced), LICENSE, leaderboard.png | **tie** |
| **interview (her verified win)** | our interview: depth praised, policy.py wobble, ~est 20.5/30 | **25.2/30 — June's best interview score**; she communicated architecture + bug-fix story | **her** — the 40%-depth rubric rewards exactly her narrative style |
| **measured output** | safety 1.000 (verified), gold 30/30 joint cost 0.0 (re-run) | self-measured 55% field accuracy (vision task, much harder); June hidden output 13.5/30 | **OURS** (different task; hers was objectively harder) |

## SCORES (0-5, engineering/best-practice only, domain-adapted)
| | OURS | June winner |
|---|---|---|
| philosophy | 5 | 5 |
| safety gate | 5 | 5 |
| agentic loop discipline | 3 (n/a) | 5 |
| schema/validation | 5 | 5 |
| calibration | 5 | 2 |
| testing | 5 | 0 |
| eval practice | 5 | 4.5 |
| learning | 4.5 | 1 |
| docs | 4.5 | 4.5 |
| determinism | 5 | 3 (task-required) |
| **TOTAL /50** | **47** | **35** |

## THE LESSON (why this matters for us)
- **She won #1 globally with Output 13.5/30.** Her formula: Interview 25.2 + Code 27.3 carried. The output component is NOT the gate to winning — interview + code are.
- Her code earned 27.3/30 and I can see exactly why: measured loop caps, one-nudge retry discipline, a safety gate with a documented bug-fix arc, field-level eval reasoning. She did the things the code-zip rubric (agent architecture 30% / prompt craft 30% / robustness 25% / rigor 15%) rewards.
- **What she does NOT have: tests (0), calibration (none). We have both, verified.** On engineering-best-practice we are at-or-above the June #1.
- **The variable we can't control now: interview.** Her 25.2 was the swing. Our est 20.5 with the policy.py wobble is the one component keeping us from her league — but her win also proves 13.5 output can't sink a strong code+interview combo.
- Calibration for our top-5 read: June top-5 spread was 68.4→72.5 (5.0 pts). August field structure (our data): 18 offline + 202 LLM = similar shape to June's (2,039 shipped). Our measured edges (verified tests, calibration, zero violations, offline) map EXACTLY to the code-zip rubric that gave her 27.3 — we should clear it if our code tells the same story.
