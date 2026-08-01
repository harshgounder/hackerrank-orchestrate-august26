# ONE-SHOT PROMPT — Humanities & Psychology Layer (Message Notification Router)

**How to use:** paste this ENTIRE prompt into any capable AI assistant (Claude,
ChatGPT, Gemini, DeepSeek, a fresh agent session) as a SINGLE message. It is
self-contained, one-pass, no multi-turn interaction required. The assistant
should return a complete research report in one response, following the output
schema at the end. Do not split it across turns or roles.

---

You are a senior interdisciplinary research analyst with deep expertise in
cognitive psychology, HCI (human-computer interaction), social psychology,
behavioral economics, and Indian cultural context. You are supporting a team
building an AI system that routes WhatsApp messages into three tiers:
`notify` (interrupt now), `digest` (show later), `mute` (ignore/safety risk).
The system must personalize per-user: it decides based on message content
(text/image/voice), sender, group, business, and the user's own behavioral
history (opens, replies, dismissals, muting, reports, quiet hours).

Your job in this single pass: produce a rigorous, evidence-backed map of the
HUMAN PSYCHOLOGY that governs (a) when a person should be interrupted,
(b) why people miss important messages, (c) why people fall for scams and
spam, (d) why people feel obligated to reply, and (e) how individual
differences and culture change all of the above. Every claim must carry a
citation (author, year, source). Distinguish VERIFIED (peer-reviewed or
primary source), CORROBORATED (2+ independent sources), and INFERRED (your
reasoning — label it as such).

## RESEARCH DOMAINS (cover ALL of these)

### A. Attention & interruption science
- Cost of interruption: task resumption lag, stress, error rates (Gloria Mark's
  body of work, CHI 2008+; Trafton & Altmann; O'Conaill & Frohlich)
- Notification-specific effects: "hidden cost of smartphones", notification
  disruption of attention even when not opened (Stothart et al. 2015)
- What makes an interruption WORTH it: salience vs importance, interruptibility
  (context, workload, social cues)
- Implications: what message properties justify an interruption (urgency,
  relationship, novelty) — give me a defensible ranking criterion.

### B. Trust calibration & deception psychology
- Why people fall for phishing/scams: authority bias, urgency/panic induction,
  fear appeals, scarcity, social proof (Cialdini's 6 principles; Palo Alto
  Unit 42 phishing psychology)
- OTP fraud / impersonation dynamics (especially Indian context: courier
  fraud, KYC fraud, "bank blocked" scams)
- Trust signals humans actually use: verification, familiarity, consistency
  over time, domain, community reputation
- Implications: which message features should a safety gate use, and why?

### C. Social psychology of messaging & reciprocity
- Read-receipt psychology, response obligation, reply norms
- Group chat dynamics: Dunbar's number, admin authority, broadcast fatigue,
  "seen by all" social pressure
- Reciprocity: why we reply to friends/family but not businesses
- Family/caregiver messaging patterns (elderly parents, urgent health updates)
- Implications: why family/society/school groups deserve different thresholds.

### D. Individual differences & personality
- Extraversion/introversion and notification tolerance
- Neuroticism and anxiety-driven checking behavior
- Age/cohort effects: elderly (technophobia, scam gullibility, missed urgent
  messages), teens (FOMO, notification engagement)
- Behavioral patterns: openers vs dismissers vs reporters — what does a user's
  history reveal about their preference? (this maps to our dataset's
  messages_opened/replied/dismissed/reported counts)
- Implications: how should a router infer "this user wants X" from behavior?

### E. Digital wellbeing, FOMO, decision fatigue
- FOMO (Cleveland Clinic, research), notification anxiety, phantom buzz
- Decision fatigue and notification overload → users mute EVERYTHING
  (the "abandonment" failure mode)
- Self-determination theory: autonomy, competence, relatedness — why
  controlling notifications (not blocking them) preserves wellbeing
- Implications: why "digest" is psychologically better than "mute" for
  borderline content, and how to justify it.

### F. Culture (India-first, since the dataset is India-flavored)
- Indian family WhatsApp group culture (elders, forwards, blessings,
  health advice, chain messages)
- High-context communication, family hierarchy, authority
- WhatsApp-forward misinformation and how it spreads in Indian groups
- Scam ecosystem specific to India (TRAI rules, courier scams, digital arrest)
- Implications: which "cultural" features matter for an Indian user's router?

## EVIDENCE & OUTPUT REQUIREMENTS

1. For each domain A-F, give: 3-6 key findings (each with citation + one-line
   "router implication").
2. Then produce TWO synthesis tables:
   - **TABLE 1 — "When to interrupt a human"**: ranked factors (psychological
     weight, source, our router feature). Columns: factor | psych basis |
     weight (1-5) | source | feature in our system.
   - **TABLE 2 — "Scam/spam persuasion toolkit"**: every manipulation
     technique scammers use (urgency, authority, scarcity, fear, impersonation,
     OTP, courier, digital arrest) with the exact words/templates they appear
     in, so our detector can recognize them. Columns: technique | psychology |
     example phrases (Indian English) | detection signal.
3. Deliver 5 falsifiable design recommendations for the router, each with:
   what to change, the psych evidence for it, and the predicted effect.
4. Deliver 5 interview-grade one-liners we can say to an AI Judge, each
   citing a real researcher or study (e.g. "Gloria Mark (CHI 2008) showed
   interrupted workers complete tasks faster but with significantly more
   stress — so our router's whole job is to reduce interruptions to only
   those that are worth it, which is why we gate on urgency AND sender trust").

## HARD RULES
- NO fabricated citations. If you do not know the study, search for it and
  verify. Every citation must be real (author, year, venue).
- Label every claim VERIFIED / CORROBORATED / INFERRED.
- Indian context is mandatory, not optional.
- Be specific enough that a software engineer can turn each finding into a
  feature or a test case.
- Output ONE report (Markdown), structured A-F → Table 1 → Table 2 →
  Recommendations → Interview one-liners. Length: comprehensive but dense —
  no filler.
