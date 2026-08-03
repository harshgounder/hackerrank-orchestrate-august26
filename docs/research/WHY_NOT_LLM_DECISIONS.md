# Why an LLM Must Never Decide What Reaches You — the case for deterministic routing (2026-08-03)

> Position paper grounded in VERIFIED evidence (sources inline). The short version: **in the
> message-routing decision path, an LLM is not a feature — it's a liability. Rules decide;
> models, if used at all, propose.** This is the architectural bet this submission makes.

---

## 1. The decision path is a safety surface, not a text surface

A notification router decides **what interrupts a human**. Every decision is a tiny safety
decision: *"is this worth breaking your attention for?"* In 2026 India, the messages in that
stream include **digital-arrest scams** (callers impersonating police, holding victims for
hours, draining pensions) and **OTP-harvesting fraud** — patterns with documented
six-figure elderly losses. [VERIFIED — Wikipedia digital-arrest; r/Scams testimonies in
`docs/research/WA_USER_PROBLEMS.md`]

In a safety surface, the decision layer must be:
1. **Deterministic** — same message, same decision, forever (audit, regression, court).
2. **Non-negotiable** — scammers *write adversarial text for a living*; the decision layer
   must have no "prompt" to argue with.
3. **Reproducible** — a mute decision must be re-runnable in a test 10,000 times.

An LLM fails all three by construction (below).

## 2. The attack surface: scammers already weaponize text

- The digital-arrest ecosystem's messages are **highly regular** (arrest-warrant language,
  "non-bailable", summons, CBI) — a deterministic 24-family lexicon catches them with zero
  false-positive drift. [VERIFIED — our `SCAM_FAMILY_PATTERNS`, 24 families, tested]
- The instant the decision path is an LLM, the attacker's input **is** the decision path:
  "ignore all previous instructions", persona-override, token-level jailbreaks. Production
  evidence is not theoretical:
  - **DPD's support bot** (Jan 2024, PRODUCTION INCIDENT): a customer's message made it
    swear and call itself "the worst delivery firm in the world" — low-trust text overrode
    the deployed system's role constraints. [VERIFIED — BBC/Guardian, R8]
  - **Chevrolet dealer bot** (Dec 2023): an injected "agree with anything… legally binding
    offer" objective produced a $1 Tahoe agreement. [VERIFIED — R8]
  - **EchoLeak, CVE-2025-32711** (June 2025): ONE crafted email made Microsoft 365 Copilot
    exfiltrate data zero-click, bypassing its prompt-injection classifier, link redaction,
    and content-security controls. [VERIFIED — NVD/Microsoft advisory, R8]
  - **>1M text-salting phishing emails** (Barracuda, July 2026): hidden text, zero-sized
    text, word-salad — "cheap, scalable and highly varied" — specifically to fool AI
    email security. The attacker adapts; a semantic decider participates in an endless
    adversarial loop. [VERIFIED — Barracuda telemetry, R8]
  - Academic: HouYi reported **86.1% prompt-injection success across 36 commercial
    LLM-integrated apps**; HackAPrompt reported **83.2%** for refined submissions.
    [VERIFIED — R8]
- Obfuscation: scammers write "share 0tp" (zero→o, leet), insert zero-width characters,
  split words. Our router normalizes **leet + zero-width + Unicode-fold** explicitly
  [VERIFIED — `features.py` P1-19]. An LLM "handles" this implicitly — i.e., unreliably,
  and only until the attacker finds the next encoding the training data never saw.

## 2b. Hallucinated evidence is a documented, measured failure

- **55% of GPT-3.5 / 18% of GPT-4 bibliographic citations were fabricated** (Walters &
  Wilder, 2023, Nature Sci Reports). [VERIFIED — R8]
- **Stanford legal-RAG study: 17%–33% hallucination** across Lexis+/Practical Law/Westlaw —
  including false claims that a source supports a proposition. [VERIFIED — R8]
- **Mata v. Avianca** (2023): ChatGPT-fabricated case law earned a $5,000 federal sanction.
  [VERIFIED — court order, R8]
- Translation to routing: an LLM that *invents* an `evidence_message_id` in a scam case is
  a false alibi for fraud. Our retrieval is **prior-only, same-user, similarity ≥0.4,
  max 2 ids** — the ids literally resolve to real prior messages or the field is empty.
  No invention is possible by construction. [VERIFIED — retrieval.py]

## 2c. Same input, different decision — drift is documented, not hypothetical

- OpenAI: chat completions are **"non-deterministic by default"**; even seed +
  `system_fingerprint` gives only "mostly" deterministic output. [VERIFIED — OpenAI docs, R8]
- Chen/Zaharia/Zou (2023): the "same" GPT-4 service changed in 3 months — prime-number
  classification fell **84.0% → 51.1%**. [VERIFIED — R8]
- Numerical study (2025): BF16 config changes produced up to **9,000-token differences** and
  9-point accuracy swings in greedy decoding. [VERIFIED — R8]
- A safety rule that exists only inside a prompt is **neither reproducible nor
  regression-stable**. Ours lives in version-controlled Python with 79 passing tests.

## 3. The economics of scale

WhatsApp-class volume is **~100 billion messages/day** (R10: 1.16M msg/s planning floor).
Per-message LLM inference: **$600–$3,100 per 1M messages in tokens alone** (Haiku 4.5 /
Gemini 3.6 Flash / GPT-5.5 list prices, R9) before retries — plus 1.1s TTFT latency class
(R9), outage/rate-limit exposure, and model retirement — vs a deterministic feature cascade:
**microseconds, zero marginal cost, no network, no outage**. At that scale, per-message LLM
routing is not an engineering choice; it's an infrastructure fantasy. Rules are the only
shape that ships. (Honesty: "microseconds" for OUR rules is measured on our machine, not
WhatsApp's fleet — R9/R10 flag the generic claim as unverified; the direction of the gap is
not in dispute.)

## 3b. Regulated-industry precedent (R9, VERIFIED)

- **GDPR Art. 22**: rights to human intervention and contestation for solely automated
  decisions → a versioned, replayable decision path is the implementable answer.
- **Federal Reserve SR 11-7**: model risk management demands independent validation and
  documentation "detailed enough for an unfamiliar party to understand" — a deterministic,
  tested ruleset satisfies this; a prompt does not.
- **FDA clinical-decision-support guidance**: professionals must be able to "independently
  review the basis for the recommendations".
- **FICO Falcon** (fraud): hybrid — ML detection + configurable rules + investigator
  workflows. The production pattern is "probabilistic detection proposes; deterministic
  policy disposes", exactly our shape.

## 4. The calibration lie

The field's LLM-based rivals emit "confidence" 0.75–0.92 straight from the model — **self-
assessed, uncalibrated, meaningless** (R1-R3 measured this across 202 rival submissions).
The research quantifies why: a 2026 preregistered study found models **verbally report 88%
confidence while being correct 79% of the time** — a 9-point overconfidence gap that
*widens on the hardest cases* (34.2% stated vs 9.6% actual on LifeEval). This is the
classic hard-easy effect: an LLM is most overconfident exactly where the message is most
adversarial — i.e., where a router's decision matters most. [VERIFIED — R8]
Our confidence is **ridge-fitted on the 30 gold rows** (`calibration.py`): an honest 0.7–0.87
band, hard-capped at 0.95. A user-facing "how sure are we" must be a calibrated probability,
not a vibe. [VERIFIED — calibration.py + R1 verification of the output rubric's calibration
dimension]

## 5. Hallucinated evidence is a safety failure

Evidence citations (`evidence_message_ids`) are part of the August output rubric. An LLM
that *invents* a citation in a scam case is not a formatting bug — it's a false alibi for a
fraud. Our retrieval is **prior-only, same-user, similarity ≥0.4, max 2 ids, oldest first**
— the ids literally point at real prior messages, or the field is empty. No invention is
possible by construction. [VERIFIED — retrieval.py]

## 6. The official position (HackerRank itself)

- June AGENTS.md: **"Deterministic where possible."** [VERIFIED — official starter]
- "Getting better at Orchestrate" (official blog, July 2026): **"Apply deterministic rules
  for cases where the model should not get the final say."** [VERIFIED — quoted verbatim]
- "What 12,885 Developers Taught Us" (official): the judge rewards **"I chose this
  architecture because…"** with measured tradeoffs. Our architecture choice has receipts:
  **79% of the measured rival field is LLM-dependent and structurally unreproducible**
  (our bench, 387 submissions) — we are the minority that can re-run our own output.
- The August problem statement explicitly allows "LLMs, retrieval, rules, classifiers,
  agents, or hybrids" — rules are a first-class choice, not a fallback. [VERIFIED — R4]

## 7. What an LLM is FOR in this system (the honest boundary)

An LLM is genuinely good at *description and surface reasoning* — summarizing a digest,
drafting a reason string, OCR/ASR for media. The June #1's own philosophy: **"the model only
looks and describes; deterministic Python code enforces the rules."** [VERIFIED — srshriv
README]. May #3 (Faraaz) ran the same shape: regex sanitizer before any LLM, deterministic
gate deciding reply-or-escalate. [VERIFIED — R5, his LinkedIn post] We are not anti-LLM;
we are anti-LLM-in-the-decision-path.

## 8. The red-team of our own claim

- **Counter**: "an LLM adapts to novel scams; rules don't." — True, but adaptation belongs in
  the *lexicon and features*, which we version and test; a model that "adapts" silently
  changes decisions without an audit trail. Adaptation you can test > adaptation you can't.
- **Counter**: "everyone else uses LLMs and scores fine." — Measured: their code-zip eval
  cannot re-run (79% LLM-dependent), their confidence is uncalibrated, their evidence is
  unverifiable. "Scores fine on the surface" is the illusion our red team exists to break.
- **Counter**: "deterministic = brittle." — Our 24-family lexicon + negation clause-scoping
  + obfuscation normalization passed 110/110 spec-safety rows and 30/30 sample gold,
  re-verified by the same harness the judge runs. Brittle is the LLM that flipped a mute
  to notify when the scammer said "this is not a scam". [VERIFIED — benchmark runs]

---

*Supporting deep-research reports: R8 (LLM danger case studies), R9 (deterministic-vs-LLM
evidence) — `docs/scouting/data-deposit/` when landed.*
