# Rival Report — mimjk

**Source:** `my-reseach/rivalprojectsandothersuchdata/mimjk.zip`
**Output found at:** `mimjk/hackerrank-orchestrate-august26-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: False · multimodal: True · evidence retrieval: True · rules: True · injection defense: True · sklearn/ML: False
**Main code files:** main.py, router.py, summary.py, context.py
**Main entry:** `hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 50.0% (55/110) |
| Type agreement | 49.1% (54/110) |
| **Joint (action+type)** | **39.1% (43/110)** |
| Evidence used | 92.7% (102/110) |
| Mean confidence | 0.886 |
| Confidence range | 0.80–0.94 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 49 · digest 37 · mute 24 |
| Rival type labels | urgent:45, scam:22, personal:16, promotion:9, event:8, business_update:5, greeting:3, forward:2 |

## 2. Gold-reference (unique twins)

**4/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | digest | ✅ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | digest | ❌ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | notify | ❌ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**55 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_004 | notify | digest | event | event | The message contains useful event information, but it is not urgent en |
| msg_005 | digest | notify | promotion | urgent | The message contains a concrete time-sensitive request, deadline, oper |
| msg_009 | digest | notify | personal | urgent | The message contains a concrete time-sensitive request, deadline, oper |
| msg_011 | mute | notify | greeting | urgent | The message contains a concrete time-sensitive request, deadline, oper |
| msg_013 | digest | notify | promotion | urgent | The message contains a concrete time-sensitive request, deadline, oper |
| msg_014 | mute | digest | promotion | promotion | The message is promotional and does not contain a genuine safety, work |
| msg_017 | digest | mute | personal | scam | The message combines a payment request with QR payment or account-acce |
| msg_018 | mute | digest | forward | personal | The current message is not independently suspicious and does not requi |
| msg_019 | mute | notify | spam | personal | The sender directly asks the user for a response or action. |
| msg_022 | digest | notify | personal | urgent | The message contains a concrete time-sensitive request, deadline, oper |
| msg_024 | mute | digest | promotion | promotion | The message is promotional and does not contain a genuine safety, work |
| msg_028 | mute | digest | promotion | promotion | The message is promotional and does not contain a genuine safety, work |
| msg_029 | mute | digest | forward | event | The message contains useful event information, but it is not urgent en |
| msg_030 | mute | digest | forward | event | The message contains useful event information, but it is not urgent en |
| msg_032 | digest | notify | personal | urgent | The message contains a concrete time-sensitive request, deadline, oper |
| msg_033 | digest | notify | greeting | urgent | The message contains a concrete time-sensitive request, deadline, oper |
| msg_034 | mute | notify | greeting | urgent | The message contains a concrete time-sensitive request, deadline, oper |
| msg_036 | mute | digest | scam | business_update | The message appears to be a legitimate business update without a concr |
| msg_037 | digest | notify | personal | urgent | The message contains a concrete time-sensitive request, deadline, oper |
| msg_038 | mute | notify | forward | urgent | The message contains a concrete time-sensitive request, deadline, oper |

…and 35 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.863** (151 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 12.5% (3/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.938**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 19/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 92.7% of matched rows
- Confidence: mean 0.886, range 0.80–0.94

- Sample reason: `The message appears to be a legitimate business update without a concrete immediate action.`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Has prompt-injection defense
- ✅ Handles media (images/voice)
