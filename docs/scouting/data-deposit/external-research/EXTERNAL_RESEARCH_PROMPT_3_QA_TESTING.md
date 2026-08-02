# EXTERNAL RESEARCH PROMPT 3 — QA + Testing layer design for the router

Run this in ANY capable LLM (Claude, GPT, Gemini, etc.). Self-contained — no
files needed. Goal: design the definitive QA + testing layer for our router,
mapped from the standard software-testing taxonomy to OUR exact system, so we
can defend "how do you know it works?" in the AI-judge interview AND catch
bugs before the 6PM IST deadline.

---

You are a principal QA engineer + testing-strategy consultant. The system
under test is a DETERMINISTIC, OFFLINE WhatsApp message-notification router
(no LLM at runtime): input = message + user + group + business + history CSVs
+ optional image/voice media; output = per-message
action/message_type/reason/confidence/evidence_message_ids (110 rows).

It has a rule cascade: risk → urgency → business → group → personal → digest
fallback (first gate that fires wins), a features layer (lexicons, regex
families, per-user history stats), an evidence retriever, and a confidence
calibrator.

## What already exists (do NOT re-suggest)

- 19 pytest unit tests (router, adapt, learning-layer, calibration-audit)
- 59 adversarial edge cases (scam families, injection, QR-threats, personal-
  ization twins, legit-negatives)
- System eval on 30 gold rows (100% joint)
- Determinism gate (byte-identical reruns)
- Calibration audit (Brier, ECE, Wilson, Poisson-binomial, two-bin)
- Shadow multi-label audit (F1 first-match info-loss), replay harness
- verify.sh canonical gate runner

## YOUR TASK — design the missing layers, mapped from this taxonomy

For EACH item below: give the concrete test we should write, the exact inputs
(the message text + context + expected output), and the pass/fail contract.

### 1. Property-based tests (invariants that must ALWAYS hold)
Propose 12-15 router INVARIANTS, e.g.:
- action ∈ {notify,digest,mute} for every input; type ∈ the 11 allowed values
- same input → same output (already have, but formalize as a property)
- confidence ∈ [0,1] and ≤ 0.95
- evidence IDs exist in message_history.csv and predate the incoming message
- a scam-flagged message is NEVER notify
- an emergency-flagged message is NEVER mute
- evidence_message_ids is either "none" or 1-3 semicolon-separated IDs
- reasons are non-empty, ≤ 200 chars, no template placeholders leaked
Give the full list + how to generate randomized inputs (random messages from
a template pool with random user/group/business context) that exercise them.

### 2. Mutation testing
Which 10 single-line mutations of the router logic would the current test
suite MOST likely FAIL to catch (i.e., where is the suite blind)? Give each
as: mutate X (file, line concept) → the bug it simulates → which existing
test should catch it → which test would NOT catch it (blind spot). Then give
5 mutations we should ADD TESTS for.

### 3. Fuzz testing
Design a lightweight fuzzer (pure Python, no new deps): random text
generators (unicode, emoji, zero-width, RTL, homoglyphs, 10KB strings, empty,
whitespace, Hinglish), random user/group/business contexts, random media
flags. The contract: no crashes/exceptions, always returns a valid row,
runtime bounded. Give the generator spec + the assertion set.

### 4. Boundary-value analysis
The router has numeric thresholds (confidence cap 0.95, evidence sim
threshold 0.45, forwarded_count cutoffs, urgency/time-sensitive counts, DND
window edges, dismissal/mute history counts). List EVERY threshold you can
infer + the boundary cases (just below, at, just above) + expected behavior.
Minimum 15 boundaries.

### 5. State-transition / gate-order tests
The cascade order (risk→urgency→business→group→personal→fallback) is a
state machine. Design tests that prove: (a) each gate CAN fire and produce
its action, (b) the FIRST match wins (a message matching both risk and
urgency must take the risk action), (c) no gate is dead code. Also: what
happens on empty/None every field?

### 6. Differential / golden-file testing
The 110-row output.csv is the golden file. Design: (a) a canonical-snapshot
check (SHA-256 of sorted output + schema validation), (b) a differential
report that flags WHICH fields changed when a refactor alters output (action
vs type vs reason vs confidence vs evidence), (c) the quarantine rule (any
unexpected diff blocks commit).

### 7. Coverage + code-quality gates
Which coverage targets are defensible for a rule engine (line/branch on
features.py + policy.py)? How to measure without new deps (trace module)?
Which complexity smells matter here (long functions, duplicated regex,
magic numbers) and the top 3 refactors that would reduce risk?

### 8. Interview defense
The judge asks "how do you test this?" — give the 3-sentence answer that
names: unit + property + mutation + fuzz + boundary + golden + determinism +
adversarial, in a way that sounds rigorous but honest (we have 19 unit tests,
59 adversarial cases, etc.). Also the honest limits: what we DON'T test
(real user studies, performance under load — N/A offline, accessibility).

### 9. TOP-10 BUILD LIST
Rank the 10 highest-value test artifacts to build in the next 2 hours, each
with: name, file it lives in, what it catches, effort (S/M/L), and why now.

Be concrete and code-shaped. Every test must be implementable in pure
Python with zero new dependencies. Minimum 12 properties, 10 mutations,
10 boundaries, 10 fuzz generators.
