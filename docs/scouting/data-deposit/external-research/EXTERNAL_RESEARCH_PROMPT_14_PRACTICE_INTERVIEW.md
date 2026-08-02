# EXTERNAL RESEARCH PROMPT 14 — PRACTICE INTERVIEW (hands-on, self-contained)

**HackerRank Orchestrate Aug'26 · prompt 14 of the judge-recon parallel set (8-14) · HANDS-ON: experience the AI interviewer yourself**
*⚠️ THIS ONE IS FOR THE HUMAN CONTEST PARTICIPANT (not an external AI). It is a practical mission: take HackerRank's public AI Fluency mock interview and document it as recon.*

## WHY THIS EXISTS

HackerRank's "AI-powered Mock Interview" (the AI Fluency interview) is a PUBLIC feature on hackerrank.com — the same product family as the Orchestrate AI judge (voice-based, camera-on, dynamic follow-ups, feedback report). Every Orchestrate contest participant also receives free AI Mock Interview credits. Taking the practice interview = experiencing the actual judge's behavior BEFORE the real 30-minute interview. Highest-fidelity recon available.

## FULL CONTEXT (what you're prepping for)

The real contest interview: 30 minutes, voice call, camera on, mandatory. The AI judge:
- introduces the interview, explains the flow, describes the topics it will cover
- asks questions about YOUR submission (a deterministic offline WhatsApp-message router — risk/safety gating, evidence retrieval, confidence calibration, architecture trade-offs, failure modes)
- asks FOLLOW-UP questions based on your responses, explores topics deeper
- warns (staff verbatim): claiming your system is "completely deterministic" triggers deep questions about the exact circuit-breakers / risk-gating you implemented
- ends with a feedback report: overall recommendation + strengths/improvements + full recording/transcript

## MISSION — take the practice interview, document EVERYTHING

### Step 1: Setup (mirror the real interview conditions)
- Stable internet, working mic + camera, quiet room
- Go to hackerrank.com → log in → **Prepare** tab → **AI Fluency** card under "AI-powered Mock Interviews" → **Take Interview** (use your participation credits; if none, see support article 3282259518)
- Turn ON the on-screen transcript toggle during the interview

### Step 2: During the interview — log behavior
- How it INTRODUCES itself (exact wording — does it name the model? say "I'm an AI interviewer"?)
- The topics it says it will cover
- Every question, verbatim (transcript toggle)
- Follow-up behavior: after your answers, does it drill? how? (quote 2-3 follow-up examples)
- How it handles: pauses, "I don't know" answers, long answers, technical depth, safety/risk topics
- Voice/mic quirks, latency, whether camera matters
- How it ENDS + whether it confirms before ending

### Step 3: After — document the feedback report
- Save/screenshot the feedback report
- Record verbatim: overall recommendation wording, the scale, strengths/improvements sections, section-level feedback, grades received
- Note what it PRAISED and CRITICIZED (reveals the rubric's operationalization)

### Step 4: Transfer to the real interview
- Map the practice experience onto the real one: draft the 3 most likely opening questions + 3 follow-up drills an AI judge would ask about a deterministic offline rule-cascade router (100% joint on public sample, #3/183 leaderboard, negation clause-scoping, 48 safety-first mutes, evidence retrieval with no training-window, honest underconfident calibration)
- Note any product details the practice interview reveals (model hints, provider, grading)

## DELIVERABLES — `practice_interview_log.md`
1. Interview transcript (verbatim questions + follow-ups)
2. Behavior analysis (intro / questioning / follow-up / ending patterns)
3. Feedback report contents (verbatim wording)
4. Transfer map: likely real-interview questions + drills based on observed style
5. Practical notes: setup gotchas, mic tips, surprises

## RULES
- Answer honestly — treat it as a real dry run (answer as you would in the real interview)
- If the practice interview is unavailable (no credits/region): document that, then find a public demo/walkthrough video of the HackerRank AI interview (YouTube) and report from it instead
