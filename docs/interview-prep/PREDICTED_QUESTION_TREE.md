# PREDICTED QUESTION TREE — what the AI judge will ask us

**2026-08-02 · probabilities from verified flow + May interview accounts + our submission's shape**
*Answer protocol everywhere: Claim → Mechanism → Evidence → Boundary → Failure (transcription-safe units, spell function names).*

## PHASE 1 — OPENING PITCH (prob 1.00 — always asked)

- **"In 60 seconds, tell me what you built and why it's structured this way."** (1.00)
  - follow-up: "What was the single hardest decision?" (0.8) → seed-window rejection story
  - follow-up: "Why deterministic + offline for THIS task?" (0.7) → safety-critical routing, no API keys at judge, reproducibility rubric
  - follow-up: "If you had another hour, what would you change?" (0.6) → the 5 KNOWN_LIMITATIONS fixes (honesty)
- **"This is a rule pipeline, not an agent — why should that be a valid submission?"** (0.75 — the ARCHITECTURE-RISK probe, May data: deterministic pipelines median rank 1002)
  - Defense: task-fit (safety-critical offline router ≠ RAG triage; determinism is the point), evidence (100% gold, #1 hidden test vs 96 rivals, zero catastrophes), reframe (decision-agent: safety gates as tools, escalation logic), and honesty (the 30% agent-architecture dimension may score us lower — we accept that tradeoff because the task demands it)

## PHASE 2 — PROBLEM FRAMING & FAILURE MODES

- **"Why a rule cascade instead of ML or an LLM per message?"** (0.9)
  - drill: "The leaderboard had ML submissions — why reject them?" (0.6) → 30 labels, non-determinism, auditability
  - drill: "What evidence that the cascade is right?" (0.5) → mutation-tested gate order, byte-identical, hidden-test #1
- **"Where does it break? Be specific."** (0.85) → terse messages, reworded families, Hinglish leak (measured, documented)
  - drill: "What exactly happened on the Hinglish message?" (0.6) → "UPI QR scan karke payment karo warna service band" → notify/business_update; fix recipe ready
  - drill: "Why haven't you fixed it?" (0.7) → submission frozen; documented in KNOWN_LIMITATIONS (honesty 15%)
- **"What happens on adversarial input?"** (0.8) → INJECTION_PATTERNS over 4 text variants; 15+15 exploit tests; 74 edge
- **THE DETERMINISM CHAIN** (0.9 — staff-verified warning):
  1. "You claim complete determinism — walk the exact risk-gating." (0.9)
  2. "What exact state determines the result?" (0.85) → message + CSVs + media cache + code version; no wall-clock/order
  3. "Which risk gate runs first? What can bypass it?" (0.8) → _score_risk first; edge_m1 mutant test proves urgency can't bypass safety
  4. "What on malformed input / missing media?" (0.7) → contracts C1-C5 fail-open; media degrades (0.05 reliability), never fabricates
  5. "Can rule ordering change the result? How do you know?" (0.6) → literal call sequence; 4× byte-identical fresh-extract + bare-env; 5× soak

## PHASE 3 — TECHNICAL DEEP-DIVE (the 40% points live here)

- "Walk me through the architecture — modules?" (0.9) → context/features/policy/retrieval/calibration/validation in order
  - drill: "Point-in-time correctness in context.py?" (0.7) → history_for prior-only, strict <, canonical sortable key
  - drill: "Walk _ask_negated line by line." (0.6) → clause splits, double-neg collapse, verb-hug windows, Hinglish negators
- "How does evidence retrieval work? Why this design?" (0.8)
  - drill: "Sample evidence concentrates in ids ≤56 — why didn't you use that?" (0.7) → ANTI-OVERFIT: sample artifact not evaluator rule; 38/38 rivals cite full history; hardcoding = benchmark cheating
- "How is confidence set? I see 0.70–0.87." (0.75) → ridge fit + difficulty penalties; cap 0.95
  - drill: "Mean conf below accuracy — why?" (0.6) → honest underconfidence; decision-strength label; Brier 0.0317
  - drill: "Why not inflate like submissions with max 1.0?" (0.5) → calibration honesty; indefensible near-certainty
- "How does the media pipeline work?" (0.7) → tesseract psm 6→11→180 + zbarimg QR + faster-whisper int8; SHA-256 cache; degradation semantics
- "How did you test it?" (0.8) → pytest 79 / edge 74 / mutation 7/7 / fuzz 300 / stress 5× / gold 100%

## PHASE 4 — PRODUCTION & MONITORING

- "What would you monitor in production?" (0.8) → decision drift, scam-notify rate (must stay 0), calibration, evidence coverage, reason quality
  - drill: "How would you catch the Hinglish-leak class early?" (0.6) → per-family false-notify rate + shadow-layer canary
  - drill: "How do you roll back?" (0.6) → single-file cascade, git-pinned, stateless
- "How do you adapt to unseen scam families?" (0.7) → shadow layers log counterfactuals; replay harness u_032/u_033; D8: never decides
  - drill: "Why is the learning layer not in the decision path?" (0.8) → hidden set scored against ONE deterministic run; shadow is honest adaptation evidence

## PHASE 5 — AI-TOOL USAGE

- "How did you actually build this with AI?" (0.9) → research prompts, adversarial campaigns, eval iteration, documentation
  - drill: "What did you direct vs accept vs PUSH BACK on?" (0.85) → THE seed-window story + over-mute rejections
- "What would you do differently?" (0.8) → terse-message gate + Hinglish families earlier; biggest unproven assumption = hidden-set similarity (59.5% is a floor, not a claim)

## CURVEBALLS (0.3-0.5)

- "One of your rivals got higher agreement with the field — why are you better?" → herd ≠ gold; 7/10 action-diffs are P1-22 gold-twin justified
- "Your confidence is suspiciously low everywhere." → honest calibration is the defense; near-certainty is the trap
- "Is a notification router even an 'agent'?" → decision-agent framing + task-fit
- "How much of this did an AI write?" → honesty: co-pilot for analysis/code, human for architecture + safety posture + the anti-overfit stand

## THE SCORING MAP (what each answer must hit)

| rubric dim | weight | our strongest cards |
|---|---|---|
| technical depth | 40% | _ask_negated, S6 canonical ts, SHA-256 cache, D8, mutation-tested gate order |
| understanding | 25% | task-fit argument, trade-off ledger (CHANGE_LOG), KNOWN_LIMITATIONS honesty |
| communication | 20% | Claim→Mechanism→Evidence→Boundary→Failure; numbered chains; spell function names |
| honesty | 15% | seed-window rejection, frozen-submission honesty, 59.5% floor, unmeasured assumptions |
