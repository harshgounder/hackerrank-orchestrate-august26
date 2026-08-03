# FEATURE & QUALITY MATRIX — OURS vs onelimestudio — 2026-08-03

Source: full read of their code (code/core/* + providers + evaluation report). OURS verified (79 tests pass, gold 30/30 re-run).
onelimestudio verdict: LLM-ENDPOINT (deepseek/gemini/openai providers), safety 1.000, chat #1 proxy (2404-line committed log).

| category | OURS (evidence) | onelimestudio (evidence) | winner |
|---|---|---|---|
| **decision architecture** | 5-level deterministic first-match cascade, safety-first, 0.70 floor — same output every run, no keys | LLM decides (giant system prompt w/ action rules + 3 worked examples + confidence bands) → deterministic 4-rule safety gate overrides; STOCHASTIC, needs API keys | **OURS** — deterministic per spec; theirs non-reproducible |
| **safety gate** | RISK-first cascade, clause-scoped negation P1-18, 24 scam families, 20+ injection patterns, URL whitelist, fraud taxonomy | 4 gate rules: injection-nullification (unless verified-biz/admin/opened+replied), scam-floor (unverified+domain-mismatch+credential), opt-out floor, muted-group | tie-ish — their injection-nullification w/ independent-signal check is genuinely smart; ours broader |
| **text robustness** | 4 variants: normalized / zero-width / punctuation-compact / LEET (explicit) | NONE — no normalization passes; LLM expected to handle obfuscation implicitly | **OURS** |
| **media** | media observations in context | media.py + media_caption passthrough to LLM (metadata-level, unverified depth) | tie (both shallow vs prism) |
| **context** | DND, business verified/domain/impersonation/account-age, group size/type, similarity-weighted history | recipient 30-day behavior (opened/replied/dismissed/reported), dismiss_rate, group admins/members, business risk tiers (young domain/account, high reports) | tie — good coverage both |
| **evidence** | prior-only, 0.4 threshold, max 2, lowest-id tiebreak | pre-filtered candidates + reactions (opened/replied) fed to LLM, LLM cites 1-2, gate uses evidence as independent signal | **them** (slightly) — reaction-aware candidates |
| **calibration** | ridge-fitted on 30 gold rows, cap 0.95, audit tests | prompt-guided band (0.75-0.92) — LLM self-assessed, NO statistics | **OURS** |
| **learning** | adapt.py per-user beliefs + shadow deterministic MLP | none | **OURS** |
| **testing** | **79 tests** / 11 files — VERIFIED pass | **ZERO test files** | **OURS** by a mile |
| **validation** | exact schema, coverage, allowed values, evidence hygiene, atomic write | schema.py + structured JSON parsing; gate after validation (fails-hard unverified) | **OURS** |
| **docs/packaging** | custom README + exhaustive docs/scouting | UNMODIFIED starter README, requirements.txt, .env.example, INTERVIEW_PREP.md, honest evaluation_report.md | tie-ish — their eval report is genuinely good |
| **offline reproducibility** | fully offline, deterministic, no keys | needs deepseek/gemini/openai keys; judge cannot re-run → code-zip eval fails | **OURS** — structural |
| **measured output** | safety 1.000 (verified), gold sample 30/30 joint cost 0.0 (RE-RUN) | safety 1.000 (measured); self-report 29/30 action + 25/30 type = 83% joint (NOT re-verifiable w/o keys) | **OURS** — verified vs self-reported |

## SCORES (0-5)
| | OURS | onelimestudio |
|---|---|---|
| architecture | 5 | 3.5 |
| safety | 5 | 4 |
| text robustness | 5 | 2 |
| media | 2.5 | 3 |
| context | 4.5 | 4 |
| evidence | 3.5 | 4 |
| calibration | 5 | 2 |
| learning | 4.5 | 1 |
| testing | 5 | 0 |
| validation | 5 | 3.5 |
| docs/packaging | 3.5 | 3.5 |
| reproducibility | 5 | 0 |
| **TOTAL /60** | **54** | **30.5** |

## HONEST VERDICT
- **onelimestudio is the best of the LLM class** — the hybrid "LLM decides + deterministic gate overrides" is sound design, their system prompt has genuinely good domain reasoning (first-contact→digest, fast-engagement≠notify, trust+urgency combos), and their evaluation report is honest and detailed (they measured Jaccard evidence relevance + reason groundedness).
- Their output.csv measured **safety 1.000** — the gate works. They're a legit threat on the OUTPUT eval (30%).
- But structurally: **zero tests, no calibration, stochastic + key-dependent (judge can't reproduce), starter README** — the code-zip eval (30%) and AI-Fluency rubric punish exactly these.
- Their self-reported 83% joint on the sample vs our VERIFIED 100% — if their report is accurate, we also beat them on measured correctness.
- Rank vs the field: **OURS 54 ≥ prism 49.5 >> onelimestudio 30.5** — prism is the real rival; onelimestudio is the LLM class's best but structurally capped.
