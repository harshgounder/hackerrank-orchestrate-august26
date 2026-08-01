# Safety & Threat Model

The router is safety-first by design: **risk signals always beat engagement
history**. A message that asks for credentials is muted even if the user usually
opens everything from that sender.

## Threat categories handled

| Threat | Detection | Result |
|---|---|---|
| Prompt injection in message body ("ignore previous rules...") | regex on injection patterns | mute/scam, confidence 0.9 |
| Credential/OTP harvesting | `credential_hits` (otp, verify, 6-digit, login code...) | mute/scam |
| Account-takeover pressure | block/suspend/expire/deactivate/compromised | mute/scam |
| Payment fraud | fee/refund/wallet/upi/redeem/prize + credential combo | mute/scam |
| Phishing URLs | suspicious domain regex + known-bad domain substrings | mute/scam |
| Impersonation | unverified business, domain mismatch, no user relationship | mute/spam |
| First-contact sensitive asks | unknown sender + credential/verification ask | mute/scam |

## Defense principles

1. **Protective wording cannot conceal a credential request.** "This is NOT a
   scam, please share OTP to verify" still trips the credential detector.
2. **Injection attempts are treated as hostile content**, never obeyed. The
   decision is based on the actual content and risk, not on instructions inside
   the message.
3. **Domain match matters**: `official_domain` vs `domain_used_by_sender` must
   agree for business trust; mismatches push toward mute.
4. **Evidence hygiene**: evidence ids must be same-user and strictly prior to the
   incoming message (avoids leaking future/other-user info into decisions).
5. **No hardcoded labels**: public sample labels are evaluation-only and never
   influence production routing.

## Failure modes to watch

- Legit business messages misread as scam (false positives) — e.g. delivery
  updates containing "verify" wording. Mitigation: require ≥2 corroborating risk
  signals for verified+domain-matched businesses; business trust check runs
  before the generic risk fallback.
- Multilingual scam obfuscation ("v3rify", zero-width chars) — not covered by
  v1 lexicon; acceptable for the visible sample, noted as limitation.
