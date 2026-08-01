# Scouting Report — Phase 1: ask-the-team (organizer Q&A)

Source: `~/Desktop/ho-aug/[DiscordKit] ask-the-team_HackerRank Orchestrate_20260802_024707.txt`
Window: 30/07 07:41 → 02/08 02:45 · 200 messages exported
Compiled: 2026-08-02 03:00 IST

---

## 🚨 CRITICAL FINDINGS (action required)

### C1. Deadline is Aug 2, 6:00 PM IST — ~15h from now
- Organizer `hackerrank_orchestrate` (01/08 10:44): "The challenge remains open until
  2 August, 6:00 PM". In-office session ends 10 PM, but challenge stays open.
- `shloka0603` confirmed interview window: "open until 12hr after Hackathon ends"
  → interview deadline ≈ **Aug 3, 6:00 AM IST**.
- `x.241` noted last time interview deadline was preponed; `shloka0603` said this time
  "it is set" — do NOT assume it holds, take the interview early after submitting.

### C2. YOU CAN ONLY SUBMIT ONCE
- `sharanyar.chandra` (01/08 20:15): "you can only submit once".
- No test uploads, no "simple versions first". Every file must be perfect before submit.
- This changes our strategy: full validation, no dry runs that consume the single slot.

### C3. ONLY `output.csv` IS EVALUATED FOR SCORING
- `shreesh_dev` (02/08 00:08): "Only the Output.csv w.r.t the provided datasets will be evaluated!"
- code.zip + log.txt are still REQUIRED deliverables, but the score comes from output.csv.
- Implication: maximize output.csv quality; keep code.zip honest + runnable; log.txt complete.

### C4. `evidence_message_ids` is scored on RELEVANCE, not exact match
- `vinayaksonthalia` asked: exact ground-truth ID match (a) vs relevance (b)?
- `shloka0603` (01/08 21:45): "it's the second one" → **relevance-based**.
- Citing a same-sender similar-content historical message counts even if not the exact
  ground-truth ID. Our evidence recall (75% exact-match) is likely UNDER-scored by that
  metric — relevance-based scoring should help us. Prioritize same-sender + similar-content
  evidence, not ID-perfect evidence.

### C5. Interview rules
- Available right after submission, open until 12h after hackathon ends.
- Camera mandatory (no-cam folks told to post in support channel for help).
- `shreesh_dev`: "Nope, answer it on your own. The AI Judge tests your understanding...
  you're totally free to keep written notes or key points with you for reference."
  → NOTES ALLOWED. Chatbot NOT allowed during interview.
- We should prepare a notes sheet (docs/INTERVIEW_PREP.md → expand).

---

## ✅ CONFIRMED RULES / CLARIFICATIONS

| Topic | Answer | Source |
|---|---|---|
| Problem statement link | `hackerrank.com/contests/hackerrank-orchestrate-august26/challenges/message-notification-router` (submit link also given as `priority-inbox-routing` — same contest, two slugs) | `_peenguinn_`, `sharanyar.chandra` |
| Any AI tool allowed? | YES — "you can use any kind of LLM you want. External APIs or self-hosted models - both are totally accepted" | `shreesh_dev` 23:53 |
| Rule-based (no API key) valid? | Implied yes — multiple rule-based participants discussing; no rejection; "just submit 3 files" | `tejasboyxi`, `mubasher.dev` |
| Use last project / templates? | Not officially answered (participants: "problem statement will be different") | — |
| Can you submit multiple times? | **NO — once only** | `sharanyar.chandra` |
| Where does transcript go? | **log.txt, NOT AGENTS.md** (AGENTS.md is the rules file) | `sharanyar.chandra` |
| Logging with browser AI (Gemini)? | "export the entire conversation by running the AGENTS.md and add to log.txt" | `shloka0603` |
| Switch sessions while logging? | Yes — "the agent will automatically log the updates" | `shreesh_dev` |
| How is data evaluated? | Only output.csv; hidden ground truth; sample_messages shows format; "based on the CSVs... which show user behavior" | `shloka0603`, `shreesh_dev` |
| Is there a test.csv? | No — `messages.csv` IS the test set ("you have to use messages.csv") | `shloka0603` |
| What's evaluation/ for? | "main.py in evaluate/ is for you to write the evaluation pipeline... code/ folder is main agent" | `shloka0603` |
| LLM keys provided? | No — bring your own or none | (implied, multiple asks) |
| Zip upload failing? | Some participants had upload issues (size/format); `ms_1612`, `bravo5990` — bravo solved by using the right link | — |
| Dataset media/sender mismatches (JioMart image vs Shopee message)? | Flagged by `ishanavasthi` to organizers ("consider during evaluation") — KNOWN issue, don't over-index on media-sender consistency | `ishanavasthi` 00:22 |

---

## 📋 PARTICIPANT LANDSCAPE (from ask-the-team)

- **Volume**: 200 messages, **122 unique speakers across both channels**
  (77 ask-the-team + 69 general-chat — verified by regex). Many are NEW to
  AI-agent workflows ("how do I start", "where's the problem statement",
  "what's the evaluation folder", "how does log.txt work").
- **Skill spread**: mostly beginners. Several asked what the dataset is, whether they need
  an API key, whether AI tools are allowed. Only a handful (vinayaksonthalia's evidence
  question, ishanavasthi's dataset-audit) show deeper understanding.
- **Tool choices mentioned**: Claude Code on VSCode, opencode + DeepSeek v4 flash
  (mubasher.dev recommends it as free), ChatGPT web + VS Code, Gemini.
- **Common confusion**: log.txt generation, single vs multiple submission, where the PS is,
  whether output.csv is scored, what evaluation/ does. We are AHEAD on all of these.

## 🎯 IMPLICATIONS FOR US

1. **Submit exactly once, perfectly** — build a pre-submit checklist and run it cold.
2. **output.csv is everything** — keep improving it (evidence recall + confidence calibration).
3. **Relevance-based evidence scoring** — audit our `retrieve_evidence()` to prefer
   same-sender similar-content historical messages; drop exact-ID chasing.
4. **Interview notes allowed** — prepare a tight 1-page cheat sheet; take interview EARLY
   (before Aug 3 6 AM, don't trust the deadline to hold).
5. **Competition is weak** — most participants are beginners fighting setup, not
   architecture. Our 100%-sample router + docs + tests is a top-quartile submission.
6. **Known dataset mismatch** — our perception layer should not hard-require media to
   match sender (JioMart/Shopee case); text + context carry the signal.

---
Confidence: 17/20 (direct organizer quotes, multiple corroborations). Unknown: exact
leaderboard scoring weights, whether submission link slug matters (priority-inbox-routing
vs message-notification-router) — low risk, use the official challenge link.

## Correction log (red-team pass, 2026-08-02)
- "~50+ participants" → **122 unique speakers** (regex-verified over both files).
- "second one" (evidence scoring) VERIFIED with full context: vinayaksonthalia
  asked (a) exact-match vs (b) relevance at 20:55; shloka0603 answered
  "it's the second one" at 21:45 → (b) relevance-based. Attribution stands.
- "event moved to 10:30PM" = the LIVE walkthrough session (9PM→10:30PM), NOT the
  hackathon deadline. Deadline unchanged: Aug 2, 6PM IST (autosubmit 1 min before).
- UNVERIFIED participant claim flagged: "final product is only 30% of the mark"
  (skelow) — no organizer source; do not rely on it.
