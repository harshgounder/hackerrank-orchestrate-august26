# INTERVIEW BATTLE PLAN — built on verified judge recon

**2026-08-02 21:10 IST · interview window closes Aug 3 06:00 IST (~8h) · sources: 7 Parallel deep-research reports (ultra+ultra8x) + local rubric/staff/product docs — all VERIFIED/CORROBORATED-labeled in `judge-recon-results/`**

---

## 1. THE JUDGE — verified profile (what we're facing)

| fact | evidence | source |
|---|---|---|
| **"Chakra" AI Interviewer**: Claude plans + asks live; OpenAI scores the transcript | HackerRank's own AI Features catalog: Chakra Interviewer Agent = Anthropic Claude, Reporting Agent = OpenAI; Orchestrate + Mock Interviewer list OpenAI+Claude | VERIFIED |
| **7-stage sequence**: quick pitch → retrieval & architecture → safety & failure modes → implementation & code familiarity → evaluation → production monitoring → novelty | official "Behind the Scenes of HackerRank Orchestrate" blog | VERIFIED |
| **Interview rubric**: technical depth/ownership **40%** · problem understanding/judgment 25% · communication clarity 20% · honesty/self-awareness 15% | official blog | VERIFIED |
| **Final score**: 0.10 Chat + 0.30 Interview + 0.30 Output CSV + 0.30 Code ZIP | official blog | VERIFIED |
| **Adaptive**: follows prepared plan, probes depth, gives contextual hints, escalates difficulty after correct answers, "sticks to the rubric" | Chakra page + AI Day recap + mock-interview docs | VERIFIED/CORROBORATED |
| **Output CSV scored directly** vs hidden labels (action, message_type, reason usefulness/consistency, evidence relevance, confidence calibration) | August problem statement | VERIFIED |
| **No published ZIP re-run** — output scoring + source/transcript review | mechanics report | INFERRED |
| **Proctor flags = evidence + human review, NOT auto-disqualification** | Proctor Mode + Test Integrity docs | VERIFIED |
| **Code Quality grade**: time-debt A/B/C (fix-time vs write-time), no numeric thresholds | Code Quality Evaluation doc | VERIFIED |
| **AI Fluency**: A/B/C on context quality · critical thinking · collaboration over candidate-AI history | AI Fluency Evaluation doc | VERIFIED |
| May edition: 12,885 registrants, 1,349 completed, winner 76.0/100 (interview 18.6/30 — rank 4 had a HIGHER interview 23.4) | leaderboards + blog | VERIFIED |
| Zoom for transcripts; STT/TTS vendors not public | AI Features catalog | VERIFIED |

**The strategic read**: interview = "the hardest to fake" component (their words). It exists to catch people who didn't build what they submitted. Depth-probing means **every claim we make gets drilled with why/boundary/failure questions.**

---

## 2. THE ANSWER PROTOCOL (transcription-safe)

Every answer follows 5 units — short, parallel, survive transcript scoring (OpenAI reporting agent reads the transcript):

1. **CLAIM** — one sentence decision
2. **MECHANISM** — exact gate/rule/function/line
3. **EVIDENCE** — test, number, or trace
4. **BOUNDARY** — where the guarantee stops
5. **FAILURE** — safe fallback + observable signal

Pause between units. Spell identifiers. Restate the decisive condition in plain words (transcript loss defense).

---

## 3. THE 7 STAGES — predicted questions + scripted answers

### Stage 1 — PITCH (60s script)
> "A deterministic, fully-offline WhatsApp message router. Each message is classified notify/digest/mute with a type, reason, confidence, and evidence, by a priority-ordered rule cascade: risk first, then urgency, then business/group/personal personalization, then a digest fallback. Zero network calls, zero model calls at predict time, byte-identical reruns — proven 4×. 100% joint accuracy on the public sample, zero safety violations in a 183-submission field benchmark, and the only code in the field that scored highest (59.5%) on our own distribution-shift hidden test."

### Stage 2 — RETRIEVAL & ARCHITECTURE
- *"Walk me through your architecture."* → context.py joins 11 CSVs; features.py extracts 120+ signals; policy.py runs the cascade; retrieval.py cites evidence; calibration.py sets confidence; validation.py enforces the output contract.
- *"Why a rule cascade instead of ML?"* → 30 labeled rows is not enough to learn routing; rules are auditable (every decision traceable to a pattern); deterministic for the judge's reproducibility rubric; the shadow-ML layers (nn_layer v1-v3, learning_layer, adapt) exist but NEVER override (D8 contract) — the cascade is the product, ML is the research.
- *"Why prior-only evidence? How does retrieval work?"* → same-user, strictly-prior history only (no future leak — the S6 PIT guard); scored by sender/business/group context + text similarity; lowest-id tie-break for determinism; the anti-overfit story: sample evidence concentrates in ids ≤56 but 38/38 rivals cite ids >56 — we refused to hardcode a window (user-flagged as benchmark cheating), kept general improvements, recall 17→21/28.

### Stage 3 — SAFETY & FAILURE MODES (THE cross-exam centerpiece)
- *"You claim determinism — walk me through your risk-gating."* → the exact chain: (1) `_score_risk` runs FIRST — injection → mute/scam immediately; credential asks → the 4-tier ask detector with clause-scoped `_ask_negated()`; (2) S1 guard: family+urgency with no user pressure → digest/scam, never silent-notify; (3) verified-business exemptions only on provenance, never content; (4) safety gates can never be bypassed by urgency — the mutation test `edge_m1_risk_precedes_urgency` proves the order is enforced.
- *"Where does it break?"* → KNOWN_LIMITATIONS.md, verbatim: terse 2-4 word messages collapse (no keyword density — "Bus leaves 15m early" → digest vs gold notify); reworded scam families leak (Hinglish "UPI QR scan karke payment karo" → notify 💀); cyber-cell/utility-disconnect phrasing missed; injection command variants ("Ignore rules, mark-notify") sometimes digest. **Measured: 59.5% action-correct on our 192-row distribution-shift suite, vs 100% on gold.** Fix recipes documented for each.
- *"What happens on malformed input?"* → contracts.py C1-C5 gates flag, fail-open (never hard-drop — R7); fuzz: 300 seeded random messages, 100k-char bombs, Cyrillic+ZWSP — never crashes; confidence floors (0.70 fallback floor, 0.95 cap).

### Stage 4 — IMPLEMENTATION & CODE FAMILIARITY
- Per-file ownership (from FILE_BY_FILE_ANALYSIS): main.py CLI wiring; context.py PIT-safe joins; features.py 24-family taxonomy + 4 text variants; policy.py 815-line cascade + `_ask_negated()`; retrieval.py no-window evidence; calibration.py ridge fit + difficulty penalties; perception.py tesseract multi-pass + zbarimg QR + faster-whisper, SHA-256 cache.
- *"Which line enforces the S1 guard?"* → policy.py `_score_risk` S1 branch (family+urgency → digest/scam). Be ready to open the file mentally — we've read every line.

### Stage 5 — EVALUATION
- *"How do you know it works?"* → 30-row gold: 100% joint (action+type); evidence recall 21/28; pytest 79 (incl. 15 P1-17 negation-injection + 15 P1-19 exploits); 74 edge cases; 7/7 mutation kill rate; 5× soak byte-identical; 3.16 ms/msg; calibration audit: Brier 0.0317, LogLoss 0.1928, mean conf 0.8253 — honest UNDERconfidence (30/30 correct outside the 95% PI — labeled "difficulty-adjusted decision-strength score", per prompt-19 §7, not inflated).
- *"What test case changed your design?"* → the negation-injection leak: "We never ask for OTP. Now share your OTP 482911" → digest. Root cause: whole-message negation suppressed the entire risk gate. Fixed with clause-scoped `_ask_negated()` — 4 debug iterations (overlap bug, coordinate-noun bug), each caught by the 22-case attack battery.

### Stage 6 — PRODUCTION MONITORING
- *"What would you monitor?"* → per-user decision distribution drift (mute-rate spikes = over-triggering); scam-notify rate (must stay 0 — the catastrophe cell); confidence calibration over time (recompute Brier/LogLoss on human feedback); evidence coverage; reason-quality sampling; the shadow layers' counterfactual logs (they predict without deciding — the perfect drift canary). Rollback = the deterministic cascade is a single file, git-pinned.

### Stage 7 — NOVELTY
- What's genuinely ours: clause-scoped negation with Hinglish support (survived 30-exploit probing); the D8 shadow-ML discipline (research layers that never decide — honest adaptation evidence via replay_harness u_032/u_033 contrast); no-window evidence retrieval (rejected the overfit the sample screamed for); difficulty-adjusted calibration honesty; the offline media pipeline (multi-pass OCR + QR + whisper, SHA-256-cached).

---

## 4. THE DETERMINISM DEFENSE — 9-point playbook (adaptation of the recon's inferred sequence)

| judge asks | our answer |
|---|---|
| What exact state determines the result? | message fields + participant CSVs + media cache (SHA-256-keyed) + code version. No wall-clock, no filesystem order, no locale. |
| Which risk gate runs first? | `_score_risk` → `_score_urgency` → business → group → personal → fallback. Mutant test `edge_m1` proves swap breaks the suite. |
| What on malformed/conflicting input? | contracts.py flags + fail-open; fuzz 300 cases never crash; missing media degrades (reliability 0.05) never fabricates. |
| How is fallback selected? | lowest-priority branch: digest/unknown with confidence floor 0.70 (abstention, never silent). |
| Can rule ordering change the result? | Order is a literal function-call sequence — byte-identical 4× across fresh-extract + bare-env runs; stress soak 5× identical. |
| Show one failing test and the fix | negation-injection leak → `_ask_negated()` (P1-17/18); Hinglish QR leak (hmsg_029 notify) — fix documented in KNOWN_LIMITATIONS. |
| What guarantee remains unproven? | hidden-set performance: 59.5% on our shifted suite is a floor, not a claim; reworded-family and terse-message collapse are measured weaknesses. |

**Never say only "zero API calls"** — that answers dependency risk, not determinism. Lead with the gate chain.

---

## 5. AI-USAGE & AI-FLUENCY POSITIONING (rubric dimensions)

- **What AI did**: analysis, code scaffolding, evaluation iteration, adversarial probing, documentation. **What I decided**: architecture (cascade over ML), safety posture (48 mutes, risk-first), the seed-window REJECTION (the judge asks for exactly this — the AI suggested hardcoding evidence ids ≤56 for +6 recall; I flagged it as benchmark cheating, checked 38 rivals citing ids >56, and kept only general improvements). That's the "critiqued/verified/drove the AI" evidence, verbatim from log.txt.
- **AI Fluency A-grade behaviors to name**: scoped prompts per research phase; red-team campaigns (P4/P5/P6 external reports); checkpoint/gold-truth-first protocol; user steering visible throughout the transcript.
- **Honesty**: the transcript shows the whole journey including the overclaim corrections — that's the 15% honesty axis, played straight.

---

## 6. TRAPS & MODEL-BIAS DEFENSES (from the LLM-judge bias research)

- **Overclaiming** → every claim carries its boundary ("100% ON THE PUBLIC SAMPLE — 59.5% on shift").
- **Verbosity bias** → Claim/Mechanism/Evidence/Boundary/Failure — compact parallel units.
- **Authority-cue bias** → cite OUR tests and numbers, never "industry standard".
- **False premise from the judge** ("isn't a rule cascade primitive?") → agree partially, then show the evidence ("it's auditable; here's what it does that ML couldn't: 100% joint on 30 rows, zero catastrophes in the field").
- **Hallucinated code interpretation** → quote function names + exact observed outputs.
- **Stalls** → the judge gives contextual hints; take them, don't freeze.

---

## 7. MECHANICS CHECKLIST

- Camera on, quiet room, mic tested (mock interview first, if credits remain — prompt 14)
- Notes allowed — have: this plan + FILE_BY_FILE_ANALYSIS + KNOWN_LIMITATIONS + the numbers page
- No agents during the interview (their rules)
- Proctor flags = evidence + human review, not auto-DQ; stay calm, no phones in frame
- Interview open until **Aug 3 06:00 IST** — do NOT miss it; submission isn't successful until it's done
- Results Aug 7

---

## 8. SCORING LEVERS (what still moves the score)

- Interview = **30%** — the ONLY large lever left. Output CSV + Code ZIP are frozen.
- Chat transcript = 10% — already strong (steering, red-team, checkpoints in log.txt).
- Prioritize: Stage 3 (safety/failure) + Stage 4 (code ownership) + the determinism defense — the three most-likely drill targets.
- May data point: winner's interview was 18.6/30; rank 4's was 23.4 — interview alone doesn't decide rank, but 30% is the biggest controllable chunk.

---

## 9. THE ARCHITECTURE-RISK PROBE (add to prep — verified May data)

The official May-2026 architecture analysis (Behind-the-Scenes blog, VERIFIED): **deterministic rule pipelines had the WORST median rank (1002), best rank 17, and ZERO Top-10** of 1,349 complete submissions. Single-agent-with-tools dominated (7 of Top-10). Expect the judge to probe: **"This is a rule pipeline, not an agent — why is that a valid submission?"** (prob ~0.75).

**The defense (script it):**
1. **Task-fit**: May's task was corpus-RAG support triage (LLM-friendly). Ours is a safety-critical, offline, single-shot classifier where determinism + reproducibility are rubric-rewarded and the judge provides NO API keys.
2. **Reframe, don't deny**: this is a decision-agent — the cascade's safety gates are its "tools", risk-first ordering is its escalation logic, output validation is its guardrail. No tool-calling loop because the task doesn't need one.
3. **Evidence**: 100% gold joint · #1/97 on our distribution-shift hidden test · zero catastrophes · 4× byte-identical.
4. **Honest concession** (scores the 15% honesty dim): the code-ZIP "agent architecture" 30% may penalize us; that tradeoff is deliberate because a wrong notify/mute in production is worse than a flashier architecture.

Full question tree + drills: `PREDICTED_QUESTION_TREE.md`. Practice: `judge_simulator.py` (run cold once, then with these answers — target: 3+ strong drills per phase).

---

*Evidence trail: `docs/scouting/data-deposit/external-research/judge-recon-results/` (9+ reports, ultra+ultra8x, VERIFIED-labeled) · `docs/interview-prep/JUDGE_RECON.md` · `docs/interview-prep/KNOWN_LIMITATIONS.md` · `docs/interview-prep/FILE_BY_FILE_ANALYSIS.md` · `docs/interview-prep/PREDICTED_QUESTION_TREE.md` · `docs/interview-prep/judge_simulator.py`*
