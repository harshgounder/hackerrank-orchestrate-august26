# IDEAS — beyond the baseline (my take + what research suggests)

## A. Router-product ideas (what to add to the system)

### A1. Deep message-type taxonomy (beyond the 11 coarse labels)
The problem statement's labels (personal/urgent/event/payment/business_update/
promotion/greeting/forward/spam/scam/unknown) are coarse. Research suggests a
finer internal taxonomy drives better routing + better `reason` text:
- **Attack side**: OTP-phishing, courier-fraud, KYC-fraud, digital-arrest,
  job-offer scam, investment/pump, romance, lottery, fake support,
  impersonation, UPI-redirect, malware-APK, family-emergency, charity,
  sextortion, loan-app — each with its own script + trigger + severity.
  (task-2 subagent is building this right now)
- **Value side**: medical emergency, family safety, work escalation,
  time-critical logistics, payment confirm, legal notice, school safety —
  each with urgency anchor + impact-if-missed.
- Even if we output the coarse label, an internal fine-grained label makes
  `reason` and `confidence` sharper. This is a strong differentiator.

### A2. Quantified urgency & attack-impact scores
Instead of binary "urgent or not", compute:
- `urgency_score` (0-10, anchored: 10 = medical emergency now; 0 = greeting)
- `attack_severity` (0-10, anchored: 10 = credential theft in progress)
- `trust_score` (0-10: verified business + user history = high; unknown sender
  + pressure = low)
- Combined → action + calibrated confidence. This gives the AI Judge a
  "scoring rubric" story and matches the psychology research (Mark:
  interruption cost must be justified).

### A3. Adaptive per-user learning (Hermes-style) — DESIGNED, see adaptive/
- Belief store per user, feedback loop from opens/replies/dismissals,
  decay toward prior, privacy toggle (local/session/cloud), wipe right.
- This is the "system that knows you" — the strongest differentiator vs
  static-rule submissions.

### A4. Two-stage: cheap prefilter + expensive reasoner
- Stage 1: cheap rules/features route obvious cases (scam lexicon, verified
  business, direct mention) — deterministic, offline, fast.
- Stage 2: only borderline messages go to an LLM/VLM (if available) or a
  deeper media-aware pass. Saves cost, keeps determinism for the bulk.
- We effectively have this; formalize it as "tiered reasoning".

### A5. Prompt-injection defense as a first-class feature
- The dataset contains prompt-injection attempts (sample_msg_053). We handle
  it; make it a headline: "our router treats messages as DATA, never as
  instructions — injection attempts are muted as safety risk." Interview gold.

### A6. Evidence as a retrieval system (not a lookup)
- `evidence_message_ids` scored on relevance (organizer confirmed). Our
  retrieval now matches gold sparsity. Idea: also mine `reason` text for
  "why" that cites the evidence — judge reads reasons, not just scores.

## B. Submission-product ideas

### B1. Interview cheat-sheet (1 page, notes allowed)
- Q&A matrix: architecture, decisions, ablations (numbers!), psych citations,
  failure cases, privacy story, future work. We have INTERVIEW_PREP.md;
  refresh it with the psychology + adaptive + taxonomy content.

### B2. Demo artifacts that prove personalization
- u_032 vs u_033 same-message-different-action example (we have it).
- Show the calibration table (gold 0.84 vs ours 0.838).
- Show the ablation numbers (content-only vs full) from public writeups.

### B3. log.txt narrative
- The transcript is a submission deliverable. We're logging per-turn. Make
  sure the story reads: research → architecture → v1 → debugging → v2 →
  math grounding → red-team → psychology → taxonomy. It's a feature.

## C. Research/product ideas beyond the hackathon (from the deposit)

### C1. The gap we found (players/landscape_matrix.md)
- No product does personalized AI routing of WhatsApp notifications with
  privacy-first local learning. Daywise schedules; Truecaller identifies;
  Apple/Google summarize; nobody adapts per-user with local storage + wipe.
- That's a real startup wedge (per the Field Manual: pain + observable
  behavior + enabling change (AI) + reachable user (WhatsApp 500M+ India)
  + demoable wedge (our 100%-sample router)).

### C2. TRAI angle
- TRAI TCCCPR-2018 regulates commercial SMS; WhatsApp business messaging is
  adjacent. A "compliant routing" pitch: your router enforces consent-based
  messaging preferences automatically. Regulatory tailwind.

## D. What I'd prioritize next (given ~12h to deadline)

1. Wait for taxonomy subagent → fold attack/value taxonomies into features.py
   as detection signals (cheap, deterministic, high value)
2. Wait for products/repos subagent → steal the best open-source detection
   patterns (license-permitting), add to our lexicon
3. Build adapt.py skeleton (local mode) + pre-fit from message_events.csv
   → show convergence demo
4. Refresh INTERVIEW_PREP.md with psych citations + privacy story
5. Final: rebuild output.csv, code.zip, validate, log, commit

## E. Risks to watch

- Don't overfit the public sample (30 rows) — hidden set differs.
- Don't let adaptive learning break determinism of the submitted output.csv
  (we ship the static cascade output; adaptation is a design feature, not the
  submission's runtime).
- Verify every claim we tell the judge (red-team rule).
