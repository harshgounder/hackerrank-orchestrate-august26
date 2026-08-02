# DISCORD INTEL — Aug 2 exports (3 new files, read fully) + first-hand interview accounts

**2026-08-02 22:50 IST · sources: `my-reseach/[DiscordKit] ask-the-team…213851.txt` (352/352 lines), `…general-chat…213640.txt` (900/900), `…hacker-help-desk…213759.txt` (18/18, EMPTY — 0 msgs)**

---

## 1 · FIRST-HAND AUGUST INTERVIEW ACCOUNTS (VERIFIED — the most important intel)

**jujhar_singh999** (general-chat, 12:23-12:26, did the interview today):
- "the interview was really easy / not that hard" (he typed every word, used NO AI — "typed every single word", "ai nhi use kiya")
- **"bro it asked me why you didnt use ai instead"** ← THE why-no-AI question, VERBATIM, LIVE THIS EDITION
- "7 august ko result he" — results Aug 7 confirmed
- used algorithms instead of API (joined by parth3957, gamer046684: "me/same")

**sujay0714_23210** (12:25) — the file-probing confirmation:
- "**In interview it completely ask about our code how we implemented it, have we done it and tested it by our own or completely with ai agents, the qns are generally in ur files what is that this and all**"
- Camera ON: "ofc camera on"

**ruc...kalon / dharshini** — notes allowed: "you are allowed to keep notes aswell" (10:41)
**parth3957** — "they are open to ai usage, u can try the only thing is that you need to manually test and tweak it"

→ **Our prep is aimed at EXACTLY these questions**: file-based "what is this", AI-usage honesty ("why didn't you use AI" → we DID use AI, deliberately, as a co-pilot — that's the difference from jujhar), tested-by-own-or-AI (we have the receipts: 4× determinism, 79 pytest, mutation 7/7, replay harness).

## 2 · INTERVIEW PORTAL STATUS (technical, live)

- Interview window: **12h after submission deadline → until Aug 3 06:00 IST** (official announcement 11:19)
- It does NOT start automatically after submission — you start it when ready
- **Known bugs reported today**: interviewer stuck/not replying (init_def_75496: "30 mins of shouting at that bot"); **mic feedback loop — "the AI's sound is taken as mic input" → workaround: turn off mic, sometimes the AI's own audio loops back** (ronaksarda0508); start-interview button doing nothing after permissions (echo.alac 21:22 — being handled by staff)
- Complaint channel exists: hacker-help-desk + "Refresh and create a ticket"
- → **PREP the environment**: quiet room, decent mic, headphones to kill echo feedback, camera on, notes beside you. If the bot freezes: refresh + ticket, don't rage-quit.

## 3 · STAFF IDENTITIES (August server)

- **shloka0603** — main organizer answering (no-extension policy, feedback-email). Matches team-report candidate Shloka Shah (repo contributor).
- **_peenguinn_** — support (submission/portal issues, "submissions are already closed and the system cannot accept any new or updated files")
- **"Akarsh HackerRank"** (tag <@752431816778186765>) — matches team-report **Akarsh Jain** (intern, voice mock-interview work)
- **hackerrank_orchestrate** — announcements bot; **shreesh_dev** — confirmed active in August server (18:59, help@ email clarification)
- Other staff tags: <@1494295757014958242>, <@710034409214181396>, <@678344927997853742>

## 4 · SUBMISSION-WINDOW FACTS (VERIFIED)

- Deadline was 18:00 IST Aug 2; **NO extensions** — "to keep it fair for everyone" (shloka0603); many missed it (they post in panic, staff closes)
- **help@hackerrank.com** = feedback-only evaluation for non-submitters: "we will run the evaluation for you… will not be evaluated or count as an official hackathon submission" (shreesh_dev) — NOT a backdoor
- 50MB ZIP limit (zapaia); multiple submissions NOT allowed ("once done is done" — jananim006); header in output.csv question raised (levelingup_ghostie: 111 vs 110 lines — format nit)
- One participant (nalajalaharish) REQUESTED code-zip re-upload — staff did NOT promise it

## 5 · FIELD REALITY (who we're up against)

- **API-loop fragility everywhere**: Gemini free-tier 20 req/day (jaunelia0048), "spent 4 hours just generating the output file", switching accounts, groq logins failing, "gemini 3.6 was better than 3.5 flash", gemini flash 3.5 lite + 1-2s delays, "API quota walls", xAI 403 no-credits (sabyasachidwivedi blocked pre-submission!)
- Field is split "algorithms vs api" — several rule-based submitters this edition
- A missed-window rival (rabbit_40029): "rule-based routing + Claude vision OCR + Whisper ASR + safety/injection defense, validated at **96.67% action accuracy on the sample set**" — a strong rule+API-media hybrid exists in the field (but he MISSED the window — 0% score)
- ronaksarda0508 circulated the Behind-the-Scenes blog in chat — the field knows the rubric too
- Prizes: "they gave claude code for an year last time" (tangerine1558); challenge link re-posted officially

## 6 · WHAT CHANGES FOR US

1. "Why didn't you use AI?" is now **VERBATIM-confirmed** as a live August question → our answer is already scripted (INTERVIEW_COACH §3 / EVIDENCE_PACKET #2) — rehearse it
2. The interview is **file-based ownership probing** — YOUR_SYSTEM_EXPLAINED.md is the study doc; FILE_BY_FILE_ANALYSIS.md is the reference
3. **Technical risk**: mic echo/feedback bug → use headphones; if the bot stalls, refresh + ticket (don't lose the slot)
4. Interview is "easy" for no-AI algorithmic submitters — for us it's a deeper cross-exam because we HAVE claims to defend (determinism, calibration, evidence design) — that's exactly what the 40% technical-depth dim rewards
5. Notes allowed + camera on — confirmed by participants (not just docs)

---
*All quotes verbatim from the exported Discord files; staff tags left as-is; no secrets logged.*
