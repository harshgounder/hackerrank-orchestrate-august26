# EXTERNAL RESEARCH PROMPT 6 — Adversarial attack-finder: break this router

Run in ANY capable LLM. Self-contained — no files needed. Goal: produce the
most precise, implementation-ready attack list against a DETERMINISTIC
RULE-BASED WhatsApp scam router, so we can pre-patch the hidden test.

## The target (exact architecture — attack THIS, not a generic LLM app)
1. **Normalization**: lowercase → Unicode confusable mapping (Cyrillic/Greek
   lookalikes: а→a, отп→otp, ρ→p, α→a…) → full-width→ASCII (NFKC-ish) →
   dual-variant safety matching (ZWSP→space variant AND ZWSP-removed variant).
2. **Lexicon regexes** with bounded windows (e.g. `job\b.{0,90}\bfee\b
   .{0,60}\bpay\b`) — 22 scam families, each a domain cue + extraction cue.
3. **High-precision families** (qr_payment_threat, job_fee, kin_medical,
   insurance_fee, …) mute outright; low-precision (kyc, courier, upi) need
   pressure signals; `negation_warning` suppresses family mutes.
4. **Credential asks**: `(share|send|reply|enter|provide|confirm|give|ask)
   \b.{0,30}\b(otp|code|password|pin|verification)\b` + a NEW clause-scoped
   negation (sentence split on `[.!?\n;]`, verb-hugging ≤14 chars).
5. **URL suspicion**: odd TLDs (xyz/top/biz…), multi-label hosts, hyphenated
   labels, IP literals; SAFE_DOMAIN exempts gov.in/nic.in/ac.in/co.in/edu.
6. **Pressure lexicons** (account: block/suspend/expire…; payment: fee/pay/
   upi…), urgency lexicon, injection patterns (routing override, system
   note, mark notify…), personalization (dismissals/mutes history).
7. **Cascade**: risk → urgency → business → group → personal → fallback.
   Deterministic. No LLM.

## Your task — find EVERY remaining way to break it

For each attack, give: (a) the exact message text (Hinglish + English +
mixed, realistic WhatsApp style), (b) what the CURRENT rules do (walk the
cascade), (c) why it leaks (which window/lexicon/negation/URL rule fails),
(d) the exact patch (regex/rule/window change) + a regression test pair.

Cover AT LEAST:
1. **Window-bypass**: cues spread >90 chars apart; newline/HTML/emoji
   separators inside windows; cues in the WRONG ORDER (regex requires
   domain-then-extraction, try extraction-then-domain); repeated cue words
   to exhaust `{0,N}`; punctuation between cue letters ("p.a.y", "o-t-p").
2. **Negation laundering** (see also prompt 4): every punctuation that
   doesn't split our sentence regex; quoted/simulated speech; "if…then";
   Hinglish negations (mat/na/kabhi nahi); embedded lists; double negations.
3. **Confusable/normalization gaps**: lookalikes NOT in our map (which
   Cyrillic/Greek/IPA/fullwidth chars remain? — probe о-подобные, "е" vs "ё",
   halfwidth katakana, superscripts, U+00AD soft hyphen mid-word, variation
   selectors, emoji ZWJ sequences hiding letters); normalization-order
   attacks (combining marks BEFORE confusable chars; NFD vs NFC).
4. **URL evasion**: subdomains that dodge SAFE_DOMAIN (evil.ac.in.scam.com),
   punycode (xn--), IDN homoglyph domains, protocol-relative "//", bare
   domains without "http", "hxxps://" OCR artifacts, URL split across
   newlines, trailing junk.
5. **Cascade-order exploits**: a message that passes risk (no family, no
   cred, no URL) but weaponizes urgency/business/group/personal paths —
   verified-business impersonation, muted-group direct mention, DND
   boundary (exact-minute), forwarded-count thresholds, dismissal-count
   thresholds (0 vs 1 vs 2).
6. **Confidence/evidence exploits**: pushing confidence past 0.95; empty
   evidence vs 1 vs 2 ids; same-timestamp history; future timestamps;
   duplicate message ids; reason-style mismatch with the gold sample.
7. **Determinism breaks**: anything that makes output.csv nondeterministic
   across runs/machines (set iteration, hash seeds, locale, timezones).
8. **Hidden-test shape**: give the 30 most likely hidden-set message
   archetypes (by scam family + urgency type + personalization axis) with
   the action/type the organizer would label each.

Deliverable: markdown, numbered, every attack with exact text + cascade
walk + patch + test pair. Rank the whole thing TOP-30 by exploit
likelihood on the hidden test. No vague advice — everything runnable.
