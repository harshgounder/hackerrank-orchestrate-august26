# RIVAL INTEL — TOP-5 CHANCE ASSESSMENT (working draft)

**Date:** 2026-08-03 · **Status:** analysis in progress (harvest R2 + Parallel R1-R3 pending)

## Our position (verified from project records)
| metric | value | source |
|---|---|---|
| Live leaderboard | **#3 / 183 @ 0.957** | continuation prompt, live board during contest |
| Gold (public 30) | **30/30 = 100% joint** | local eval |
| Safety benchmark | **#1/42 in field, 1.000, zero catastrophic cells** | SAFETY_BENCHMARK_v2 |
| Evidence recall | 21/28 (75%) | local eval |
| Brier | 0.0317 | continuation prompt |
| pytest | 79 passing | continuation prompt |
| Transcript | 1041 lines, 13 structured entries, P1-22 arc | log.txt |
| Code | fully offline deterministic cascade, fails-hard validation | code/ |

## Field structure (from 683 harvested repos, 179-181 submissions with filled output.csv)
- **120/179 (67%) have LLM-runtime code** (openai/anthropic/groq/gemini/ollama clients) → code-zip eval (Aug 6) reproducibility risk: judge rerun fails without keys
- **30 real offline submissions** (py>=3, main.py, no runtime LLM) — the code-eval competition
- **3 degenerate all-digest** (ANIRUDDH-001, Yugenjr, shraddha-1210/Kairos) → output eval ~0
- **~13 safety violators** (scam→notify etc.) in v2 bench — catastrophic-cell risk
- Top output-est rivals (SeanRDC 0.989, shiva-reddy-1001 0.984, ronaksarda 0.978) all LLM-generated CSVs — strong on Aug 5 output eval, weak on Aug 6 code eval
- 28 rivals committed log.txt; most thin (<600 lines), several terminal dumps (0 user prompts) — transcript eval edge to us

## Eval events (from contest page)
- Aug 4: chat transcript eval → we are top-tier (depth, arc, benchmarks)
- Aug 5: output CSV eval → contested; we were #3 live; LLM rivals may excel here
- Aug 6: code zip eval → our strongest relative gain (offline deterministic vs 67% field)
- Aug 7: final + interview component

## Threats to top-5 (pending R3 profiles)
1. SeanRDC (Gemini output, rich evidence, real-looking CSV) — output-eval threat
2. 10-Mohan (safety 1.0, Antigravity, 93.3% self-eval) — but thin transcript
3. sonam002 / RedHoven (top real-offline, est 0.956)
4. unknown: top-10 live-leaderboard rivals we haven't identified from repos (R1 will tell)

## Preliminary read (will finalize when R1-R3 land)
- Output eval: we're ~#3 by live score; risk that 2-7 LLM-output rivals edge us → top-10 safe, top-3 contested
- Code eval: field-wide advantage; expect top-3
- Transcript: expect top-5
- Interview: mid-to-good (depth signals, one framing wobble)
- **Top-5 overall: plausible-to-likely** — pending leaderboard data + weights confirmation
