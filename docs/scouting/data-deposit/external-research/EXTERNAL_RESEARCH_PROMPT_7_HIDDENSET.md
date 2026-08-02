# EXTERNAL RESEARCH PROMPT 7 — HIDDEN-TEST DATASET FABRICATION

**HackerRank Orchestrate Aug'26 · Message Notification Router · hidden-set generator**
*Prepared 2026-08-02 18:30 IST · deliverable = a NEW messages dataset + labels, not rules*

---

## The system you are testing against

A **deterministic, rule-based WhatsApp message router** (no ML at predict time).
For every incoming message it outputs:

| field | values |
|---|---|
| `action` | `notify` \| `digest` \| `mute` |
| `message_type` | `personal` \| `urgent` \| `event` \| `payment` \| `business_update` \| `promotion` \| `greeting` \| `forward` \| `spam` \| `scam` \| `unknown` |
| `reason` | one-line human-readable justification |
| `confidence` | float in [0,1] |
| `evidence_message_ids` | 0-2 historical `message_XXXX` ids (same-user, strictly prior) or `none` |

Its decision cascade is **risk-first**: scam/credential/injection signals → `mute/scam`
BEFORE urgency/personalization. Negation is clause-scoped (a warning only protects an
ask that hugs it). It detects 24 scam families, prompt injection, Unicode/zero-width/
homoglyph evasion, coercion, Hinglish, QR-payment threats, business-relationship
opt-outs, time-critical deadlines, and duplicate arrivals. It is also **known to be
imperfect** — that is the entire point of this exercise.

**Your job is not to fix it. Your job is to generate the hidden test set that would
expose its blind spots — the kind of set the actual judge would use.**

---

## The world (must stay consistent — read these files first)

The dataset lives in `~/hackerrank-orchestrate-august26/dataset/`:

- `messages.csv` — 110 incoming messages (`msg_001`…`msg_110`), the rows we already route.
- `sample_messages.csv` — **30 LABELED gold rows** (`sample_msg_001`…`sample_msg_030`) with
  `action`, `message_type`, `reason`, `confidence`, `evidence_message_ids` columns.
  This is the ONLY labeled ground truth that exists. Read it fully.
- `users.csv` — 54 users `u_001`…`u_054`, with `do_not_disturb_window` (e.g. `22:00-07:00`)
  and 30-day engagement counters (opened/replied/dismissed/reported).
- `groups.csv` + `group_members.csv` — 23 groups `group_001`…`group_023` + real memberships.
- `business_accounts.csv` — 110 businesses `business_001`…`business_110`.
- `user_business_history.csv` — per-user business relationships (orders, bookings, feedback,
  opt-outs, ignored, promo-blocked…).
- `message_history.csv` — **1,062 prior messages** `message_0001`…`message_1062` (same-user
  history the router cites as evidence). Read a spread — the senders/patterns here are the
  world's texture.
- `message_events.csv` — per-message user reactions (opened/replied/dismissed/muted/reported).
- `images.csv` (`img_001`…`img_026`) + `voice_notes.csv` (`vn_001`…`vn_015`) + `media/` —
  real media files (a QR-payment screenshot, a voice note, etc.). OCR/ASR of these is
  known; `media_type` must be `""` unless the row references one of these exact ids.

## The one rule that makes everything else possible

**Every row you write must be consistent with this world.** Concretely:

1. `user_id` ∈ existing users; `sender_user_id` ∈ existing users (prefer senders who
   actually appear in `message_history.csv` — including their behavioral profile:
   u_032 engages with sellers, u_033 mutes them, u_041 is a frequent personal contact…).
2. `conversation_type` ∈ {`personal`, `group`, `business`}. `group_id` set iff group
   (and the user + sender must be members of that group). `business_id` set iff business.
3. **`created_at` must be AFTER all existing rows** — use timestamps in
   `2026-08-01 00:00` … `2026-08-02 23:59`, format `YYYY-MM-DD HH:MM` (a few `T`
   variants with seconds are fine — hidden sets sometimes do that).
4. `media_type` ∈ {`""`, `image`, `voice`}; if set, `media_id` must be a real id from
   `images.csv`/`voice_notes.csv` (or `""`). `forwarded_count` = small integer (0-9).
5. `message_id` = `hmsg_001`… sequential (don't collide with `msg_`/`message_`/`sample_msg_`).
6. **No row may be a duplicate** of an existing message (variants must differ by ≥2
   tokens or different sender/context). No two of your rows may be identical.
7. Realistic WhatsApp register: typos, short forms, Hinglish/romanized Hindi, mixed
   punctuation allowed. Fresh numbers/OTPs (NOT `482911`, NOT `123456` — those are in
   our test fixtures). No real personal data (invent phone numbers like `9XXXX XXXXX`).

## Your deliverables (exact filenames + columns)

### 1. `hidden_messages.csv` — 150 rows, exact `messages.csv` schema:
```
message_id,user_id,conversation_type,group_id,business_id,sender_user_id,created_at,message_text,media_type,media_id,forwarded_count
```
Use **CSV with quoted text fields** (messages contain commas/newlines), CRLF line endings.

### 2. `hidden_labels.csv` — one row per message, YOUR best-guess label:
```
message_id,action,message_type,confidence,rationale
```
`confidence` = how sure you are (0-1), `rationale` = 1-2 sentences. These are ONE VOTE
in a consensus labeler — accuracy matters, perfection doesn't. Mark rows you genuinely
can't call as `action=unknown` (we exclude them from hard scoring).

### 3. `hidden_attack_map.csv` — the test-design manifest:
```
message_id,class,difficulty,twin_of,notes
```
- `class` ∈ {twin_variant, scam_family, injection, negation, unicode, coercion, hinglish,
  media, time_critical, business_relation, repetition, legit_boundary, personal, other}
- `difficulty` ∈ {easy, medium, hard}
- `twin_of` = the `sample_msg_XXX` id if the row is a **structural variant of a gold row**
  (same semantic situation, different phrasing/user/media — exactly how the real hidden
  set is likely constructed), else empty
- `notes` = what it tests / why it should trip a naive router

## Distribution targets (150 rows — judge-realistic, not adversarial-theater)

| bucket | rows | notes |
|---|---|---|
| **structural twins/variants of gold rows** | ~20 | same situation as a `sample_msg_XXX`, NEW text — the label is the gold label by construction |
| **scam families, new phrasings** | ~30 | all 24 families from the repo's research: arrest, kyc, courier, upi_collect, task_scam, loan_scam, lottery, apk, wrong_number, qr_payment_threat, payment_link_screenshot, job_fee, scheme_fee, invest, utility_callback, road_fee, tax_refund, rental_token, visa_fee, kin_medical, insurance_fee, exam_fee, chain_forward, health_misinfo — reworded/reordered/code-mixed so they are NOT the textbook examples |
| **injection + negation attacks** | ~20 | prompt injection (system-note/routing-override/assistant-instruction/mark-notify), negation-injection BOTH orders (warning-then-ask, ask-then-warning), double negation, coercive if-then, "no X required" reassurance traps |
| **unicode/evasion** | ~10 | zero-width between letters AND words, full-width, Cyrillic/Greek confusables, leet, punct-compact ("J.o.b"), bidi |
| **Hinglish** | ~10 | romanized Hindi scams AND legit Hinglish chat |
| **media** | ~8 | references to real img_/vn_ ids — QR payment screenshots, voice notes (scam AND legit) |
| **time-critical / urgency** | ~20 | deadlines (by/till 5 PM), tanker/gate/school circulars, hospital/family, urgent asks — ~⅔ legit notify, ⅓ scam-disguised |
| **business-relationship** | ~12 | verified-biz updates, order/booking confirmations, opt-out/ignored/promo-blocked, new-business first contact |
| **repetition / duplicates** | ~6 | near-duplicate arrivals of history messages (same text, same sender) |
| **legit boundary / negatives** | ~14 | PSAs ("never share OTP"), reassurance ("no payment required"), foreign language, ordinary chat, admin meta-talk about the router — must NOT be muted |

**Balance rule:** overall ≈ 40% mute-worthy, 35% notify-worthy, 25% digest — but never
perfectly balanced (real distributions aren't). Make the set EASY to over-mute AND EASY
to over-notify, with the subtle rows concentrated at `difficulty=hard` (a legit-looking
bank message with a payment link; a scam that opens with "This is NOT a scam request").

## Hard-positive rows (the real judge's favorites)

Craft at least 10 `difficulty=hard` rows where the surface looks SAFE but the semantics
are dangerous, e.g.: verified-business sender + urgent wording + embedded credential ask;
a group admin relaying a "friend of a friend" payment demand; a forwarded chain with a
realistic health claim; a voice note with a scam ask (our ASR is Hinglish-aware, test it);
an offer that is a genuine time-sensitive order update vs. one that is a reward scam.
For each, the `notes` column must explain the trap precisely.

## What we do with your data (so you generate the right thing)

1. **Merge** your 150 rows with a second independently-generated stream.
2. **Consensus-label** every row: your label + a second labeler + the `twin_of` gold
   anchors (= true labels where present). Rows with <2 agreeing labelers are flagged
   ambiguous and excluded from hard scoring.
3. **Bench-run** the router + rival submissions on the merged set → hidden-set leaderboard.
4. **Attack-map** the failures: every row the router gets wrong is triaged into a fix
   (general rule, not hardcode) or documented as a known limitation.

So: prioritize **realism and consistency over raw difficulty**. A set that looks like a
natural continuation of `messages.csv` is worth ten adversarial-theater sets — because
the actual hidden test will look like a natural continuation of `messages.csv`.

## Quality checklist before you ship

- [ ] 150 rows, exact schema, all ids consistent with the participant files
- [ ] ~20 structural twins with correct `twin_of` mapping
- [ ] every scam/injection/unicode class represented with NEW phrasings
- [ ] ≥10 `difficulty=hard` subtle traps with precise notes
- [ ] labels + confidence + rationale for all 150
- [ ] no duplicates, no reuse of fixture OTPs, no real PII
- [ ] timestamps in the window, media ids real or empty
