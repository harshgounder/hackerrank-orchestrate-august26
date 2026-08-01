# HackerRank Orchestrate Aug26 — Scouting & Intelligence Plan (v1)

## Phase 0 — Process Reset (2026-08-02)
**Failure logged:** I executed the build phase without a plan/checkpoints and without
confirming the user's phase. User's own skill (thinking-before-acting) flags this exact
failure class (IIC session, 2026-08-01). Fix: phased plan + checkpoints + user controls
phase transitions.

## Goal
Scout competitors + mine organizer answers from the two Discord exports, extract
actionable intel for our submission, and document everything in reports.

## KNOWN
- 2 Discord exports in ~/Desktop/ho-aug/:
  - general-chat (932 lines, 31 Jul 00:50 → 02 Aug 02:46)
  - ask-the-team (957 lines, same window)
- Our router: 100% joint on 30 public samples, evidence recall 75%
- Submission: code.zip + output.csv + chat transcript (log.txt)
- Results: Aug 7. AI Judge interview after submission.

## GOAL
- Who are we up against? (competitor count, approaches, skill level)
- What do participants struggle with? (common doubts = weak spots / judging hints)
- What did organizers clarify? (contract details, allowed/forbidden, eval hints)
- What submission-time gotchas exist? (deadline, format, judge interview)

## CONSTRAINTS
- Do not leak our own approach in any public channel (we only READ).
- Keep log.txt updated (AGENTS.md compliance).
- Reports land in ~/hackerrank-orchestrate-august26/docs/scouting/

## PHASES (each with checkpoint → user sign-off before next)

### Phase 1 — Read & digest ask-the-team.txt
- Read fully. Extract: every Q&A (organizer answers), clarifications, rule changes,
  submission requirements, judge interview details, deadline info.
- Deliverable: ask-the-team digest report (Q → A → implication for us).

### Phase 2 — Read & digest general-chat.txt
- Read fully. Extract: participant approaches (tech stacks, ideas shared), pain points,
  count of active participants, hints at difficulty, anything about media/voice/images,
  team composition, venue vs online.

### Phase 3 — Synthesis report: competitor landscape
- Merge both channels: who's building what, common doubts, organizer hints,
  risks/opportunities for us. Confidence-tagged. Decision tree for our next move
  (evidence recall push vs hardening vs submission prep).

### Phase 4 — Action items + user review
- Concrete changes to our submission driven by intel. Present to user. WAIT for sign-off.

## CHECKPOINT RULES
- After each phase: present digest + ask user before proceeding (user controls phases).
- Read ONE file at a time (per thinking-before-acting: one paper/file at a time rule).
- No skipping ahead, no parallel channel reading.
