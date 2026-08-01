# Architecture

## Pipeline

```text
dataset/*.csv + media/
        │
        ▼
context.py  — relational context builder (joins per message)
        │
        ▼
features.py — interpretable feature extraction
        │
        ▼
retrieval.py — same-user, prior-only evidence retrieval
        │
        ▼
policy.py  — safety-first routing cascade
        │
        ▼
validation.py — contract + evidence validation, atomic write
        │
        ▼
output.csv + artifacts/decision_trace.jsonl
```

## Decision cascade (priority order)

1. **RISK** — prompt injection, credential/OTP requests with pressure, phishing
   domains, unverified business with no relationship → `mute` (scam/spam).
   Safety always overrides engagement history.
2. **URGENCY** — direct mention of the user, time-sensitive admin notice, work
   deadline/escalation → `notify` (urgent/event).
3. **TRUST** — verified business + domain match + matching order/booking history →
   `notify` (business_update/event/payment).
4. **VALUE** — legitimate promos, opt-ins, group info, greetings, casual → `digest`.
5. **NOISE** — repeated forwards, opt-outs, ignored patterns → `mute`.

## Evidence contract

- `evidence_message_ids` must reference **same-user, prior-only** history
  (`created_at < incoming.created_at`).
- Ranked by: sender match (0.4) > business match (0.4) > group match (0.2) +
  text similarity (0.5·Jaccard) + event signals (replied/opened/reported/dismissed).
- `none` when no useful historical message exists.

## Determinism

No network calls, no secrets, no model APIs in the default path. Byte-identical
output across runs. Media perception (OCR/ASR) is an offline optional stage with
SHA-256-verified, cached observations.

## Evaluator

`code/evaluation/main.py` routes the 30 solved sample rows (which are separate
messages, `sample_msg_*`, NOT a subset of messages.csv) and scores action / type /
joint accuracy + evidence recall. Sample labels are evaluation-only.
