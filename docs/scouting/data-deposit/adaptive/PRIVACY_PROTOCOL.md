# Privacy Protocol — the three modes, local-first, wipe right

## 1. Data inventory (what the adaptive layer touches)

| Data | Type | Example | Sensitivity |
|---|---|---|---|
| user_id | identifier | u_001 | low (pseudonym in dataset) |
| behavioral counts | usage | messages_opened_30d | medium |
| reaction events | behavior | dismissed msg_045 | medium |
| message content | personal | "Dad is unwell" | HIGH |
| media (image/voice) | personal | photo/audio | HIGH |
| learned weights | derived | urgency_scale=0.8 | low (aggregate-ish, but user-attributable) |

## 2. The three modes (user toggle)

### `local` — DEFAULT
- Everything on-device: `~/.router/adapt/<user_id>.json`
- Zero network calls. Router runs fully offline (local OCR/ASR already).
- Message content NEVER written to disk beyond the dataset itself.
- **This is the mode our hackathon submission uses.** No user data leaves the
  machine; nothing to wipe because nothing is stored remotely.

### `session`
- Beliefs live in memory only; discarded when the process exits.
- Useful for shared/public machines or demos.
- Zero persistence by construction — wipe = close the process.

### `cloud` — OPT-IN ONLY
- Encrypted sync to a company server for cross-device routing.
- Requires explicit consent at onboarding (checkbox, not pre-ticked).
- Consent is revocable; revocation deletes server copies.

## 3. Wipe protocol (right to erasure)

```
$ router --wipe-user u_001
→ deletes local belief file
→ sends delete request to server (cloud mode)
→ server: delete user rows, keep ONLY a tombstone receipt
   (user_id_hash, deletion_timestamp, no data)
→ logs the wipe event (no content) to the audit log
```

- **Retention cap**: raw reaction logs purge after 30 days (configurable);
  only distilled weights persist (they're derived, lower sensitivity).
- **Freeze**: `--freeze` stops all learning; router runs static cascade with
  current weights. Unfreeze resumes.
- **Anonymization in cloud**: user_id → salted SHA-256; weights stored under
  the hash only; no PII fields (no name, phone, email) ever collected.

## 4. Compliance framing

- Mirrors DPDP Act 2023 (India) principles: consent, purpose limitation,
  data minimization, right to erasure. The problem statement's own guidance
  ("personalized decisions using user data") is satisfied without storing
  content.
- AGENTS.md (challenge rules): secrets never logged, no user data in code
  repo — the belief store is git-ignored, outside the repo.

## 5. What we actually ship in the hackathon

1. `code/router/adapt.py` — local-mode adaptive weights (pure python)
2. CLI: `--mode local|session|cloud`, `--wipe-user`, `--freeze`
3. Pre-fit beliefs from `message_events.csv` (offline training pass) so the
   static submission ALSO shows personalization signal
4. README section documenting the privacy design — strong AI-Judge talking
   point

## 6. Security threat model

- Local file permissions: 0600, owner-only.
- Cloud mode: TLS 1.3, server-side encryption at rest, key rotation.
- No raw content ever transmitted in cloud mode either — only distilled
  weights (design decision: even cloud sync excludes message text/media).
- Prompt-injection safety: feedback ingestion never lets message content
  modify code paths — only numeric weight deltas bounded to [-0.5, +0.5]
  per event (an attacker cannot "scam the learner" into extreme weights).
