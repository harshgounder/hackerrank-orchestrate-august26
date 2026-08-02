# Rival Report — balakoyyamani

**Source:** `my-reseach/rivalprojectsandothersuchdata/balakoyyamani.zip`
**Output found at:** `balakoyyamani/hackerrank-orchestrate-august26-main-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** LLM-API — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, router.py, config.py, multimodal.py
**Main entry:** `hackerrank-orchestrate-august26-main-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 64.5% (71/110) |
| Type agreement | 50.9% (56/110) |
| **Joint (action+type)** | **47.3% (52/110)** |
| Evidence used | 74.5% (82/110) |
| Mean confidence | 0.939 |
| Confidence range | 0.80–1.00 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 27 · digest 28 · mute 55 |
| Rival type labels | scam:20, urgent:18, promotion:15, spam:13, personal:12, business_update:9, greeting:8, forward:6 |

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

**39 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_004 | notify | digest | event | business_update | Non-urgent business notification from an unverified sender with no est |
| msg_005 | digest | notify | promotion | urgent | The message contains a time-sensitive request to collect an item by a  |
| msg_006 | notify | digest | urgent | business_update | Informational update regarding society maintenance hours and payment p |
| msg_017 | digest | mute | personal | spam | High scam indicator score: phishing, credential theft, or social engin |
| msg_022 | digest | mute | personal | scam | The message requests payment via an external link from an unverified s |
| msg_023 | digest | mute | business_update | scam | Unverified business with no existing relationship sending a generic ba |
| msg_027 | digest | mute | promotion | promotion | Commercial marketing offer from a business account. |
| msg_030 | mute | digest | forward | promotion | Non-urgent peer-to-peer sale of a used item in a group chat. |
| msg_031 | notify | digest | urgent | event | The message is a confirmation of a scheduled work sync and a request f |
| msg_035 | digest | mute | business_update | promotion | Unsolicited marketing message from an unverified business with no exis |
| msg_037 | digest | notify | personal | urgent | The message indicates a time-sensitive water tank delivery requiring i |
| msg_040 | notify | mute | personal | greeting | Highly forwarded chain message or viral spam with no personal relevanc |
| msg_041 | digest | mute | unknown | spam | Unsolicited survey request from an unverified business with no establi |
| msg_043 | notify | mute | urgent | forward | Highly forwarded chain message or viral spam with no personal relevanc |
| msg_045 | digest | notify | personal | business_update | Time-sensitive delivery notification requiring immediate action to rec |
| msg_047 | notify | digest | urgent | event | Informational update about building maintenance that is useful but not |
| msg_048 | notify | mute | urgent | spam | High scam indicator score: phishing, credential theft, or social engin |
| msg_049 | digest | notify | promotion | business_update | Legitimate order fulfillment or delivery status notification. |
| msg_055 | digest | notify | personal | urgent | The message explicitly requests an urgent call within a ten-minute win |
| msg_059 | digest | mute | personal | scam | High scam indicator score: phishing, credential theft, or social engin |

…and 19 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.894** (117 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 8.3% (2/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.958**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 66/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 74.5% of matched rows
- Confidence: mean 0.939, range 0.80–1.00

- Sample reason: `Unverified business with no existing relationship sending a generic banking alert is a strong indicator of a phishing at`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Handles media (images/voice)
