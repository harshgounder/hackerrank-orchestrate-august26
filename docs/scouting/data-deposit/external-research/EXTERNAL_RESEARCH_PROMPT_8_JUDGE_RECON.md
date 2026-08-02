# EXTERNAL RESEARCH PROMPT 8 — JUDGE RECON (AI interviewer reverse-engineering)

**HackerRank Orchestrate Aug'26 · target: the AI judge that runs the 30-min interview + scores our submission**
*Prepared 2026-08-02 19:45 IST · we already have the rubric + product docs (in-repo). This prompt fills the RESIDUAL gaps. Deliverables at the bottom.*

## Context you need

HackerRank's "Orchestrate" contest series (May/June/Aug 2026) evaluates 3 files: code ZIP, output CSV, and a chat log.txt. After submission, a mandatory **30-minute voice interview with an "AI Judge"** (camera on) runs — then feedback, results ~1 week later. The AI judge is built on HackerRank's own AI stack (their "AI Add-on / Advanced Evaluation" + "AI-powered Mock Interview" products — we have these product docs). The contest is powered by an Anthropic partnership (prize = "Claude code for a year", may edition's corpus = Claude docs). The official contest: `hackerrank.com/contests/hackerrank-orchestrate-august26/challenges/message-notification-router`. Staff contact on Discord: shreesh_dev. Our submission: a deterministic, offline, rule-cascade WhatsApp message router (code/ in our repo).

## Your task — fill these 8 intelligence gaps. Use every channel: web search, LinkedIn, GitHub, HackerRank help center, Discord/community archives, blog posts, job postings, press releases, past-contest participants.

### G1. The Orchestrate product team — WHO built the judge
- Who leads HackerRank's "Orchestrate" / AI-judge initiative? (product managers, engineers, the CEO — identify by name)
- Their backgrounds (previous companies, experience with LLM evaluation systems)
- GitHub org: `interviewstreet` (HackerRank's org) — who commits to the orchestrate starter repos? Any private/public activity hinting at the evaluation system?
- LinkedIn posts / engineering blog posts about "Orchestrate" or the AI judge — ANY public statement from HackerRank about how the judge works

### G2. The AI Mock Interview's underlying model — WHICH LLM powers the judge
- HackerRank AI Mock Interview product: which model provider (Anthropic Claude? OpenAI? Google?) — find evidence: engineering blog, support docs, job postings ("experience with Claude/OpenAI"), press, patents, product pages
- The "AI Fluency" and "Advanced Evaluation" graders: same model? fine-tuned? prompted?
- Any HackerRank technical talk / blog about their "AI Judge" or "interview intelligence" architecture (prompt design, rubric engine, guardrails)
- CEO posts (the "Reinventing competitive programming" tweet, 114 likes) — full text + follow-ups

### G3. Past winners' interview experiences — THE GOLD
- May 2026 and June 2026 Orchestrate winners / finalists: names (LinkedIn/GitHub), their writeups, ANY public account of the AI-judge interview (questions asked, flow, feedback report content)
- HackerRank community forums / Discord archives / Reddit r/HackerRank / X: participants describing the interview ("the AI judge asked me about...", "it followed up on...")
- The may26/june26 support-ticket / damage-claim challenges: what did the judge probe in those editions?

### G4. Sample AI Fluency interview questions
- HackerRank's public AI Fluency Mock Interview: what questions does it ask (sample prompts, practice interviews, YouTube walkthroughs, blog examples)
- The question taxonomy: AI concepts? project-specific? behavioral?

### G5. The feedback report — what it contains
- Public screenshots/examples of the AI-interview feedback report (overall recommendation wording, strengths/improvements structure)
- What the "overall recommendation" scale is (hire/no-hire? A/B/C? score?)

### G6. Integrity & proctoring signals
- January 2026 release notes mention: "object detection in webcam feeds, deleted code analysis, interpretable flags" — what proctoring runs during the interview? (eye tracking? tab switching? audio analysis?)
- Any documented penalty for gaming attempts

### G7. The Discord staff
- shreesh_dev (and any other staff in the Orchestrate Discord): real identity, role at HackerRank, other statements about the judge (post-history mining)

### G8. The hidden-test harness
- How HackerRank runs submitted code on the test dataset (sandbox? timeout? which runtimes?) — the "Test Dataset" mechanic quote: "you will be provided with the Test Dataset and you have to run the agent you've built against the Test Dataset and produce the Output CSV"
- Do they re-run our code, or only grade our output.csv? (may26 README says submissions produce output.csv by running locally — evidence either way)

## Deliverables (exact format)

1. `judge_recon_findings.md` — per-gap answers, each with: finding, source URL, confidence (VERIFIED/CORROBORATED/INFERRED/UNVERIFIED), and the raw quote where possible. Number the gaps G1–G8.
2. `judge_sample_questions.md` — every actual/sample AI-judge or AI-fluency interview question you found, categorized (architecture / safety / code-level / behavioral).
3. `judge_model_evidence.md` — every scrap of evidence on WHICH model powers the judge, with URLs.

## Rules
- VERIFIED > CORROBORATED > INFERRED > UNVERIFIED. Label every claim. Never present speculation as fact.
- If a gap has NO public info, say "no public info found" — do not fabricate.
- Prioritize G1, G2, G3, G4 in that order (highest interview leverage).
