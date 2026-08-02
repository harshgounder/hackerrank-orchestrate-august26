# INTERVIEW CROSS-EXAMINATION ANSWERS (pre-scripted)

Sources: may26 official rubric + staff AI-Judge explainer (ask-the-team
19/06/2026 00:12) + our CHANGE_LOG + decision trace. Every answer below is
TRUE of the actual code — no invented claims.

## Q1: "You claim your system is deterministic — walk me through the exact circuit-breakers / risk-gating you implemented to guarantee that."

**Answer (the chain, top to bottom):**
1. **Determinism foundation**: no LLM in the routing path; a pure rule cascade
   over extracted features. Same input → same output, byte-for-byte (verified
   by regenerating output.csv multiple times, byte-identical). No sampling, no
   floating-point ordering, no network. Media perception is cached
   (SHA-256-keyed) so OCR/ASR results are stable across runs.
2. **Safety-first gate (risk cascade)**: EVERY message hits `_score_risk`
   before anything else. Order is fixed and never skips:
   a. **explicit credential ask** (share/send/enter OTP, password, CVV) → mute/scam
   b. **scam-family + pressure/credential** (KYC/courier/UPI-collect w/ block,
      suspend, fee, refund) → mute/scam
   c. **high-precision families** (task-farming, instant loan, APK, digital
      arrest) → mute/scam — the pattern IS the signature
   d. **wrong-number opener pivoting to income** → mute/scam
   e. **S1 guard**: scam-family hit + urgency but NO credential/payment ask →
      digest/scam (never silent-notify — courier/KYC scripts weaponize urgency)
3. **Warning-safety**: messages that WARN about scams ("never share OTP") are
   detected by negation patterns and never classified as the scam they warn about.
4. **Urgency gate is trust-gated**: urgency alone never notifies from unknown
   senders; verified business + relationship (recent order/booking) or group
   admin/school context required. Scam-family + urgency already filtered by S1.
5. **Bounded adaptation**: adapt.py deltas are capped ±0.5/event with 30-day
   decay — an attacker can't "scam the learner" into extreme weights. (Note:
   prototype, deliberately NOT wired into output.csv for determinism.)
6. **Confidence is calibrated**: ridge fit against the gold sample (0.838 vs
   0.840); clamped to a narrow honest band — we never present a wrong mute as
   near-certain.

**Why deterministic?** The rubric rewards reproducibility, and the judge runs
our code on a hidden test set — a probabilistic path could give different
answers on different runs, which is indefensible in a 24h build.

## Q2: "Where does your agent break, and how would you fix it?"

**Honest failure modes (from our own failure-case audit — 22 structural modes):**
1. **Hinglish/mixed-script voice notes** — ASR auto-detects language now
   (vn_015 came out Hindi), but low-quality audio still transcribes to
   garbage. Fix: confidence-gated ASR + flag empty transcripts as "media
   present, content unknown" → route conservatively.
2. **Homoglyph URLs** (IDN punycode) — we normalize confusable Cyrillic, but a
   lookalike *domain* (e.g. `bаnk.com`) still passes domain checks. Fix:
   punycode decode + brand-lexicon domain distance.
3. **Novel scam families** — the 9 taxonomy families are high-precision but
   closed-world. A brand-new scam pattern misses the family gate and falls to
   generic risk. Fix: periodic taxonomy refresh + a "novel-ask" signal (credential
   + pressure + short window) that catches unknown patterns structurally.
4. **Per-user personalization is intentionally conservative** — adapt.py
   exists but isn't wired; a user who wants MORE notifications (not fewer)
   can't express that today. Fix: expose preference toggles + wire the learner
   inside the safety envelope (P1, designed in R3 report).

## Q3: "What alternatives did you consider and why did you reject them?"

1. **LLM-every-message** (what most participants do): rejected — non-
   deterministic, rate-limited, needs API keys (none provided), can't be
   audited. We use LLM-grade *research* to build lexicons, then compile them
   into a deterministic router.
2. **Pure ML classifier** (train on 30 rows): rejected — 30 labeled rows
   can't train a trustworthy model; rule cascade with evidence-retrieval
   generalizes and is explainable.
3. **Hard mute on all unknowns**: rejected — misses real urgent personal
   messages (gold sample has unknown-sender digests, not mutes). We chose
   digest = reversible abstention (research R1: silence anxiety).
4. **Score-then-threshold single gate**: rejected — the failure audit showed
   cascade order matters (risk→urgency→channel); a single score can't express
   "urgent BUT scam" (the S1 case).

## Q4: "How did you use AI while building, and what did YOU decide?"

**Honest answer**: I used AI agents for research synthesis (platform/product/
taxonomy landscape, failure-case audit), code generation, and as a red-team
adversary (the 44-case edge suite is adversarial-tested). I personally decided:
the risk-first cascade order, the gold-truth-first rule (after an AI "fix"
dropped 100%→96.67% — I rolled back to checkpoint and re-did it with
gold-validated expectations), the checkpoint protocol (clean-tree + backup
repo before risky changes), and the determinism boundary (adapt.py stays a
prototype). The log.txt shows this steering — including the one mistake and
its rollback, which is the honesty the rubric asks for.

## Q5: "Why is your architecture lean? No framework?"

**Answer**: zero dependencies beyond stdlib + pandas/numpy + offline OCR/ASR.
A LangChain-style monolith would be 20× the code with no accuracy gain for a
50-row-per-call rule engine. Each module has one job: context assembly →
feature extraction → cascade scoring → evidence retrieval → calibration →
validation. The 30-row sample scores 100% joint with 8 test files; the
codebase is ~2,500 lines of readable Python. Lean = auditable = the rubric's
"purposeful architecture".
