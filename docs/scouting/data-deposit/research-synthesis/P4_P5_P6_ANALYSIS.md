# P4/P5/P6 External Research Analysis (2026-08-02 ~16:15 IST)

Deep-read to EOF, zero skims, then APPLIED (not just summarized).

## P4 — Hardening Negation Scope Against Scam Laundering (484L)

**Verdict: [V]-grade actionable.** Found REAL leaks in our P1-17 fix:
- Clause boundaries: `; : | / ( ) dashes ellipses but/however/anyway/lekin`
  were not split — "We never ask OTP; send the OTP" leaked.
- Per-clause negations: global negs let clause-1 "never" cancel clause-2 asks.
- Double negation ("do not not share") = affirmative — not safety.
- Negative inverters ("don't forget to share") = affirmative.
- Pronoun asks ("send it") with anaphora to a credential elsewhere.
- Coordinate objects ("do not share your PIN **or OTP**").
- Hinglish negators (mat/nahi/kabhi nahi).
- Bare vs qualified "code" (wifi/pickup code legit; unqualified = ask).
- Coercive if-then ("if you don't share OTP then block") — negation is not
  protective when followed by a threat consequent.

**Applied:** `_ask_negated` rewritten: CLAUSE_BOUNDARY split, per-clause negs,
double-neg collapse, INVERTERS, pronoun asks w/ `_cred_anywhere`, coordinate
protection, coercive-if, clause-relative offsets (found the base-mix bug).
**13/13 P4 attacks muted, 9/9 PSAs safe, gold 100%, 110-row diff 0.**

## P5 — Defensible Scoring Strategy (432L)

**Verdict: [C] strategic.** No code change needed (scoring contract):
- Wilson 88.6-100% for 30/30 — a CONDITIONAL interval, NOT a hidden-score
  prediction. Never say "we expect 88.6-100% on the hidden leaderboard."
- Underconfidence (our p=0.012 Poisson finding) = liability ONLY if graded as
  probability; honest labeling "decision-strength" is defensible.
- Interview pattern: "measured result, exact scope, limitation, next test."
- Do NOT globally inflate confidence; fit monotonic mapping w/ CV if time.

## P6 — Breaking the Deterministic Scam Filter: 30 Exploits (601L)

**Verdict: [V] the deepest report.** Probed all 30 against our real code:
8 real gaps found + fixed:
1. newline-split family cues (`.{0,N}` doesn't cross `\n`) — covered by
   compact-variant families.
2. wrong-order cues (pay→fee→job) — job_fee reversed alternation.
3. punctuated cues (J.o.b / f-e-e / p.a.y) — text_l_p punct-compacted variant.
4. coercive if-then — threat-consequent rule.
5. unmapped confusables (ο/е/ɑ/ς/ϲ/ᵖ) — CONFUSABLES extended.
6. word-joiner U+2060 + variation selectors — removed (joiner) vs space
   (separator) split in Default_Ignorable handling.
7. public-suffix co.in/org.in — SAFE_DOMAIN restricted to curated orgs
   (sbi.co.in, irctc.co.in, rbi.org.in…); refund.co.in stays suspicious.
8. punctuated/leet injection (Sys.tem n0te: m.a.r.k) — text_l_d directive
   variant (punct-removal between letters + leet map), whitespace-safe.
Plus: Hinglish negators in NEGATION_PATTERNS; unqualified-bare-code ask gate
(wifi/pickup/house/school-qualified codes stay legit).

**Applied: 8/8 exploits fixed, 7/7 PSAs safe, 15 regression tests,
edge 74, pytest 74, mutation 7/7, gold 100%, output byte-identical.**

## Cross-report consistency
All three independently converged on: clause-scoped negation, canonical
variants, positive-event-wins, and "measure, scope, don't overclaim."
