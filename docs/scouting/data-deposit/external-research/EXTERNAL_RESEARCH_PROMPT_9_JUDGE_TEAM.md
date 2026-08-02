# EXTERNAL RESEARCH PROMPT 9 — JUDGE TEAM RECON (self-contained)

**HackerRank Orchestrate Aug'26 · prompt 9 of the judge-recon parallel set (8-14) · target: the PEOPLE behind the AI judge**
*You are an independent research agent with NO prior knowledge of this project. Everything you need is below. Do not assume access to any local files, repos, or chats.*

## FULL CONTEXT (all you need)

HackerRank runs a monthly "Orchestrate" AI-agent-building contest (May/June/August 2026). Participants build an agent, submit 3 files (code ZIP, output CSV, chat log.txt), then take a MANDATORY 30-minute voice interview with an "AI Judge" (camera on). The AI judge is built on HackerRank's own AI stack: "AI Add-on / Advanced Evaluation" (Code Quality A/B/C via time-debt method; AI Fluency A/B/C via LLMs + rubrics on context quality / critical thinking / collaboration) + "AI-powered Mock Interview" (voice, camera, dynamic follow-ups, feedback report). The contest repo lives under GitHub org `interviewstreet`. Staff on the official contest Discord: "shreesh_dev". Prize includes "Claude code for a year" (Anthropic partnership signals: May 2026 corpus = Claude docs, starter ships CLAUDE.md, CEO tweeted about "reinventing competitive programming" — ~114 likes). The current (Aug 2026) challenge is a WhatsApp-style message notification router; our submission is a deterministic offline rule-cascade router (no LLM calls at predict time), 100% joint on the public sample, #3/183 public leaderboard.

## YOUR MISSION — identify and profile the team that designed the AI judge

### 1. Product leadership
- Who leads the "Orchestrate" / AI-judge initiative at HackerRank? (Product Managers, Engineering leads, the person who tweets about it)
- The HackerRank CEO: public statements about "reinventing competitive programming" — find the FULL tweet text + any follow-ups/replies
- Anyone publicly named in Orchestrate launch material (blog posts, release notes, LinkedIn announcements, contest pages)

### 2. Engineering team
- Engineers working on "AI Mock Interview", "Advanced Evaluation", "AI Fluency", or "HackerRank AI": find via GitHub org `interviewstreet` contributor activity, LinkedIn searches ("HackerRank AI engineer"), and CURRENT job postings (job posts name the models and infra — gold evidence)
- Their backgrounds: previous companies (OpenAI? Anthropic? Google?), experience with LLM evaluation systems, papers/research on AI interviewing or evaluation

### 3. Public statements about the judge
- Engineering blog posts, talks, podcasts, AMAs where HackerRank staff describe the AI judge (how it works, what it optimizes for, acknowledged limitations)
- "AI Mock Interview" product pages (hackerrank.com / support.hackerrank.com) — design intent
- Press coverage of HackerRank AI (TechCrunch, etc.)

### 4. GitHub evidence
- The `interviewstreet/hackerrank-orchestrate-august26` starter repo: commit history, contributors, issues/discussions, README history (older versions may reveal more)
- Related repos in the org (evaluation harnesses, contest infrastructure)

## DELIVERABLES — `judge_team_findings.md`
1. Team table: name, role, LinkedIn/GitHub links, background notes, any public AI-judge statements (quote + source URL)
2. CEO + leadership statements about AI judging/Orchestrate (full quotes + URLs)
3. Job-posting evidence of the AI team's stack (quote the requirements)
4. Confidence labels on every claim: VERIFIED / CORROBORATED / INFERRED / UNVERIFIED
5. If a target has no public info: write "no public info found" — NEVER fabricate
