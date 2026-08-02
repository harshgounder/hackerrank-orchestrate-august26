# 16_ADAPTIVE_LAYER_WIRE_OR_DELETE.md

You are an ML systems architect. We built a WhatsApp notification router
(notify/digest/mute + message_type per message, 110 messages, offline,
deterministic). It currently has a DEAD CODE problem: two modules exist but
are NOT wired into the live decision path:

1. `adapt.py` — a designed adaptive/personalization layer (per-user learning,
   feedback loops, caps) that was built but never integrated.
2. `nn_layer_v3.py` — a pure-numpy neural engagement model (0.748 test acc)
   trained on 412 historical rows, also not wired.

## SITUATION (self-contained — the judge cross-examines)

An AI judge will VOICE-interview us in 30 minutes and will read our code.
They WILL notice: the live router is a static rule cascade, yet our docs
claim "personalization". This is a known vulnerability. We must decide:
WIRE one of them into the live path, or DELIBERATELY NOT, and explain why
honestly in the interview.

## YOUR TASK

Research and give a decision recommendation:
1. **Failure modes of adaptive layers in production** (real incidents):
   feedback loops, self-confirming mutes, cold-start, non-stationarity,
   poisoning, privacy. How real systems (spam filters, recommender
   systems, Gmail priority inbox) handle the feedback-not-ground-truth
   problem. 5+ documented cases with URLs.
2. **What a SAFE minimal wiring looks like**: e.g. adaptive layer only
   ADJUSTS confidence (not actions), or only adjusts digest-vs-notify
   when evidence is weak, with hard safety caps and no learned mutes.
   Give the exact "safe subset" design.
3. **What the interview answer should be** in 3 variants: (a) we wired it
   safely, (b) we deliberately did not and here's the engineering rationale
   (determinism for evaluation, hidden-set reproducibility, gold-truth
   stability), (c) hybrid. Which is most defensible for a hackathon judged
   on determinism + reproducibility + honesty?
4. **Precedent**: do hackathon/eval judges penalize deterministic systems
   without learning? Do they reward honest scoping? (look at AI-judge
   rubrics, competition writeups)
5. For each: [V]/[C]/[U] + URLs.

## DELIVERABLE

A decision memo saved to `my-reseach/16_ADAPTIVE_WIRE_OR_DELETE.md`:
recommendation (wire-safe-subset / don't-wire / hybrid), the exact safe
design if wiring, the 3 interview answers verbatim, and 5+ real adaptive-
layer failure cases with URLs. Minimum 15 real URLs.
