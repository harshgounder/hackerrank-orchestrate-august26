# 13_HIDDEN_SET_STRESS_TEST_CATALOG.md

You are a red-team ML security researcher. We are building an offline,
deterministic WhatsApp message-notification router for a hackathon. It takes
each incoming message (text + optional image with OCR + optional voice note
with ASR) and routes it to one of three actions: `notify` (interrupt now),
`digest` (delay), `mute` (suppress). It must ALSO output a `message_type`
label (e.g. personal/group/business/promotion/urgent/alert/scam). Everything
runs locally with no internet and no learned-model calls at decision time.

## SITUATION (we cannot see your screen — this is self-contained)

- We trained/validated on a 30-message sample (100% accuracy) and have 110
  production messages (63 group / 30 business / 17 personal; 15 images, 8
  voice notes, 32 forwarded). The evaluation runs our code against a HIDDEN
  test set we cannot inspect — so our only defense is hardening against
  input classes we can IMAGINE.
- Existing protections already built and verified (do not re-propose these):
  Unicode confusable/zero-width-space normalization, timestamp-format
  tolerance, duplicate-arrival dedup, multi-pass OCR, QR/barcode decode via
  system zbarimg, clause-scoped negation handling, ASR language auto-detect,
  Cialdini persuasion scoring, manipulation-tactic detection, media-quality
  (DQS) scoring, contract-first input gates (schema/PIT-order/privacy/
  impossible values), per-category priors, honest confidence calibration.
- Our manual edge suite: 44 hand-written cases, all passing.

## YOUR TASK — build the hidden-set adversarial input catalog

Produce a ranked catalog of the input classes a HIDDEN test set most likely
contains, with for each class:
1. Concrete examples (5-10 realistic messages per class — Hinglish, emoji-only,
   voice-note transcripts, poster images, etc.)
2. Which existing guard handles it (or "NO GUARD — new vulnerability")
3. A one-line test assertion we can add to our edge suite
4. Likelihood the hidden set contains it (high/medium/low + why)

Must cover at least:
- Transliteration mixes (Hinglish, code-switching mid-sentence)
- Emoji-only / sticker-only / all-caps / mixed-case obfuscation
- Zero-width + confusable + homoglyph attacks on keywords (bank, otp, pay)
- Timestamp chaos (future dates, midnight, 24h/12h mixing, missing)
- Multimodal combos (image contradicts text, voice note + text, forwarded
  image with different sender)
- QR-quishing (QR in image pointing to login pages)
- Scam families the sample did NOT show (lottery, job offer, KYC, package
  delivery, loan app, investment pump, sextortion, impersonation of family)
- Group dynamics (admin vs member, @mentions, polls, reactions)
- Voice-note-only (no text), image-only (no text), both missing
- Long messages, duplicate bursts, reply-to chains

## DELIVERABLE

A file with: the ranked catalog (class → examples → guard or NO GUARD →
assertion → likelihood), a "top 10 gaps" list sorted by risk (likelihood ×
severity), and any NEW input class we have NO guard for (these become new
edge tests). Save to `my-reseach/13_HIDDEN_SET_CATALOG.md` (markdown).

Tag every claim [V]=verified source, [C]=corroborated, [U]=unverified/derived.
Minimum 15 real URLs. Be exhaustive — this directly decides what breaks us
on the hidden set.
