# AI Judge Interview Prep

The AI Judge gets our submission and may ask about approach, decisions, and AI
usage. 30 minutes, camera on. These are the talking points.

## The one-sentence pitch

> "I built a deterministic, safety-first, offline WhatsApp message router that
> combines relational context (user, group, business, history), interpretable
> feature extraction, same-user prior-only evidence retrieval, and a cascade
> policy where scam/credential/injection risk always overrides engagement."

## Likely questions & answers

**Why this architecture?**
A pure LLM call per message is non-deterministic, costly at 110+ messages, and
hard to audit. The cascade gives: safety guarantees first, explainable reasons,
byte-identical reruns. LLM-style reasoning is emulated with interpretable rules.

**How did you use AI?**
As the developer/co-pilot: analysis, code scaffolding, evaluation iteration, and
documentation. The shipped system itself runs offline with zero model calls.
(Keep honest — the log.txt shows the whole process.)

**How do you personalize?**
Users.csv behavior (open/reply/dismiss/report rates, DND window), group role and
mute state, business relationship history (orders/bookings/opt-in/opt-out), and
per-user message history with event reactions. Same text → different action for
different users (e.g. kurta-sale poster: digest for one, mute for another).

**How does evidence retrieval work?**
Same-user, prior-only history. Ranked by sender/business/group match + text
similarity + event signals (replied/opened = useful; dismissed/reported = risk).
Returns ≤3 ids or `none`.

**How do you handle media?**
images.csv/voice_notes.csv give paths; the system inspects the files. Image
posters → OCR/caption; voice notes → transcription. Media observations are
SHA-256-verified and cached. (Ablation evidence: removing media drops joint
accuracy ~10pts on the visible sample.)

**Why mute over digest for borderline cases?**
False-negative (missing a scam) is worse than false-positive (muting a promo).
Safety-first ordering encodes that.

**Confidence calibration?**
Heuristic confidence derived from signal strength, bounded [0,1], not a
statistically calibrated probability — stated honestly as a limitation.

**What would you improve with more time?**
A small fine-tuned classifier or LLM judge for hard cases, URL reputation lookup,
contact-graph trust, and calibrated confidence on a larger holdout.

## Facts to remember

- 110 production rows, 30 public sample rows (digest 11 / mute 10 / notify 9)
- Results announced August 7, 2026
- Submission: code.zip + output.csv + chat transcript (log.txt)
