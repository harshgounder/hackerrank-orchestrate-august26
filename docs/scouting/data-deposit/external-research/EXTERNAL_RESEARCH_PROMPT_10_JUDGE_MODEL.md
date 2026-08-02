# EXTERNAL RESEARCH PROMPT 10 — JUDGE MODEL RECON (self-contained)

**HackerRank Orchestrate Aug'26 · prompt 10 of the judge-recon parallel set (8-14) · target: the MODEL + architecture behind the AI judge**
*You are an independent research agent with NO prior knowledge of this project. Everything you need is below. Do not assume access to any local files, repos, or chats.*

## FULL CONTEXT (all you need)

HackerRank runs a monthly "Orchestrate" AI-agent-building contest (May/June/August 2026). Participants submit a code ZIP + output CSV + chat log.txt, then take a MANDATORY 30-minute voice interview with an "AI Judge" (camera on). The judge is HackerRank's own AI stack:
- **AI Add-on / Advanced Evaluation** (their Screen product): Code Quality graded A/B/C via the "time-debt" method (estimated fix-time vs write-time ratio); AI Fluency graded A/B/C via "LLMs and standard rubrics" analyzing candidate-AI conversations on 3 axes (context quality, critical thinking, collaboration). Their support doc states: "HackerRank provides a prompt listing specific rules and issues to the AI model along with the candidate's code. The AI generates feedback... organized into categories."
- **AI-powered Mock Interview**: voice-based, camera-on, dynamic follow-up questions based on answers, ends with a feedback report (overall recommendation + strengths/improvements + recording/transcript).

Anthropic signals: the May 2026 edition's support corpus was a Claude help-center export (thousands of Claude/Bedrock docs); the winner's prize = "Claude code for a year" (~$1.2k Claude Max credits); the starter repo ships a CLAUDE.md file; staff said "use your own AI credits/models". The current (Aug 2026) challenge is a WhatsApp-style message router; our submission is deterministic, fully offline, zero API calls at predict time. Staff warning (verbatim): "if you claim your system is completely deterministic, the judge will ask you to explain the exact circuit-breakers or risk-gating you implemented."

## YOUR MISSION — evidence on the model + architecture

### 1. Which LLM
- Search HackerRank engineering blog, support docs, release notes, press, patents, job postings, LinkedIn for the model powering: AI Mock Interview, AI Fluency evaluation, Code Quality evaluation, Advanced Evaluation
- Look for: "Claude", "Anthropic", "Bedrock", "GPT", "Azure OpenAI", "Gemini", "Vertex" in HackerRank AI contexts
- HackerRank's public AI partnership announcements (find dates and scope — especially any Anthropic partnership)
- Fine-tuned vs prompted base model? Evidence either way

### 2. Architecture of the interview
- The voice pipeline: speech-to-text (which STT?), the LLM core, text-to-speech (which TTS?) — evidence from HackerRank docs/jobs/bug reports
- The "rubric prompt" pattern (see context quote) — anything more specific: prompt structure, evaluation flow, grading rubric
- Follow-up generation: how the judge decides to drill deeper (heuristic? model-initiated?)

### 3. Model behavior profile (interview-judge context)
- Based on the identified model (e.g., if Claude): behavioral traits relevant to an interview judge — follow-up persistence, code-reading ability, hallucination tendencies, how it handles determinism/risk claims, questioning style
- Known weaknesses of that model in evaluation contexts (so we can pre-empt them)
- If the model is unidentified: build a generic "what to expect from an LLM interview judge" profile from the product docs + any public demos

## DELIVERABLES — `judge_model_evidence.md`
1. Model verdict: which LLM(s) power the judge + the evidence chain (every quote + URL)
2. Architecture description (text): candidate code → ? → grades; voice → STT → LLM → TTS
3. Behavioral profile of the model in an interview-judge role (with confidence labels)
4. Confidence labels on every claim: VERIFIED / CORROBORATED / INFERRED / UNVERIFIED
5. If no public evidence: "no public info found" — NEVER fabricate
