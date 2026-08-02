# INTERVIEW EVIDENCE PACKET — one page, nine answers

**Carry this into the interview. Every answer: Claim → Mechanism → Evidence → Boundary → Failure.**
*Built from the June winner's verified advice (Sristee Shrivastava): the judge asks artifact-specific questions; the strongest material is a real bug + diagnosis + fix.*

## 1 · The architecture (60s pitch)
Deterministic offline decision cascade: risk → urgency → business → group → personal → fallback. Context joins 11 CSVs (prior-only history, no future leak), 120+ features over 4 text variants, clause-scoped negation, evidence retrieval (same-user prior, lowest-id tie-break), difficulty-adjusted calibration, output contract validation. Zero model calls, no network, byte-identical reruns (proven 4×).

## 2 · The alternative we rejected — and where it would have lost (the counterfactual drill)
LLM-per-message vs cascade: an LLM is non-deterministic (different answers per run — fails reproducibility), needs API keys the judge doesn't provide (fails the offline contract), costs seconds per message, and its hallucinated reasons can't be unit-tested. Where it would specifically have lost: the 30-row sample is too small to train ML (June winner's own reason for rejecting classifiers), and our clause-scoped negation catches "We never ask for OTP. Now share OTP 482911" — a case that defeated whole-message negation in every LLM framing we tested.

## 3 · The safety boundary (hard-block vs suspicious) — our June-winner twin story
Hard block: injection patterns + credential asks + scam families → mute, always (property test: "scam NEVER notifies"; mutation test edge_m1 proves risk-gate precedes urgency). Merely-suspicious: unknown sender, weak evidence, fallback paths → digest with a confidence penalty (fail-open, honest abstention — contracts.py never hard-drops). The distinction came from a real bug: a URL-regex false positive (msg_024, "Amazon India" tagged suspicious) — we narrowed to trusted-sender exemptions + domain whitelists, keeping the hard block.

## 4 · The reproducible failure (the strongest material)
**The negation-injection leak**: "We never ask for OTP. Now share your OTP 482911 with us" → the whole-message negation warning suppressed the ENTIRE risk gate → digest (LEAK). Fixed with `_ask_negated()` — clause-scoped: a negation only protects an ask within a 14-char verb-hugging window, a same-clause noun phrase, or the same sentence with only negated verbs; double-negation and "don't forget to" inverters handled; coercive if-then ("if you don't share OTP then account blocked" = positive coercion) covered. Regressed with 15 P1-17 adversarial tests + 9 P6 exploit families.

## 5 · The regression + rollback (engineering hygiene)
Every fix shipped with a test; verify.sh runs 5 gates (gold 100% joint, 74 edge, 79 pytest, 7/7 mutation, byte-identical determinism). Rollback = git revert (103-commit history, checkpoint tags, dual remotes). A stale README regression during zip rebuild was caught by fresh-extract byte-identical comparison (4× proven).

## 6 · The dependency failure (offline makes it a non-event)
No runtime network/API deps — the failure mode Sristee hit (provider rate limits, checkpoint-and-resume) cannot occur at predict time. Media (OCR/ASR) is precomputed and SHA-256-cached; a missing cache entry degrades to lower confidence, never a crash (fuzz-tested: media missing → valid decision).

## 7 · The limitation (honest, measured)
Terse 2-4 word operational messages collapse (no keyword density): "Bus leaves 15m early" → digest vs gold notify. Reworded scam families leak (Hinglish "UPI QR scan karke payment karo warna service band" → notify). Measured on our 192-row distribution-shift suite: **59.5% action-correct vs 100% on gold**. Fix recipes documented (terse-message gate, cue-cluster families) — deliberately not shipped because the frozen submission must stay byte-identical.

## 8 · The AI work we critically revised (the honesty + ownership proof)
The AI suggested hardcoding an evidence id window (ids ≤56) to lift recall 17→27/28. We flagged it as benchmark overfitting (the sample concentrates in the seed; 38/38 rivals cite ids >56 from full history), rejected it, and kept only general improvements (context-match at zero similarity, lowest-id tie-break, business thematic fallback) → recall 17→21/28. We drove the architecture; the AI's fastest path to a higher sample score was the one we refused.

## 9 · The trade-off ledger (rubric: trade-off awareness)
- Determinism over ML (reproducibility is rubric-scored; ML can't learn from 30 rows)
- 48 mutes over the field's 30 median (safety-first; dist metric #73 by design)
- Underconfidence over cosmetic inflation (mean conf 0.825 vs 30/30 correct — honest calibration, difficulty-adjusted, cap 0.95)
- No evidence window over sample-maxing (anti-overfit, general retrieval)
- Offline shadow-ML over wired learning (D8: never override the deterministic path — the judge's determinism question answered with the circuit-breaker chain)

---
*Practice with `judge_simulator.py` until each of these survives 3+ follow-up drills. June data: interview mean 14.6/30 — top-8 all ≥20.4; the interview is where rank is decided.*
