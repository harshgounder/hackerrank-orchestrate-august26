# EXTERNAL RESEARCH PROMPT 2 — Non-scam decision dimensions (hidden-test coverage)

Run this in ANY capable LLM (Claude, GPT, Gemini, etc.). Self-contained — no
files needed. Goal: find where our router is weak on the NON-scam dimensions
of the problem statement, so we can patch before the 6PM IST deadline.

---

You are a senior product researcher + ML engineer. We built a deterministic
WhatsApp message notification router (notify / digest / mute + message_type +
reason + confidence + evidence_message_ids) for the HackerRank Orchestrate
Aug 2026 "Message Notification Router" hackathon. Scam detection is DONE and
well-tested (we caught and fixed 5 injection rows + 4 QR-payment-threat leaks
+ 1 false-positive FedEx mute in our own 110-row audit). The problem statement
emphasizes SIX dimensions, and we want you to red-team the other five:

> "The routing decision must be PERSONALIZED to the receiving user. A sale
> poster may be useful for one user and unwanted noise for another. A payment
> reminder may be legitimate from a trusted admin but risky from a new sender.
> A MUTED FAMILY GROUP can still contain an URGENT DIRECT MENTION. At the same
> time, clear scam or safety risk should be muted regardless of the user's
> usual engagement."
> — problem_statement.md, HackerRank Orchestrate August 2026

## Our current design (so you don't suggest what we already do)

- Deterministic rule cascade: risk → urgency → business → group → personal →
  digest fallback. First gate that fires wins.
- Personalization: per-user history (opened/replied/dismissed/muted/reported
  counts), group membership + admin role + group mute state, business
  relationship (verified? orders/bookings/opt-ins/opt-outs), user quiet hours
  (DND window), daily notification load, repetition (similar historical
  messages dismissed/muted → mute).
- Urgency: lexicon + time-sensitivity + direct-mention detection, admin-trust
  branch, DND-aware.
- Multimodal: OCR on images, ASR on voice notes (faster-whisper), transcripts
  fused into features; media-missing → degraded (never treated as safe).
- Evidence: same-user prior-only retrieval (sender/business/group/text-sim/
  freshness), 1-2 IDs, never padded.
- Confidence: difficulty-adjusted decision-strength (calibrated to gold
  sample's confidence distribution, capped 0.95).
- Determinism: byte-identical reruns, verified.

## YOUR TASK — red-team the non-scam dimensions. Output tight markdown.

### A. PERSONALIZATION (highest priority)
The hidden set surely contains "same text, different user → different action"
pairs (the statement literally says "A sale poster may be useful for one user
and unwanted noise for another"). List concrete twin-test families:
(i) the message template, (ii) user A's profile/history that makes it
notify/digest, (iii) user B's profile/history that makes it digest/mute,
(iv) the exact feature that must discriminate. Families to cover: sale
poster/promo vs engaged user; payment reminder from trusted admin vs new
sender; muted-family-group urgent mention; repeated promo from a business the
user bought from once vs never; event invite in a group the user never opens;
greeting/forward patterns. For each: verdict ADD (likely in hidden set) or
SKIP + one-line why. Also: what personalization signals are in the CSVs
(users.csv, groups.csv, group_members.csv, user_business_history.csv,
message_events.csv, daily_notification_summary.csv) that a gold labeler would
use but a lazy rule engine would miss?

### B. URGENCY + DIRECT MENTION
The statement's "muted family group can still contain an urgent direct
mention" is a planted trap. Give: (i) the exact urgent-direct-mention
templates that must NOTIFY even from muted groups / low-activity senders,
(ii) urgency signals that are REAL but don't use obvious words ("can you come
online", "before the client meeting", "gate closes in 10 mins", "bus leaves
15 mins early", "refund edge case before the call"), (iii) urgency impostors
(scam-adjacent urgency, promo countdowns, "limited time") that should NOT
notify, and the feature that separates them. Verdict per family.

### C. REPETITION / OVERLOAD
A user who ignores/mutes the same business or group repeatedly should get
mute; a user with a heavy daily notification load should digest more. Give:
(i) the repetition thresholds you'd defend (how many dismissed/muted
similar-messages before mute?), (ii) the overload signal from
daily_notification_summary.csv and how it should shift decisions, (iii) the
edge case where repetition should NOT mute (a genuinely urgent update from an
otherwise-ignored sender).

### D. MULTIMODAL (images + voice)
The hidden set includes image posters/screenshots and voice notes. Give:
(i) image types that must NOTIFY (event posters with date/time, emergency
notices, QR codes, handwritten notes) vs DIGEST (promo posters, memes) vs
MUTE (screenshots of scams), with the OCR-signal that discriminates,
(ii) voice-note types (urgent family voice, work voice, scam voice-clone
requests for money, casual voice) and ASR-signal discriminators, (iii) the
degraded-media case (file missing, empty transcript, garbled ASR) — what
should the action be and what should confidence be? (iv) the "voice note
asks me to send money" family (deepfake/friend-in-distress) — exact templates.

### E. EVIDENCE + REASON + CONFIDENCE (judge-facing)
The statement says scoring considers "usefulness and consistency of reason"
and "reasonable confidence calibration" and "evidence_message_ids point to
relevant historical messages". Give: (i) what a "consistent" reason looks
like (same decision pattern → same reason family) and 3 common consistency
violations a judge would catch, (ii) when evidence="none" is correct vs
lazy, (iii) the confidence values a judge would call "reasonable" per action
(notify urgent ~0.8-0.9, fallback digest ~0.6-0.7, etc.) and what looks
suspicious (all-0.99, all-0.5, confidence > 0.95).

### F. THE 6 MOST LIKELY NON-SCAM HIDDEN-SET TRAPS
Rank the 6 specific message patterns the author most likely planted on these
dimensions (given they planted injection rows, QR-threats, admin-impersonation,
legit-vs-scam twins on the scam axis). For each: exact template + our correct
action + the feature that decides it.

### G. TOP-10 PATCH LIST
End with a ranked table: rank, dimension, family, exact signature, action we
should take (new feature / threshold change / rule reorder / new edge test),
and estimated impact on hidden-set accuracy.

Be concrete: exact message templates, exact features, defensible numbers.
Minimum 25 distinct templates across A-F. Indian-WhatsApp-authentic (Hinglish
OK).
