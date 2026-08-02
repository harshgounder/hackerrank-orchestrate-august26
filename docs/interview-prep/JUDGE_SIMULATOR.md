# JUDGE SIMULATOR — mock the AI judge (Chakra)

**2026-08-02 21:40 IST · `judge_simulator.py` — a runnable, highest-fidelity mock of HackerRank's AI judge interview**
*Built from VERIFIED recon: the Behind-the-Scenes blog's exact rubric + flow, the Chakra product page's documented behaviors, May correlation data, and staff quotes.*

## Run it

```bash
cd ~/hackerrank-orchestrate-august26
.venv/bin/python docs/interview-prep/judge_simulator.py        # full 5-phase interview
```

Answer out loud (voice-to-text or type). Type `hint` for the answer skeleton, `end` to stop early.

## What it models (and the evidence for each)

| behavior | modeled | verified source |
|---|---|---|
| 5-phase flow: pitch → framing/failure → deep-dive → production/monitoring → AI-tool usage | ✅ | BTS blog verbatim: "asks an opening pitch, probes problem framing and failure modes, runs a technical deep-dive into the candidate's code, testing, asks about production viability and monitoring, and probes how the candidate worked with their AI tools" |
| Adaptive depth probing (strong answer → harder follow-up; weak → hint + re-ask) | ✅ | Chakra product page: "adapting in real time, probing for depth", "escalating difficulty after correct answers" |
| Derailment refusal | ✅ | Chakra product page verbatim redirect: "That's a great question, and I'm happy to come back to it later. For now, let's stay focused on your technical experience." |
| Rubric scoring: technical depth 40 / understanding 25 / communication 20 / honesty 15 | ✅ | BTS blog verbatim weights |
| Feedback report: dimension scores + overall recommendation + strengths/improvements | ✅ | Chakra report structure (recommendation, summary, evidence) |
| Determinism cross-exam chain | ✅ | staff verbatim: "if you claim your system is completely deterministic, the judge will ask you to explain the exact circuit-breakers or risk-gating" |
| Question bank tuned to OUR submission (incl. KNOWN_LIMITATIONS probes) | ✅ | our architecture + weakness audit |

## Honest fidelity limits

- The real Chakra is Claude live + OpenAI transcript scoring — semantic understanding far beyond our keyword scorer. Treat scores as directional (PASS vs WEAK), not absolute.
- Real follow-ups are generated from YOUR answer content, not a fixed drill tree. Our tree covers the verified probable chains.
- The real report includes the recording/transcript; ours is text-only.

## Best use

1. Run the full interview once cold (find where you go weak)
2. Run it again with the battle-plan answers (target: 3+ "strong" drills per phase)
3. Drill phase 2-3 repeatedly — that's where the 40% technical-depth points live

## Question tree (also in PREDICTED_QUESTION_TREE.md)

Every question in the simulator is drawn from the predicted tree — probabilities, follow-up chains, and model answers live there.
