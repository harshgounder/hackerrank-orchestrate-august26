# EXTERNAL RESEARCH PROMPT 13 — COMMUNITY & STAFF MINING (self-contained)

**HackerRank Orchestrate Aug'26 · prompt 13 of the judge-recon parallel set (8-14) · target: staff identity + community intel**
*You are an independent research agent with NO prior knowledge of this project. Everything you need is below. Do not assume access to any local files, repos, or chats.*

## FULL CONTEXT (all you need)

HackerRank runs a monthly "Orchestrate" AI-agent contest (May/June/Aug 2026) with a MANDATORY 30-minute AI-judge voice interview after submission (camera on). The judge = HackerRank's "AI-powered Mock Interview" + "AI Add-on / Advanced Evaluation" (Code Quality A/B/C via time-debt; AI Fluency A/B/C via LLMs + rubrics). The contest has an official Discord server (channels: ask-the-team, general-chat, hacker-help-desk) where a staff member named **shreesh_dev** answers questions. Verified staff statements so far:
- "No API keys provided — you will have to use your own AI credits/models"
- "You will be provided with the Test Dataset and you have to run the agent you've built against the Test Dataset and must produce the Output CSV"
- "Remove all API keys, don't keep any secrets in the final ZIP"
- "if you claim your system is completely deterministic, the judge will ask you to explain the exact circuit-breakers or risk-gating you implemented"
- "Voice call, 30 minutes, camera on, MANDATORY (submission not successful until interview done)"
- Three question axes: architecture (why structured this way, zero-bloat vs monolith), safety & hallucinations (fall-back paths, edge cases, escalate vs guess), code-level (memory management, retrieval strategy)

HackerRank's CEO tweeted about "reinventing competitive programming" (~114 likes). Winners get "Claude code for a year". Participants openly discuss builds, Gemini/Groq API rate limits, and interview prep on the Discord, Reddit, and X. The current (Aug 2026) challenge: WhatsApp-style message notification router.

## YOUR MISSION — staff identity + external community mining

### 1. Staff identity (G7)
- Identify **shreesh_dev**: real name, role at HackerRank (search "shreesh HackerRank", LinkedIn, GitHub), other statements about the AI judge
- Other staff in the Orchestrate Discord (names/roles)
- Compile staff ADVICE about the interview across editions (they've told participants what to expect — recurring answers = implicit scoring checklist)

### 2. External community mining
- Reddit r/HackerRank: threads on "Orchestrate", "AI mock interview", "AI judge", "HackerRank AI interview experience" — extract participant accounts (questions, quirks, outcomes)
- X/Twitter: "HackerRank Orchestrate", "HackerRank AI judge", "Orchestrate Aug", "hackerrank contest interview" — participant threads, staff announcements, the CEO tweet (full text + notable replies — replies often contain judging questions!)
- HackerRank community forums: AI-interview discussion threads
- YouTube: walkthroughs of the HackerRank AI mock interview / AI fluency interview
- LinkedIn: participants posting "I won HackerRank Orchestrate" / "completed the AI interview" — posts sometimes quote the judge

### 3. Cross-edition patterns
- Staff themes across editions (determinism, no API keys, interview mandatory, evaluation criteria) — compile as an implicit scoring checklist
- Any participant who documented the FULL interview transcript publicly (holy grail — copy it)

## DELIVERABLES — `judge_community_findings.md`
1. Staff identity dossier (name, role, links, judge-related statements with quotes + URLs)
2. External participant accounts (Reddit/X/YouTube/LinkedIn) — quoted, with URLs
3. The CEO tweet full text + notable replies
4. Cross-edition staff themes (implicit scoring checklist)
5. Confidence labels: VERIFIED / CORROBORATED / INFERRED / UNVERIFIED
6. If nothing found: "no public info found" — NEVER fabricate
