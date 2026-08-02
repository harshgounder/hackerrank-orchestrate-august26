# PAST-EDITION + DISCORD INTELLIGENCE — judged evidence (DEEP v2)

Re-analyzed 2026-08-02 08:45 IST (methodology v2 — systematic staff-message
extraction from ALL 4 chat exports + full repo reads, not first-100-lines).

## 0. Sources (all in my-reseach/)

| File | What it is | Depth |
|---|---|---|
| `[DiscordKit] ask-the-team_..._20260802_081107.txt` | AUG edition, today 02:10-08:10 | 26 msgs, fully read |
| `2:45to8:07generalchat2ndaug.txt` | AUG edition, today 02:45-08:06 | 29 msgs, fully read |
| `24thmayto30thjulyasktheteam.txt` | MAY-JUNE ask-the-team | 976 lines, ALL staff msgs extracted (40) |
| `generalchat24thmayto31stjuly.txt` | MAY-JUNE general chat | 1057 lines, topic-mined |
| `hackerrank-orchestrate-may26-main.zip` | Starter repo (evaluation criteria + support tickets) | fully read |
| `hackerrank-orchestrate-june26-main.zip` | Starter repo (multimodal claims) | fully read |

## 1. THE JUDGING RUBRIC (may26 official evalutation_criteria.md — VERIFIED, primary source)

| Dimension | What they check | Our status |
|---|---|---|
| 1. **Agent Design** (reads `code/`) | architecture & approach; grounded answers; **escalation logic**; **determinism & reproducibility** (seeded, pinned deps, runnable `code/README.md`); engineering hygiene (secrets from env) | ✅✅✅ |
| 2. **AI Judge Interview** (30-min voice, camera) | depth of understanding; **trade-off awareness** (alternatives + why rejected); **failure-mode reasoning** (where it breaks + fix); **honesty about AI assistance** | ✅ (CHANGE_LOG = trade-off ledger) |
| 3. **Output CSV** | per-row scoring on all 5 columns | ✅ 100% joint sample |
| 4. **AI Fluency** (log.txt) | clear scoped prompts; **critiqued/verified/drove the AI**; user visibly steering | ✅ (gold-truth-first, checkpoints, red-team) |

## 2. HOW TEST CASES ARE SCORED (staff shreesh_dev, general chat 19/06 00:26 — VERBATIM)

> "You need to Submit your code as a ZIP File, Output CSV, and the Chat
> Transcript... You will be provided with the **Test Dataset** and you have to
> **run the agent you've built against the Test Dataset** and must Produce the
> Output CSV Dataset"

→ **They run OUR submitted code on the hidden test dataset.** The code's
runtime behavior scores. Determinism + offline = reproducible = rubric win.

## 3. THE AI JUDGE INTERVIEW (staff shreesh_dev, ask-the-team 19/06 00:12 — VERBATIM SUMMARY)

- **Voice call, 30 minutes, camera on, MANDATORY** (submission not successful until interview done)
- Goal: prove YOU understand the system, "didn't blindly copy-paste heavy bloated framework templates"
- Three question axes:
  1. **Architecture** — why structured this way? tradeoffs (zero-bloat vs monolith)
  2. **Safety & Hallucinations** — fall-back paths, edge cases, when to escalate vs guess
  3. **Code-level** — memory management, retrieval strategy
- **The pitch** → walk through solution + flow, then **cross-examination**
- ⚠️ DIRECT HIT: *"if you claim your multi-agent system is completely deterministic, the judge will ask you to explain the exact circuit-breakers or risk-gating you implemented to guarantee that"* — **we ARE deterministic → MUST be able to walk the risk-gating chain** (risk-first cascade → S1 scam-urgency guard → taxonomy pressure-gate → warning-safe negation → deterministic fallback → confidence floors)
- Scoring: articulation + code quality + actual output + transcript

## 4. SUBMISSION MECHANICS (may26 README + staff)

- **3 files**: code ZIP (exclude virtualenvs, node_modules, build artifacts, `data/` corpus, CSVs), output CSV, log.txt
- ZIP **must be < 50 MB** (trackory_23, aug 2 chat)
- Our challenge URL: `hackerrank.com/contests/hackerrank-orchestrate-august26/challenges/message-notification-router`
- No API keys provided — "you will have to use your own AI credits/models" (staff 19/06 11:24) → our offline router is fully self-sufficient
- "Remove all API keys, don't keep any secrets in the final ZIP" (staff, june)
- Deadline: submission before Aug 2 6PM IST; **interview closes Aug 3 6AM IST** (staff, aug 2)
- Results Aug 7, 2026

## 5. PRIZES (staff VERIFIED)

- Win: **~$1.2k in Claude Max 5x credits** + tech opportunities (june breakdown; may winner got "Claude code for a year")
- Participation: **10 HackerRank AI Mock Interview credits** + participation certificate
- 114 likes on CEO tweet = active community

## 6. EDITION THROUGH-LINE (why our architecture is the right shape)

| Edition | Task | Core skills tested |
|---|---|---|
| May26 | Support-ticket triage (3 ecosystems, corpus-grounded, escalate/reply) | grounded retrieval + escalation |
| June26 | Multimodal damage-claim verification (images = source of truth) | multimodal perception + evidence + risk |
| Aug26 (ours) | WhatsApp message router (text/image/voice → notify/digest/mute) | **ALL THREE**: multimodal + personalized + safety escalation |

→ Every edition rewards: evidence-grounded decisions, explicit escalation/safety
logic, determinism, and honest engineering. That is exactly what we built.

## 7. COMPETITIVE LANDSCAPE (from chats — what others are doing)

- Most participants: Gemini/Groq API loops, rate-limited ("gemini daily api calls limit is 20"), struggling to produce full output ("only 10 lines"), uploading with errors, submitting late
- ryyyn__: "Use different models for example from groq" (model-hopping = fragile)
- Very few deterministic/offline approaches visible in chat → our architecture is differentiated
- skelow. (05:26): "in algorithms the answers are deterministic and obvious in AI its not. The point is just to be very close to the truth but will never reach it" → judge expects imperfection; honesty + nearness wins

## 8. ACTION ITEMS (delta from this intel)

1. **Pre-write the interview cross-examination answers**: "walk me through your risk-gating" — script the circuit-breaker chain (P0 — highest leverage)
2. **Verify code.zip < 50MB, excludes dataset/ + .venv** — rebuild before submission
3. **Include a runnable eval entry point** in the zip (june edition mandated `evaluation/` folder; may rubric rewards "runnable code/README.md") — confirm our `code/evaluation/main.py` + README are in the zip
4. **Interview is mandatory** — don't submit then disappear; interview closes Aug 3 6AM IST
5. Keep log.txt honest — "user visibly steering" is a scored dimension; our checkpoint/red-team/gold-truth-first trail is exactly the evidence

## 9. EVIDENCE TAGS

- VERIFIED (primary source): rubric dimensions, test-dataset mechanic (verbatim quote), AI-judge explainer (verbatim), 3-file submission, <50MB, no API keys, deadline/interview window, prizes, edition through-line
- CORROBORATED: CEO tweet exists (114 likes, "Reinventing competitive programming..." — exact text not extractable; staff summarized it as evaluation-criteria clarification), june26 evaluation-folder mandate
- UNVERIFIED: exact CEO tweet wording; per-row scoring weights (rubric shows dimensions, not weights)
