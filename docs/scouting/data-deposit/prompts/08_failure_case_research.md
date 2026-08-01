# 08_FAILURE_CASE_RESEARCH_PROMPT

You are a red-team / reliability research analyst. A team is building an AI
"message notification router" (WhatsApp): every incoming message (text / image
/ voice note) is routed to notify / digest / mute, personalized per user,
detecting scams, urgency, promotions, and personal importance. They have a
working deterministic cascade + adaptive learning layer (adapt.py) and a 40-case
adversarial test suite. Your job: find the FAILURE CASES they have not thought
of — edge cases, degenerate inputs, adversarial inputs, and real-world
incidents where similar systems failed in the wild.

## Part 1 — Real-world failure autopsy (what actually went wrong in the wild)
Research real incidents where notification systems, spam filters, scam
detectors, or recommender systems FAILED in production. Find concrete cases:
- Notification/alert systems that buried critical alerts (hospitals, ops,
  security — e.g. alert fatigue disasters, missed alarms with documented harm)
- Spam/email filters that dropped legitimate urgent mail (gmail false
  positives, doctor/pharmacy email dropped)
- Scam detection that failed (real victims, documented attack sequences)
- Recommender/learning systems with feedback loops that self-amplified errors
  (YouTube radicalization loop, recsys popularity collapse)
- Content moderators / classifiers with adversarial evasion (how spammers
  adapt to filters — obfuscation, homoglyphs, image-based spam, voice spoofing)
For each: what failed | why (root cause) | the mechanism | what guard would
have prevented it | source URL. Aim for 15-25 documented incidents with real
citations. Tag each VERIFIED / CORROBORATED / UNVERIFIED.

## Part 2 — Degenerate & adversarial input taxonomy
Enumerate every weird, malicious, or broken input the router could receive:
- Text: homoglyphs (fυll-width OTP), zero-width chars, ALL-CAPS OTP, unicode
  confusables ("bаnk" with Cyrillic а), newline-injection, HTML/markdown
  injection, quoted-text spoofing ("do not reply" then a fake OTP in quotes),
  mixed script (Hinglish "OTP share karo"), emoji-only messages, link
  shorteners (bit.ly/xyz), punycode domains, lookalike TLDs (bank.in vs bank.in)
- Voice: whispered OTP, TTS-generated voice notes, background noise, non-English
  Hinglish/regional-language scams, pitch-shifted deepfake voices, very short
  clips, very long clips, silent audio
- Image: screenshots of scam messages (text-in-image that OCR must catch),
  handwritten notes, flipped/rotated posters, low-res/compressed images,
  images with watermark text, photo of a screen, adversarial images (noise that
  breaks OCR), images where the REAL content is a QR code or link
- Behavioral: sender spoofing display-name tricks ("AMAZON" vs "Amazon
  Delivery"), number-similarity attacks (+91-98 vs +91-89), group-name spoofing,
  admin impersonation, business impersonating personal, brand-name squatting
- Data: empty text + empty media, missing sender, missing timestamps,
  malformed CSV fields, future timestamps, DST/UTC edge cases, extremely long
  text (10k chars), extremely short, repeated identical messages, burst traffic
For each: input | why it breaks naive routers | current router behavior if
guessable | recommended guard | severity (1-10) | source URL if any. Aim for
30-50 inputs. Tag V/C/U.

## Part 3 — Failure modes of OUR cascade (from the 40-case suite)
Given the router's cascade (risk → urgency → business → group → personal →
fallback) and the adaptive layer (bounded deltas, 30-day decay, freeze, wipe),
find structural failure modes:
- Cascade-order bugs (e.g. a message that should hit TWO gates)
- Confidence calibration failures (overconfident scam, underconfident urgent)
- Evidence-retrieval failures (wrong evidence, evidence leaking future)
- Adaptation pathologies (feedback loop, poisoning, drift, cold-start)
- Media-pipeline failures (OCR fails → wrong route; transcript missing)
- Evaluation blind spots (the 30-row sample can't catch X)
For each: failure mode | trigger | harm | detection | mitigation. Aim for
15-25. Tag V/C/U.

## Part 4 — Prioritized guard list
Merge Parts 1-3 into a prioritized list of guards the team should implement
before submission. Rank by: harm prevented × probability / implementation cost.
For each: guard | which failures it kills | cost (S/M/L) | priority (P0/P1/P2).

## Output format
Structured markdown, tables everywhere, every row with evidence URL or
V/C/U tag. NO fabrication — if you cannot verify a claim, mark it UNVERIFIED
and say what would verify it. End with a "top 10 guards" executive summary.
