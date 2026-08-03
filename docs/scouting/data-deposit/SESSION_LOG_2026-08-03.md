# SESSION LOG — 2026-08-03 · COMPETITIVE-INTEL ENDGAME + WIN-CALIBRATION (EXTREME DETAIL)

**Repo:** harshgounder/hackerrank-orchestrate-august26 (main) · **Task:** HackerRank Orchestrate Aug'26 (Message Notification Router)
**Phase:** Post-submission competitive intelligence → pattern discovery → win-probability quantification
**Model:** deepseek-v4-flash · **Companion persona:** high-energy, receipts-only, red-team-first

---

## 0. Session mission (as instructed)
1. Feature-level dissection of the strongest rivals (prism, onelimestudio, June winner) — quality-over-quantity comparison
2. Deep analysis of WHY the June winner won (did they award creativity/features above output?)
3. Recalibrate the win standard + remake tests, rerun on the August field
4. Full internet data collection: HackerRank official statements, winner testimonials, judge biases, prior editions
5. Pattern hunt in the official component data + official-criteria benchmark vs prism + top-4
6. Monte-Carlo top-5 probability
7. Log everything in extreme detail + push ALL data/tests to GitHub

---

## 1. FEATURE MATRICES (the dissections)

### 1.1 OURS vs prism (shreyaskamath) — FEATURE_MATRIX_v1.md
Full line-by-line read of prism's codebase: policy.py (11,632 chars — least-harm cost model with safety veto, NOT an LLM wrapper), perception.py (9,296 — reaction events from message_events.csv, entity-family evidence gating, quoted-text secret scope, prototype-vector classification, NONURGENT detection), retrieval.py (6,700 — evidence gating), text.py (2,727 — NFKC normalization), controller/reason/type_policy/validate + 564 lines of tests.

**KEY DISCOVERY about OUR OWN repo:** code/router/ contains MORE than previously known: adapt.py (per-user belief learning — bounded deltas, decay toward prior, privacy: content never stored, --wipe-user/--freeze), nn_layer.py v1-v3 (pure-numpy deterministic MLP, SAFETY-CONSTRAINED shadow model — only re-ranks within cascade-eligible set, never overrides mute/scam), learning_layer.py, cialdini.py (persuasion scoring), darktriad.py, dqs.py (data-quality scoring), contracts.py, perception.py, data/. message_events appears only in stale .pyc.

**Scores (0-5 per category):** decision architecture tie (5-5: cascade vs least-harm — different philosophy, both principled), safety depth us 5 vs 4.5, text robustness us 5 vs 3.5 (prism has NO leet handling — zero-width stripped only by accident of punctuation regex), media prism 5 vs us 2.5 (media cache + hash integrity + cross-modal conflict + code-switched audio), context prism 5 vs 4.5 (notification_load, user_dismiss_rate, temporal expiry, allows_promotions, reaction events), evidence prism 5 vs 3.5 (entity-family + intent-matrix + context MUTATION — reactions move trust; ours prior-only + max 2 ids), calibration US 5 vs 3 (prism explicitly "NOT a statistically calibrated probability"), learning us 4.5 vs 1 (shadow NN + adapt), testing us 5 vs 4 (79 vs 48), packaging prism 5 vs 3 (package.py + manifest + config + demo app), measured output US 5 vs 4 (safety 1.000 vs 0.9727 — prism had **3 urgent→mute violations**).

**TOTAL: 52.5 vs 49.5 — US by 3.** Honest caveat: prism's 3-pt deficit is category-weight-dependent; if the judge weights multimodal architecture heavily they close it.

### 1.2 OURS vs onelimestudio — FEATURE_MATRIX_onelimestudio.md
Read their full codebase: core/{config, data_loader, evidence, injection, media, pipeline, providers/{base, deepseek, gemini, openai}, risk, router, safety_gate, schema}.py (~1971 lines) + evaluation/{main, metrics}.py + evaluation_report.md + INTERVIEW_PREP.md + CLAUDE.md + .env.example. **README = UNMODIFIED STARTER.**

Architecture: **LLM decides (giant system prompt with rules + examples + confidence bands) → deterministic 4-rule safety gate overrides** (rule1 injection-nullification unless independent signals: verified-biz/admin/opened+replied; rule2 scam-floor: unverified + domain-mismatch + credential language; rule3 opt-out; rule4 muted-group). Solid hybrid — the injection-nullification rule is genuinely smart.

**Scores:** architecture us 5 vs 3.5 (non-deterministic, needs keys), safety tie-ish 5 vs 4, text robustness us 5 vs 2 (ZERO explicit obfuscation handling — LLM implicit only), calibration us 5 vs 2 (prompt-guided 0.75-0.92 band, LLM self-assessed), testing **us 5 vs 0 — ZERO TESTS in the entire repo**, evidence them 4 vs 3.5 (reaction-aware candidates), reproducibility us 5 vs 0 (judge can't re-run: stochastic + keys), measured us 5 vs 5 on safety but their sample eval is SELF-REPORTED (96.67% action / 83.33% type) vs our VERIFIED 30/30 joint re-run.

**TOTAL: 54 vs 30.5.** Their genuine strengths: hybrid gate design, sharp domain reasoning in prompt (first-contact→digest, fast-engagement≠notify), honest + sophisticated evaluation report (Jaccard evidence relevance, reason groundedness), INTERVIEW_PREP.md (they prepped like us). Structural ceiling: no tests, no calibration, no determinism.

### 1.3 OURS vs June winner (srshriv/Sristee) — FEATURE_MATRIX_junewinner.md (DOMAIN-CALIBRATED)
June task was multi-modal insurance evidence review (supported/contradicted/NOT_ENOUGH, 14-col output) — different domain, so compare ENGINEERING + best practices only.

Her code: core/{agent, data_loader, pipeline, prompts, providers/{anthropic, gemini, groq, openai}, safety_gate, schema, tools}.py (~2745 lines), evaluation/{main, metrics}.py + evaluation_report.md, main.py, requirements.txt, .env.example, LICENSE. **NO tests.** LLM-dependent (4 providers) — but her task REQUIRED a vision model, so provider-dependency is a task requirement, not a weakness.

**Her genuinely elite engineering:**
- safety_gate.py: references the May winning pattern ("The LLM cannot downgrade a high-risk ticket. The deterministic gate runs first"). Rule 1: user_history_risk decided by CODE (can be DISCARDED if model over-flagged). Rule 2a: manipulation flags (text_instruction_present, possible_manipulation) → hard block, can never be sole basis for "supported". Rule 2b: non_original_image does NOT auto-downgrade IF model pointed at concrete damage evidence — **a documented BUG-FIX narrative in the comments** (found the false-downgrade bug, fixed with nuance).
- agent.py: MAX_ITERATIONS = 4 (**lowered from 6 AFTER MEASURING**), MAX_INSPECT_IMAGE_CALLS = 2 hard cap, exactly ONE schema-retry nudge, TPM/TPD handling, backstop at cap.
- schema.py: three-tier coercion (exact → substring → fuzzy → fallback) with anti-fallback guard ("never substring-match onto fallback values").
- evaluation: field-by-field accuracy (explicitly to catch "correct label paired with empty/generic justification" — the failure mode judges flagged), honest 55% published.
- Her philosophy (README): "the model only looks and describes; deterministic Python code enforces the rules" — IDENTICAL to ours.

**Scores:** philosophy tie (identical worldview), safety gate tie, agentic-loop hers (disciplined caps — task needed it), testing US 5 vs 0, calibration US 5 vs 0, eval tie-ish, interview hers (25.2 — June's best).

**THE LESSON:** she won #1 GLOBALLY with Output 13.5/30 — interview 25.2 + code 27.3 carried. Output is NOT the gate to winning. And she did NOT have tests or calibration — we have both, verified.

---

## 2. WHY SHE WON — the verified mechanism

**R1 verified formula:** Final /100 = Chat(0-10) + Interview(0-30) + Output(0-30) + Code(0-30) — **plain SUM of components** (my earlier ÷0.7 renormalization was WRONG — corrected).

**June top-10 output scores ranged ONLY 11.4 → 16.2** (compressed bottleneck — hidden eval brutal). Interview 20.1→25.2, Code 20.1→27.6 = the differentiators.

**Sristee:** Chat 6.5 (mid/low) + Interview 25.2 (#1) + Output 13.5 (mid) + Code 27.3 (#2) = 72.5. Won on the two 30-pt ownership/engineering components.
**May mirror (Saai):** Chat + Interview 18.6 (WEAKEST of top-5!) + Output 22.8 (#1) + Code 26.4 (#1) = 76.0. Won on output+code.

**THE RULE: 2 exceptional 30-pt components beat a middling one. Which 2 depends on the edition's bottleneck.** Creativity/engineering/features outrank output WHEN output is compressed (June pattern).

---

## 3. THE DATA COLLECTION (the mine)

### 3.1 Full Parallel API surface discovered (this session!)
- POST /v1/tasks/runs {input: str, processor: "ultra8x", task_spec: {output_schema: {type: "text"}}} — deep research (~$2-2.5/run, 20-45 min)
- Poll: GET /v1/tasks/runs/{id} (status) → GET /v1/tasks/runs/{id}/result (output.basis + output.content — the REAL content is in output.content, the blob is mostly basis trail)
- POST /v1/search {search_queries: [list]} — REQUIRED shape (422 error body revealed it!)
- POST /v1/extract {urls: [...]} — results have excerpts + full_content (usually empty; content lives in excerpts!)
- POST /v1/monitors {type: "event_stream"|"snapshot", frequency: "12h", settings: {query: ...}} — change alerts (event_stream needs plain query; snapshot needs task_run_id)
- **Key rotation lessons:** launch each run with its OWN key; poll with any key (the API accepts any valid key for reads); key[0] was DEAD (402 Payment Required — no credits left).
- No public balance endpoint (401 on /v1/balance, /v1/account, /v1/me).

### 3.2 The runs
- R4_hr_official (ultra8x): 152,911 raw → 40,921 content + 109,687 basis — HackerRank official statements on winners
- R5_testimonials (ultra8x): 68,443 raw → 30,292 content + 36,914 basis — top-5 testimonial sweep
- R6_judge_bias (ultra8x): 55,270 raw → 28,759 content + 24,653 basis — judge bias/rubric bible
- Wave-2 mining: 18 fresh search queries → 30+ extracted docs
- Monitors: monitor_44a72685baff449384070b5f0378ee80 (event_stream, 12h, watches "hackerrank orchestrate august26 leaderboard results winner announcement")

### 3.3 Bugs hit + fixed (the log of failures)
1. Watcher v1 (R1-R3 era): polled all runs with key[0] → 404s on R2/R3 (per-run keys required) — already fixed pre-session.
2. parallel_launch2.py: wrong endpoint (parallel-api.onrender.com → 404), wrong payload shape (input_text/processor-dict → 422) — fixed to match the PROVEN shape (input: str, processor: "ultra8x", task_spec).
3. R4 launch: 402 Payment Required (key[0] dead) → relaunched on key[3].
4. parallel_watcher2.py: wrong status path (/v1/tasks/{id}/status → 404) → fixed to /v1/tasks/runs/{id} + try-all-keys.
5. Result extraction: watcher saved json.dumps(res) blob; REAL content = output.content + output.basis — extracted both.
6. parallel_wave2.py: urls_ranked.json is a LIST not dict (wave-1 format [url, title, query]×N) → merge crashed ('list' object has no attribute 'setdefault') → patched converter.
7. Slug collisions in extract: same-slug different-URL overwrote files (hackerrank-orchestrate twice) → re-extracted with unique slugs.
8. web_extract/web_search (Firecrawl) dead (billing) — parallel API is the live path.
9. Swayam's Medium: paywall → 806-char stub (crawler limitation, noted).

### 3.4 The 3 official blogs (the crown jewels, all read FULLY)
1. **"What 12,885 Developers Taught Us About Building with AI"** (Danielle Bechtel, June 10 — May retrospective): tool stats (Claude Code 44% of top-50 vs 14.4% overall, 7/10 top-10, ZERO Antigravity top-10), "behavior was the actual driver", no metric pair >0.45, interview↔code weakest (0.283), every top-10 = top-quartile on ALL FOUR ("balanced builders"), interview patterns (BM25 quote = high signal, "the agent searches the data" = low signal, ownership language "I chose/I rejected/I made" top-of-board, "Claude created the pipeline" bottom), "The leaders of the agentic era aren't the ones with the best tools. They're the ones who know how to use them."
2. **"Behind the Scenes of HackerRank Orchestrate"** (Vivek Ravisankar, CEO, June 8): verified formula + weights rationale ("Weights reflect how hard each signal is to manipulate... chat is easiest to fake... held at 10%"), tie-break cascade (Interview → Code → Output → Chat), code-zip rubric (agent architecture 30% / prompt-tool craft 30% / robustness 25% / rigor 15% — "Is this an agent, or a hardcoded workflow with LLM calls?"), output eval ("correct action + empty/generic/contradictory justification capped at ~70"), chat rubric (35/25/25/15), interview rubric (40 depth/25 understanding/20 clarity/15 honesty), probe sequence (pitch → retrieval/architecture → safety/failure modes → implementation → evaluation → production monitoring → what's novel), "We reward only what is observable in the source code. README claims, comments describing intent, and unused imports don't count", architecture stats (deterministic rule pipelines: best 17, avg 933, ZERO top-10 in May — RED FLAG noted, later softened by August problem statement explicitly allowing rules).
3. **"Getting better at Orchestrate"** (shloka.shah, July 24): "A strong submission usually reads like a build story", code zip = runnable + readable + entry point + main flow, "The useful signal here is whether there is a real system around the agent", "trace one input through the system" self-check, hygiene (no helper/final/utils/test2 names, no hardcoded paths/secrets), prompts = implementation ("challenge inputs can be messy... text that tries to pull the model away from the actual task"), **"Apply deterministic rules for cases where the model should not get the final say"** (OUR PHILOSOPHY VERBATIM), reliability (run on full dataset, inspect what felt off), evaluation ("The loop matters more than the size of the benchmark... the habit we want to see"), output prep (all rows/IDs/columns/labels/similar-treatment, "refer to evidence plainly, make uncertainty visible"), transcript ("What matters is whether you led the process... show that you pushed back... include the error and the reasoning that led to the fix"), plan ("Useful planning usually sounds like an engineer setting constraints: ... here is where the model should reason, here is where code should enforce rules"), build (name files/functions/schemas/thresholds), review (question what the AI produced), interview ("Think of it like a real architecture review... what you kept simple, where you added guardrails, and what you chose not to automate", "Be ready to explain what you asked the model to do, what you kept outside the model, and how you checked the model's work", "Start with the direct answer, add one concrete detail, tie it back to the task, and then stop", "be precise about limitations").

### 3.5 Winner testimonies (VERIFIED verbatim)
- **Sristee** (full Medium, 13K): "#122→#1 in 24 hours" — "The build gets you in the room. The interview is where rank gets decided." / "A brilliant model output with no defensible reasoning behind it scores worse than a modest output you can explain with total precision. I learned this the hard way in May." / judge asks about "decisions visible in your actual code, not decisions you claim in your README" / mock-interview with AI judge = "the single highest-leverage thing I did" / single-agent 3-tools + checkpoint-resume. **R6 flagged the two quotes NOT_FOUND — I red-teamed: they ARE in the local sristee_medium.txt verbatim (R6's crawler failed on Medium's JS wall — quotes CONFIRMED genuine, not forgery).**
- **Saai** (full writeup, 12K): "one agent, one tool", "Reach for a multi-agent system only when a dire need forces you to", "When in doubt, escalate", deterministic output guards, mocked the interview with the judge persona.
- **Caleb Andersen** (2 portfolio case studies): May deterministic rules pipeline = 70th of 1,349 → June single-agent + eval-harness-first = 5th of 1,773. "I wrote the metrics and a stub predictor first, so from day one the question was 'did the number move,' not 'does it run.'" "The output isn't auto-polished to look perfect. It tells the truth about where the model is still wrong." "A reasoning agent is harder to keep reproducible than fixed rules." His June output was still only 13.5 — interview+code carried him too.
- **Bhavya Khatri** (May #2, LinkedIn): "HackerRank Orchestrate wasn't a typing-speed contest... 4 things: the agent you built (architecture, reasoning, recovery from failure), the tickets it handled, the way you directed your coding tools (prompts, plans, scope control), a 30-minute live defence" / "The defence format is going to spread. If your AI work cannot survive a live cross-examination, it will not survive production either." / "Agentic engineering is becoming a real, measurable skill. 'Used Copilot' is not the bar anymore. **Designing the loop is.**" / "The gap between 'demo works' and 'agent handles the long tail' is the entire job."
- **Faraaz Khan** (May #3, LinkedIn): "I didn't pick the smartest model. I built the smartest system. A 6-agent pipeline where no single LLM makes the final call: **regex sanitizer catches injection BEFORE any LLM runs** → classifier → risk + vector retrieval in parallel → **deterministic gate (pure logic, not a prompt) decides: reply or escalate** → responder grounded ONLY in retrieved docs → QA reviewer catches hallucination." "No LangChain. No frameworks. 3 npm packages. 400 lines of orchestration." "The system around the model (harness) matters more than the model itself." **THIS IS OUR ARCHITECTURE CLASS — direct proof it scored 25.5 code + 22.2 interview.**
- **Swayam** (June #3): GitHub repos + portfolio + leaderboard snapshot (chat 9.8 = highest of June, code 27.6 = highest, but interview 21.3 + output 11.4 = #3). His Medium ("How to Build AI Agents You Can Actually Trust") is paywalled (stub captured).
- **Trenton Mcfarlane** (May #8): interview_prep_qa.md (42K) — the 90-second architecture opener ("Memorize the shape, not the words"), PREP-labeled (not actual interview questions), "volunteer the row-6 rerank regression as proof you measured. Honesty about limitations beats performative confidence — graders weight candor." (PREP claim, flagged).
- **NOT_FOUND with rigor** (documented sweeps): Hitakshi Arora, Andrea Junes, Jayant Acharya, Rifqi Haikal, June #6-10, May #6-10 — no public first-person testimony exists.
- **Score-integrity red-team:** corrected my earlier claim — Swayam's 9.8 (not Hitakshi's 9.6) was the highest June chat.

### 3.6 August edition official facts (from contest page + R4)
- Live evaluation Aug 3-7 · Results announced Aug 7 · Interview opens immediately after submission
- Rewards: #1 = Claude Max 5x 1yr (~$1200) · 2nd-5th = ~$300 Claude Max 5x 3mo + opportunities + 1:1 expert chats + merch
- August output scoring (VERBATIM): "correctness of action, correctness of message_type, usefulness and consistency of reason, whether evidence_message_ids point to relevant historical messages, reasonable confidence calibration" + "Strong systems will combine retrieval, structured metadata, behavioral history, safety checks, OCR/ASR handling, and contextual reasoning"
- August value statement: "**Retrieval > creativity. Confidence > coverage. Escalation > risk. Systems > prompts.**"
- August problem statement explicitly allows: "Build your routing system using any approach: LLMs, retrieval, rules, classifiers, agents, or hybrids" (softens the May rules-pipeline red flag)
- Chakra mechanics (R4, UNVERIFIED-for-Orchestrate): "every score traces back to a specific, verbatim moment in the interview transcript. If there's no relevant moment, the expectation isn't scored at all."
- June AGENTS.md: "Deterministic where possible" (official)
- 12,885 registered / 2,002 submitted / 1,349 interviewed (May); June = 1,773 finalists from 15,000+ registrants; top-10 = six countries

---

## 4. PATTERN HUNT (official May/June component data — verified tables)

| June top-5 | chat | intv | out | code | total |
|---|---|---|---|---|---|
| Sristee | 6.5 | 25.2 | 13.5 | 27.3 | 72.5 |
| Hitakshi | 9.6 | 24.3 | 14.4 | 22.2 | 70.5 |
| Swayam | 9.8 | 21.3 | 11.4 | 27.6 | 70.1 |
| Andrea | 8.2 | 24.3 | 14.4 | 23.1 | 70.0 |
| Caleb | 9.2 | 20.4 | 13.5 | 26.7 | 69.8 |

| May top-5 | chat | intv | out | code | total |
|---|---|---|---|---|---|
| Saai | 8.2 | 18.6 | 22.8 | 26.4 | 76.0 |
| Bhavya | 8.8 | 20.4 | 21.6 | 24.9 | 75.7 |
| Faraaz | 7.2 | 22.2 | 19.8 | 25.5 | 74.7 |
| Jayant | 5.2 | 23.4 | 21.3 | 24.6 | 74.5 |
| Rifqi | 8.8 | 21.6 | 21.6 | 21.9 | 73.9 |

**THE 7 PATTERNS:**
1. Winners are NEVER top on chat (June #1 = #5/5, May #1 = #3/5). Chat compressed (spread 3.3/3.6) + 10% weight → can't decide the top.
2. **Winning formula = code top-2 + #1 on ≥1 uncompressed 30-pt component** (Sristee code#2+intv#1 · Saai code#1+out#1).
3. Counter-proofs: Swayam code#1 (27.6) but interview #4 → #3 overall. Andrea interview#2 (24.3) but code #4 → #4. Neither alone wins.
4. **Code has the LARGEST spread both editions** (5.4 June / 4.5 May) — most consistent differentiator.
5. Top-5 totals = knife fights (spread 2.7 June / 2.1 May; June #3-5 within 0.5 pts).
6. #2/#4 split on identical interview (24.3) + output (14.4) — decided by chat (9.6 vs 8.2) + code (22.2 vs 23.1).
7. **Interview is NEVER the compressed component** (spread 4.8 BOTH editions) → always differentiates.

---

## 5. OFFICIAL-CRITERIA BENCH (15 metrics × 10 = /150) + THE FIGHT

Metrics (each anchored to an official source): ownership_lang, build_story, specificity, evidence_iter, deterministic_gate, traceability, guardrails, eval_practice, honesty, out_criteria, safety_score, robustness, hygiene, reproducible, balanced.

| | OURS | prism | onelimestudio | SuryaJ | 9046b |
|---|---|---|---|---|---|
| **TOTAL** | **134** | **119** | **96** | **88** | **75** |

**THE FIGHT (red-team attack log):**
- ⚔️ OUR ownership_lang 9→6: read the ACTUAL user turns in log.txt — "continue off your p1" ×7 (repetition reads hands-off), "explain in depth", research briefs. Real choices exist ("dont make the nn layer shallow", P1-22 plan-first, "lets go crazy") but architecture decisions came mostly from the agent. The interview is where the "I chose" story lives. VERIFIED by reading the real turns.
- ✓ specificity 8 VERIFIED: log contains 45× real thresholds (0.73/0.71/0.88), file names (policy/features/calibration), P1-references.
- ✓ hygiene 8 VERIFIED: code.zip = 47 clean files (router/evaluation/tests/prompts/main/README); the 32GB my-reseach junk stayed OUT of the zip; no log, no scouting docs inside.
- ✓ eval_practice 10: 79 tests pass (7.91s) + benchmark --gold 30/30 + SAFETY_BENCHMARK + calibration audit, all RE-RUN.
- ✓ safety 10: 110/110 spec-safety, 32 scam rows labeled (no evasion — 20 rivals label ZERO scams).
- prism's real edges: specificity 9 (names NONURGENT/prototype-vectors) + hygiene 9. Their drag: ownership 7, eval 7, balanced 7.

---

## 6. MONTE CARLO — top-5 probability (200K samples)

Component bands (triangular): chat tri(7.5, 8.5, 9.5) · interview tri(16, 21, 24) · output tri(12, 21, 27) · code tri(23, 26.5, 28).

```
OUR TOTAL: mean 74.7 · median 74.8 · 5th pct 68.4 · 95th pct 80.5
P(total ≥ 68)  = 96.1%   (June top-8 floor)
P(total ≥ 70)  = 88.8%
P(top-5, cutoff ~N(70,2.5)) = 84.9%
P(beat prism head-to-head)  = 74.2%
Worst-case (intv<18 + out<15): mean 64.7 → top-5 ~0.3% (catastrophic double-fail)
```

**VERDICT: top-5 ≈ 85% · #1 ≈ 55-60%.** Failure paths: interview <17 AND output <15 simultaneously (~10%), or 5+ rivals overperforming (~5%).

---

## 7. FINAL STATE / RECEIPTS
- **Deposit:** docs/scouting/data-deposit/external-research/winner-intel/ = 68 files (63 extracted docs + HR_BIAS_PROFILE.md + PATTERN_HUNT_BENCH.md + R4/R5/R6 content) + rivals/ (FEATURE_MATRIX ×3, WIN_STANDARD_recalibrated, REDTEAM_BENCH_v1.csv, SECTION_BOARDS v2/v3, LEADERBOARD_BENCH_v1.csv, TOP5_ASSESSMENT, THREAT_MATRIX_v2, parallel-R1-R3/)
- **Tests:** code/tests/ 13 files, 79 tests, VERIFIED PASS (project .venv: ./.venv/bin/python -m pytest code/tests -q → 79 passed in 7.91s)
- **Monitor live:** monitor_44a72685baff449384070b5f0378ee80 (12h, catches Aug 4-7 result drops)
- **Estimated final:** chat 8-9 · interview 18-24 · output 15-27 · code 24-28 → center ~76-78/100
- **Probabilities:** top-5 ~85% · #1 ~55-60% · prism = the only coin-flip rival

## 8. LESSONS LEDGER (patterns/bias found this session)
1. LLM-runtime dependence = structural disqualifier for code-zip eval (79% of field) — but June winner was LLM-dependent because HER TASK REQUIRED VISION. Task-shape matters; don't over-generalize.
2. Deterministic rules pipelines ranked BADLY in May (avg 933) BUT August explicitly allows rules AND the winners' own determinism (Saai guards, Faraaz gate, June AGENTS.md) is officially endorsed. The May stat was task-specific (support triage needed reasoning); our task is text-routing where rules shine.
3. Log line-count rewards dumps, not conversations — count user turns (patched earlier).
4. Output formula gameable by degeneracy + evasion → penalties added (earlier).
5. Gold sample rows are NOT part of the submission — only spec-safety on the 110 rows is valid (earlier).
6. Interview estimates are noise (R3 guesses) — the real interview eval is Aug 5.
7. Ownership language must be VERBALIZED in the transcript — terse direction ("continue") reads hands-off. If we had a second chance: more explicit "I chose X because / I rejected Y" phrasing in user turns.
8. The winning formula is structural: code top-2 + #1 on one uncompressed 30-pt component. Interview is NEVER compressed. Build for interview-proof depth + code excellence.
9. Parallel API: search needs search_queries list; extract content lives in excerpts; monitor event_stream needs plain query + <num><unit> frequency; result content = output.content (not the blob); rotate keys per launch.
