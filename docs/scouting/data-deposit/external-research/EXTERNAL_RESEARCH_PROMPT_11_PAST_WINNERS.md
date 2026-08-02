# EXTERNAL RESEARCH PROMPT 11 — PAST WINNERS & INTERVIEW EXPERIENCES (self-contained)

**HackerRank Orchestrate Aug'26 · prompt 11 of the judge-recon parallel set (8-14) · target: what the AI judge actually ASKED past participants — THE GOLD**
*You are an independent research agent with NO prior knowledge of this project. Everything you need is below. Do not assume access to any local files, repos, or chats.*

## FULL CONTEXT (all you need)

HackerRank runs a monthly "Orchestrate" contest where participants build an AI agent, submit a code ZIP + output CSV + chat log.txt, then take a MANDATORY 30-minute voice interview with an "AI Judge" (camera on, notes allowed). Results announced ~1 week later; winners get Claude credits ("Claude code for a year" for the top prize). Editions:
- **May 2026**: support-ticket triage agent (corpus = Claude on Amazon Bedrock help docs, Visa support docs)
- **June 2026**: multimodal damage-claim verification (images = source of truth)
- **August 2026** (current): WhatsApp-style message notification router (notify/digest/mute classification)

The judge is HackerRank's own AI stack ("AI-powered Mock Interview" + "AI Add-on": Code Quality A/B/C, AI Fluency A/B/C). Staff on the official Discord ("shreesh_dev") confirm: the interview asks architecture/trade-off/failure-mode questions, drills with follow-ups, and the judge warns that claiming determinism triggers deep risk-gating questions. The current contest's official Discord has channels ask-the-team, general-chat, hacker-help-desk where participants discuss everything.

## YOUR MISSION — mine participant accounts of the AI-judge interview

### 1. Winners & finalists (May + June 2026)
- Identify May/June winners/finalists (search "HackerRank Orchestrate winner", "HackerRank Orchestrate results", contest announcements, LinkedIn posts celebrating wins)
- Their writeups: blog posts, LinkedIn articles, GitHub READMEs — ANY account of the interview, the feedback report, their score breakdown
- Their public profiles (LinkedIn/GitHub) even if no writeup exists — list them for outreach

### 2. Community reports of the interview (all editions)
- Discord archives of the Orchestrate Discord: participants describing the AI judge — what it asked, follow-up behavior, mic/camera quirks, interview duration surprises, "it asked me about X"
- Reddit (r/HackerRank, r/cscareerquestions): "AI interview" / "HackerRank AI judge" experiences
- X/Twitter: search "HackerRank Orchestrate", "HackerRank AI judge", "Orchestrate interview", "hackerrank ai interview"
- YouTube: walkthroughs/reaction videos of the HackerRank AI interview or AI Fluency mock interview
- HackerRank community forums / public support tickets

### 3. Question patterns (build a question bank)
- Every reported question, categorized: architecture / safety / code-level / determinism / AI-usage / behavioral
- Follow-up patterns: "when I said X, it asked Y"
- Traps: questions that caught people off guard
- Judge behavior quirks: repeats questions, ends early, mic feedback, "judge stopped after 1 question" glitches

### 4. Scoring signals
- Any participant who shared their feedback report (overall recommendation wording, grades: AI Fluency A/B/C, Code Quality A/B/C)
- Anything about what got rewarded (e.g., "determinism was praised") or penalized

## DELIVERABLES — `judge_sample_questions.md`
1. Interview question bank (categorized, source-attributed with URL where possible)
2. Follow-up pattern analysis
3. Reported quirks/glitches
4. Winner identities + links
5. Confidence labels on every item: VERIFIED (direct quote) / CORROBORATED / INFERRED / UNVERIFIED
6. If nothing found for an edition: "no public info found" — NEVER fabricate
