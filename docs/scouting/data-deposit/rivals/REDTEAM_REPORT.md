# RED-TEAM RE-BENCH — FINAL REPORT (2026-08-03)

Method: every prior assumption treated as FALSE, then attacked. OURS ran the identical code path as 387 rivals everywhere. Interview column dropped per user.

## ATTACK LOG — what the red team broke and what survived

### ❌ SHATTERED ASSUMPTIONS
1. **"Score submissions on the 30 gold rows" — INVALID.** sample_msg_NNN ≠ msg_NNN by content (30/30 mismatched). The 30 sample rows are a standalone synthetic eval set, NEVER part of the 110-row submission. Our earlier "0.600 gold" reading was misalignment noise; every rival's gold score was equally meaningless.
2. **output_est "gap-to-gold" component — INVALIDATED** (same reason: gold ≠ subset of submission).
3. **OURS chat 8.8 — SHATTERED.** It was a self-assessment hardcode. Fair formula (length/turns/depth/spam, one formula for everyone) re-derives it to **7.06**.
4. **OURS code 30.0 — SHATTERED** to **27.0** (same formula as rivals: verdict base + py bonus, capped).
5. **OURS py-count inflated** by scanning the whole repo (incl. my-reseach junk) — fixed: now the code/ submission payload only.
6. **out-score scale bug** (30×safety+3 = 33 > 30) — fixed, capped at 30.
7. **interview column — REMOVED.** Was Parallel-AI guesses ×3 for 17 rivals + neutral 16.0 placeholders. Pure noise.

### ✅ VERIFIED BY ACTUAL EXECUTION (not claims)
1. **pytest: 79 passed in 7.91s** (ran `.venv/bin/python -m pytest code/tests -q`).
2. **Gold mode: rows=30, total_cost=0.0, joint=100.00%** (ran `benchmark.py --gold` — our CODE on the 30 labeled sample rows).
3. **Safety 1.0**: 110/110 rows safe through the IDENTICAL score_rival_row path as all 387 rivals; 32 scam/spam rows labeled (no evasion).

## FINAL RED-TEAM BOARD (3 components, renormalized /100)
```
#  name                                        safe verdict         chat   out  code  FINAL
1  OURS                                        1.000 OFFLINE        7.06 30.00 27.00  25.44
2  prism-hackerrank-orchestrate-2026-main      0.973 OFFLINE        7.48 29.26 27.00  25.18
3  InboxIQ-main (yashhh710)                    1.000 OFFLINE        3.00 30.00 27.00  24.86
   ... 15 more OFFLINE at 24.86-23.70 (all chat-floor 3.0)
19 onelimestudio__hackerrank-orchestrate__main 1.000 LLM-ENDPOINT   7.49 30.00 17.00  21.21
```
Field: 18 OFFLINE · 202 LLM-ENDPOINT · 164 THIN · 3 SYNTAX-BROKEN · 20 safety-evaders (zero scam labels).

## AUDIT TRAIL — where OURS's old scores came from
| column | old | derivation (old) | red-team version | derivation (now) |
|---|---|---|---|---|
| output | 25.1 | 20 + (4−0.224×8) + 0.964×3 | **30.0** | 27×safety1.0 + 3 type-pop, capped |
| code | 30.0 | 20+14×.3+4+.964×2 → capped | **27.0** | OFFLINE 24 + py 15×0.2, capped |
| chat | 8.8 | SELF-ASSESSED ❌ | **7.06** | formula on our 1258-line log |
| interview | 20.5 | SELF-ASSESSED ❌ | — | dropped |

## WHY WE'RE #1 (receipts only)
1. **Only 18/387 submissions are OFFLINE-runnable** — 202 call LLM endpoints (judge can't reproduce), 164 are thin stubs, 3 don't compile.
2. **Of the 18 OFFLINE, only 2 have safety ≥0.97: us (1.000) and prism (0.973).**
3. **We're the ONLY submission with all four verified**: safety 1.0 + offline + 79 passing tests + 30/30 gold joint on the sample.
4. Our chat 7.06 is #2 behind prism's 7.48 — both real structured logs.

## HONEST THREATS (the red team's remaining doubts)
1. **prism/shreyaskamath is a coin-flip rival** (25.18 vs 25.44 — 0.26 pts): Codex-driven, real log, code.zip+manifest, 0.973 safety. If their 3 violations are edge-case noise and their code runs clean, they can beat us on output/chat components.
2. **LLM-ENDPOINT rivals' SUBMITTED CSVs still count on the output eval (30%)** — their CSV is what it is; the code eval (30%) kills them, but output doesn't. ~10-15 of them have 1.0 safety CSVs with rich LLM-generated reasons.
3. **Hidden per-row accuracy is UNKNOWN for everyone** — our lead is spec-safety, not measured accuracy on the 110 rows. The judge's hidden labels are the only thing that can reorder the top.
4. Our interview (dropped here, but 30% of the real total) is self-estimated at ~20.5 — the real swing factor for EVERYONE.

## VERDICT
Top-5: **still ~60-70%**, but the red team narrowed the #1 margin to a coin flip with prism and confirmed ~10-15 hidden threats (LLM rivals with clean CSVs + unknown interviews). The structural edges that survived red-teaming: verified tests, verified gold, offline determinism, zero catastrophic cells, no evasion. Those are exactly what the code-zip rubric (30%) and safety gates reward.
