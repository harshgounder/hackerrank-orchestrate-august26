# Trust the Number, Not the Display Name

## Executive Summary

- **Identity Is A Join**: A display name is only a claim, while an exact canonical phone-number match ties that claim to the business or contact table -> P1-11 should alert when a strong brand or contact-name match is paired with an unrecognized number.
- **Unicode Skeleton First**: Unicode UTS #39 and ICU define confusable skeletons that catch cross-script lookalikes such as `Bаnk`, where the `а` is Cyrillic -> run `toNFKC_Casefold`, invisible-character checks, and skeleton matching before edit distance.
- **Short Brands Need More Evidence**: One edit in a four-character brand such as `HDFC` changes 25% of the string and can collide with benign names -> never notify on short-name fuzzy similarity alone; require a number mismatch and either a content contradiction or spoof indicator.
- **Phone Distance Cannot Authenticate**: FCC guidance shows that caller ID can be falsified, including with a familiar local number, while libphonenumber treats short national-number matches as weaker than exact matches -> require canonical E.164 equality for authentication and use digit proximity only as a small risk feature.
- **Content Contradictions Catch Compromised Identities**: An exact known number can still carry anomalous requests, and BEC research uses sender metadata, linguistic features, and communication behavior -> exact-number trust must not suppress a severe credential, payment, or category contradiction.
- **Family Scams Form A Three-Part Pattern**: Police guidance describes generic kinship greetings, a lost or broken phone pretext, and urgent requests for money -> `kinship claim + unseen number + new-phone/payment language` should be a high-confidence family-impersonation rule.
- **Verification Is Positive, Not Absolute**: Meta says verified accounts may represent notable entities or subscribers to verification products -> a badge may reduce risk, but it must not override severe content anomalies or substitute for the local number directory.
- **False-Positive Claims Need Local Data**: Zero false positives among 110 benign messages would still have an exact one-sided 95% upper rate of about **2.69%** -> treat the rates below as launch targets, not measured performance, and expand the benign test set before claiming sub-1% FPR.

Target path: `my-reseach/15_SENDER_IDENTITY_SPEC.md`. This interface cannot write to the repository, so the text below is the complete file content.

## 1. Scope, Evidence Tags, and Data Contract

P1-11 is an identity-consistency layer. It must not duplicate the URL, OTP, credential, persuasion, manipulation, QR, or negation detectors already implemented. Instead, it consumes their outputs as evidence and answers three questions: who does the sender claim to be, is the sending number authorized for that identity, and is the message compatible with that identity's category?

Use these evidence tags throughout the implementation and tests:

| Tag | Meaning | How it may affect routing |
|---|---|---|
| **[V] Verified** | Directly supported by a standard, official warning, platform document, or cited study. | May justify a production feature, but not an uncited numeric threshold. |
| **[C] Configured** | A proposed engineering threshold, score, FPR budget, or product decision. | Ship behind configuration and calibrate on labeled local data. |
| **[U] Unvalidated** | Plausible but not established for WhatsApp or this 110-message corpus. | Never use alone for `notify`; log and evaluate first. |

The minimum input contract is:

```text
Message:
  sender_display_name_raw
  sender_phone_raw
  sender_default_region
  sender_badge_status              # only if tied to this account/number
  display_name_provenance          # whatsapp_profile | local_contact | unknown
  body
  existing_detector_outputs        # URLs, credentials, persuasion, QR, negation, etc.

Business:
  business_id
  official_names[]
  explicit_aliases[]
  official_phone_numbers[]
  category                         # bank | delivery | government | retail | other
  verification_status_by_number{}

Contact:
  contact_id
  saved_names[]
  relationship_aliases[]           # mum, dad, brother, etc., if known
  known_phone_numbers[]
  user_messaged_before
  last_interaction_time             # if available
```

`display_name_provenance` is important. Meta documents that a user-set name can appear instead of the business display name. A locally saved contact label is therefore not equivalent to a remotely asserted profile name ([1_scope_evidence_tags_and_data_contract[0]] [31]). WhatsApp also notes that people who have a user's number may contact them even when they are not saved contacts ([1_scope_evidence_tags_and_data_contract[1]] [54]).

**Case study - HDFC Bank directory join.** Suppose the input says `HDFC Bank`, but the canonical sender number is absent from every HDFC record. The name is not evidence of authenticity. It is the reason to perform the number join. If the number is known and the text is an ordinary transaction alert, P1-11 emits no impersonation signal. If the number is unknown, the identity conflict is high even before examining a URL.

A second message may arrive from HDFC's exact directory number while asking the user to reveal an OTP. HDFC states that bank representatives will not ask for an OTP ([1_scope_evidence_tags_and_data_contract[2]] [92]). P1-11 should label that case `known_account_content_anomaly`, not declare it safe merely because the number matches.

**Decision-ready insight:** make the business/contact tables the authentication anchor, but retain a separate content-anomaly path for compromised, reassigned, or incomplete identities.

## 2. Unicode Brand Matching Catches HDFČ and Cyrillic Bаnk

### 2.1 Build the brand lexicon

At process start, expand each business into approved aliases. Accept aliases only from the business table or a reviewed configuration file. Do not learn an alias merely because it appears frequently in inbound messages.

For every official name and alias, precompute:

```text
raw
nfkc_casefold
comparison_key
all_tokens
core_tokens
compact_core
uts39_skeleton
script_set
```

Use Unicode's `toNFKC_Casefold` operation for case-insensitive, compatibility-insensitive comparison. UAX #31 says this operation also handles default-ignorable characters for identifier comparison ([2_unicode_brand_matching_catches_hdf_and_cyrillic_b_nk[0]] [124]). Use ICU `SpoofChecker` for restriction-level, invisible-character, mixed-number-system, and confusable checks rather than maintaining a hand-written Cyrillic-to-Latin table ([2_unicode_brand_matching_catches_hdf_and_cyrillic_b_nk[1]] [68]). UTS #39 defines confusable detection through skeletons; two strings that produce the same skeleton are confusable candidates ([2_unicode_brand_matching_catches_hdf_and_cyrillic_b_nk[2]] [123]).

Skeletons should be recomputed when the Unicode/ICU version changes. ICU warns that confusable mappings evolve, so a skeleton should be treated as an internal comparison key, not a display value or permanent external identifier.

### 2.2 Normalize without erasing the attack

```pseudo
function normalize_name(raw):
    source = raw or ""
    folded = unicode.toNFKC_Casefold(source)
    checks = ICU.SpoofChecker.failsChecks(source)
    skeleton = ICU.SpoofChecker.getSkeleton(source)

    comparison = replace_unicode_punctuation_and_separators_with_space(folded)
    comparison = collapse_whitespace(comparison).trim()
    tokens = split_on_space(comparison)

    legal = {"ltd", "limited", "inc", "llc", "plc", "company", "co"}
    decorative = {"official", "verified", "support", "care", "helpdesk",
                  "alerts", "new"}
    core = remove_suffix_tokens_for_candidate_generation(tokens, legal | decorative)

    return {
      raw: source,
      key: join(tokens, " "),
      tokens: tokens,
      core_tokens: core,
      compact_core: join(core, ""),
      skeleton: skeleton,
      mixed_script: checks has RESTRICTION_LEVEL,
      invisible: checks has INVISIBLE or removed_default_ignorable(source),
      decorative_suffix_present: tokens != core
    }
```

Suffix removal is only for candidate generation. Preserve `decorative_suffix_present` as a risk feature. Thus `HDFC_Official`, `hdfc.bank`, and `HDFC Bank Ltd-New` all retrieve the HDFC record, but the suffix does not make the sender authentic.

Do not transliterate arbitrary scripts into Latin. A legitimate local-script brand should be an explicit reviewed alias. This avoids treating unrelated words in different languages as the same company. UTS #39's restriction levels and script checks are safer than an unrestricted transliteration rule ([2_unicode_brand_matching_catches_hdf_and_cyrillic_b_nk[2]] [123]).

### 2.3 Candidate-generation thresholds

Let `a` and `b` be compact core names, `d` their Levenshtein distance, and:

```text
lev_sim = 1 - d / max(length(a), length(b))
token_jaccard = |tokens_a intersect tokens_b| / |tokens_a union tokens_b|
```

Use this ordered decision table. These are **[C] launch settings**, not published universal thresholds.

| Match class | Concrete rule | Strength |
|---|---|---|
| Exact | Comparison keys equal. | Strong |
| Core exact | Core token sequences equal after reviewed suffix removal. | Strong; record suffix feature. |
| Skeleton collision | UTS #39 skeletons equal while raw strings differ. | Strong spoof candidate. |
| Very short fuzzy | Core length 1-4 and `d = 1`. | Weak only; never notify alone. |
| Short fuzzy | Length 5-8 and `d <= 1`. | Medium. |
| Medium fuzzy | Length 9-15, `d <= 2`, and `lev_sim >= 0.85`. | Medium. |
| Long/token fuzzy | Length over 15 and either `lev_sim >= 0.90` or `token_jaccard >= 0.75`. | Medium. |

Jaro-Winkler may be logged as a ranking feature, but should not decide an alert. Its prefix preference can overrate names that copy a brand prefix and append misleading text. The classic comparison by Cohen, Ravikumar, and Fienberg shows that name-matching metrics behave differently across datasets, supporting local evaluation rather than a universal score cutoff ([2_unicode_brand_matching_catches_hdf_and_cyrillic_b_nk[3]] [138]).

**Case study - two kinds of HDFC lookalike.** `HDFC Bаnk` uses a Cyrillic `а`. Its UTS #39 skeleton should collide with `HDFC Bank`; an unrecognized phone number therefore produces a strong brand-number conflict. `HDFČ Bank` may not collapse to the same comparison key, but character distance retrieves HDFC as a candidate. Because HDFC is short, the latter still needs the unknown-number conflict before P1-11 escalates.

**Decision-ready insight:** use exact, core, and skeleton collisions as the high-precision path; use edit distance to retrieve candidates, not to authenticate senders.

## 3. Phone Identity: E.164 Exact Match Before Edit Distance

### 3.1 Canonical matching

Parse every sender and directory number with libphonenumber using an explicit default region. Store the canonical E.164 form and national significant number. E.164 defines the international numbering plan and limits the complete number to at most 15 digits ([3_phone_identity_e_164_exact_match_before_edit_distance[0]] [15]).

Google's `PhoneNumberUtil.MatchType` distinguishes `EXACT_MATCH`, `NSN_MATCH`, `SHORT_NSN_MATCH`, `NO_MATCH`, and `NOT_A_NUMBER`. `SHORT_NSN_MATCH` can mean that one national number is merely a suffix of the other, such as `6571234` versus `+1 345 657 1234`; it is not identity proof ([3_phone_identity_e_164_exact_match_before_edit_distance[1]] [122]).

```pseudo
function canonical_phone(raw, default_region):
    parsed = libphonenumber.parse(raw, default_region)
    if not parsed or not is_possible_number(parsed):
        return {status: INVALID, digits: unicode_decimal_digits_only(raw)}
    return {
      status: VALID,
      e164: format(parsed, E164),
      country_code: parsed.country_code,
      nsn: national_significant_number(parsed),
      region: region_code_for_number(parsed)
    }

function authorized_number(sender, entity):
    for official in entity.official_phone_numbers:
        if sender.e164 == canonical_phone(official).e164:
            return EXACT
    return NO_MATCH
```

Treat `NSN_MATCH` as authentic only when an explicit region resolves both inputs to the same full E.164 number. Never accept a suffix-only match, last-seven-digit match, or shared prefix as authentication.

### 3.2 Number proximity is a risk feature, not a trust feature

For a sender and trusted number in the same country:

```pseudo
function phone_proximity(sender, trusted):
    if sender.e164 == trusted.e164:
        return EXACT
    if sender.country_code != trusted.country_code:
        return DIFFERENT_COUNTRY

    lev = levenshtein(sender.nsn, trusted.nsn)
    lcp = longest_common_prefix(sender.nsn, trusted.nsn)
    lcp_ratio = lcp / max(length(sender.nsn), length(trusted.nsn))

    if length(sender.nsn) == length(trusted.nsn):
        ham = hamming(sender.nsn, trusted.nsn)
    else:
        ham = null

    lookalike = (ham == 1) or (lev == 1)
    prefix_neighbor = (lcp >= max(4, length(trusted.nsn) - 4)) and (lev <= 2)
    return {lev, ham, lcp_ratio, lookalike, prefix_neighbor}
```

The thresholds above are **[U] WhatsApp heuristics**. The open research located official evidence for caller-ID and neighbor spoofing, but not a validated WhatsApp fraud threshold such as "one digit means malicious." The FCC says scammers can falsify caller ID, use a local-looking number, or display a known company or government number ([3_phone_identity_e_164_exact_match_before_edit_distance[2]] [17]). That means PSTN spoofing can even be exact; no edit distance bounds the attack. Do not infer that PSTN caller-ID spoofing changes WhatsApp's registered account number.

Use proximity only when it reinforces an existing identity claim. A one-digit-near number with an unrelated name and ordinary content gets no P1-11 alert. A one-digit-near number named after the trusted contact, plus a new-number or payment claim, gets only 5 additional risk points because the name, number mismatch, and content carry the decision.

**Case study - neighbor number versus HDFC identity.** A random sender whose number shares six leading digits with HDFC's official number is not authenticated by that prefix. If its name is `HDFC Bank`, the exact number mismatch is already the decisive conflict. If its name is unrelated and it sends ordinary conversation, proximity alone must remain silent.

Number reassignment is a further false-positive source. The FCC operates a Reassigned Numbers Database specifically so callers can determine whether a number may have been reassigned (FCC Reassigned Numbers Database). Therefore, even an exact old contact number should be combined with recency and content, not treated as permanent proof of a person.

**Decision-ready insight:** exact canonical equality can satisfy the number check; edit distance, prefix similarity, and short national matches can only increase suspicion.

## 4. Known Sender Versus Content: Contradictions Compound Risk

### 4.1 Extract claims and classify intent

Create a small identity-claim extractor over the display name and body:

```text
business-name claim: exact/core/skeleton/fuzzy match to business table
category claim: "your bank", "courier", "tax office", "police", etc.
personal claim: "it's me", "your son", "your sister", "save my new number"
```

Then classify the dominant message intent into `banking`, `delivery`, `government`, `retail`, `personal`, or `unknown`. Use a confidence threshold of **0.80 [C]** and abstain below it. A compact supervised classifier or deterministic category lexicon is preferable to an unconstrained generative judgment for 110 messages.

| Sender category | Content normally compatible with the category | High-risk contradiction consumed from existing detectors |
|---|---|---|
| Bank | Transaction notice, balance/card service, fraud alert, statement. | Reveal OTP/PIN/password, move funds to a "safe" account, gift card or crypto payment. |
| Delivery | Tracking, delivery attempt, pickup, address confirmation, customs. | Investment, bank KYC, loan, tax arrest, unrelated credential request. |
| Government | Tax, benefit, license, fine, or official notice relevant to that agency. | Gift cards, crypto, secret payment, immediate phone transfer, password request. |
| Retail | Order, receipt, return, promotion, customer support. | Bank-account suspension, government penalty, unrelated investment. |
| Personal contact | Broad personal conversation. | Speaking as a bank/government office or demanding institutional credentials. |

This table is an ontology, not a replacement for the existing scam detectors. For example, P1-11 should consume `credential_request=true` from the existing clause-aware detector rather than search for OTP again. HDFC says representatives will not request OTPs ([4_known_sender_versus_content_contradictions_compound_risk[0]] [92]). USPS Postal Inspection Service says legitimate tracking texts are initiated by the customer for a specific package, use short codes, contain no link, and carry no tracking-service fee ([4_known_sender_versus_content_contradictions_compound_risk[1]] [95]). These are category-specific consistency checks.

### 4.2 Decision rules

```pseudo
if strong_business_name_match and sender_number not in all_official_numbers:
    emit BRAND_NUMBER_CONFLICT

if body_claims_business and sender_number not in all_official_numbers:
    emit BODY_CLAIM_NUMBER_CONFLICT

if matched_contact_name and sender_number not in contact.known_phone_numbers:
    emit CONTACT_NUMBER_CONFLICT

if sender_entity.category != message_intent and intent_confidence >= 0.80:
    emit CATEGORY_CONTENT_CONTRADICTION

if exact_known_number and existing_detector_outputs.severe_scam_request:
    emit KNOWN_ACCOUNT_CONTENT_ANOMALY
```

Do not use the very high performance numbers from email research as WhatsApp expectations. A systematic BEC review reports systems using sender metadata, linguistic style, sentiment, and behavior, but also notes proprietary corpora, unrealistic public datasets, controlled evaluations, and limited geographic generalization ([4_known_sender_versus_content_contradictions_compound_risk[2]] [117]). Those findings support feature fusion, not direct transfer of an email model's FPR.

**Case study - known personal contact speaking as a bank.** `Ravi` arrives from Ravi's exact historical number, but the body claims an HDFC account is suspended and asks for an OTP. Number identity and content identity disagree. The result should be `known_account_content_anomaly`, because the account may be compromised or the sender may be forwarding a scam. If the clause says "HDFC will never ask for your OTP," the existing clause-scoped negation result prevents the credential feature from firing and avoids a false alert.

A different message displays `Ravi` from an unseen number and contains the same bank claim. That message has both a contact-number conflict and category contradiction, so it receives a higher impersonation score than the exact-number case.

**Decision-ready insight:** authenticate the channel and classify the request independently; a contradiction between them is more valuable than either signal alone.

## 5. Family and Friend New-Number Impersonation

PSNI describes the "Hi Mum" or "Hi Dad" pattern: scammers use generic greetings, claim a phone was lost or damaged, provide a new number, create urgency, and ask for an invoice or transfer to be paid ([5_family_and_friend_new_number_impersonation[0]] [30]). New Zealand Police similarly warns of scammers pretending to be a family member or friend in difficulty and asking for money or card information ([5_family_and_friend_new_number_impersonation[1]] [42]). The FTC documents family-emergency impersonation and recommends contacting the supposed relative through a number already known to be genuine ([5_family_and_friend_new_number_impersonation[2]] [28]).

Implement three feature groups:

```text
KINSHIP:
  mum, mom, mummy, dad, daddy, son, daughter, brother, sister,
  grandma, grandpa, aunt, uncle, cousin, "it's me", "your child"

NUMBER_CHANGE:
  new number, save this number, lost my phone, phone broken,
  damaged phone, replacement SIM, cannot access old phone,
  cannot use banking app, temporary number

REQUEST_OR_PRESSURE:
  urgent, emergency, today, immediately, pay invoice, transfer,
  send money, card details, cannot call, keep this private
```

```pseudo
kin = contains_kinship_claim(body) or display_matches_relationship_alias
unseen = sender.e164 not in all_numbers_for_claimed_contact
changed = contains_number_change_pretext(body)
high_risk = existing_detector_outputs.payment_or_credential_request
urgent = existing_detector_outputs.urgency_or_pressure

if kin and unseen and changed and (high_risk or urgent):
    notify FAMILY_IMPERSONATION_HIGH
elif kin and unseen and changed:
    digest FAMILY_NEW_NUMBER_VERIFY
elif kin and unseen and high_risk:
    notify FAMILY_IMPERSONATION_HIGH
else:
    no_family_identity_decision
```

A generic `Hi Mum` from an unseen number should score more highly than a message that correctly uses a specific private name, but generic wording must not be required. Attackers may know family details from social media, and AI-generated voices can make emergency requests more believable ([5_family_and_friend_new_number_impersonation[2]] [28]; FCC grandparent-scam warning).

**Case study - genuine new phone versus scam.** `Hi Mum, this is my new number because my phone broke` is plausible and should produce a digest-level verification prompt, not a fraud declaration. Add `I need you to pay this invoice in the next ten minutes` and the combination becomes notify-level. The system should tell the user to call the old number or verify through another established channel; it must not suggest replying with security-answer facts that could themselves be harvested.

The principal false positives are a genuine new device, an unsynchronized address book, a shared family phone, and a relative using a temporary number. Requiring both a relationship claim and a number conflict, plus either a new-number pretext or risky request, contains this risk.

**Decision-ready insight:** no single family phrase is decisive; the operationally useful signature is the conjunction of claimed relationship, unseen number, channel-change story, and urgent value transfer.

## 6. P1-11 Scoring, Message Types, and Router Integration

Use group maxima rather than adding every correlated string feature. Exact match, core match, and skeleton collision often describe the same underlying name imitation.

```pseudo
function p1_11(message, businesses, contacts):
    sender_phone = canonical_phone(message.sender_phone_raw,
                                   message.sender_default_region)
    sender_name = normalize_name(message.sender_display_name_raw)

    brand_candidates = match_business_names(sender_name, businesses)
    body_claims = extract_identity_claims(message.body, businesses, contacts)
    contact_candidate = match_contact_or_relationship(message, contacts)
    intent, intent_conf = classify_intent(message.body)

    identity = 0
    reasons = []

    best_brand = highest_strength(brand_candidates)
    if best_brand.strong and not authorized_number(sender_phone, best_brand.entity):
        identity = max(identity, 65)
        reasons += ["strong_brand_wrong_number"]
    elif best_brand.medium and not authorized_number(sender_phone, best_brand.entity):
        identity = max(identity, 50)
        reasons += ["fuzzy_brand_wrong_number"]

    if body_claims.known_business and not authorized_number(sender_phone,
                                                            body_claims.entity):
        identity = max(identity, 45)
        reasons += ["body_claim_wrong_number"]

    if contact_candidate and sender_phone.e164 not in contact_candidate.numbers:
        identity = max(identity, 55)
        reasons += ["contact_name_wrong_number"]

    if exact_known_sender(sender_phone) and severe_scam_output(message):
        identity = max(identity, 50)
        reasons += ["known_account_content_anomaly"]

    content = 0
    if severe_scam_output(message): content = max(content, 25)
    if category_contradiction(best_brand or body_claims, intent, intent_conf):
        content = max(content, 20)
    if requests_new_beneficiary_or_value_transfer(message):
        content = max(content, 15)

    family = family_features(message, contact_candidate, sender_phone)
    family_points = 25 if family.kin and family.unseen and family.changed else 0

    proximity = nearest_trusted_number(sender_phone, businesses, contacts)
    proximity_points = 5 if proximity.lookalike and identity > 0 else 0

    trust_adjustment = 0
    if sender_badge_is_verified_for_this_number(message): trust_adjustment -= 20
    if message.display_name_provenance == "local_contact": trust_adjustment -= 5

    score = clamp(identity + content + family_points + proximity_points
                  + trust_adjustment, 0, 100)

    if family.high_risk: score = max(score, 75)

    if score >= 65:
        return notify("impersonation_high", score, reasons)
    if score >= 40:
        return digest("impersonation_suspected", score, reasons)
    return no_p1_override(score, reasons)
```

### Required message types

| Message type | Default route | Meaning |
|---|---|---|
| `brand_number_conflict` | `notify` for strong match; `digest` for fuzzy-only match | Display or body claims a known business, but the number is not authorized. |
| `contact_number_conflict` | `digest`, upgraded by risky content | A known personal name appears on an unseen number. |
| `known_account_content_anomaly` | `digest` or `notify` with severe existing signal | Number is known, but the request contradicts expected behavior. |
| `family_new_number_verify` | `digest` | Relationship and new-number claims exist without a risky request. |
| `family_impersonation_high` | `notify` | Relationship claim, unseen number, and urgent payment/credential evidence. |
| `directory_gap_verified_account` | `digest` | A sender-level badge is present but the number is absent from the local directory. |
| `phone_lookalike_only` | No P1 override | Digit proximity without an identity/content conflict. |

Meta says a badge reflects a multi-step verification based on activity across Meta products or information/documents, and some badges come from subscription products (WhatsApp verified-account documentation). Therefore, a verified account with a directory mismatch should normally become a directory-review event. Severe scam content can still override that reduction.

**Case study - verified new branch number.** A verified HDFC account sends from a number missing in the hackathon's table. A hard "wrong number equals scam" rule would create a false positive. The score reduction routes the message to `directory_gap_verified_account`. If the same account requests an OTP or unrelated crypto transfer, the independent content path restores notify-level risk.

**Decision-ready insight:** expose reason codes and preserve independent evidence groups so that routing is explainable and correlated features do not inflate scores.

## 7. Expected False Positives and Calibration Plan

No cited source supplies an FPR for this exact WhatsApp identity join. Published BEC and smishing results use different datasets, channels, labels, and adversaries. The rates below are therefore **[C] acceptance budgets**, not verified predictions.

| Rule family | Launch route | FPR budget on labeled benign traffic | Main false positives |
|---|---|---:|---|
| Strong exact/core/skeleton brand plus unauthorized number | Notify | <=0.5% target | Incomplete business-number table, authorized vendor or branch, number change. |
| Fuzzy brand plus unauthorized number, no other signal | Digest | <=3% target | Short brands, unrelated similar names, multilingual aliases. |
| Phone proximity alone | No override | **[U] unknown** | Dense numbering plans, family plans, recycled numbers, coincidental prefixes. |
| Known exact sender plus severe content contradiction | Notify/digest | <=1% target | Legitimate fraud warnings, quoted scam examples, forwarded messages. |
| Family triad plus payment/credential request | Notify | <=1% target | Genuine new phone plus real emergency. |
| Family new-number claim without risky request | Digest | <=5% target | Genuine device or SIM changes. |
| Overall P1-11 notify layer | Notify | At most 1 false notify in 110 benign messages, then expand testing | Combined directory and classifier errors. |

For the available 110 messages, report the observed confusion matrix separately for `notify` and `digest`. Do not combine digest review items with user-interrupting false notifications.

```text
notify_FPR = benign_notify / all_benign
digest_candidate_rate = benign_digest / all_benign
attack_recall = detected_attack / all_labeled_attack
precision = detected_attack / all_messages_flagged_as_attack
```

An observed `0/110` false-notify result is 0%, but it does not establish a population FPR below 1%. The exact one-sided upper bound is:

```text
p_upper = 1 - 0.05^(1/110) = approximately 0.0269, or 2.69%
```

The rule-of-three approximation gives `3/110 = 2.73%`. NIST documents confidence intervals for proportions, including Wilson and exact methods ([7_expected_false_positives_and_calibration_plan[0]] [106]); the original exact-binomial method is due to Clopper and Pearson ([7_expected_false_positives_and_calibration_plan[1]] [107]). Roughly 300 benign examples with zero false positives are needed before the rule of three supports a one-sided upper rate near 1%.

Calibration procedure:

1. Manually label all 110 messages as benign, impersonation, or ambiguous, with a claimed entity and correct route.
2. Freeze 70% for threshold development and 30% for a final check, while acknowledging that 110 is too small for stable rare-event estimates.
3. Add synthetic attacks only to measure recall, never to estimate benign FPR. Include Unicode, suffix, wrong-number, family, and account-content mutations.
4. Tune name thresholds on all nonmatching business pairs, not only attacks. There are many opportunities for accidental short-name collisions among 110 businesses.
5. Measure each ablation: exact/core, skeleton, fuzzy name, number conflict, category mismatch, family rule, and proximity.
6. Fail the release if a fuzzy or phone-proximity feature can independently produce `notify`.
7. Log candidate scores, winning business/contact, canonical numbers, and reason codes without logging OTPs or unnecessary message secrets.

**Decision-ready insight:** target near-zero user-interrupting false positives, but report confidence bounds and abstentions rather than presenting a 110-message result as a production FPR.

## 8. Edge Suite: One-Line Assertions

Each assertion is intentionally testable and identifies whether its basis is verified, configured, or still unvalidated.

| ID | Tag | Input condition | One-line assertion |
|---|---|---|---|
| E01 | [V] | `HDFC Bаnk`, with Cyrillic `а`, from an unauthorized number | UTS #39 skeleton collision plus number mismatch returns `notify/brand_number_conflict`. |
| E02 | [C] | `HDFČ Bank` from an unauthorized number | Edit-distance candidate plus number mismatch returns at least `digest`, upgraded by scam content. |
| E03 | [V] | `HDF` plus a zero-width/default-ignorable character plus `C Bank` | Invisible/confusable detection preserves a spoof reason and resolves the HDFC candidate. |
| E04 | [C] | `HDFC_Official` from an unauthorized number | Decorative suffix is removed only for candidate lookup; core exact match returns `notify`. |
| E05 | [C] | `hdfc.bank` from an unauthorized number | Punctuation tokenization yields `hdfc bank`; wrong number returns `notify`. |
| E06 | [C] | `HDFC Bank Ltd-New` from an unauthorized number | Legal/decorative suffix handling retrieves HDFC and records `decorative_suffix_present`. |
| E07 | [C] | Four-character name one edit from HDFC, unrelated text, unknown number | Short fuzzy match alone never notifies; return at most `digest`. |
| E08 | [V] | Exact HDFC name and a canonical number listed among multiple official numbers | Exact number authorization suppresses the brand-number conflict. |
| E09 | [V] | `+91 98765 43210` versus formatting variants of the same number | E.164 canonicalization treats formatting variants as the same number. |
| E10 | [V] | `6571234` versus `+1 345 657 1234` | libphonenumber `SHORT_NSN_MATCH` does not authenticate the sender. |
| E11 | [U] | Number is one digit from a trusted contact but name/content are unrelated | Phone adjacency alone produces no route override. |
| E12 | [V] | Number shares a local prefix with a bank but is not exact | Neighbor-style prefix similarity never authenticates the number. |
| E13 | [C] | Exact known HDFC number says `Never share your OTP` | Existing clause-scoped negation prevents a credential-request contradiction; P1-11 does not duplicate it. |
| E14 | [V] | Exact known HDFC number says `Send me the OTP now` | Bank-content contradiction returns `known_account_content_anomaly` and `notify`. |
| E15 | [C] | Exact Ravi contact number sends ordinary personal conversation | Identity and content are consistent; P1-11 emits no override. |
| E16 | [C] | Exact Ravi number sends a bank KYC/OTP request | Personal-sender versus bank-content contradiction returns `known_account_content_anomaly`. |
| E17 | [C] | `Ravi` from an unseen number says only `new phone, save this` | Contact-number conflict returns `digest`, not an automatic fraud declaration. |
| E18 | [V] | `Hi Mum, phone broke, new number, pay this invoice now` | Kinship, unseen number, channel-change pretext, and payment request return `notify/family_impersonation_high`. |
| E19 | [V] | Known Mum number asks about dinner | No number conflict or risky request means no family-impersonation signal. |
| E20 | [V] | Unknown number claims USPS delivery but user never initiated tracking and a fee is requested | Delivery identity mismatch plus service inconsistency returns `notify` when existing risk outputs agree. |
| E21 | [V] | Random number claims a tax agency and demands immediate sensitive data | Government identity mismatch plus risky request returns `notify`. |
| E22 | [C] | Body says `This is HDFC` while display name is `Customer Care` and number is unauthorized | Body-level brand claim creates a business candidate and number conflict. |
| E23 | [V] | Sender-level verified badge exists, brand matches, but number is missing from local directory and content is benign | Reduce risk and return `digest/directory_gap_verified_account` for directory review. |
| E24 | [C] | Verified sender has severe credential or payment contradiction | Badge reduction cannot suppress `known_account_content_anomaly`. |
| E25 | [C] | Legitimate non-Latin reviewed alias from an official number | Explicit alias plus exact number passes even if a naive mixed-script rule would object. |
| E26 | [C] | Unrecognized business called `Bank Cafe` | Generic category token `bank` alone does not create an HDFC or other known-brand match. |
| E27 | [V] | Old contact number is exact but behavior and profile are inconsistent after a long gap | Number reassignment risk permits a digest-level identity review instead of permanent trust. |
| E28 | [C] | Name shown by the user's address book rather than the remote profile | Preserve `local_contact` provenance and do not label the text itself a display-name spoof. |

### Required unit-test shape

```pseudo
assert detect(name="HDFC Bаnk", phone=RANDOM, text="account blocked").route == NOTIFY
assert detect(name="HDGC", phone=RANDOM, text="hello").route != NOTIFY
assert phone_match("6571234", "+13456571234") != AUTHENTICATED
assert detect(name="Mum", phone=UNSEEN,
              text="phone broke, pay this invoice now").message_type ==
       "family_impersonation_high"
assert detect(name="HDFC Bank", phone=HDFC_OFFICIAL,
              text="Never share your OTP").reasons excludes "credential_request"
assert detect(name="HDFC Bank", phone=HDFC_OFFICIAL,
              text="Send your OTP now").message_type ==
       "known_account_content_anomaly"
```

**Decision-ready insight:** the edge suite must test safe negatives and directory gaps as aggressively as obvious scams; otherwise the hackathon detector will appear accurate only because it lacks realistic benign collisions.

## 9. Evidence Register: URLs and Implementation Assertions

| Tag | Source | One-line implementation assertion |
|---|---|---|
| [V] | [9_evidence_register_urls_and_implementation_assertions[0]] [123] | Use standardized confusable skeletons and restriction checks instead of a hand-written homoglyph map. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[1]] [125] | Normalize canonically and keep normalization separate from visual-confusable detection. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[2]] [124] | Use `toNFKC_Casefold` for compatibility- and case-insensitive identifier comparison. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[3]] [68] | Compute skeletons and inspect restriction, invisible, and mixed-number checks at runtime. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[4]] [31] | Preserve whether the visible name came from a verified business profile or a user-edited/local label. |
| [V] | WhatsApp verified business accounts | Treat a badge as positive evidence tied to that account, not as permission to ignore contradictory content. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[5]] [54] | Unknown senders and impersonation of family or known businesses are explicit platform risk contexts. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[6]] [122] | Require exact canonical identity; reject suffix-only `SHORT_NSN_MATCH` as authentication. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[7]] [15] | Store valid international numbers in canonical E.164 form. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[8]] [17] | A familiar or local-looking number does not prove identity. |
| [V] | FCC Reassigned Numbers Database | Exact historical number ownership can become stale after reassignment. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[9]] [92] | An HDFC identity asking the user to disclose an OTP creates a content contradiction. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[10]] [95] | Unexpected tracking, links, or tracking-service fees contradict the documented USPS text workflow. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[11]] [30] | Generic kinship greeting, broken/lost phone, new number, urgency, and payment form a verified scam pattern. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[12]] [28] | Verify a claimed relative through an independently known channel before acting. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[13]] [42] | Family/friend impersonators may request money or card information. |
| [V] | FCC grandparent-scam warning | Voice realism or apparent familiarity must not replace independent verification. |
| [V] | California FTB scam guidance | Government identity plus immediate payment or sensitive-data demands is a category contradiction. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[14]] [138] | Compare multiple name metrics locally instead of assuming one universal threshold. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[15]] [117] | Fuse sender, content, linguistic, and behavioral evidence while avoiding direct transfer of email metrics. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[16]] [106] | Report uncertainty around an observed FPR instead of reporting only the point estimate. |
| [V] | [9_evidence_register_urls_and_implementation_assertions[17]] [107] | Use an exact binomial upper bound when zero false positives occur in a small sample. |
| [U] | [9_evidence_register_urls_and_implementation_assertions[8]] [17] | No sourced evidence validates a one- or two-digit WhatsApp proximity threshold, so proximity cannot alert alone. |

## Synthesis

P1-11 combines four mechanisms that solve different failure modes. Unicode skeleton matching addresses visual deception; fuzzy name matching retrieves near-brand candidates; exact phone joins test whether a claim is authorized; and content consistency catches malicious or compromised known accounts. They must not be collapsed into one fuzzy score.

| Dimension | Brand-name mechanism | Phone mechanism | Content mechanism | Family mechanism |
|---|---|---|---|---|
| Primary question | Does the name imitate a known entity? | Is this an authorized number? | Does the request fit the sender/category? | Does an unseen sender claim a relationship and channel change? |
| Strongest evidence | Exact/core/skeleton collision. | Canonical E.164 equality or mismatch. | Severe request plus category contradiction. | Kinship plus unseen number plus new-phone/payment story. |
| Main trade-off | Unicode and short-name false matches. | Directory gaps, number changes, reassignment. | Legitimate fraud warnings and forwarded text. | Genuine new phones and real emergencies. |
| Proper scope | Candidate generation and spoof detection. | Authentication anchor. | Independent contradiction check. | Specialized personal-contact rule. |
| Unsafe shortcut | Edit score alone. | Prefix, last digits, or proximity as proof. | Keyword alone without negation/context. | `mum` or `dad` alone. |

The central tension is that the number is stronger than the name but not infallible. A wrong number paired with a strong known-brand claim is high-value evidence. An exact number can nevertheless be stale, reassigned, or associated with a compromised account. Content analysis therefore remains necessary, but its role is contradiction detection, not free-form speculation about what every business might say.

A second tension concerns aggressive fuzzy matching. The strings that most need protection, such as `HDFC`, are short enough that one edit also creates many accidental neighbors. UTS #39 skeleton equality is more precise for cross-script attacks, while core-token matching handles suffix tricks deterministically. Fuzzy distance belongs after those operations and before the number join; it should retrieve a candidate, not convict a sender.

The resulting production rule is simple: **strong claimed identity + unauthorized number is the main impersonation path; exact known identity + severe incompatible request is the compromised-identity path; family claim + unseen number + channel-change/payment story is the personal-impersonation path.** Number proximity contributes explanation but never a decision. With reason-coded outputs, conservative route thresholds, and FPR confidence bounds, this design is implementable for the 110-message hackathon corpus without overstating what the data can prove.

## References

1. *UTS #39: Unicode Security Mechanisms*. http://unicode.org/reports/tr39
2. *UTS #39: Unicode Security Mechanisms*. https://www.unicode.org/reports/tr39/tr39-13.html
3. *UTS #39 | unicodetools - unicode-org.github.io*. https://unicode-org.github.io/unicodetools/security.html
4. *Formatting Dates and Times | ICU Documentation*. https://unicode-org.github.io/icu/userguide/format_parse/datetime
5. *URL Standard*. http://url.spec.whatwg.org/
6. *http://medium.com/dnb-data-science-hub/company-name-matching-6a6330710334*. http://medium.com/dnb-data-science-hub/company-name-matching-6a6330710334
7. *Jaro-Winkler vs. Levenshtein in AML Screening*. http://flagright.com/post/jaro-winkler-vs-levenshtein-choosing-the-right-algorithm-for-aml-screening
8. *Data Cleaning with Fuzzy Matching in Python: Fix Typos, ...*. http://medium.com/%40aliakbarhosseinzadeh/data-cleaning-with-fuzzy-matching-in-python-fix-typos-names-and-more-5da6015016a4
9. *Fuzzy string matching in Python (with examples)*. http://typesense.org/learn/fuzzy-string-matching-python
10. *Fuzzy Name Matching Techniques*. http://babelstreet.com/blog/fuzzy-name-matching-techniques
11. *ITU-T Rec. E.164 (05/97) The international public ...*. https://www.itu.int/ITU-T/worksem/ip-telecoms/e164/e164.pdf
12. *Regex for e.164 phone number*. http://ihateregex.io/expr/e164-phone
13. *What is E.164?*. http://twilio.com/docs/glossary/what-e164
14. *Regular Expressions for ITU E.123 and E.164 phone number formats – SecureAuth Support*. http://support.secureauth.com/hc/en-us/articles/360036402211-Regular-Expressions-for-ITU-E-123-and-E-164-phone-number-formats
15. *The international public telecommunication numbering plan*. https://www.itu.int/rec/t-rec-e.164/en
16. *Caller ID Spoofing Federal Communications Commission (.gov) https://www.fcc.gov › sites › default › files › calle...*. https://www.fcc.gov/sites/default/files/caller_id_spoofing.pdf
17. *Caller ID Spoofing Federal Communications Commission (.gov) https://www.fcc.gov › consumers › guides*. https://www.fcc.gov/consumers/guides/spoofing
18. *Typosquatting and Domain Fraud: Lessons from a Recent ...*. https://www.lathropgpm.com/insights/typosquatting-and-domain-fraud-lessons-from-a-recent-incident
19. *Typosquatting*. https://en.wikipedia.org/wiki/Typosquatting
20. *From Domain Intelligence to UDRP Decision: A Typosquatting ...*. https://adex.com/blog/typosquatting-case
21. *How to Reduce False Positives Using Connected Intelligence*. https://cofense.com/Blog/How-to-Reduce-False-Positives-Using-Connected-Intelligence
22. *Entity Matching by Pool-Based Active Learning*. http://mdpi.com/2079-9292/13/3/559
23. *Profiling Entity Matching Benchmark Tasks | Request PDF*. http://researchgate.net/publication/346267573_Profiling_Entity_Matching_Benchmark_Tasks
24. *Profiling Entity Matching Benchmark Tasks*. http://dl.acm.org/doi/10.1145/3340531.3412781
25. *Precision-Recall Trade-off in Fraud Detection | Inference Systems*. https://inferensys.com/glossary/financial-fraud-anomaly-detection/false-positive-reduction-strategies/precision-recall-trade-off
26. *Consumer Advice | Federal Trade Commission Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov*. http://consumer.ftc.gov/
27. *WhatsApp 'Hi Mum' Scam UK: Spot a Fake Family Text*. https://beatthescam.com/guides/whatsapp-family-emergency-scam
28. *Family Emergency Scams | Consumer Advice*. https://consumer.ftc.gov/all-scams/family-emergency-scams
29. *Impersonator Scams - FTC Consumer Advice*. https://consumer.ftc.gov/features/pass-it-on/impersonator-scams
30. *How to spot a WhatsApp family impersonation scam | PSNI*. https://www.psni.police.uk/safety-and-support/keeping-safe/scams-and-fraud/whatsapp-family-impersonation-scam
31. *Display names - Meta for Developers - Facebook*. https://developers.facebook.com/documentation/business-messaging/whatsapp/display-names
32. *WhatsApp Business Verification: Get the Verified Badge and ...*. https://www.revechat.com/blog/whatsapp-business-verification
33. *About verified business accounts*. http://faq.whatsapp.com/794517045178057
34. *How To Verify Your WhatsApp Account And Get a Blue Tick in 2026*. https://www.wati.io/en/blog/whatsapp-verification
35. *WhatsApp Business Display Name Rejection - Meta for Developers*. http://developers.facebook.com/community/threads/1403475985165100
36. *Email Impersonation Protection: How to Spot and Stop Attacks | Sublime Security*. http://sublime.security/articles/email-impersonation-protection
37. *Smishing and Sender ID Spoofing: A Detection and Prevention ...*. https://abhandshake.com/community/smishing-sender-id-spoofing-guide
38. *Abhishek Chaudhary - Semantic Scholar*. https://www.semanticscholar.org/author/Abhishek-Chaudhary/2330476440
39. *False Positives in AI Detection: Complete Guide 2026*. https://proofademic.ai/blog/false-positives-ai-detection-guide
40. *Anomaly Detection : A Survey*. http://i2pc.es/coss/Docencia/SignalProcessingReviews/Chandola2009.pdf
41. *UK Police Issue Warning Over Huge WhatsApp Scam*. https://www.infosecurity-magazine.com/news/uk-police-whatsapp-scam
42. *Police warn of WhatsApp scam*. https://www.police.govt.nz/news/release/police-warn-whatsapp-scam
43. *Hi Mum! Said Dad*. https://uk.linkedin.com/company/himumsaiddad
44. *description: Browse and view scams details reported to the BBB. Examine and share scams with others to help protect you from existing schemes.*. http://bbb.org/scamtracker/lookupscam/1309447?returnTo=/scamtracker/lookupscam?view=map
45. *Impersonation scams*. https://www.takefive-stopfraud.org.uk/protect-yourself/impersonation-fraud
46. *BBB Institute for Marketplace Trust, Zelle® launch education campaign on payment safety | Early Warning*. http://earlywarning.com/press-release/bbb-institute-marketplace-trust-zeller-launch-education-campaign-payment-safety
47. *We've been made aware that fraudsters are impersonating ...*. http://facebook.com/gntybank/posts/weve-been-made-aware-that-fraudsters-are-impersonating-our-888-customer-care-num/1422767719892433
48. *PB Scam Ranger Webinar Series - Impersonation Scam - YouTube*. https://www.youtube.com/watch?v=nVjAGk5_1LQ
49. *Business Email Compromise (BEC) Protection - Mimecast*. http://mimecast.com/use-cases/advanced-bec-protection
50. *Detecting Phishing Emails Using Natural Language ...*. https://ieeexplore.ieee.org/document/10941056
51. *Compromised Account (Anomaly) Detection*. https://sc1.checkpoint.com/documents/Harmony_Email_and_Collaboration/Topics-Harmony-Email-Collaboration-Admin-Guide/Anomaly-detection.htm
52. *Detection and prevention of spear phishing attacks: A ...*. https://www.sciencedirect.com/science/article/pii/S0167404825000069
53. *Security*. https://www.findanomaly.ai/security
54. *About suspicious messages and scams | WhatsApp Help Center*. https://faq.whatsapp.com/2286952358121083
55. *7 On Your Side: What's up with WhatsApp? New phishing scam going around - abc7NY*. https://abc7ny.com/post/7-side-whats-whatsapp-new-phishing-scam-going-around/18833786
56. *Is this a scam? Today i have got this message and i think it ...*. https://www.reddit.com/r/facebook/comments/1bpr9s5/is_this_a_scam_today_i_have_got_this_message_and
57. *Fetched web page*. http://invesco.com/content/dam/invesco/corporate/en/pdfs/general/WhatsApp-and-LinkedIn-Reporting-Guidance.pdf
58. *Is this WhatsApp message about a booking.com reservation a scam?*. https://www.facebook.com/groups/544764125895308/posts/2443537199351315
59. *Matching company names at scale!*. http://medium.com/wbaa/matching-company-names-at-scale-af20429a80c7
60. *A Multi-Stage Approach for Company Name Matching*. http://etinginfrati.com/company-matching
61. *Company Name Matching*. https://medium.com/dnb-data-science-hub/company-name-matching-6a6330710334
62. *Entity Resolution at Scale, Part 4: Thresholds, Scores, and ...*. https://www.zingg.ai/post/entity-resolution-at-scale-part-4-thresholds-active-learning
63. *MatchType | Oracle Cloud Infrastructure SDK for TypeScript and ...*. https://docs.oracle.com/en-us/iaas/tools/typescript/latest/enums/_loadbalancer_lib_model_path_match_type_.pathmatchtype.matchtype.html
64. *backend/node_modules/libphonenumber-js/README.md*. https://gitcin.cin.ufpe.br/jpam/cincoders/-/blob/b9530485ca7cadb34a76f35354325b8b9ecbe66a/backend/node_modules/libphonenumber-js/README.md
65. *PhoneNumberUtil (libphonenumber 8.5.2 API) - javadoc.io*. https://www.javadoc.io/doc/com.googlecode.libphonenumber/libphonenumber/8.5.2/com/google/i18n/phonenumbers/PhoneNumberUtil.html
66. *libphonenumber/FAQ.md at master - GitHub*. https://github.com/google/libphonenumber/blob/master/FAQ.md
67. *google/libphonenumber: Google's common Java, C++ and ... - GitHub*. https://github.com/google/libphonenumber
68. *SpoofChecker (ICU4J 78)*. https://unicode-org.github.io/icu-docs/apidoc/released/icu4j/com/ibm/icu/text/SpoofChecker.html
69. *Stabilized Technical Report*. https://unicode.org/reports/tr36/
70. *Caller ID Spoofing | Federal Communications Commission*. http://fcc.gov/consumers/guides/spoofing
71. *'Grandparent' Scams Get More Sophisticated | Federal Communications Commission*. http://fcc.gov/consumers/scam-alert/grandparent-scams-get-more-sophisticated
72. *Scams | FTB.ca.gov*. http://ftb.ca.gov/help/scams/index.html
73. *Machine learning-based smishing detection using fuzzy logic ...*. https://www.sciencedirect.com/science/article/pii/S2773186326000228
74. *Smishing (SMS phishing): attacks, examples, and defense - Vectra AI*. https://www.vectra.ai/topics/smishing
75. *False Positive Rate - an overview | ScienceDirect Topics*. https://www.sciencedirect.com/topics/computer-science/false-positive-rate
76. *SMS Phishing: How to Spot Threats and Protect Your Financial ...*. https://mai.capital/resources/sms-phishing-identifying-threats-protecting-your-financial-security
77. *USPS: Welcome*. https://www.usps.com/
78. *USPS "Your package could not be delivered" text is a ... Malwarebytes https://www.malwarebytes.com › blog › news › 2022/04*. https://www.malwarebytes.com/blog/news/2022/04/usps-your-package-could-not-be-delivered-text-is-a-smishing-scam
79. *Protect Yourself From These 5 Scams In 2026 | Sun Canyon Bank*. http://suncanyon.bank/blog/post/protect-yourself-from-these-5-scams-in-2026
80. *Ria Money Transfer on Instagram: "Your hard-earned ...*. http://instagram.com/p/DW3_-W8CryM
81. *Banks never ask for your OTP, PIN, or personal details over ... Facebook · PhonePe 40+ reactions · 4 months ago*. https://www.facebook.com/OfficialPhonePe/posts/sir-please-share-the-otp-thats-how-many-scams-beginremember-banks-never-ask-for-/1245785344325229
82. *UAX #15: Unicode Normalization*. https://www.unicode.org/standard/reports/tr15/tr15-21.html
83. *UTS #39: Unicode Security Mechanisms*. https://www.unicode.org/L2/L2015/15139-uts39-10d1.pdf
84. *UAX #15: Unicode Normalization Forms*. http://www.unicode.org/reports/tr15
85. *python - How to match a substring in a string, ignoring case - Stack Overflow*. http://stackoverflow.com/questions/6579876/how-to-match-a-substring-in-a-string-ignoring-case
86. *Chapter 3 – Unicode 16.0.0*. https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-3
87. *Paper Title (use style: paper title) - arXiv.org*. https://arxiv.org/pdf/2502.04759
88. *Email and Collaboration Security | TrendAI (US)*. http://trendaisecurity.com/en-us/platform/email-security
89. *Precision and recall in continuous anomaly detection*. https://piantedosi.github.io/precision_and_recall_in_continuous_anomaly_detection
90. *Password Reset*. https://www.dhb.bank/Pages/PasswordReset.aspx
91. *Preventing Vishing |Voice Phishing Aware EC-Council https://aware.eccouncil.org › vishing*. https://aware.eccouncil.org/vishing.html
92. *The importance of reporting an unauthorised OTP alert*. https://v.hdfcbank.com/vigil-aunty/blog/otp-alert-the-dangers-of-ignoring-unrecognised-transactions.html
93. *Impersonation of Mortgage Loan Servicing Companies Scam*. https://dfi.wa.gov/consumer/alerts/impersonation-mortgage-loan-servicing-companies-scam
94. *USPS: Welcome*. http://usps.com/
95. *Smishing: Package Tracking Text Scams*. https://www.uspis.gov/news/scam-article/smishing-package-tracking-text-scams
96. *Smishing: Package Tracking Text Scams*. https://loup.com/smishing-package-tracking-text-scams
97. *Learn to Recognize Fraud - Spain*. http://ups.com/es/en/support/shipping-support/legal-terms-and-conditions/learn-to-recognize-fraud
98. *⚠️ UPS PARCEL SCAM... - St. Lucie County Sheriff's Office | Facebook*. http://facebook.com/stluciesheriff/posts/%EF%B8%8F-ups-parcel-scam-the-ups-urgent-parcel-delivery-scam-is-a-phishing-attempt-wher/1453770713452937
99. *Federal Trade Commission | Protecting America's Consumers*. http://ftc.gov/
100. *Text messages from the IRS | Internal Revenue Service*. https://www.irs.gov/privacy-disclosure/text-messages-from-the-irs
101. *Dirty Dozen tax scams for 2026: IRS reminds taxpayers to ...*. https://www.irs.gov/newsroom/dirty-dozen-tax-scams-for-2026-irs-reminds-taxpayers-to-watch-out-for-dangerous-threats
102. *Fetched web page*. http://pitneybowes.com/content/dam/support/account-support/en/W9s/pbgfs_w9.pdf
103. *Rule of three (statistics) - Wikipedia*. https://en.wikipedia.org/wiki/Rule_of_three_%28statistics%29
104. *A Concise Guide to the Statistical Rule of Three - Statology*. https://www.statology.org/a-concise-guide-to-the-statistical-rule-of-three
105. *Binomial proportion confidence interval*. https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval
106. *7.2.4.1. Confidence intervals - NIST*. https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm
107. *Fetched web page*. http://barestatistics.nl/uploads/1/1/7/9/11797954/clopper__pearson_1934.pdf
108. *PhoneNumberUtil (libphonenumber 8.9.1 API)*. https://www.javadoc.io/doc/com.googlecode.libphonenumber/libphonenumber/8.9.1/com/google/i18n/phonenumbers/PhoneNumberUtil.html
109. *Using libphonenumber for International Phone Numbers*. https://phrase.com/blog/posts/libphonenumber-international-phone-numbers
110. *libphonenumber-js*. http://npmjs.com/package/libphonenumber-js
111. [libphonenumber [Js] get country code only](https://stackoverflow.com/questions/40893156/libphonenumber-js-get-country-code-only)
112. *EnsembleLink: Accurate Record Linkage Without Training ...*. http://arxiv.org/html/2601.21138v1
113. *2. Comparing - Python Record Linkage Toolkit - Read the Docs*. https://recordlinkage.readthedocs.io/en/latest/ref-compare.html
114. *Deep Dive into String Similarity: From Edit Distance to ...*. https://medium.com/data-science-collective/deep-dive-into-string-similarity-from-edit-distance-to-fuzzy-matching-theory-and-practice-in-68e214c0cb1d
115. *Master Company Name Matching in Minutes with Python's ...*. http://hackernoon.com/master-company-name-matching-in-minutes-with-pythons-ready-made-libraries
116. *Jaro–Winkler distance*. https://en.wikipedia.org/wiki/Jaro%E2%80%93Winkler_distance
117. *Business email compromise: A systematic review of understanding ...*. https://www.sciencedirect.com/science/article/abs/pii/S0167404825003190
118. *Business email compromise phishing detection based on machine ...*. https://wrap.warwick.ac.uk/id/eprint/182755
119. *What Is BEC? - Business Email Compromise Defined*. https://www.proofpoint.com/us/threat-reference/business-email-compromise
120. *NLP for Phishing Detection: Real-time Email ...*. https://linuxsecurity.com/news/server-security/nlp-phishing-detection
121. *Fetched web page*. https://raw.githubusercontent.com/google/libphonenumber/master/java/libphonenumber/src/com/google/i18n/phonenumbers/PhoneNumberUtil.java
122. *libphonenumber/java/libphonenumber/src/com/google/i18n/phonenumbers/PhoneNumberUtil.java at master · google/libphonenumber · GitHub*. https://github.com/google/libphonenumber/blob/master/java/libphonenumber/src/com/google/i18n/phonenumbers/PhoneNumberUtil.java
123. *UTS #39: Unicode Security Mechanisms*. https://unicode.org/reports/tr39
124. *UAX #31: Unicode Identifiers and Syntax*. https://www.unicode.org/reports/tr31/
125. *UAX #15: Unicode Normalization Forms*. https://unicode.org/reports/tr15/
126. *Consumer Advice | Federal Trade Commission Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov*. https://consumer.ftc.gov/
127. *Reassigned Numbers Database*. http://fcc.gov/reassigned-numbers-database
128. *Scams | Consumer Advice Consumer Advice | Federal Trade Commission (.gov) https://consumer.ftc.gov › scams*. https://consumer.ftc.gov/scams
129. *Fetched web page*. http://docs.fcc.gov/public/attachments/DOC-368493A1.pdf
130. *PUBLIC NOTICE*. https://docs.fcc.gov/public/attachments/DA-21-1649A1.pdf
131. *WhatsApp Scam? Account Takeover?*. https://www.reddit.com/r/Scams/comments/1r89ieq/whatsapp_scam_account_takeover
132. *WhatsApp Account Takeover in 2026: How It Happens and ... Keepnet Labs https://keepnetlabs.com › Blog*. https://keepnetlabs.com/blog/whats-app-hack-threats-and-protection-strategies
133. *SIM Swapping Attacks: Tell-Tale Signs & 5 Defensive Measures*. http://flolive.net/blog/glossary/sim-swapping-attacks-tell-tale-signs-and-5-defensive-measures
134. *Account Takeover Fraud in 2026: How Attackers Get In and How ...*. https://www.deepidv.com/media/articles/account-takeover-fraud-2026-prevention-guide
135. *Account Takeover Prevention: Tactics, Detection, and Best Practices - Veriff*. http://veriff.com/customer-id-verification/account-takeover-prevention
136. *A comparison of string DISTANCE metrics for name- ...*. https://www.researchgate.net/publication/2834776_A_comparison_of_string_DISTANCE_metrics_for_name-matching_tasks
137. *A comparison of string distance metrics for name-matching tasks*. https://dl.acm.org/doi/10.5555/3104278.3104293
138. *A Comparison of String Distance Metrics for Name-Matching ...*. https://www.cs.cmu.edu/~wcohen/postscript/ijcai-ws-2003.pdf
139. [[PDF] Comparing Various String Distance Algorithms in the Task of Name ...](https://ww2.amstat.org/meetings/sdss/2019/onlineprogram/ViewPresentation.cfm?file=306269.pdf)
