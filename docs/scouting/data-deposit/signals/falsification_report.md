# Falsification Report — Role D (adversarial kill-list)

Each top claim run through the 9 falsification tests. Survivors carry the brief.

## Claims under attack

**C1: "Notification overload is a big real problem"**
- Reddit test: PASS (multiple independent signal classes: group spam, business
  promos, OTP scams, work overload — not one echo chamber)
- Money test: PASS (SaneBox/Superhuman/Inbox Zero paid; Truecaller paid)
- Platform-risk test: PARTIAL FAIL — Meta could ship this; chat filters show
  they're trying. BUT they shipped manual filters, not personalization.
- **VERDICT: SURVIVES** (tier 4-5 evidence), with the caveat that we must
  differentiate from what Meta could ship.

**C2: "Per-user trust-aware routing is unsolved"**
- Existing-solution test: PASS (nothing does per-user trust + multimodal)
- Negation test: PARTIAL — OS summaries exist but don't route by sender trust.
- **VERDICT: SURVIVES** — this is our wedge.

**C3: "Safety over-ride (scam > engagement) is novel"**
- Confound test: CAUTION — the *pain* is notification overload; the *scam*
  signal is a subset. Both are real in the dataset.
- **VERDICT: SURVIVES as a REQUIREMENT** (organizer's own problem statement
  mandates it), not as a differentiator.

**C4: "Media understanding is worth ~10-30 pts accuracy"**
- Overfit test: the 100% sample includes media cases (school circular, kurta
  poster, voice notes); a public writeup's ablation showed no-media → 90%.
- **VERDICT: SURVIVES** (corroborated by ablation writeup + our eval).

**C5: "Competition is weak"** (from Discord scouting)
- Recency test: PASS (Aug 2026, current)
- **VERDICT: CAUTION** — 122 speakers but only a handful show depth; the
  leaderboard is hidden. Treat as UNVERIFIED-ISH; keep our quality bar
  independent of their weakness.

**C6: "Relevance-based evidence scoring"**
- **VERDICT: SURVIVES** — direct organizer quote (shloka0603: "it's the second
  one") on a (a)/(b) question. High confidence.

## Kill-list (rejected or demoted)
1. ~~"The final product is only 30% of the mark"~~ (skelow, unsourced) → UNVERIFIED, dropped.
2. ~~"Submission slug matters (message-notification-router vs priority-inbox-routing)"~~
   → both point to the same challenge; use the official link. Demoted to low-risk note.
3. ~~"OS vendors will eat the market"~~ → they ship grouping/summary, not
   per-sender trust; the wedge survives platform risk.

## Survivors feeding the final brief
1. Real, paid, regulated problem (tier 4-5).
2. Per-user trust-aware multimodal routing = open wedge.
3. Safety gate is mandatory (organizer-specified), not optional.
4. Media understanding materially improves routing.
5. Evidence = relevance-scored, sparse is better (gold-calibrated).
6. Confidence should track organizer calibration (fitted, LOO MAE 0.023).
