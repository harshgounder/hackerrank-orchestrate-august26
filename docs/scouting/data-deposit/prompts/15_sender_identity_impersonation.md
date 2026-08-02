# 15_SENDER_IDENTITY_AND_IMPERSONATION.md

You are a fraud-detection researcher. We built a WhatsApp notification router
(notify/digest/mute + message_type per message) for a hackathon. It must
detect IMPERSONATION attacks: a scammer pretending to be a known bank,
delivery service, government office, or the user's own contact.

## SITUATION (self-contained)

- We have: 110 incoming messages with sender display names, sender phone
  numbers, and a "business account" table (110 businesses with official
  names, categories like bank/delivery/retail, verification status) + user
  contact history (who the user has messaged before).
- Built already (don't re-propose): URL/phishing-domain heuristics, OTP/
  credential-pattern detection, Cialdini persuasion scoring, manipulation-
  tactic detection, QR-quishing decode, clause-scoped negation.
- NOT built — research needed:
  **P1-11 sender-identity cross-check**: does the sender's display name /
    phone number match a known business or contact, and does the message
    content match what that sender would legitimately say? E.g. a message
    from "HDFC Bank" with a random phone number, or from a personal contact
    name but with bank-scam content.

## YOUR TASK

Research and specify:
1. **Brand-name lexicons**: how to detect a display name impersonating a
   known business — Unicode homoglyphs in brand names (HDFC→HDFČ, Bank→Bаnk
   with Cyrillic а), suffix tricks (HDFC_Official, hdfc.bank, HDFC Bank
   Ltd-New), number-vs-name mismatch. Give a concrete algorithm (normalize →
   tokenize → edit distance / similarity against business table → threshold).
2. **Number edit-distance**: how close a scammer's phone number can be to a
   real contact's number (number-spoofing adjacency) — research on phone-
   number proximity attacks and what distance metric to use (Levenshtein on
   digits, prefix match).
3. **Known-sender-vs-content mismatch**: if a message claims to be from a
   business the user HAS messaged, but the sender number differs → flag;
   if the display name matches but content is a scam pattern → flag. What
   signals matter, what false-positive rates to expect.
4. **Family/friend impersonation**: messages claiming to be from a relative
   (mum/dad/brother) with new-number patterns — how real-world vishing/smishing
   does this, what textual signals exist.
5. For each: [V]/[C]/[U] tags + URLs + a one-line assertion for our edge suite.

## DELIVERABLE

A design spec saved to `my-reseach/15_SENDER_IDENTITY_SPEC.md` with concrete
algorithms (pseudocode), thresholds, expected false-positive rates, and edge
test assertions. Minimum 15 real URLs. This becomes the P1-11 implementation.
