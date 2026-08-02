# Rival Report — agautam367

**Source:** `my-reseach/rivalprojectsandothersuchdata/agautam367.zip`
**Output found at:** `agautam367/hackerrank-orchestrate-submission-main/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, layer5_llm.py, layer4_rules.py, layer2_media.py
**Main entry:** `hackerrank-orchestrate-submission-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 63.6% (70/110) |
| Type agreement | 43.6% (48/110) |
| **Joint (action+type)** | **39.1% (43/110)** |
| Evidence used | 90.0% (99/110) |
| Mean confidence | 0.862 |
| Confidence range | 0.45–0.99 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 23 · digest 19 · mute 68 |
| Rival type labels | scam:32, promotion:21, urgent:18, unknown:13, personal:8, forward:7, business_update:4, event:3 |

## 2. Gold-reference (unique twins)

**3/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | mute | ❌ |
| sample_msg_011 | msg_010 | digest | mute | ❌ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | digest | ❌ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**40 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_003 | notify | mute | business_update | promotion | User has opted out of promotions from this business. |
| msg_004 | notify | mute | event | promotion | User has opted out of promotions from this business. |
| msg_005 | digest | mute | promotion | unknown | The image could not be decoded, leaving the message content entirely u |
| msg_008 | digest | mute | promotion | promotion | User has opted out of promotions from this business. |
| msg_010 | digest | mute | business_update | promotion | User has opted out of promotions from this business. |
| msg_013 | digest | mute | promotion | promotion | Off-topic furniture sale in a university faculty advising group, from  |
| msg_017 | digest | mute | personal | scam | Urgent payment pressure tactic in a muted, high-report group where the |
| msg_022 | digest | mute | personal | scam | Non-admin payment request with a link and screenshot instruction close |
| msg_023 | digest | mute | business_update | promotion | User has opted out of promotions from this business. |
| msg_025 | notify | mute | business_update | promotion | User has opted out of promotions from this business. |
| msg_027 | digest | mute | promotion | promotion | User has opted out of promotions from this business. |
| msg_031 | notify | digest | urgent | unknown | Image could not be decoded so content is unknown; the group is active  |
| msg_035 | digest | mute | business_update | promotion | User has opted out of promotions from this business. |
| msg_037 | digest | notify | personal | urgent | Time-sensitive water tank arrival alert from a society admin — user mu |
| msg_040 | notify | mute | personal | scam | Message matches scam/phishing patterns and this sender/thread has a hi |
| msg_045 | digest | notify | personal | urgent | A delivery agent is waiting at the gate with a time-sensitive 10-minut |
| msg_048 | notify | mute | urgent | scam | Message matches scam/phishing patterns and this sender/thread has a hi |
| msg_049 | digest | mute | promotion | promotion | User has opted out of promotions from this business. |
| msg_055 | digest | notify | personal | urgent | A family member explicitly requests an urgent callback with a 10-minut |
| msg_059 | digest | mute | personal | scam | This message uses classic financial scam tactics — requesting account  |

…and 20 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.876** (136 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 79/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 1 rows
- Evidence column populated: 90.0% of matched rows
- Confidence: mean 0.862, range 0.45–0.99

- Sample reason: `User has opted out of promotions from this business.`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Handles media (images/voice)
