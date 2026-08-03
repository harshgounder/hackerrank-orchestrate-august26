# WIN-CALIBRATED STANDARD — 2026-08-03

## The verified mechanism (R1 sources: official HackerRank formula + June/May final boards)
- **Final /100 = Chat(0-10) + Interview(0-30) + Output(0-30) + Code ZIP(0-30) — PLAIN SUM.** (Component maxima ARE the weights.)
- **Compensatory scoring**: 2 exceptional 30-pt components outweigh a middling one. No single profile wins every edition.
- **June**: output was the compressed bottleneck — top-10 ALL scored 11.4-16.2 (hidden eval brutal). Interview (20.1-25.2) + Code (20.1-27.6) differentiated. Winner Sristee: Chat 6.5 + Intv 25.2 (#1) + Out 13.5 + Code 27.3 (#2) = 72.5.
- **May**: output differentiated. Winner Saai: Out 22.8 (#1) + Code 26.4 (#1) + Intv 18.6 (weak) = 76.0.
- **Bars**: June top-8 floor 68.1 (May 72.4) · winners 72.5-76.0 · #1-#10 spread 5.0 (June) / 3.7 (May) · #8-#9 gap 0.1.
- **Interview = 30 pts AND first tiebreak** → the highest-leverage single component.

## Why she won (deep)
1. June's hidden output eval compressed EVERYONE (top-10 range 11.4-16.2 = 5 pts of total spread). Nobody could separate on output.
2. That left interview + code = 60 pts as the arena. She scored 84% of interview max (25.2, best in top-10) + 91% of code max (27.3, 2nd).
3. Her code earned 27.3 via exactly the rubric's language: bounded agentic loop (measured caps, one-nudge retries), deterministic post-hoc safety gate with a documented bug-fix arc, three-tier schema coercion, field-level honest evaluation. "Agent architecture + robustness + rigor."
4. Her chat was merely 6.5 (top-10's ~median) and output merely 13.5 (mid) — she did not lead those. She won on the two differentiators.
5. **Creativity/features/engineering > output IS how June was won** — but May was won by output. The winner adapts to the edition's bottleneck.

## Recalibrated August standard (applied to our field)
- **OURS (neutral assumptions)**: chat 8.6 + intv 16.0 (neutral) + out 30.0 (spec proxy) + code-zip rubric 28.5 = **83.1 → #1/387**
- **Top-5 cut (est)**: 73.8 (onelimestudio) — above the 68.1 June floor
- **Scenario table (all TOP-5 vs June bar 68.1)**:
  | intv \ out-real | 15 | 20 | 25 |
  |---|---|---|---|
  | 16 | 68.1 ✓ | 73.1 ✓ | 78.1 ✓ |
  | 18 | 70.1 ✓ | 75.1 ✓ | 80.1 ✓ |
  | 20 | 72.1 ✓ | 77.1 ✓ | 82.1 ✓ |
  | 22 | 74.1 ✓ | 79.1 ✓ | 84.1 ✓ |
  | 24 | 76.1 ✓ | 81.1 ✓ | 86.1 ✓ |
  **ALL 15 scenarios clear the June top-8 floor.** Only an interview <16 combined with hidden-output <15 (both unlikely given verified gold/spec performance + interviewer's positive close) drops us to the bubble.
- **Rivals in striking range**: prism (77.4 — real code, multimodal, 48 tests), 9046balaji (74.8 — needs R3-intv 24 to stay there; Ollama-dependent), onelimestudio (73.8 — LLM-hybrid, 0 tests).

## Caveats (unchanged honesty)
- "out 30.0" = spec-safety proxy; hidden output will compress (June: 11.4-16.2). Our 30/30 verified gold + calibration is the strongest known position heading into it.
- Code-zip rubric 24-28.5 = my hand-grounded proxy from full code reads, not the judge's score.
- Interview neutral 16 for unprofiled rivals; R3-rated ones carry their estimate.
- The one uncontrollable: interview score (Aug 5). Given the interviewer's unprompted "understands everything in depth, genuinely done things," <16 is a tail risk, not the base case.
