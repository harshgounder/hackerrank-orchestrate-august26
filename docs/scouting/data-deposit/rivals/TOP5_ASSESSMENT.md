# RIVAL INTEL — TOP-5 CHANCE ASSESSMENT (FINAL)

**Date:** 2026-08-03 · **Status:** COMPLETE — all harvests + 3x Parallel deep research landed

## VERIFIED SCORING MECHANICS (Parallel R1, HackerRank official boards + retrospective)
- **Final = 0.10·Chat + 0.30·Interview + 0.30·Output + 0.30·Code** — tie-break: Interview → Code → Output → Chat
- Schedule: Chat eval **Aug 4**, Interview eval **Aug 5**, Output eval **Aug 6**, Code + final **Aug 7**
- **Output eval is multi-field**: action + message_type + reason usefulness + evidence relevance + confidence calibration
- Chat rubric: 35% architecture ownership / 25% technical specificity / 25% iteration+verification / 15% safety awareness
- Interview rubric: 40% technical depth+ownership / 25% problem understanding / 20% communication / 15% honesty
- Code rubric: 30% agent architecture / 30% prompt+tool craft / 25% agent robustness / 15% engineering rigor

## CALIBRATION (VERIFIED)
- June: 1,773 ranked · top-8 floor 68.1/100 · top-10 spread 5.0 pts · winner 72.5 (Chat 6.5 + Interview 25.2 + Output 13.5 + Code 27.3 — won on interview+code)
- May: 1,349 ranked · top-8 floor 72.4 · spread 3.7 pts · winner 76.0 (Output 22.8 + Code 26.4, weak interview 18.6)
- June winner's public repo: deterministic-code-enforces-rules philosophy + safety gate + schema validation — SAME architecture class as ours (built independently)

## OUR COMPONENT ESTIMATES
| component | weight | evidence | est | range |
|---|---|---|---|---|
| Chat /10 | 10% | 1041-line structured log, P1-22 arc, 3 benchmarks, iteration, safety arc; field transcripts thin (most U=0 terminal dumps) | 8.8 | 8.0-9.5 |
| Interview /30 | 30% | interviewer: "understands everything in depth, genuinely done things"; policy.py framing wobble; stutter | 20.5 | 18-23 |
| Output /30 | 30% | live #3/183 @ 0.957, gold 30/30 joint (100%), safety 1.0 zero catastrophic, evidence 0.96, calibrated conf | 24.5 | 22-27 |
| Code /30 | 30% | offline deterministic cascade, fails-hard validation, 79 pytest, benchmark suite | 25.5 | 24-27 |
| **Final** | | | **~79** | **72-87** |

Top-5 bar (May/June interpolation): ~73-75. **Projected above it, variance ±4-6.**

## FIELD STRUCTURE (FINAL NUMBERS, 1075 repos / 386 submissions / 135 unique-ish)
- **306/386 (79%) LLM-runtime-dependent** → code-zip eval weak: unreproducible, stochastic, keys-required
- **55 real offline submissions** (47 safety-clean) — the actual code-eval competition
- 5 degenerate (all-digest: ANIRUDDH-001, Yugenjr, shraddha-1210/Kairos, OrchestrateAUG_Hackathon, mohithbs-stack)
- ~13 safety violators (scam→notify or urgent→mute cells)
- 7 broken-schema outputs (hmsg_/message_0107/empty/1001 id formats)
- 28 committed transcripts — mostly thin/terminal dumps
- Top LLM-output rivals (SeanRDC/Gemini, shiva-reddy/Gemini+OpenAI, ronaksarda/Groq+Cerebras, deepankarsingh106, sohitkumar7505) → strong Aug 6 output potential, weak Aug 7 code
- R3 content-fingerprint sweep: 87 renamed/aliased repos found, 79 ALREADY in corpus (name-hunt coverage held up), 8 new (6 landed)

## NAMED THREATS (R3 profiles, VERIFIED where marked)
10-Mohan (93.3% self-claim, Antigravity, thin transcript), 9046balaji (Ollama hybrid, 9 commits), Aadhi5699 (TS multi-agent, 14-day history), SuryaJanardhan (4-tier rules, 12 commits), AarushVarma00 (zero-dep python), 16A9DA (exits if no API key — verified unreproducible), 24A31A05DZ (deterministic), pmrinal2005/Doota (Cloudflare, LLM), tushar-kosish (Gemini/Playwright, 47-case sim — overengineered), srshriv = June winner NOT in August.

## TOP-5 VERDICT
- **Output (30%)**: contested — 5-15 LLM rivals could land ≥24; we were #3 live → expect top-10, possibly top-5
- **Code (30%)**: field-wide advantage → expect top-5 (79% of field structurally broken)
- **Chat (10%)**: expect top-5 (elite transcript vs thin field)
- **Interview (30%)**: THE swing — depth (40%) is our strength, communication (20%) is the risk
- **Probability: ~60-70% top-5**, dominated by interview scoring + hidden-output labels. Not a lock — a 5.0-pt spread means 3-4 rivals at 70-72 could knock us from 5th to 9th if interview lands low.

## PENDING
- Leaderboard page itself is auth-walled (403 REST, no wayback, cua-driver broken) — live standings not re-verified; R1 found no public Aug leaderboard snapshot
- 2 R2 repos failed download (arjunlohan, sanketkokate712/8Aug — empty/renamed)
