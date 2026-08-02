# EXTERNAL RESEARCH PROMPT 9 — JUDGE TEAM RECON (who built the AI judge)

**HackerRank Orchestrate Aug'26 · prompt 9 of the judge-recon parallel set (9-14) · target: the PEOPLE behind the AI judge**
*You are one of several parallel recon agents. Cover ONLY this scope. Deliverables at the bottom.*

## Context
HackerRank's "Orchestrate" contest series (May/June/Aug 2026) ends with a mandatory 30-min voice interview run by an "AI Judge" — built on HackerRank's own AI stack (their "AI Add-on / Advanced Evaluation" + "AI-powered Mock Interview" products). The contest repo lives under the GitHub org `interviewstreet`. Staff on Discord: shreesh_dev. Prize includes "Claude code for a year" (Anthropic partnership). We need to know the PEOPLE who designed the judge — their experience, biases, and public statements reveal how it thinks.

## Mission — identify and profile the team

### 1. Product leadership
- Who leads the "Orchestrate" / AI-judge initiative at HackerRank? (Product Managers, Engineering leads, the person who tweets about it)
- The HackerRank CEO (public statements about "reinventing competitive programming" — find the full tweet + any follow-ups)
- Anyone publicly named in Orchestrate launch material (blog posts, release notes, LinkedIn announcements, contest pages)

### 2. Engineering team
- Engineers working on "AI Mock Interview", "Advanced Evaluation", "AI Fluency", or "HackerRank AI" — find via GitHub org `interviewstreet` contributor activity, LinkedIn searches ("HackerRank AI engineer"), job postings (current open roles describing the AI team's stack — job posts are gold: they name the models and infra)
- Their backgrounds: previous companies (OpenAI? Anthropic? Google?), experience with LLM evaluation systems, published research/papers on AI interviewing or evaluation

### 3. Public statements about the judge
- Engineering blog posts, talks, podcasts, AMAs where HackerRank staff describe the AI judge (how it works, what it optimizes for, limitations they acknowledge)
- The "AI Mock Interview" product pages (hackerrank.com / support.hackerrank.com) — anything revealing design intent
- Press coverage of HackerRank AI (TechCrunch, etc.)

### 4. GitHub evidence
- The `interviewstreet/hackerrank-orchestrate-august26` starter repo: commit history, contributors, issue/discussion activity, README history (older versions may reveal more)
- Related repos in the org (evaluation harnesses, contest infrastructure)

## Deliverables
`judge_team_findings.md`:
1. Team table: name, role, LinkedIn/GitHub links, background notes, any public AI-judge statements (quote + source URL)
2. CEO + leadership statements about AI judging/Orchestrate (full quotes + URLs)
3. Job-posting evidence of the AI team's stack (quote the requirements)
4. Confidence labels on every claim: VERIFIED / CORROBORATED / INFERRED / UNVERIFIED
5. If a target has no public info: write "no public info found" — NEVER fabricate
