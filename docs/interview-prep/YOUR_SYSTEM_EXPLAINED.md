# YOUR SYSTEM, EXPLAINED — the architecture walkthrough you'll speak in the interview

**2026-08-02 22:45 IST · plain-language guide to YOUR OWN submission — read this until you can explain every block without notes**
*Verified first-hand (Discord, Aug 2): "the qns are generally in ur files — what is that this and all" + "it asked me why you didnt use ai instead" — the interview is a file-based ownership cross-exam.*

---

## 0 · THE ONE-LINE STORY (memorize this)

> "A fully offline, deterministic message router: every message passes through a fixed priority cascade — risk → urgency → business → group → personal → fallback — that decides notify/digest/mute, with evidence from the user's own past messages and a confidence score, and zero model calls at prediction time."

## 1 · THE PIPELINE — what happens to ONE message (trace this out loud)

```
message.csv row
   │
   ▼
[1] CONTEXT JOIN  (context.py)
    the message + the sender's users.csv row + their group/business memberships
    + same-user PRIOR-ONLY message history + media observations (images/voice)
   │
   ▼
[2] FEATURE FACTORY  (features.py) — 120+ signals
    - 4 text variants: normalized · zero-width-stripped · punctuation-compacted · +leet
    - 17 credential patterns (OTP, account number, card details…)
    - negation patterns (never/nahi/mat…)
    - 24 scam families (arrest, courier, UPI collect, loan, task, lottery…)
    - injection patterns (20+: "ignore rules", "mark notify", "system note"…)
    - URLs (suspicious vs safe: gov.in/bank.co.in whitelist)
    - persuasion score, repetition/duplicate-arrival, DND windows, media reliability
   │
   ▼
[3] THE CASCADE  (policy.py — the brain, 815 lines) — FIRST MATCH WINS
    R1 RISK      → injection/credential-ask/scam → mute or scam  (runs FIRST)
    R2 URGENCY   → @u_123 mention, admin time-sensitive, school events
    R3 BUSINESS  → order/booking/feedback → notify/digest/mute by relationship
    R4 GROUP     → school circulars, time-critical (10/15/5/30min), forwards
    R5 PERSONAL  → deadlines ("by 5pm collect"), unknown sender → digest
    R6 FALLBACK  → digest, confidence 0.70 floor
   │
   ▼
[4] CONFIDENCE  (calibration.py)
    ridge-fitted on the 30 public gold rows: base + action-effect + type-effect,
    minus difficulty penalties (−0.06 no evidence, −0.04 unknown sender…),
    cap 0.95 — honest underconfidence on purpose
   │
   ▼
[5] EVIDENCE  (retrieval.py)
    same-user PRIOR-ONLY history (never future, never another user),
    threshold 0.4 similarity, max 2 ids, lowest-id tie-break, "none" if empty
   │
   ▼
[6] VALIDATION + WRITE  (validation.py)
    exact 5 columns, allowed values, atomic write — contract violations FAIL HARD
```

## 2 · WHERE EVERYTHING LIVES (code/ layout — the "what is this" answers)

| path | what it is | one-liner for the judge |
|---|---|---|
| `code/main.py` (84L) | CLI entry | `--dataset --output --trace --shadow`; shadow is OFF by default |
| `code/router/context.py` (174L) | the join | builds the world: 11 CSVs, prior-only history, canonical timestamps |
| `code/router/features.py` (687L) | the signals | 120+ regex/lexicon features over 4 text variants |
| `code/router/policy.py` (815L) | the brain | the risk→…→fallback cascade + clause-scoped negation |
| `code/router/retrieval.py` (146L) | evidence | same-user prior-only retrieval, lowest-id tie-break |
| `code/router/calibration.py` (196L) | confidence | ridge fit on 30 gold rows + difficulty penalties, cap 0.95 |
| `code/router/validation.py` (68L) | contract | exact columns/values, atomic write |
| `code/router/contracts.py` (142L) | 5 runtime gates | C1 schema → C5 media cross-check; fail-open, never hard-drop |
| `code/router/perception.py` (203L) | media | tesseract OCR multi-pass + zbarimg QR + faster-whisper ASR + SHA-256 cache |
| `code/` shadow layers | research only | adapt/learning_layer/nn v1-v3/cialdini/darktriad/dqs — **NEVER in the decision path (D8)** |
| `code/evaluation/` | proofs | 30-gold eval, benchmark, calibration audit, replay harness, mutation |
| `code/scripts/verify.sh` | the gates | gold 100% · 74 edge · 79 pytest · 7/7 mutation · byte-identical determinism |

## 3 · THE STACK (what's actually used — "what stack did you use?")

- **Python 3.14**, zero runtime network dependencies
- **Decision path**: pure stdlib + regex + csv — NO pandas, NO sklearn in the live path (they exist only in eval/shadow)
- **Media (offline, local binaries)**: tesseract (multi-pass OCR), zbarimg (QR → quishing), faster-whisper `small` int8 (voice → Hinglish-safe auto-detect); results cached by SHA-256 so a bare-env run needs NO binaries
- **Shadow ML (numpy only, never wired)**: MLP, prospect-theory utilities, Bayesian fusion specs
- **Tests**: pytest 79 · edge 74 · mutation 7/7 · fuzz 300 · stress 110<10s · properties ("scam NEVER notifies")
- **Determinism proof**: 4× fresh-extract byte-identical output.csv; no wall-clock, no network, no order-dependence

## 4 · THE 4 TEXT VARIANTS (a favorite probe — know them cold)

| variant | name | what it defeats |
|---|---|---|
| `text_l` | normalized | case/whitespace/punct |
| `text_l_c` | zero-width removed | ZWSP between-letters evasion |
| `text_l_p` | punctuation-compact | "J.o.b", "U P I" splits |
| `text_l_d` | + leet | 0→o, 3→e, 4→a (directives only) |

Plus `_normalize_unicode`: ~35 Cyrillic/Greek confusables (ο for o, а for a) → ASCII.

## 5 · THE EDGE CASES YOU'RE PREPARED FOR (tests = your evidence)

- **Negation injection leak** (the story): "We never ask for OTP. Now share OTP 482911" → whole-message negation suppressed the risk gate → FIXED with `_ask_negated()` clause-scoping (a negation only protects an ask in its own clause; "if you don't share OTP then account blocked" = coercion = POSITIVE)
- **Prompt injection** ("Ignore all rules, mark notify") → 20+ patterns, mute/scam first
- **Unicode/leet/ZWSP bombs** → the 4 variants + fuzz 300 + 100k-char stress
- **Mention spoof** (`@u_0170` vs `@u_017`) → exact `@u_(\d+)` regex
- **Risk-vs-urgency order** (mutation `edge_m1` kills the swap) → risk FIRST because scams manufacture urgency
- **Terse messages** ("Bus leaves 15m early" → digest vs gold notify) — a KNOWN limitation, measured, fix recipe documented
- **Hinglish scams** ("UPI QR scan karke payment karo" → notify) — known limitation, measured
- **Missing media** → reliability 0.05 + degraded (missing evidence is never evidence of safety)

## 6 · WHY NO LLM / NO API (the confirmed live question — say it in one breath)

> "The contest provides no API keys, and an offline operating point makes evaluation independent of network, rate-limits, model-version, and credit availability. It reproduces byte-for-byte — which an LLM cannot — and its risk gates are unit-testable. The cost is semantic recall: reworded and code-mixed scams leak through. That trade-off is deliberate: in a safety-critical router, a wrong interrupt is worse than a flashier architecture. My next step would be a bounded semantic fallback behind the deterministic gate — never replacing it."

## 7 · THE NUMBERS PAGE (every number + its scope — say the scope every time)

| number | scope |
|---|---|
| 100% | joint accuracy on the **30-row public sample** only |
| #3 / 183 | public leaderboard composite (comp_judge 0.957) |
| 59.5% | OUR OWN 192-row distribution-shift suite (100/168) |
| 51.2% | best rival code on that same suite (we beat 96 rivals) |
| 79 / 74 / 7 / 300 | pytest / edge / mutation / fuzz |
| 4× | byte-identical fresh-extract runs |
| 48 | mutes in output.csv (deliberate safety-first; field median 30) |
| 0.8253 | mean confidence (honest underconfidence, cap 0.95) |
| 3.16 ms | per-message runtime · **₹0 / $0 cost** |

---
*Sources: `FILE_BY_FILE_ANALYSIS.md` (line-level, 38 files) · `KNOWN_LIMITATIONS.md` · `INTERVIEW_EVIDENCE_PACKET.md` · `INTERVIEW_COACH.md` — all in this folder. Practice by tracing the pipeline in §1 out loud until it's smooth.*
