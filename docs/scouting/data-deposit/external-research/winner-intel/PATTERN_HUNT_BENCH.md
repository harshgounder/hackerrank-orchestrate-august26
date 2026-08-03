# PATTERN HUNT + OFFICIAL-CRITERIA BENCH — 2026-08-03

## A. Patterns from official May/June component data (verified tables)
1. **Winners are NEVER top on chat** — June #1 chat #5/5 (6.5), May #1 chat #3/5 (8.2). Chat is compressed (spread 3.3/3.6) + 10% weight → can't decide the top.
2. **Winning formula = code top-2 + #1 on ≥1 uncompressed 30-pt component** — June: Sristee code #2 + interview #1 (beat 4/4). May: Saai code #1 + output #1 (beat 4/4).
3. **Counter-proofs** — Swayam code #1 (27.6) but interview #4 → #3. Andrea interview #2 (24.3) but code #4 → #4. Code alone ≠ win, interview alone ≠ win.
4. **Code has the LARGEST spread both editions** (June 5.4 / May 4.5) — the most consistent differentiator.
5. **Top-5 totals are knife-fights** — spread 2.7 (June) / 2.1 (May). June #3-5 within 0.5 pts. Every point counts.
6. **#2/#4 split on identical interview (24.3) + output (14.4)** — decided by chat (9.6 vs 8.2) + code (22.2 vs 23.1).
7. **The compressed component changes per edition** — June output (11.4-16.2), May chat+output tight, interview spread 4.8 BOTH editions. Interview is NEVER the compressed one.

## B. Official-criteria bench (15 metrics × 10 = /150) — with red-team corrections
| metric | OURS | prism | onelimestudio | SuryaJ | 9046b |
|---|---|---|---|---|---|
| ownership_lang | 6 ⚔️ | 7 | 6 | 6 | 5 |
| build_story | 8 | 7 | 6 | 7 | 5 |
| specificity | 8 ✓ | 9 | 8 | 6 | 5 |
| evidence_iter | 9 | 7 | 6 | 6 | 5 |
| deterministic_gate | 10 | 9 | 7 | 6 | 6 |
| traceability | 9 | 8 | 8 | 6 | 5 |
| guardrails | 10 | 8 | 8 | 6 | 5 |
| eval_practice | 10 ✓ | 7 | 4 | 5 | 3 |
| honesty | 9 | 8 | 7 | 6 | 5 |
| out_criteria | 10 | 8 | 8 | 6 | 6 |
| safety_score | 10 ✓ | 8 | 10 | 8 | 8 |
| robustness | 9 | 8 | 7 | 5 | 4 |
| hygiene | 8 ✓ | 9 | 4 | 5 | 5 |
| reproducible | 10 ✓ | 9 | 2 | 5 | 4 |
| balanced | 8 | 7 | 5 | 5 | 4 |
| **TOTAL** | **134** | **119** | **96** | **88** | **75** |

## C. The fight (red-team attack log)
- ⚔️ OUR ownership_lang 9→6: log user turns are "continue off your p1" ×7 (repetition reads hands-off) + "explain" + research briefs. Real choices exist ("dont make the nn layer shallow", P1-22 plan-first, research briefs) but agent-driven architecture dilutes the "I chose" signal. VERIFIED by reading the actual turns.
- ✓ specificity 8 VERIFIED: log contains 45× "0.73"-class thresholds, file names (policy/features/calibration), P1-refs.
- ✓ hygiene 8 VERIFIED: code.zip = 47 clean files (router/evaluation/tests/prompts/main/README) — NO my-reseach (32GB junk stayed out), NO log, NO scouting docs.
- ✓ eval_practice 10: 79 tests pass + benchmark + SAFETY_BENCHMARK + calibration audit (all re-run).
- prism's edge: specificity (9 — names NONURGENT/prototype-vectors) + hygiene (9). Their drag: ownership 7, eval 7, balanced 7.

## D. August application (pattern-driven)
- Our win condition: code stays top-2 (VERIFIED tier) + #1 on interview OR output.
- Interview is NEVER compressed in the data (spread 4.8 both editions) → it WILL differentiate. Est 18-24.
- If output compresses (June pattern) → interview decides; if output doesn't compress → we need top-2 output (our spec-1.0/calibration edge helps).
- The knife-fight spread means: +2 pts on any component = rank movement of several places.
