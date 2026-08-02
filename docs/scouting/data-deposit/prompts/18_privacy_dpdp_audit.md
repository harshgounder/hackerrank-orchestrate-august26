# 18_PRIVACY_DPDP_AUDIT.md

You are a privacy/compliance researcher. We built a WhatsApp notification
router that processes messages locally on-device (offline, no internet, no
API keys in the router). It outputs a CSV of routing decisions. An AI judge
will interview us and may probe privacy/compliance claims.

## SITUATION (self-contained)

- Our router: runs fully offline, reads local CSV files (messages, users,
  business accounts, message history), never sends data anywhere. Media
  (images/voice) is processed locally via OCR (tesseract) and ASR
  (faster-whisper). We have a privacy section in our docs claiming
  "local-first, opt-in toggle, DPDP 2025 + Meta Private Processing
  alignment". The interview is 30 minutes; India context (user is in India).

## YOUR TASK — research the privacy grounding we can defend

1. **DPDP Act 2025 (India Digital Personal Data Protection)**: the exact
   obligations that apply to a local-first notification router — consent,
   data principal rights, security safeguards, breach notification,
   significant data fiduciary rules, children's data. What do we NEED to
   claim vs must NOT overclaim? Exact sections with URLs.
2. **On-device processing as a privacy posture**: research on local vs
   cloud processing privacy benefits (Apple on-device ML, Google on-device
   federated, differential privacy) — the strongest citations that on-device
   is the gold standard for message data.
3. **WhatsApp/Meta data practices**: end-to-end encryption, what Meta does
   and doesn't see, Meta Private Processing / Privacy Layer for businesses,
   how a router fits (or doesn't) into WhatsApp's existing architecture.
4. **What a judge would ask** in a privacy cross-exam: "where does the data
   go?", "who sees transcripts?", "what if the device is compromised?",
   "do you store derived profiles?", "can users delete their data?" — and
   the correct honest answers for OUR system (data stays local; no cloud;
   derived features are in-memory/CSV; deletion = delete the CSV).
5. For each: [V]/[C]/[U] + URLs.

## DELIVERABLE

A privacy brief saved to `my-reseach/18_PRIVACY_DPDP_BRIEF.md`: (a) the
DPDP obligations table (what applies / what doesn't / why), (b) the
on-device privacy evidence (strongest 10 citations), (c) the 10 cross-exam
Q&A pairs verbatim, (d) any place we're OVERCLAIMING (flag it — we'd rather
fix the claim than get caught). Minimum 15 real URLs, prioritize official
sources (meity.gov.in, dpdp bill text, WhatsApp privacy docs).
