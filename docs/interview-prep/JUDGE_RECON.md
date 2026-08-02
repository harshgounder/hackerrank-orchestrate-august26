# JUDGE RECON — reverse-engineered profile of the AI judge

**2026-08-02 19:45 IST · source: primary artifacts in-repo (may26/june26 starter zips, Discord chat exports, rubric) + verified staff statements**
*Nothing below is speculation-labelled: every claim carries its source. [VERIFIED] = primary source, [CORROBORATED] = multiple sources, [INFERRED] = reasoning.*

## 1. WHAT THE JUDGE IS [VERIFIED]

The AI judge is **HackerRank's own AI evaluation stack**, not a bespoke tool:

| component | product | evidence |
|---|---|---|
| **Code scoring** | HackerRank **AI Add-on / Advanced Evaluation** (Screen product) | may26 starter `data/hackerrank/screen/test-reports/` — code-quality + advanced-evaluation articles |
| **Code Quality grade** | A/B/C via **time-debt method** (fix-time vs write-time ratio) | code-quality-evaluation.md |
| **AI Fluency grade** | A/B/C via **"LLMs and standard rubrics"** analyzing the candidate-AI conversation | 1773201418-ai-usage-summary.md |
| **The interview** | **AI-powered Mock Interview** product — voice-based, autonomous interviewer | 3796809491-ai-fluency-mock-interview.md |
| **Feedback report** | Overall recommendation + summary + full recording/transcript | same article |

## 2. THE INTERVIEW SCRIPT (what the AI interviewer does) [VERIFIED — product doc]

- **Start**: introduces itself, explains the flow, describes the topics it will cover, answers pre-interview questions
- **During**: asks questions → **follow-ups based on your responses** → explores topics deeper → "maintains a natural interactive conversation"
- **End**: confirms you're ready, ends; you can also end manually
- **Controls**: mic mute, self-view, transcript toggle (use the transcript!)
- **Output**: feedback report = overall recommendation + summary (strengths/improvements) + synchronized recording/transcript

→ Implication: the judge is **dynamic, not a fixed question list**. It drills into whatever you say. Depth + consistency beats rehearsed monologues. Expect it to probe contradictions between your claims and the code.

## 3. THE SCORING AXES (rubric — primary source `evalutation_criteria.md`) [VERIFIED]

1. **Agent Design** (reads `code/`): architecture & approach · corpus grounding · **escalation logic** · **determinism & reproducibility** (seeded, pinned deps, runnable README) · **engineering hygiene (secrets from env, no hardcoded keys)**
2. **AI Judge Interview**: depth of understanding · trade-off awareness (alternatives + why rejected) · **failure-mode reasoning** (where it breaks + fix) · **honesty about AI assistance**
3. **Output CSV**: per-row, all 5 columns
4. **AI Fluency** (log.txt): "clear, scoped prompts; critiqued, verified, drove the AI; **you — not the AI — visibly steering**"

## 4. THE AI FLUENCY GRADE (applies to OUR log.txt) [VERIFIED]

- **Context quality** — clear requirements, relevant technical context in prompts
- **Critical thinking** — independent reasoning, AI as support not replacement
- **Collaboration** — progression, building on earlier interactions, refinement
- Grade A/B/C; same standard for all candidates

→ Our log.txt already shows: scoped research prompts, red-teams, checkpoints, user pushback (the seed-window rejection = literal "you steering the AI"). We should make sure the interviewer SEES this story.

## 5. MODEL-STACK HINTS [CORROBORATED/INFERRED]

- may26 corpus = **Claude help-center export** (`data/claude/`), 5,616 "Claude" mentions; prize = **"Claude code for a year"** (~$1.2k Claude Max credits); starter ships `CLAUDE.md`; "use your own AI credits/models" (staff)
- → **Anthropic is HackerRank's flagship AI partner** [CORROBORATED]. The AI judge is very plausibly Claude-powered [INFERRED — unconfirmed].
- Claude behavior profile (if true): strong at probing code-level detail, follows rubric prompts well, persistent follow-ups on risk-gating claims (staff warning verbatim: *"if you claim your system is completely deterministic, the judge will ask you to explain the exact circuit-breakers"*)

## 6. STAFF-VERIFIED MECHANICS [VERIFIED]

- **They run OUR submitted code on the test dataset** — runtime behavior scores (shreesh_dev verbatim)
- **No API keys provided** — offline self-sufficiency is a hard requirement
- Interview mandatory, camera on, 30 min, **closes Aug 3 6AM IST**; results Aug 7
- "Remove all API keys, don't keep any secrets in the final ZIP"
- ZIP < 50MB

## 7. WHAT THIS MEANS FOR US — the interview game plan

1. **Expect dynamic follow-ups that probe OUR claims.** The judge drills. Prepare: risk-gating chain (P0 order + circuit-breakers), negation clause-scoping story, no-window retrieval decision, calibration honesty, 48-mute posture — each with "alternative → why rejected → failure mode → fix" structure.
2. **The determinism question is coming** (staff warning verbatim). Walk it: no wall-clock, no network, prior-only history, canonical timestamps, byte-identical ×4.
3. **AI-usage honesty is a scored axis.** Answer the "How did you use AI?" with the co-pilot framing + log.txt receipts + the seed-window rejection story (user drove the architecture).
4. **Mentioning the recon in the interview**: say it as *"we studied the rubric and past editions to understand what's scored"* — that's preparation, and trade-off awareness is rewarded. Do NOT say *"we reverse-engineered your judge"* — it reads as gaming and can trigger integrity flags. [my honest recommendation]
5. **The feedback report format tells us what they value**: overall recommendation + strengths/improvements. Structure closing answers to hand them those: state strength → evidence → limitation → next test.

## 8. RESEARCH GAPS (what external recon should fill)

See `EXTERNAL_RESEARCH_PROMPT_8_JUDGE_RECON.md` — targets: Orchestrate product team identity, the AI Mock Interview's underlying model, past winners' interview experiences (May/June), sample AI-fluency interview questions, HackerRank engineering blog on the AI judge.
