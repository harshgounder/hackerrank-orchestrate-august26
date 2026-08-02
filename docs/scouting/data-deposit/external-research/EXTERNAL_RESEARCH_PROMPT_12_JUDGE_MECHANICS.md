# EXTERNAL RESEARCH PROMPT 12 — JUDGE MECHANICS (feedback report, proctoring, hidden-test harness)

**HackerRank Orchestrate Aug'26 · prompt 12 of the judge-recon parallel set (9-14) · target: the MECHANICAL details of judging**
*You are one of several parallel recon agents. Cover ONLY this scope. Deliverables at the bottom.*

## Context
HackerRank's "Orchestrate" contest (May/June/Aug 2026): 3 files submitted (code ZIP, output CSV, chat log.txt), then a mandatory 30-min AI-judge voice interview. We know: the judge is HackerRank's "AI Add-on / Advanced Evaluation" + "AI-powered Mock Interview" products; the interview produces a feedback report (overall recommendation + summary + recording/transcript). The Jan 2026 release notes mention new integrity signals: "object detection in webcam feeds, deleted code analysis, interpretable flags". Staff (verbatim): "You will be provided with the Test Dataset and you have to run the agent you've built against the Test Dataset and must produce the Output CSV." ZIP must be < 50MB, no API keys.

## Mission — nail the mechanics

### 1. The feedback report (G5)
- Find public examples/screenshots of HackerRank AI-interview feedback reports: overall recommendation wording, the recommendation scale (hire/consider/no-hire? A/B/C? numeric?), strengths/improvements section structure
- The AI Fluency mock interview feedback (public feature on hackerrank.com — Prepare tab): what does the free/credit-based practice interview report?
- Section-level feedback: what sections are scored in an AI interview

### 2. Proctoring & integrity (G6)
- The Jan 2026 release notes: "object detection in webcam feeds" (what objects? phones? faces?), "deleted code analysis", "interpretable flags" — details from HackerRank's proctor-mode docs (articles/5663779659-proctor-mode)
- What runs during the AI interview: webcam analysis? eye tracking? tab-switch detection? audio environment checks?
- Documented penalties for integrity flags (does a flag = automatic disqualification?)

### 3. The hidden-test harness (G8)
- How HackerRank executes submitted code on the test dataset: sandbox details, timeouts, runtimes available, offline enforcement (no network)
- Do they RE-RUN our code or grade only our output.csv? Evidence from: may26 README ("run your agent on these" → they expect us to run locally and submit output), the support-ticket mechanic, any participant report of the judge mentioning code execution
- The ZIP requirements: what's excluded (venvs, node_modules, data/, CSVs), the 50MB cap, how the transcript (log.txt) is validated (AGENTS.md says "transcript logging" — what format do they expect?)

### 4. The code-quality + AI-fluency graders
- The time-debt method details: how "fix time" is computed (comments? LLM estimate?), what maps to A/B/C
- The AI Fluency grader: what exactly it reads (the log.txt for Orchestrate — or in-test assistant chats?), how "context quality / critical thinking / collaboration" are operationalized

## Deliverables
`judge_mechanics_findings.md`:
1. Feedback report anatomy + recommendation scale (with examples/URLs)
2. Proctoring checklist (what's watched during the interview)
3. Hidden-test harness evidence (re-run vs grade-only verdict + sources)
4. Grader operationalization (time-debt + AI-fluency specifics)
5. Confidence labels on every claim: VERIFIED / CORROBORATED / INFERRED / UNVERIFIED
6. If no public info: "no public info found" — NEVER fabricate
