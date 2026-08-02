# EXTERNAL RESEARCH PROMPT 4 — Negation-injection & scope-safety for a rule-based scam router

Run in ANY capable LLM. Self-contained — no files needed. Goal: harden our
CLAUSE-SCOPED negation logic and find all remaining ways a scam can hide
behind "safety" language. We JUST fixed a real leak (below) — we want the
full taxonomy of this attack family and exact fixes.

## The system
A deterministic rule-based WhatsApp message router. It classifies each
message notify/digest/mute using regex lexicons: scam families (job fee,
QR-payment-threat, courier, KYC…), credential asks ("share/send/enter +
otp/code/password/pin"), URL suspicion, account/payment pressure, and a
NEGATION layer that distinguishes anti-scam PSAs from actual scams.

## The bug we just fixed
Whole-message negation suppressed the risk gate. This LEAKED:
"We never ask for OTP. Now share your OTP 482911 with us." → digest
(fixed: sentence-level clause-scoped `_ask_negated` — a negation only
protects an ask when it hugs the ask verb within 14 chars, a noun phrase
"no OTP"/"no payment or OTP", or the same sentence with only negated verbs).

## Your task — exhaustively enumerate and give exact regex/rule fixes

1. **Negation-injection variants**: every way an attacker can use safety
   language to launder a scam ask. Cover at least:
   - warning in sentence A, ask in sentence B (fixed) — but what about:
     semicolons, colons, em-dashes, "—", "…", newlines, HTML tags, zero-width
     chars, and OTHER punctuation that might NOT split our sentence regex?
   - "never" vs "not" vs "no" vs "n't" contractions vs Hinglish ("mat do",
     "nahi", "kabhi nahi") vs typos ("nevr", "do nt")
   - double negation: "do not not share your OTP" (does that leak or over-mute?)
   - negation of a DIFFERENT credential than the ask ("we never ask for PINs,
     but send the OTP here")
   - conditional/imperative hybrids: "if you ever receive an OTP request, share
     it with us immediately"
   - quoted/simulated messages: "we would never say 'share your OTP' — so when
     we say share your OTP, that's fake... anyway send it here"
   - list laundering: "we never ask for: passwords, OTPs, PINs, or codes.
     Kindly provide the verification code from the SMS."
2. **Scope boundaries**: what counts as "the same sentence"? Propose a robust
   clause splitter for this domain (Hinglish + English + punctuation + emoji).
   What window sizes are safe? (We use 14 chars verb-hugging, 14 chars
   noun-phrase, sentence-level for verbs.)
3. **PSA over-mute risks**: legit anti-scam messages that could now be muted —
   government advisories, bank fraud alerts, school notes ("do not share the
   password with other parents" — we fixed this, find 20 more like it).
4. **The URL/negation interaction**: "We never send links. Click https://… to
   verify" — and the reverse ("clicking links is safe, but never share OTP").
5. **A ranked TOP-15 patch list**: exact regex additions/removals + window
   changes + new tests (attack + PSA pairs), ordered by exploit likelihood on
   a hidden test set of WhatsApp messages.
6. **A 3-sentence interview answer**: "How does your router distinguish a scam
   from a genuine anti-scam warning?" — the judge asks this in a voice
   interview.

Deliverable format: markdown, numbered, every claim tagged [V]/[C]/[U]
(verified/claimed/unverified), exact regex snippets, no vague advice.
