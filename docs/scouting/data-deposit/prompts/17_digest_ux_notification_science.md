# 17_DIGEST_UX_AND_NOTIFICATION_SCIENCE.md

You are a human-computer-interaction researcher. We built a WhatsApp
notification router with three actions: `notify` (interrupt now), `digest`
(hold for later), `mute` (suppress). An AI judge will voice-interview us and
may challenge our design choices with UX/behavioral questions.

## SITUATION (self-contained)

- Our router: risk-first cascade → scam/urgency guard → taxonomy pressure
  gate → warning-safe negation → deterministic fallback. Confidence is
  honestly calibrated (0.70-0.87, capped 0.95). Digest is our reversible
  default for anything uncertain. Mute only for provably low-value/repetitive/
  scam. We have a 30-minute interview where we must defend these choices.

## YOUR TASK — research the behavioral science that defends our design

1. **Digest UX**: what does the research say about delaying notifications
   vs muting them? (missed-message anxiety, "out of sight out of mind",
   digest-time preference, batching). Does holding a message for later
   improve or hurt engagement vs immediate delivery? Key papers.
2. **Interruption cost**: the actual measured cost of interrupting someone
   mid-task (task resumption, error rate, annoyance) — the numbers a judge
   would respect (e.g. 23-minute resumption claim, actual studies).
3. **Notification fatigue / alarm fatigue**: dose-response curves, when
   suppression backfires, when users stop noticing (the "boy who cried
   wolf" effect in alerts).
4. **Urgency signals that actually work**: what makes people drop everything
   (family emergency, money loss, time-sensitive) vs what they defer.
5. **Trust and calibration**: do users trust systems that never say "I'm
   sure" vs ones that overclaim? Research on confidence display and trust.
6. **The $250M Apple settlement** (May 2026, notification summaries)
   — what exactly happened, what it means for routing-vs-rewriting.
7. For each: [V]/[C]/[U] + URLs + a one-line "interview answer" we can
   actually say.

## DELIVERABLE

A research brief saved to `my-reseach/17_DIGEST_UX_BRIEF.md`: for each of
the 7 topics, the 3-5 strongest findings with exact numbers, URLs, and a
verbatim interview answer we can give in <30 seconds. Minimum 20 real URLs.
This directly feeds our AI-Judge interview preparation.
