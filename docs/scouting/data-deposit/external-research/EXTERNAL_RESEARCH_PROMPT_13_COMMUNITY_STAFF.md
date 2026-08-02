# EXTERNAL RESEARCH PROMPT 13 — COMMUNITY & STAFF MINING (Discord, Reddit, X archives)

**HackerRank Orchestrate Aug'26 · prompt 13 of the judge-recon parallel set (9-14) · target: staff identity + community intel**
*You are one of several parallel recon agents. Cover ONLY this scope. Deliverables at the bottom.*

## Context
HackerRank's "Orchestrate" contest (May/June/Aug 2026) has an official Discord server (channels: ask-the-team, general-chat, hacker-help-desk) where staff — primarily **shreesh_dev** — answer questions about judging, deadlines, and the AI interview. Participants openly discuss their builds, API key problems, and interview prep there. Other surfaces: Reddit r/HackerRank, X/Twitter, HackerRank community forums, LinkedIn. We already have the August Discord exports (in-repo); you are mining the REST of the internet + identifying the staff.

## Mission — staff identity + external community mining

### 1. Staff identity (G7)
- Identify **shreesh_dev**: real name, role at HackerRank (search "shreesh HackerRank", LinkedIn, GitHub), other statements they've made about the AI judge
- Any other staff in the Orchestrate Discord (names/roles)
- Staff post-history across editions (May/June/Aug): recurring answers about the judge — compile their ADVICE about the interview (they've told participants what to expect)

### 2. External community mining
- Reddit r/HackerRank: threads on "Orchestrate", "AI mock interview", "AI judge", "HackerRank AI interview experience" — extract participant accounts of the AI interview (questions, quirks, outcomes)
- X/Twitter: search "HackerRank Orchestrate", "HackerRank AI judge", "Orchestrate Aug", "hackerrank contest interview" — participant threads, staff announcements, the CEO's "reinventing competitive programming" tweet (full text + replies — the replies often contain participant questions about judging!)
- HackerRank community forums: any AI-interview discussion threads
- YouTube: walkthroughs of the HackerRank AI mock interview / AI fluency interview
- LinkedIn: participants posting "I won HackerRank Orchestrate" or "completed the AI interview" — their posts sometimes quote what the judge said

### 3. Cross-edition patterns
- What staff emphasized across editions (e.g., "determinism", "no API keys", "interview mandatory") — compile the repeated themes as an implicit scoring checklist
- Any participant who documented the FULL interview transcript publicly (holy grail — copy it)

## Deliverables
`judge_community_findings.md`:
1. Staff identity dossier (name, role, links, judge-related statements with quotes + URLs)
2. External participant accounts (Reddit/X/YouTube/LinkedIn) — quoted, with URLs
3. The CEO tweet full text + notable replies
4. Cross-edition staff themes (implicit scoring checklist)
5. Confidence labels: VERIFIED / CORROBORATED / INFERRED / UNVERIFIED
6. If nothing found: "no public info found" — NEVER fabricate
