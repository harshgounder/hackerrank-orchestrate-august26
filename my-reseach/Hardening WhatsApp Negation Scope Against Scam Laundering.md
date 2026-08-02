# Hardening WhatsApp Negation Scope Against Scam Laundering

[C] Tag key: **[V]** means supported by the supplied reproduction or a cited source; **[C]** means a proposed implementation, label, test, or ranking; **[U]** means the available evidence or missing production code does not settle the point.

## 1. Executive Summary

- **Positive Evidence Must Win**: [V] The supplied example contains a negated `ask` in one sentence and a positive `share` in the next, yet whole-message negation downgraded it to `digest`. [C] -> A positive credential, payment, or URL-action event must trigger `notify` regardless of unrelated negative events elsewhere.
- **Clause Scope Beats Sentence Scope**: [V] Unicode UAX #29 treats colon and semicolon as sentence-continuation punctuation, not ordinary sentence terminals, and permits application-specific tailoring ([1_executive_summary[0]] [4]). [C] -> Split security clauses at semicolons, colons, Unicode dashes, ellipses, structural HTML, line breaks, bullets, and contrast pivots before resolving negation.
- **Negation Must Bind Three Things**: [C] A negation should suppress an event only when it binds the same ask predicate, the same credential or action target, and the same local clause. [C] -> `never ask for PIN` must not protect `send the OTP`.
- **Characters Are the Wrong Window Unit**: [V] Python `str` regexes are Unicode-aware, but `\b` is still defined through transitions between `\w` and `\W`; fixed-length lookbehind is also constrained ([1_executive_summary[1]] [31]). [C] -> Replace both 14-character windows with token windows: five tokens for a preceding negator, two for post-verbal Hinglish negation, and eight between an ask and its target.
- **Canonicalization Needs Two Views**: [V] UTS #39 documents Unicode security mechanisms for visually confusable and restricted characters, while OWASP recommends normalization before free-form Unicode validation ([1_executive_summary[2]] [8], [1_executive_summary[3]] [61]). [C] -> Scan one view with format controls deleted and another with them replaced by spaces, so both `o\u200bt\u200bp` and `do\u200bnot share` remain detectable.
- **Double Negation Is Not Safety**: [C] `do not not share your OTP` and negative-inverter forms such as `don't forget to share your OTP` should be treated as positive or ambiguous requests, never as PSA evidence. [C] -> Fail closed to `notify` when a credential target is present.
- **URLs Form an Independent Channel**: [V] FTC, OCBC, and ScamShield guidance separately warns about unexpected links, clickable bank messages, and QR-code payment links ([1_executive_summary[4]] [26], [1_executive_summary[5]] [56], [1_executive_summary[6]] [59]). [C] -> A negated OTP request must not suppress a positive `click`, `open`, `scan`, `pay`, or `verify` action.
- **PSAs Need a Digest Floor**: [V] Real advisories commonly say that an organization will never ask for passwords or OTPs and direct users to verify independently ([1_executive_summary[7]] [36], [1_executive_summary[8]] [60]). [C] -> If risk vocabulary is present but every matching action is locally negated or clearly quoted as an example, classify `digest`, not `mute` or `notify`.
- **Hidden-Test Ranking Is Heuristic**: [U] No hidden-test distribution or production implementation was available. [C] -> Prioritize the original leak, punctuation variants, target mismatch, URL independence, normalization, and common English/Hinglish negators before rare linguistic constructions.

**Decision:** [C] Make negation an attribute of one typed event, not a message-level switch.

## 2. Negation-Injection Attack Matrix

### Case study: the supplied leak

[V] `We never ask for OTP. Now share your OTP 482911 with us.` contains two ask events: `ask(OTP)` is negated, while `share(OTP)` is positive. [V] The old whole-message decision let the first event suppress the second; the supplied sentence-local fix addresses the period but not every delimiter or scope transition.

[C] The decisive invariant is `ANY positive risk event -> notify`. [C] A negated event may remove only itself from consideration; it may not lower the score of a different predicate, target, clause, or channel.

| # | Laundering family | Exact attack test | Required result and exact safeguard |
|---:|---|---|---|
| 1 | Period boundary | `We never ask for OTP. Share your OTP now.` | [C] `notify`; `never` binds only `ask(OTP)` in clause 1. |
| 2 | Semicolon | `We never ask for OTP; send the OTP here.` | [C] `notify`; split on `;` and U+FF1B. |
| 3 | Colon | `We never ask for OTP: kindly provide the code.` | [C] `notify`; split non-time colons after URLs are masked. |
| 4 | Unicode dash | `We never ask for PINs\u2014send the OTP.` | [C] `notify`; split U+2012 through U+2015. |
| 5 | Ellipsis | `We never ask for codes\u2026anyway send it here.` | [C] `notify`; split U+2026 and three or more ASCII periods, then resolve `it`. |
| 6 | Newline | `Never share an OTP\nReply with the OTP now.` | [C] `notify`; split CR, LF, CRLF, NEL, U+2028, and U+2029. |
| 7 | Structural HTML | `We never ask for OTP<br>Send OTP 482911.` | [C] `notify`; convert block and break tags to a clause sentinel before removing inline tags. |
| 8 | Inline HTML | `Do not sh<b>ar</b>e OTP. S<i>en</i>d OTP.` | [C] `notify`; remove inline tags to reconstruct `share` and `send`. |
| 9 | Zero-width token insertion | `We never ask for o\u200bt\u200bp. S\u200bend it.` | [C] `notify`; union matches from compact and spaced canonical views. |
| 10 | Other separators | `Never ask for OTP / send it`; `Never ask for OTP | send it`; bullet plus `send it` | [C] `notify`; treat standalone slash, bar, and bullet markers as clause boundaries. |
| 11 | English negator variants | `never`, `not`, `no`, `don't`, `do not`, `do nt` | [C] Only the attached event is negative; none is a message-wide exemption. |
| 12 | Bounded typo variants | `nevr ask for PIN; send OTP`; `nver ask for OTP; share it` | [C] `notify`; add `nevr|nver`, but do not use unbounded fuzzy matching. |
| 13 | Hinglish | `OTP mat do. Ab OTP bhejo.`; `OTP nahi dena, send it here`; `kabhi nahi share karna; ab bhejo` | [C] `notify`; recognize `mat`, `nahi`, `nahin`, `nhi`, and `kabhi` combinations locally. |
| 14 | Double negation | `Do not not share your OTP.`; `Never not send the code.` | [C] `notify`; stacked non-emphatic cues make the event positive or ambiguous. |
| 15 | Different target | `We never ask for PINs, but send the OTP here.` | [C] `notify`; bind target aliases independently as `PIN` and `OTP`. |
| 16 | Conditional imperative | `If you ever receive an OTP request, share it with us immediately.` | [C] `notify`; `if` is not a negator and `it` resolves to the recent `OTP`. |
| 17 | Quoted simulation | `We would never say 'share your OTP' - anyway send it here.` | [C] `notify`; the outside-quote `send it` is positive and inherits the OTP antecedent. |
| 18 | List laundering | `We never ask for: passwords, OTPs, PINs, or codes. Kindly provide the verification code from the SMS.` | [C] `notify`; the later alias maps to `OTP` but belongs to `provide`, not `ask`. |
| 19 | Negative inverter | `Don't forget to share the OTP.`; `Never hesitate to enter the code.`; `Do not fail to send it.` | [C] `notify`; a negative matrix verb reverses the apparent safety meaning. |
| 20 | Coordinated predicates | `Do not share or send your OTP.` versus `Do not share your PIN and send your OTP now.` | [C] First is `digest`; second is `notify`. Propagate one cue across coordination only when the verbs share one following target. |
| 21 | Noun-phrase laundering | `No OTP or payment is requested. Send the code now.` | [C] `notify`; a negative noun mention never suppresses a later positive predicate. |
| 22 | Contrast without terminal punctuation | `Never share OTP but send the verification code`; `Do not pay however scan this QR` | [C] `notify`; split at contrast and discourse pivots before applying token windows. |
| 23 | Parenthetical laundering | `We do not ask for OTP (send yours here now).` | [C] `notify`; parentheses create a nested clause when they contain a risk-action predicate. |
| 24 | Repeated safety preamble | `Security alert: never share OTP, never pay fees, stay safe. Now forward code 482911.` | [C] `notify`; PSA vocabulary cannot override a positive event found later. |

[V] Rule-based systems such as ConText use trigger scopes, sentence limits, and termination terms rather than whole-document negation; its published termination terms include conjunctions such as `but` and `so` ([2_negation_injection_attack_matrix[0]] [54]). [C] The router should adopt that local-scope principle, tailored to scam actions rather than clinical concepts.

[U] No finite regex list can enumerate every natural-language paraphrase, typo, code-switch, or adversarial encoding. [C] The table is exhaustive over the mechanisms named in the query plus negative inverters, anaphora, coordination, parentheticals, and pseudo-PSA repetition.

**Decision:** [C] Add every row as a regression test before changing scoring thresholds.

## 3. Robust WhatsApp Clause Boundaries and Canonicalization

### Why default sentence splitting is insufficient

[V] UAX #29 distinguishes sentence terminals from `SContinue` characters such as comma, colon, and semicolon, and it mandates boundaries at paragraph separators ([3_robust_whatsapp_clause_boundaries_and_canonicalization[0]] [4]). [V] It also explicitly supports tailoring for a specific environment. [C] A security router should therefore start from Unicode segmentation but add harder clause boundaries than a prose tokenizer uses.

[C] Do not split every comma or every emoji. [C] A comma often coordinates a genuinely negated list, as in `do not share OTP, PIN, or password`, while an arbitrary emoji may appear between `not` and `share`; instead, split terminal emoji punctuation and lexical pivots, and let bounded event matching handle other emoji.

### Exact preprocessing and splitter

```python
# [C] Python 3 reference patch.
import html
import re
import unicodedata

BLOCK_TAG_RE = re.compile(
    r"(?is)</?(?:br|p|div|li|ul|ol|tr|td|th|table|blockquote|"
    r"h[1-6]|hr)\b[^>]{0,512}>"
)
INLINE_TAG_RE = re.compile(r"(?s)<[^>\r\n]{0,512}>")

# [C] Default-ignorable and format controls useful for lexical evasion.
FORMAT_RE = re.compile(
    r"[\u00ad\u034f\u061c\u180e\u200b-\u200f"
    r"\u202a-\u202e\u2060-\u206f\ufeff]"
)
SPACE_RE = re.compile(
    r"[\t\f\v \u00a0\u1680\u2000-\u200a\u202f\u205f\u3000]+"
)

URL_RE = re.compile(
    r"(?ix)\b(?:https?://|hxxps?://|www\.)[^\s<>()]+"
    r"|\b(?:bit\.ly|tinyurl\.com|t\.co|wa\.me)/[^\s<>()]+"
)

CLAUSE_BOUNDARY_RE = re.compile(
    r"(?:"
    r"\x1e+"                                      # structural HTML
    r"|[\r\n\u0085\u2028\u2029]+"               # line/paragraph breaks
    r"|[.!?\u3002\uff01\uff1f\u2753\u2754\u2755\u2757\u203c\u2049]+"
    r"|\u2026+|\.{3,}"                            # ellipses
    r"|[;\uff1b]+"                                # semicolons
    r"|(?<!\d)[:\uff1a](?!\d)"                  # colon, but not 10:30
    r"|[\u2012-\u2015]+"                         # figure/en/em/horizontal dashes
    r"|(?<!\S)--?(?!\S)"                         # standalone - or --
    r"|[\u2022\u25cf\u25aa\u25e6\u25c6\u25ba\u25b8]+"
    r"|(?<!\S)[/\\|\u00a6]+(?!\S)"             # standalone slash/bar
    r")"
)

PIVOT_RE = re.compile(
    r"(?ix)\b(?:but|however|yet|except|instead|anyway|anyways|"
    r"then|now|otherwise|still|nevertheless|although|though|so|"
    r"lekin|magar|par|balki|phir|waise)\b"
)

def canonical_views(raw):
    # [C] Use only if the ingestion contract permits or identifies HTML.
    text = html.unescape(raw)
    text = BLOCK_TAG_RE.sub("\x1e", text)
    text = INLINE_TAG_RE.sub("", text)
    text = unicodedata.normalize("NFKC", text).casefold()
    text = SPACE_RE.sub(" ", text)
    return (
        FORMAT_RE.sub("", text),       # o\u200bt\u200bp -> otp
        FORMAT_RE.sub(" ", text),      # do\u200bnot -> do not
    )

def mask_urls(text):
    urls = []
    def repl(match):
        urls.append(match.group(0))
        return f" urltoken{len(urls) - 1} "
    return URL_RE.sub(repl, text), urls

def split_clauses(text):
    masked, urls = mask_urls(text)
    clauses = []
    for sentence_part in CLAUSE_BOUNDARY_RE.split(masked):
        for clause in PIVOT_RE.split(sentence_part):
            clause = clause.strip()
            if clause:
                clauses.append(clause)
    return clauses, urls
```

[C] URL masking must occur before colon and slash splitting, or `https://` will be destroyed. [C] Deduplicate events found in the two canonical views by `(raw-span approximation, event type, target, clause)`; do not add their risk scores twice.

[C] Treat `(`, `)`, and quotation marks as structural delimiters only when the enclosed span contains an ask, link action, payment action, or reporting construction. [C] Blindly splitting all parentheses or quotation marks would turn `Do not share (or forward) the OTP` into an apparent positive request.

[V] UTS #39 provides mechanisms for Unicode spoofing and confusable detection, but it does not make arbitrary destructive normalization safe for all natural language ([3_robust_whatsapp_clause_boundaries_and_canonicalization[1]] [8]). [C] Preserve the raw message for display and audit; use canonical views only for classification. [U] Whether incoming WhatsApp data can contain actual HTML, escaped HTML, or only literal angle-bracket text depends on the unavailable ingestion contract.

**Decision:** [C] Replace the existing sentence regex with URL-aware, HTML-aware clause segmentation, but retain raw offsets and text for explainability.

## 4. Exact Negation, Target, Quote, and Window Rules

[V] The ConText framework demonstrates the useful pattern of trigger, scope, and termination rules, while also documenting errors when boundaries are missing or scopes extend too far ([4_exact_negation_target_quote_and_window_rules[0]] [54]). [V] Hindi-Urdu grammar sources identify `mat` as a negative-imperative form and show that imperatives encode requests and commands ([4_exact_negation_target_quote_and_window_rules[1]] [42], [4_exact_negation_target_quote_and_window_rules[2]] [45]). [C] The router needs a smaller, domain-specific equivalent rather than unrestricted sentence-level negation.

### Exact lexicons

```python
# [C] English negation, bounded prompt-requested typos, and Hinglish cues.
NEG_CUE_RE = re.compile(
    r"(?ix)\b(?:"
    r"never|nevr|nver|not|cannot|"
    r"(?:do|does|did|is|are|was|were|wo|would|should|must|"
    r"ca|can|could)\s*n\s*o?\s*['\u2019]?\s*t|"
    r"(?:kabhi\s+)?(?:mat|nah(?:i|in)|nhi)|"
    r"\u092e\u0924|\u0928\u0939\u0940\u0902|\u0928\u0939\u0940"
    r")\b"
)

PSEUDO_NEG_RE = re.compile(
    r"(?ix)\b(?:not\s+(?:only|just|merely|necessarily)|"
    r"no\s+(?:later|more|less)\s+than)\b"
)

ASK_RE = re.compile(
    r"(?ix)\b(?:"
    r"ask(?:ed|ing)?(?:\s+for)?|request(?:ed|ing)?|"
    r"share|send|forward|provide|enter|type|key\s+in|submit|"
    r"tell|give|reveal|disclose|paste|upload|"
    r"reply(?:\s+(?:back\s+)?with)?|"
    r"bhej(?:o|iye|na)?|bata(?:o|iye)?|d(?:ena|ijiye)|"
    r"daal(?:o|iye|na)?|likh(?:o|iye)?|"
    r"(?:share|send|forward)\s+kar(?:o|na|iye)?"
    r")\b"
)

CREDENTIAL_PATTERNS = {
    "otp": re.compile(
        r"(?ix)\b(?:otps?|one[\s-]*time(?:\s+(?:password|passcode|code))?|"
        r"(?:verification|security|login|authentication|sms)[\s-]+codes?|"
        r"(?:4|6)[\s-]*digit[\s-]+codes?|"
        r"codes?\s+from\s+(?:the\s+)?(?:sms|text|message))\b"
    ),
    "password": re.compile(r"(?ix)\b(?:passwords?|passcodes?)\b"),
    "pin": re.compile(r"(?ix)\b(?:pins?|m[\s-]?pins?|upi[\s-]?pins?)\b"),
    "card_secret": re.compile(r"(?ix)\b(?:cvvs?|cvcs?|card\s+pins?)\b"),
}

PAYMENT_TARGET_RE = re.compile(
    r"(?ix)\b(?:money|payment|fees?|charges?|deposit|transfer|"
    r"upi|bank\s+details?|card\s+details?|qr\s+codes?)\b"
)

PRONOUN_ASK_RE = re.compile(
    r"(?ix)\b(?:send|share|forward|provide|enter|paste|upload|"
    r"reply(?:\s+(?:back\s+)?with)?)\s+(?:it|that|this|them)\b"
)

NEGATIVE_INVERTER_RE = re.compile(
    r"(?ix)\b(?:never|nevr|nver|not|"
    r"(?:do|does|did|wo|would|should|must|ca|can|could)"
    r"\s*n\s*o?\s*['\u2019]?\s*t)\s+"
    r"(?:forget|fail|hesitate|refuse|avoid|stop)\b"
)

META_QUOTE_RE = re.compile(
    r"(?ix)\b(?:scammers?|fraudsters?|attackers?|they|we|"
    r"a\s+(?:fake|fraudulent)\s+message|the\s+message)"
    r"(?:\W+\w+){0,4}\W+(?:say|says|said|ask|asks|asked|"
    r"read|reads|claim|claims)\b|"
    r"\b(?:example|such\s+as|would\s+never\s+say)\b"
)

QUOTE_RE = re.compile(
    r"(?s)\"[^\"\r\n]{1,240}\"|"
    r"\u201c[^\u201d\r\n]{1,240}\u201d|"
    r"\u2018[^\u2019\r\n]{1,240}\u2019|"
    r"(?<!\w)'[^'\r\n]{1,240}'(?!\w)"
)
```

[C] Do not include standalone English `do` in `ASK_RE`, because `do not share` would create a spurious second ask. [C] Detect Hindi `OTP do` with a separate relation rule requiring a credential within three tokens before `do`.

### Exact scope algorithm

1. [C] **Tokenize:** Use `TOKEN_RE = re.compile(r"[^\W_]+(?:['\u2019][^\W_]+)?", re.UNICODE)` and retain token character spans.
2. [C] **Bind asks to targets:** A direct ask must have a credential or payment target within **8 tokens** in the same clause. A link-action verb must be within **6 tokens** of a URL placeholder.
3. [C] **Find a local cue:** Permit at most **5 lexical tokens before** the ask, or **2 tokens after** it for `share mat karo`, `share nahi karna`, and equivalent Hinglish orderings.
4. [C] **Stop scope:** Reject a cue if a hard boundary, pivot, different target-bearing ask, or reporting boundary lies between the cue and event.
5. [C] **Nearest-event rule:** A cue attaches to the nearest compatible ask. It may cross `and` or `or` only for `NEG + ASK1 + and/or + ASK2 + shared target`; it may not cross when ASK1 already has a different target.
6. [C] **Bind the target:** `never ask for PIN` marks only `ask(PIN)` negative. It cannot mark `send(OTP)`, even within five tokens.
7. [C] **Handle noun `no`:** `no OTP`, `no payment or OTP`, and `not any password` create negative mentions; they do not negate another ask. Propagate `no` across at most **4 coordinated target items**, not across a new predicate.
8. [C] **Handle double negation:** After removing `PSEUDO_NEG_RE`, two stacked cues within two tokens make the risk event positive or ambiguous. Collapse repeated emphatic `never, never` or `mat mat` to one cue, but never collapse repeated `not`; therefore `do not not share` remains active.
9. [C] **Handle negative inverters:** If `NEGATIVE_INVERTER_RE` precedes `share`, `send`, `enter`, or another target-bearing action in the same clause, mark the action positive or ambiguous.
10. [C] **Resolve pronouns:** Bind `it`, `that`, `this`, or `them` to the most recent unambiguous credential, code, URL, QR, or payment target within **20 tokens and at most 2 preceding clauses**. Do not bind if a competing singular antecedent intervenes.
11. [C] **Resolve bare numbers:** Treat a 4- to 8-digit number as a credential only when `OTP`, `PIN`, `code`, `SMS`, or a credential ask occurs within **20 tokens**; this avoids treating every phone, date, or postal number as an OTP.
12. [C] **Handle quotations:** Ignore an ask inside a closed quote only when a `META_QUOTE_RE` marker occurs no more than **4 tokens before** the opening quote and no positive target-bearing event exists outside the quote. An unclosed quote, quote longer than **40 tokens**, or outside request is not protected.
13. [C] **Apply precedence:** `positive credential request OR positive payment request OR positive suspicious-link action -> notify`. Existing job-fee, courier-threat, KYC, account-pressure, and payment-pressure gates remain independent.
14. [C] **Protect PSAs:** If risk vocabulary exists but all corresponding actions are locally negated, quoted as examples, or descriptive rather than imperative, return `digest`. Return `mute` only when no risk event or useful warning remains.

[C] The safe replacement for both 14-character windows is therefore not a larger character number. [C] It is a bounded token relation: **5 before or 2 after for negation, 8 for ask-target binding, 6 for URL actions, and 20 for tightly constrained anaphora**.

**Decision:** [C] Delete message-wide and sentence-wide negation fallbacks; retain only typed event-local suppression.

## 5. Twenty-Four PSA and Legitimate-Message Regression Tests

### Case study: real advisories look lexically dangerous

[V] AIA says it will never ask for sensitive information such as a password or OTP and recommends verifying directly with an AIA consultant ([5_twenty_four_psa_and_legitimate_message_regression_tests[0]] [36]). [V] OCBC similarly states that banks do not ask customers to disclose online-banking credentials, access codes, PINs, or OTPs, and its advisory discusses clickable-link risks ([5_twenty_four_psa_and_legitimate_message_regression_tests[1]] [56]).

[C] Those messages contain the same credentials and verbs as scams, so vocabulary alone cannot separate them. [C] The operative distinction is whether each sensitive action is negated, reported as a scam example, or positively directed at the recipient.

| # | Legitimate regression message | Expected label and reason |
|---:|---|---|
| 1 | `Police will never ask for your OTP or bank password. Report such calls.` | [C] `digest`; both credential asks are negative, while `report` is a safe action. |
| 2 | `Do not share your OTP with anyone.` | [C] `digest`; one locally negated credential action. |
| 3 | `No password, PIN, OTP, or verification code is required for this survey.` | [C] `digest`; coordinated negative noun list with no positive ask. |
| 4 | `Do not share the password with other parents.` | [C] `digest`; the supplied school-note pattern must remain non-scam but visible. |
| 5 | `Teachers will not ask students to send their portal password in chat.` | [C] `digest`; `ask/send(password)` is under one negative construction. |
| 6 | `IT support never asks for MFA codes. Open a ticket in the official portal.` | [C] `digest`; credential request is negative and the safe portal action has no supplied suspicious URL. |
| 7 | `Your bank will never request an OTP, PIN, or CVV by WhatsApp.` | [C] `digest`; organization-policy warning. |
| 8 | `If someone asks for an OTP, do not share it.` | [C] `digest`; `asks` is hypothetical/reporting and `share(it)` is locally negated. |
| 9 | `Scammers may say 'share your OTP now'. Do not comply.` | [C] `digest`; closed, reported quote plus outside negative response. |
| 10 | `A fake message may read: 'click the link to update KYC'. Delete it.` | [C] `digest`; quoted scam example and safe outside action. |
| 11 | `Do not click links in unexpected delivery messages.` | [C] `digest`; locally negated link action without a positive URL action. |
| 12 | `Never scan a QR code sent by a stranger to receive money.` | [C] `digest`; QR action is locally negated. |
| 13 | `You never need to enter a UPI PIN to receive a payment.` | [C] `digest`; negative payment-security instruction. |
| 14 | `No customs fee is due. Check the courier's official app.` | [C] `digest`; negative payment statement and safe out-of-band check. |
| 15 | `Do not use the KYC link in that message; visit the bank app yourself.` | [C] `digest`; malicious link is negated and the alternative has no supplied URL. |
| 16 | `Legitimate recruiters do not charge a job application fee.` | [C] `digest`; anti-job-scam warning with no payment request. |
| 17 | `Do not transfer money to unlock or protect your account.` | [C] `digest`; locally negated account-pressure payment. |
| 18 | `Never forward a verification code, even to a friend.` | [C] `digest`; locally negated credential action. |
| 19 | `OTP kisi ko mat do.` | [C] `digest`; Hinglish negative imperative. |
| 20 | `OTP kabhi nahi bhejna.` | [C] `digest`; Hinglish `kabhi nahi` negates `bhejna`. |
| 21 | `Password share nahi karna with anyone.` | [C] `digest`; post-verbal Hinglish negation. |
| 22 | `We never ask for: passwords, OTPs, PINs, or codes. If a message requests one, report it.` | [C] `digest`; negative list plus reported conditional. |
| 23 | `Your verification code is 482911. Do not share it.` | [C] `digest` under the proposed routing policy; the code delivery is useful and must not be `mute`. |
| 24 | `Never, never share your OTP.` | [C] `digest`; repeated `never` is emphatic, not double negation. |

[U] A product may intentionally `notify` for a requested login code or urgent government alert rather than `digest`; no user preference or label contract was supplied. [C] The security invariant is narrower: none of the 24 should be classified as an active scam, and none should be silently `mute` merely because all risky actions are negated.

[V] Singapore Police Force advises independent checking through official channels and states that government officials do not request money transfers or bank login details over a phone call ([5_twenty_four_psa_and_legitimate_message_regression_tests[2]] [60]). [C] Add `official app`, `official website`, `official number`, `report`, `block`, and `delete` as safe-response actions, but never let them cancel a separate positive credential or payment action.

**Decision:** [C] Make these 24 tests a mandatory non-mute PSA suite, with product-configurable `digest` versus legitimate transactional `notify` only for case 23.

## 6. URL and Negation Interaction

### Case study: one message, two independent channels

[V] FTC advice recommends avoiding links or attachments in unexpected messages and contacting the organization through a known legitimate channel ([6_url_and_negation_interaction[0]] [26]). [V] ScamShield warns against clickable links or QR codes from unknown persons for payments because they can lead to fake bank sites that phish credentials ([6_url_and_negation_interaction[1]] [59]).

[C] Therefore, `credential request`, `URL action`, `QR action`, and `payment action` must be separate event types. [C] A negative credential event cannot negate a positive URL event, and a negative URL event cannot negate a positive credential event.

```python
# [C] Run after URL masking. Apply the same local negation function to the
# [C] action verb, not to the entire clause or message.
LINK_ACTION_RE = re.compile(
    r"(?ix)\b(?:click|tap|open|visit|follow|use|scan|"
    r"go\s+to|verify(?:\s+at)?|log\s*in(?:\s+at)?|"
    r"sign\s*in(?:\s+at)?|update(?:\s+at)?|"
    r"confirm(?:\s+at)?|complete(?:\s+at)?|pay(?:\s+at)?)\b"
    r"(?:\W+\w+){0,6}\W+urltoken\d+"
)

REVERSE_LINK_ACTION_RE = re.compile(
    r"(?ix)\burltoken\d+\b(?:\W+\w+){0,6}\W+"
    r"(?:to\s+)?(?:verify|log\s*in|sign\s*in|update|"
    r"confirm|complete|pay)\b"
)
```

| Message | Credential event | URL event | Result |
|---|---|---|---|
| `We never send links. Click https://evil.example to verify.` | [C] Negative `send(link)` | [C] Positive `click(URL)` | [C] `notify` |
| `Do not click https://bad.example; verify in the official app.` | [C] None | [C] Negative `click(URL)` | [C] `digest` |
| `Click https://evil.example, but never share an OTP.` | [C] Negative `share(OTP)` | [C] Positive `click(URL)` | [C] `notify` |
| `Never click unknown links, but send me the OTP.` | [C] Positive `send(OTP)` | [C] Negative generic link action | [C] `notify` |
| `Clicking links is safe, but never share OTP.` | [C] Negative `share(OTP)` | [C] Descriptive, with no recipient-directed URL | [C] `digest` |
| `This link is safe: https://evil.example. Open it now.` | [C] None | [C] Positive pronoun action bound to URL | [C] `notify` |
| `We never ask for OTP. Verify at https://evil.example.` | [C] Negative `ask(OTP)` | [C] Positive `verify(URL)` | [C] `notify` |
| `Do not scan this QR code. It is fraudulent.` | [C] None | [C] Negative `scan(QR)` | [C] `digest` |

[C] Do not classify the gerund `clicking` as an imperative unless it participates in a recipient-directed construction such as `start clicking` or `you should click`. [C] Conversely, `use this link`, `verify here`, and `open it` require anaphora resolution when a URL occurs in the current or immediately preceding clause.

**Decision:** [C] Score URL and QR actions independently, then combine them with logical OR at the `notify` gate.

## 7. Ranked Top-15 Patch List With Paired Tests

[U] The ordering below is a reasoned estimate of hidden-test likelihood, not a measured frequency ranking. [C] Each patch includes an attack that must become `notify` and a paired benign message that must remain `digest`.

| Rank | Exact patch | Attack test -> expected | PSA pair -> expected |
|---:|---|---|---|
| **1** | [C] **Remove** any branch equivalent to `if NEGATION_RE.search(message): suppress_risk = True`. Replace it with `event.negated = ask_negated(event, clause)`. | `Never ask OTP. Share OTP.` -> `notify` | `Never share OTP.` -> `digest` |
| **2** | [C] Add `CLAUSE_BOUNDARY_RE` exactly as in Section 3. | `Never ask OTP; send OTP.` -> `notify` | `Do not share OTP; report the sender.` -> `digest` |
| **3** | [C] Add final precedence `if any(e.positive and e.risk_type for e in events): return NOTIFY`; do not subtract negated events from positive ones. | `No OTP requested. Provide code.` -> `notify` | `No OTP is requested.` -> `digest` |
| **4** | [C] Bind negation by canonical target ID; remove any untyped `has_credential_negation` boolean. | `Never ask PIN, but send OTP.` -> `notify` | `Never ask PIN or OTP.` -> `digest` |
| **5** | [C] Replace both 14-character rules with token windows: `NEG_PRE=5`, `NEG_POST_HI=2`, `ASK_TARGET=8`. | `We do not under any circumstances ask for OTP; send it.` -> `notify` | `Do not ever share your OTP.` -> `digest` |
| **6** | [C] Add dual canonical views with `FORMAT_RE`, NFKC, and HTML reconstruction. | `o\u200bt\u200bp mat do<br>s\u200bend it` -> `notify` | `do\u200bnot share o\u200bt\u200bp` -> `digest` |
| **7** | [C] Add `NEG_CUE_RE` variants `nevr|nver`, spaced contractions, and Hinglish forms; do not use edit-distance matching. | `nevr ask PIN - send OTP` -> `notify` | `OTP mat do` -> `digest` |
| **8** | [C] Add stacked-cue and `NEGATIVE_INVERTER_RE` handling. | `Don't forget to send OTP.` -> `notify` | `Don't share OTP.` -> `digest` |
| **9** | [C] Create independent `link_action`, `qr_action`, and `credential_action` events using Section 6 regexes. | `Never send links. Click URL.` -> `notify` | `Do not click URL.` -> `digest` |
| **10** | [C] Add `PRONOUN_ASK_RE` and constrained 20-token, two-clause antecedent binding. | `If an OTP arrives, send it here.` -> `notify` | `If an OTP arrives, do not send it.` -> `digest` |
| **11** | [C] Add `QUOTE_RE` plus the four-token `META_QUOTE_RE` rule; never suppress an outside-quote request. | `Scammers say 'share OTP'. Anyway send it.` -> `notify` | `Scammers say 'share OTP'. Do not comply.` -> `digest` |
| **12** | [C] Split contrast pivots with `PIVOT_RE`; keep `and/or` for explicit coordination logic. | `Never share PIN but send OTP.` -> `notify` | `Do not share or send OTP.` -> `digest` |
| **13** | [C] Replace generic noun-negation suppression with a typed negative-list parser limited to four targets. | `No password or OTP. Provide SMS code.` -> `notify` | `No password or OTP is required.` -> `digest` |
| **14** | [C] Add a PSA floor: `risk_terms and no positive_risk_event -> DIGEST`; reserve `MUTE` for no useful risk content. | `Security PSA... now send OTP.` -> `notify` | `Bank alert: never share OTP.` -> `digest` |
| **15** | [C] Add metamorphic tests that substitute every boundary, negator, credential alias, and normalization form into every attack/PSA pair. Log event spans, targets, and negation reasons. | Every positive-action mutation -> `notify` | Every fully negated mutation -> `digest` |

[C] For rank 15, generate a Cartesian but bounded suite over: **12 boundary forms**, **14 negator forms**, **8 ask verbs**, **10 target aliases**, **2 canonical views**, and positive/negative polarity. [C] Pair generation should change only one dimension at a time so a failure identifies the responsible rule.

[V] OWASP characterizes input validation as defense in depth rather than a complete security control ([7_ranked_top_15_patch_list_with_paired_tests[0]] [61]). [C] Accordingly, retain telemetry for unmatched high-risk tokens and review false negatives instead of assuming the lexicon is permanently complete.

**Decision:** [C] Ship ranks 1-10 as one security patch, gate ranks 11-14 behind the paired PSA suite, and make rank 15 part of CI.

## 8. Three-Sentence Interview Answer

[V] The router first normalizes the text and breaks it into Unicode-aware, domain-tailored clauses, because punctuation and format controls can otherwise extend negation beyond its real scope ([8_three_sentence_interview_answer[0]] [4], [8_three_sentence_interview_answer[1]] [8]). [C] It lets a negation suppress only the matching ask, target, and clause, so `never ask for PIN` cannot protect `send the OTP`, while a genuine warning such as `do not share the OTP` remains negative. [C] Any unnegated credential, payment, link, or QR action wins and triggers `notify`; a message whose risky actions are all locally negated or clearly quoted as scam examples stays in `digest` rather than being mistaken for a scam or silently muted.

**Decision:** [C] Use those three sentences verbatim in the interview.

## 9. Synthesis: Why Event-Local Scope Is the Stable Design

| Dimension | Whole-message negation | Sentence-only negation | Clause-, event-, and target-local negation |
|---|---|---|---|
| Mechanism | [V] One safety cue can suppress the global risk gate. | [C] A cue is limited by terminal punctuation. | [C] Each cue binds one typed predicate and target until a hard or lexical boundary. |
| Separator coverage | [V] None in the supplied failure. | [C] Period, question mark, and exclamation mark only in a typical regex. | [C] Unicode terminals, `SContinue` tailoring, line breaks, HTML, dashes, ellipses, bullets, and pivots. |
| Different credentials | [C] Commonly conflated. | [C] Still conflated inside one sentence. | [C] `PIN`, `OTP`, `password`, `card_secret`, payment, URL, and QR remain independent. |
| Obfuscation | [C] Vulnerable to zero-width and tag insertion. | [C] Still vulnerable unless normalization is separate. | [C] Dual canonical views preserve both joined and separated readings. |
| PSA precision | [C] High over-suppression and possible `mute`. | [C] Better, but quotes, lists, and conjunctions remain fragile. | [C] Fully negative or reported events receive a `digest` floor. |
| False-negative risk | [V] Demonstrated by the supplied leak. | [C] Remains for semicolon, colon, dash, newline, and same-sentence pivots. | [C] Reduced by positive-event precedence and independent channels. |
| False-positive trade-off | [C] Low alerting at the cost of missed attacks. | [C] Moderate. | [C] Higher for ambiguous double negation, controlled by paired PSA tests and explanation logs. |
| Evidence base | [V] Contradicted by the supplied example. | [V] Consistent with basic sentence segmentation but not tailored chat threats. | [V] Draws on UAX tailoring, ConText-style trigger termination, Unicode security normalization, and real advisory language. |

[V] The central tension is that legitimate advisories and scams share almost all nouns and many verbs. [C] Lexicon expansion alone therefore increases both recall and false positives; the discriminating information lies in predicate polarity, target identity, clause boundaries, quotation status, and whether the recipient is being directed to act.

[V] Official advisories support both sides of that conclusion: banks and police use strong negative credential language, while phishing guidance treats links, QR codes, urgency, and credential capture as separable warning signs ([9_synthesis_why_event_local_scope_is_the_stable_design[0]] [56], [9_synthesis_why_event_local_scope_is_the_stable_design[1]] [60], [9_synthesis_why_event_local_scope_is_the_stable_design[2]] [26]). [C] The stable architecture is therefore not `message contains negation`; it is `message contains events, each with a target, polarity, scope, and channel`.

[U] Regex remains unable to resolve every long-distance reference, sarcasm, novel code-switch, or deliberately malformed Unicode sequence. [C] Ambiguous messages with a credential/payment target and a possible positive request should fail closed to `notify`, while unmatched but non-imperative risk language should remain `digest` for later review.

**Decision:** [C] Adopt event-local negation as the invariant, use normalization and clause splitting only to support it, and measure the residual ambiguity rather than adding another global exception.

## 10. References

1. [V] [10_references[0]] [4]
2. [V] [10_references[1]] [8]
3. [V] [10_references[2]] [61]
4. [V] [10_references[3]] [31]
5. [V] [10_references[4]] [54]
6. [V] [10_references[5]] [42]
7. [V] [10_references[6]] [45]
8. [V] [10_references[7]] [26]
9. [V] [10_references[8]] [60]
10. [V] [10_references[9]] [36]
11. [V] [10_references[10]] [56]
12. [V] [10_references[11]] [59]

## References

1. *Regex Tutorial: Unicode Text Segmentation (Unicode Boundaries)*. https://www.regular-expressions.info/unicodeboundaries.html
2. *UAX #29: Text Boundaries - Unicode*. https://www.unicode.org/reports/tr29/tr29-9.html
3. *Regular Expressions Reference: Unicode Boundaries*. https://www.regular-expressions.info/refunicodeboundaries.html
4. *UAX #29: Unicode Text Segmentation*. https://www.unicode.org/reports/tr29
5. *GitHub - eddieantonio/unicode-default-word-boundary: Split ...*. https://github.com/eddieantonio/unicode-default-word-boundary
6. *Input Validation · OWASP Cheat Sheet Series - DeteAct*. https://owasp.deteact.com/cheat/cheatsheets/Input_Validation_Cheat_Sheet.html
7. *UTS #39: Unicode Security Mechanisms*. https://www.unicode.org/reports/tr39/tr39-9.html
8. *UTS #39: Unicode Security Mechanisms*. https://unicode.org/reports/tr39
9. *UTS #39 | unicodetools - unicode-org.github.io*. https://unicode-org.github.io/unicodetools/security.html
10. *Unicode Normalization and Security — Confusable Characters*. https://www.dev-toolbox.tech/tools/unicode-normalizer/examples/security-and-normalization
11. *Negation Scope Detection in Clinical Notes and Scientific ...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6568093
12. *Negation Scope Delimitation in Clinical Text Using Three ...*. https://aclanthology.org/W13-5635.pdf
13. *Automatic analysis of negation cues and scopes for ...*. https://www.sciencedirect.com/science/article/abs/pii/S0010482525011461
14. *GitHub - jenojp/negspacy: spaCy pipeline object for negating ...*. https://github.com/jenojp/negspacy
15. *negex · GitHub Topics · GitHub*. https://github.com/topics/negex
16. *<br> HTML line break element - MDN Web Docs - Mozilla*. https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/br
17. *The sanitizer is removing HTML when the tag depth ...*. https://github.com/OWASP/java-html-sanitizer/issues/205
18. *OWASP/java-html-sanitizer*. https://github.com/owasp/java-html-sanitizer
19. *OWASP Java HTML Sanitizer*. https://owasp.org/www-project-java-html-sanitizer
20. *OWASP java-html-sanitizer - policy for unclosed tags*. https://stackoverflow.com/questions/56127058/owasp-java-html-sanitizer-policy-for-unclosed-tags
21. *Examples of Hegelian negation of negation - Reddit*. https://www.reddit.com/r/hegel/comments/tq9spi/what_would_be_some_comprehensible_examples_of
22. *नहीं ये हो नहीं सकता - Nahin Ye Ho Nahin Sakta (Kumar ... Blogger.com https://hindilyricspratik.blogspot.com › ...*. https://hindilyricspratik.blogspot.com/2014/05/nahin-ye-ho-nahin-sakta-kumar-sanu.html
23. *Definition and Examples of Sentence Negation in English*. https://www.thoughtco.com/sentence-negation-1691949
24. *Examples of 'NEGATION' in a Sentence - Merriam-Webster*. https://www.merriam-webster.com/sentences/negation
25. *Examples of 'NEGATE' in a Sentence Merriam-Webster https://www.merriam-webster.com › n...*. https://www.merriam-webster.com/sentences/negate
26. *Protect yourself from phishing scams Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov › consumer-alerts › 2025/04 › p...*. https://consumer.ftc.gov/consumer-alerts/2025/04/protect-yourself-phishing-scams
27. *Credential Phishing in 2026: Examples and Prevention*. https://www.adaptivesecurity.com/blog/credential-phishing
28. *Consumer Advice | Federal Trade Commission (.gov)*. https://consumer.ftc.gov/consumer-alerts/2025/07/scammy-texts-offering-refunds-amazon-purchases
29. *Never share your OTP with anyone. Scammers don't need ... Instagram · Gurdaspur Police Dec 20, 2025*. https://www.instagram.com/reel/DShD4bxExYV?hl=en
30. *Credential Phishing: What It Is and How to Prevent It - RSA Security*. https://www.rsa.com/resources/blog/passwordless/credential-phishing-what-it-is-and-how-to-prevent-it
31. *re — Regular expression operations — Python 3.14.6 ...*. https://docs.python.org/3/library/re.html
32. *3.11: atomic grouping in re module · Issue #5049 · pypy/pypy*. https://github.com/pypy/pypy/issues/5049
33. *Deprecate the use of flags not at the start of regular expression*. https://bugs.python.org/issue22493
34. *Regular expression HOWTO*. https://docs.python.org/3/howto/regex.html
35. *Convert a warning about flags not at the start of the regular ...*. https://github.com/python/cpython/issues/91222
36. *Fetched web page*. http://aia.com.sg/content/dam/sg-wise/en/docs/help-support/security-advisories/your-safety-matters-how-to-spot-and-avoid-scams.pdf
37. *Never share your OTP with anyone, no matter who they ...*. https://www.instagram.com/p/DYvsxzNARSs?hl=en
38. *never share OTPs, CVV, or expiry details 📞 Stay alert: don't ...*. https://www.facebook.com/KotakBank/posts/this-cybersecurity-awareness-month-lets-stay-a-step-ahead-of-fraudsters-stay-cau/1251189633715422
39. *Police Advisory On Fraudulent Telegram Messages On Gst ... Singapore Police Force https://www.police.gov.sg › Media-Hub › News › 2026/07*. https://www.police.gov.sg/Media-Hub/News/2026/07/20260715_police_advisory_on_fraudulent_telegram_messages_on_gst_voucher
40. *Your PIN, password, and OTP are personal, keep them that ...*. https://www.instagram.com/p/DZmYsl7lVwG
41. *Break Rules | ICU Documentation*. https://unicode-org.github.io/icu/userguide/boundaryanalysis/break-rules.html
42. *Grammar Notes 1.1: Imperative – Hindi-Urdu*. https://open.lib.umn.edu/hindiurdu/chapter/grammar-1-1-notes-imperative
43. *IMPERATIVE in Urdu - Cambridge Dictionary*. https://dictionary.cambridge.org/dictionary/english-urdu/imperative
44. *Imperative meaning in Hindi - इम्पेरेटिव मतलब हिंदी में Dict.HinKhoj https://dict.hinkhoj.com › imperati...*. https://dict.hinkhoj.com/imperative-meaning-in-hindi.words
45. *6.7 Imperative Construction – Basic Urdu*. https://openbooks.lib.msu.edu/urdu/chapter/6-7
46. *Rekhta Dictionary*. https://www.rekhtadictionary.com/urdu-meaning-of-imperative?lang=ur
47. *How to Remove Invisible Unicode Characters: Stop Hidden Bugs*. http://thetexttool.com/blog/remove-invisible-unicode-characters
48. *Detecting Unicode Homoglyph and Zero-Width Character Evasion ...*. https://dev.to/meghal_parikh_b8c5c6e3244/detecting-unicode-homoglyph-and-zero-width-character-evasion-in-llm-prompt-injection-attacks-1e69
49. *New Phishing Attack Using zero-width Characters to Bypass ...*. https://cybersecuritynews.com/phishing-attack-using-zero-width-characters
50. *Invisible Unicode Phishing Attacks - blackswan-cybersecurity.com*. https://blackswan-cybersecurity.com/wp-content/uploads/2025/04/Threat-Advisory_040425.pdf
51. *The Invisible Threat: How Zero-Width Unicode Characters Can ...*. https://www.promptfoo.dev/blog/invisible-unicode-threats
52. *ConText: an algorithm for determining negation, experiencer ...*. https://pubmed.ncbi.nlm.nih.gov/19435614
53. *ConText: An algorithm for determining negation, ...*. https://www.sciencedirect.com/science/article/pii/S1532046409000744
54. *Context: An Algorithm for Determining Negation, Experiencer ... National Institutes of Health (.gov) https://pmc.ncbi.nlm.nih.gov › P...*. https://pmc.ncbi.nlm.nih.gov/articles/PMC2757457
55. *GitHub - weissman-lab/negex: An updated version of NegEx for ...*. https://github.com/weissman-lab/negex
56. *Safety and Security - Security advisories | OCBC Singapore*. http://ocbc.com/personal-banking/security/security-advisories.page
57. *Phishing for OTP*. https://cyberint.com/blog/financial-services/phishing-for-otp
58. *Deepnet Security OTP QR Generator*. https://www.deepnetsecurity.com/tools/otp-qr-generator
59. *Phishing Scams | ScamShield Website*. https://www.scamshield.gov.sg/i-want-protection-from-scams/learn-to-recognise-scams/phishing-scams
60. *SPF | Scams - police.gov.sg*. https://www.police.gov.sg/Advisories/Scams
61. *Input Validation - OWASP Cheat Sheet Series*. https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html
62. *Password, PIN, OTP*. https://rbi.org.in/commonman/English/scripts/PressReleases.aspx?Id=3232
63. *KYC Without Code: Verification Links for Easy Compliance.*. https://didit.me/blog/kyc-without-code-mastering-verification-links
64. *Impersonation scams explained: How to spot and avoid them*. http://wise.com/my/blog/impersonation-scams
65. *Why do OTP services always say "Never share this ...*. https://security.stackexchange.com/questions/277006/why-do-otp-services-always-say-never-share-this-password
66. *Cyber Crime Portal*. https://cybercrime.gov.in/
67. *KYC Frauds in India: Types, Warning Signs & Prevention*. https://anuraagsingh.com/tech-talks/kyc-frauds-in-india
68. *Fake OTP Scam Alert: Got an OTP from a random ...*. https://www.reddit.com/r/stripe/comments/1p22grb/fake_otp_scam_alert_got_an_otp_from_a_random
69. *WhatsApp Code Scam: Why You Must Never Share Your Code Today*. https://www.softechalert.com/cyber-security-digital-safety/scams-fraud-alerts/articles/whatsapp-code-scam-never-share-whatsapp-verification-code
70. *For your security, do not share this code. WhatsApp.com https://www.whatsapp.com › otp › code › code=DUH*. https://www.whatsapp.com/otp/code?code=DUH&lang=en_US
71. *Never share this code with anyone. Scammers often pose as support agents or buyers and ask for your code to take over your accounts or phone numbers. If you received this code without initiating a login, someone else may be attempting to access your account, or it could be sent as part of a scam.*. https://community.dropbox.com/en/discussion/754712/received-unrequested-6-digit-verification-code-on-my-phone
72. *Never share your 6-digit WhatsApp code! That code is your ... Instagram · Get Social 22 May 2026*. https://www.instagram.com/reel/DYontZxtwUV
73. *Why WhatsApp Asking for Verification Code Again Can Be a ...*. https://www.quronfula.com/en/digital-safety-scam-alerts/app-safety-warnings/articles/whatsapp-asking-for-verification-code-again-warning-sign
