# EXTERNAL RESEARCH PROMPT 12 — JUDGE MECHANICS (self-contained)

**HackerRank Orchestrate Aug'26 · prompt 12 of the judge-recon parallel set (8-14) · target: the MECHANICAL details of judging**
*You are an independent research agent with NO prior knowledge of this project. Everything you need is below. Do not assume access to any local files, repos, or chats.*

## FULL CONTEXT (all you need)

HackerRank runs a monthly "Orchestrate" AI-agent contest (May/June/Aug 2026). Submission = 3 files: code ZIP (< 50 MB, no API keys, no venvs/node_modules/data), output CSV (predictions on the challenge data), chat log.txt (transcript of AI-assisted development). Then a MANDATORY 30-min AI-judge voice interview (camera on). Results ~1 week later.

The judge = HackerRank's own AI stack:
- **AI Add-on / Advanced Evaluation** (their Screen product): Code Quality graded A/B/C via "time-debt" method; AI Fluency graded A/B/C via "LLMs and standard rubrics" over the candidate-AI conversation (axes: context quality, critical thinking, collaboration). Their doc: "HackerRank provides a prompt listing specific rules and issues to the AI model along with the candidate's code."
- **AI-powered Mock Interview**: voice, camera, dynamic follow-ups, feedback report (overall recommendation + summary + recording/transcript).

Verified staff statements (Discord, "shreesh_dev"): "You will be provided with the Test Dataset and you have to run the agent you've built against the Test Dataset and must produce the Output CSV." / "No API keys provided — you will have to use your own AI credits/models" / "Remove all API keys, don't keep any secrets in the final ZIP". HackerRank's January 2026 release notes mention new integrity signals: "object detection in webcam feeds and deleted code analysis" plus "clear, interpretable flags and reports highlighting suspicious activity with supporting evidence, while override controls ensure human judgment remains part of the evaluation process."

The current (Aug 2026) challenge: WhatsApp-style message notification router. Our submission: deterministic offline rule-cascade router (no LLM/API at predict time), 100% joint on public sample, #3/183 leaderboard.

## YOUR MISSION — nail the mechanics

### 1. The feedback report (G5)
- Find public examples/screenshots of HackerRank AI-interview feedback reports: overall recommendation wording, the recommendation scale (hire/consider/no-hire? A/B/C? numeric?), strengths/improvements structure
- The AI Fluency mock interview (public feature: hackerrank.com → Prepare tab → "AI-powered Mock Interviews" → AI Fluency): what does its report contain? What do free/credit-based attempts show?
- Section-level feedback: which sections are scored in an AI interview

### 2. Proctoring & integrity (G6)
- Details of proctor mode (HackerRank support article: proctor-mode): what is monitored — webcam object detection (what objects?), tab-switch detection, audio checks, eye tracking?
- What runs during the AI interview specifically
- Documented penalties for integrity flags (auto-disqualification? human review?)

### 3. The hidden-test harness (G8)
- How HackerRank executes submitted code on the test dataset: sandbox, timeouts, available runtimes, offline enforcement (no network)
- Do they RE-RUN our code or grade only our submitted output.csv? Evidence from: the May 2026 starter README ("run your agent on these" — participants run locally and submit output), staff quotes above, participant reports of the judge mentioning code execution
- ZIP requirements detail: what's excluded, the 50MB cap, transcript (log.txt) validation expectations

### 4. The graders (code quality + AI fluency)
- The time-debt method: how "fix time" is estimated (LLM? heuristics?), what maps to A/B/C
- The AI Fluency grader: what exactly it reads for Orchestrate (the log.txt? in-test assistant chats?), how the 3 axes are operationalized

## DELIVERABLES — `judge_mechanics_findings.md`
1. Feedback report anatomy + recommendation scale (examples/URLs)
2. Proctoring checklist (what's watched during the interview)
3. Hidden-test harness verdict (re-run vs grade-only + sources)
4. Grader operationalization (time-debt + AI-fluency specifics)
5. Confidence labels on every claim: VERIFIED / CORROBORATED / INFERRED / UNVERIFIED
6. If no public info: "no public info found" — NEVER fabricate
