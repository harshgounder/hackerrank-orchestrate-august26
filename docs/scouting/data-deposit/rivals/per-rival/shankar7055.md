# Rival Report — shankar7055

**Source:** `my-reseach/rivalprojectsandothersuchdata/shankar7055.zip`
**Output found at:** `shankar7055/HackerRank-Orchestrate-submission-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** hybrid (LLM + rules) — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: True · sklearn/ML: False
**Main code files:** main.py, dryrun.py, three_gaps.py, analyze_data.py
**Main entry:** `HackerRank-Orchestrate-submission-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 70.9% (78/110) |
| Type agreement | 43.6% (48/110) |
| **Joint (action+type)** | **37.3% (41/110)** |
| Evidence used | 69.1% (76/110) |
| Mean confidence | 0.801 |
| Confidence range | 0.63–0.97 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 42 · digest 19 · mute 49 |
| Rival type labels | scam:21, business_update:17, personal:16, promotion:15, urgent:12, event:11, spam:10, payment:4 |

## 2. Gold-reference (unique twins)

**5/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | mute | ❌ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**32 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | personal | Sender trust and positive history with similar messages indicate a gen |
| msg_013 | digest | mute | promotion | promotion | The message is a repetitive, low-value promotion with no personalizati |
| msg_017 | digest | mute | personal | promotion | The message is a repetitive, low-value payment request with no direct  |
| msg_022 | digest | notify | personal | payment | The message contains a time-sensitive payment request with a specific  |
| msg_023 | digest | notify | business_update | payment | The message is from a verified business and the user has an active ord |
| msg_027 | digest | mute | promotion | promotion | The message is a repetitive, low-value promotion with no personalizati |
| msg_033 | digest | notify | greeting | personal | Sender trust and positive history indicate a genuine, non-urgent perso |
| msg_037 | digest | notify | personal | urgent | Sender trust and time-sensitive content override other factors |
| msg_040 | notify | mute | personal | forward | High forward count (7) combined with chain-letter / blessing language  |
| msg_045 | digest | notify | personal | personal | Sender trust and matching positive history indicate a genuine, time-se |
| msg_048 | notify | mute | urgent | scam | The message contains a suspicious QR code payment request with a sense |
| msg_049 | digest | notify | promotion | event | The message is a time-sensitive event related to the user's active ord |
| msg_050 | mute | digest | spam | business_update | The message is a routine business update with no direct mention or urg |
| msg_053 | mute | digest | forward | business_update | Sender trust and positive history outweigh the lack of direct mention  |
| msg_055 | digest | notify | personal | urgent | Sender trust and content indicating a time-sensitive, personal request |
| msg_059 | digest | mute | personal | scam | The message asks for sensitive account information, which is a known s |
| msg_060 | mute | notify | scam | urgent | The message is from a trusted sender with a matching positive history  |
| msg_063 | digest | mute | personal | scam | The message contains a suspicious request for payment with a sense of  |
| msg_067 | digest | notify | promotion | payment | Sender trust and matching positive history indicate a genuine payment  |
| msg_075 | digest | notify | business_update | event | The message is from a business the user has an active order with, indi |

…and 12 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.914** (95 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 4.2% (1/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.979**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 97/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 8 rows
- Evidence column populated: 69.1% of matched rows
- Confidence: mean 0.801, range 0.63–0.97

- Sample reason: `The message is from a verified business and the user has an active order with the business, indicating a relevant and po`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Has prompt-injection defense
- ✅ Handles media (images/voice)
