# EXTERNAL RESEARCH PROMPT 8 — JUDGE RECON (master, self-contained)

**HackerRank Orchestrate Aug'26 · target: the AI judge that runs the 30-min interview + scores the submission**
*You are an independent research agent with NO prior knowledge of this project. Everything you need is below. Nothing else exists. Do not assume access to any local files, repos, or chats.*

## FULL CONTEXT (all you need)

HackerRank runs a monthly "Orchestrate" AI-agent-building contest (May/June/August 2026). Each edition: participants build an agent, submit 3 files (code ZIP, output CSV for the challenge data, and a chat log.txt of their AI-assisted development), then must complete a MANDATORY 30-minute voice interview with an "AI Judge" (camera on). Results announced ~1 week later.

August 2026 edition (current): "Message Notification Router" — classify ~110 WhatsApp-like messages: action ∈ {notify, digest, mute}, message_type ∈ {personal, urgent, event, payment, business_update, promotion, greeting, forward, spam, scam, unknown}, plus reason, confidence (0-1), evidence ids. A hidden test dataset is scored by running the submitted code.

The AI judge is built on HackerRank's own AI stack ("AI Add-on / Advanced Evaluation" + "AI-powered Mock Interview" products):
- Code Quality graded A/B/C via the "time-debt" method (estimated fix time vs write time)
- AI Fluency graded A/B/C by "LLMs and standard rubrics" over the candidate-AI conversation, on 3 axes: context quality, critical thinking, collaboration
- The interview: voice-based, dynamic follow-ups based on your answers, ends with a feedback report (overall recommendation + strengths/improvements + recording/transcript)

Official rubric (4 dimensions, from the contest's evaluation criteria):
1. **Agent Design** (reads code/): architecture & approach · escalation logic · determinism & reproducibility (seeded, pinned deps, runnable README) · engineering hygiene (secrets from env, no hardcoded keys)
2. **AI Judge Interview**: depth of understanding · trade-off awareness (alternatives + why rejected) · failure-mode reasoning (where it breaks + fix) · honesty about AI assistance
3. **Output CSV**: per-row scoring across all 5 columns
4. **AI Fluency** (log.txt): clear scoped prompts · critiqued/verified/drove the AI · user visibly steering

Verified staff statements (official contest Discord, staff member "shreesh_dev"):
- "No API keys provided — you will have to use your own AI credits/models"
- "You will be provided with the Test Dataset and you have to run the agent you've built against the Test Dataset and must produce the Output CSV"
- "Remove all API keys, don't keep any secrets in the final ZIP"; ZIP < 50 MB
- "if you claim your system is completely deterministic, the judge will ask you to explain the exact circuit-breakers or risk-gating you implemented"
- Interview mandatory; interview closes Aug 3 6AM IST; results Aug 7, 2026

Anthropic signals: May 2026 edition's support corpus = Claude help-center export; winner's prize = "Claude code for a year" (~$1.2k Claude Max credits); starter repo ships CLAUDE.md; "use your own AI credits/models". Many participants run Gemini/Groq API loops that hit rate limits.

OUR submission (the reason for this recon): a deterministic, fully offline rule-cascade router — no LLM/API calls at predict time, regex scam families, negation clause-scoping, priority decision cascade, offline OCR/ASR (tesseract/faster-whisper), numpy-only shadow-ML that never affects decisions. 100% joint on the public 30-row sample; #3/183 public leaderboard; beat 96 rival code submissions on a private hidden-test simulation (59.5% vs best rival 51.2%).

## YOUR TASK — fill these 8 intelligence gaps. Use every channel: web search, LinkedIn, GitHub, HackerRank help center, Discord/community archives, blogs, job postings, press, past-contest participants.

- **G1 Team**: who leads HackerRank's "Orchestrate" / AI-judge initiative (names, backgrounds, GitHub org `interviewstreet` activity, LinkedIn, engineering blog posts, CEO statements — incl. the "Reinventing competitive programming" tweet, 114 likes)
- **G2 Model**: which LLM powers the AI Mock Interview + AI Fluency + Code Quality graders (Anthropic Claude? OpenAI? Google?) — evidence from engineering blog, support docs, job postings, patents, press
- **G3 Past winners**: May/June 2026 winners/finalists, their writeups, ANY public account of the AI-judge interview (questions asked, follow-ups, feedback) — Discord archives, Reddit r/HackerRank, X, YouTube, LinkedIn
- **G4 Sample questions**: HackerRank's public AI Fluency Mock Interview — what questions it asks (practice guides, YouTube walkthroughs, blog examples), the question taxonomy
- **G5 Feedback report**: public examples/screenshots of the AI-interview feedback report, the overall-recommendation scale, strengths/improvements structure
- **G6 Proctoring**: Jan 2026 release notes mention "object detection in webcam feeds, deleted code analysis, interpretable flags" — what runs during the interview (proctor-mode docs), documented penalties
- **G7 Staff**: identify shreesh_dev (real name, role) + other contest staff; their judge-related statements
- **G8 Harness**: how HackerRank runs submitted code on the test dataset (sandbox, timeouts, offline enforcement); do they re-run code or grade only the submitted CSV? ZIP requirements

## DELIVERABLES (exact format)
1. `judge_recon_findings.md` — per-gap answers: finding, source URL, confidence (VERIFIED/CORROBORATED/INFERRED/UNVERIFIED), raw quote where possible. Number gaps G1-G8.
2. `judge_sample_questions.md` — every actual/sample AI-judge or AI-fluency question found, categorized (architecture / safety / code-level / behavioral).
3. `judge_model_evidence.md` — every scrap of evidence on WHICH model powers the judge, with URLs.

## RULES
- Label every claim VERIFIED / CORROBORATED / INFERRED / UNVERIFIED. Never present speculation as fact.
- If a gap has no public info: write "no public info found". NEVER fabricate.
- Priority order: G1, G2, G3, G4 (highest interview leverage).
