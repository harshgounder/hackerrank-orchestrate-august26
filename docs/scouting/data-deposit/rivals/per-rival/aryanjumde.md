# Rival Report — aryanjumde

**Source:** `my-reseach/rivalprojectsandothersuchdata/aryanjumde.zip`
**Output found at:** `aryanjumde/hackerrank-orchestrate-3-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** rules/heuristic — LLM: False · multimodal: True · evidence retrieval: True · rules: True · injection defense: True · sklearn/ML: False
**Main code files:** server.ts, main.py, types.ts, vite.config.ts
**Main entry:** `hackerrank-orchestrate-3-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 58.2% (64/110) |
| Type agreement | 45.5% (50/110) |
| **Joint (action+type)** | **41.8% (46/110)** |
| Evidence used | 99.1% (109/110) |
| Mean confidence | 0.798 |
| Confidence range | 0.75–0.91 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 15 · digest 71 · mute 24 |
| Rival type labels | personal:66, scam:12, urgent:7, promotion:6, business_update:5, greeting:5, event:4, spam:3 |

## 2. Gold-reference (unique twins)

**6/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | digest | ✅ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**46 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | notify | digest | urgent | personal | Message is safe and conversational, saved for standard digest review. |
| msg_006 | notify | digest | urgent | personal | Message is safe and conversational, saved for standard digest review. |
| msg_018 | mute | digest | forward | personal | Message is safe and conversational, saved for standard digest review. |
| msg_019 | mute | digest | spam | personal | Message is safe and conversational, saved for standard digest review. |
| msg_020 | mute | notify | scam | urgent | The message contains a direct time-sensitive request or operational de |
| msg_021 | notify | digest | urgent | personal | The message is safe casual chat with no urgent action required. |
| msg_024 | mute | digest | promotion | personal | Message is safe and conversational, saved for standard digest review. |
| msg_026 | mute | notify | scam | business_update | A verified business is sending an update that matches the user's recen |
| msg_028 | mute | digest | promotion | personal | Message is safe and conversational, saved for standard digest review. |
| msg_029 | mute | digest | forward | promotion | The message matches the user's known interests but is still low priori |
| msg_031 | notify | digest | urgent | personal | Message is safe and conversational, saved for standard digest review. |
| msg_036 | mute | digest | scam | personal | Message is safe and conversational, saved for standard digest review. |
| msg_038 | mute | notify | forward | urgent | The message contains a direct time-sensitive request or operational de |
| msg_039 | notify | digest | urgent | personal | The message is safe casual chat with no urgent action required. |
| msg_040 | notify | digest | personal | personal | Message is safe and conversational, saved for standard digest review. |
| msg_042 | notify | mute | urgent | scam | The message uses fake support language, OTP requests, or account-block |
| msg_043 | notify | mute | urgent | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_047 | notify | digest | urgent | personal | Message is safe and conversational, saved for standard digest review. |
| msg_048 | notify | digest | urgent | personal | Message is safe and conversational, saved for standard digest review. |
| msg_049 | digest | notify | promotion | business_update | A verified business is sending an update that matches the user's recen |

…and 26 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.888** (123 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 8.3% (2/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.958**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 18/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 99.1% of matched rows
- Confidence: mean 0.798, range 0.75–0.91

- Sample reason: `Message is safe and conversational, saved for standard digest review.`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Has prompt-injection defense
- ✅ Handles media (images/voice)
