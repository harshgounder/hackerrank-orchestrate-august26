# EXTERNAL RESEARCH PROMPT 10 — JUDGE MODEL RECON (which LLM powers the AI judge)

**HackerRank Orchestrate Aug'26 · prompt 10 of the judge-recon parallel set (9-14) · target: the MODEL + architecture behind the AI judge**
*You are one of several parallel recon agents. Cover ONLY this scope. Deliverables at the bottom.*

## Context
HackerRank's "Orchestrate" contest (May/June/Aug 2026) runs a mandatory 30-min voice interview with an "AI Judge" + grades code and chat transcripts. We know it's HackerRank's own AI stack: "AI Add-on / Advanced Evaluation" (Code Quality graded A/B/C via time-debt method; AI Fluency graded A/B/C via "LLMs and standard rubrics") and "AI-powered Mock Interview" (voice, camera, dynamic follow-ups). The may edition's support corpus was a Claude help-center export, the prize is "Claude code for a year", and the starter ships CLAUDE.md → Anthropic partnership is likely. We need PROOF of which model(s) the judge actually runs, and how the evaluation pipeline is built.

## Mission — evidence on the model + architecture

### 1. Which LLM
- Search HackerRank engineering blog, support docs, release notes, press, patents, job postings, LinkedIn posts for the model powering: AI Mock Interview, AI Fluency evaluation, Code Quality evaluation, Advanced Evaluation
- Look for: "Claude", "Anthropic", "Bedrock", "GPT", "Azure OpenAI", "Gemini", "Vertex" in HackerRank AI contexts
- HackerRank's public AI partnership announcements (they've announced Anthropic partnerships — find the dates and scope)
- Do the graders run a fine-tuned model or a prompted base model? Evidence either way

### 2. Architecture of the interview
- How the voice pipeline works: STT (speech-to-text), the LLM core, TTS (voice output) — evidence from HackerRank docs/jobs/bugs
- The "rubric prompt" pattern: support docs say "HackerRank provides a prompt listing specific rules and issues to the AI model along with the candidate's code" — find anything more specific (prompt structure, evaluation flow)
- Follow-up generation: how the judge decides to drill deeper (heuristic? model-initiated?)

### 3. Model behavior profile
- Based on the identified model (e.g., if Claude): known behavioral traits relevant to an interview judge — follow-up persistence, code-reading ability, hallucination tendencies, how it handles "determinism" claims, safety/risk questioning style
- Known weaknesses of that model in evaluation contexts (so we can pre-empt them)

## Deliverables
`judge_model_evidence.md`:
1. Model verdict: which LLM(s) power the judge + the evidence chain (every quote + URL)
2. Architecture diagram (text): candidate code → ? → grades; voice → STT → LLM → TTS
3. Behavioral profile of the model in an interview-judge role (with confidence labels)
4. Confidence labels: VERIFIED / CORROBORATED / INFERRED / UNVERIFIED
5. If no public evidence: "no public info found" — NEVER fabricate
