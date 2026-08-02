# Rival Report — garvnanda

**Source:** `my-reseach/rivalprojectsandothersuchdata/garvnanda.zip`
**Output found at:** `garvnanda/Hackerrank-orchestrate-august-2026-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** no main file — LLM: True · multimodal: True · evidence retrieval: True · rules: False · injection defense: True · sklearn/ML: True
**Main code files:** media.py, config.py, evaluate.py, retrieval.py

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 66.4% (73/110) |
| Type agreement | 54.5% (60/110) |
| **Joint (action+type)** | **47.3% (52/110)** |
| Evidence used | 98.2% (108/110) |
| Mean confidence | 0.877 |
| Confidence range | 0.50–0.96 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 39 · digest 11 · mute 60 |
| Rival type labels | urgent:33, scam:23, promotion:14, business_update:7, event:7, forward:7, spam:7, greeting:5 |

## 2. Gold-reference (unique twins)

**4/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | mute | ❌ |
| sample_msg_011 | msg_010 | digest | mute | ❌ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**37 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | urgent | The message contains a time-sensitive request regarding a specific ite |
| msg_009 | digest | mute | personal | forward | The sender has a pattern of sending similar messages that the user usu |
| msg_010 | digest | mute | business_update | business_update | The user has opted out of promotions and has a history of dismissing s |
| msg_013 | digest | mute | promotion | promotion | The message is a promotional offer that the user has previously dismis |
| msg_017 | digest | mute | personal | spam | The message is a repetitive payment request from a non-admin sender in |
| msg_022 | digest | notify | personal | urgent | The message contains a time-sensitive payment reminder that requires i |
| msg_023 | digest | notify | business_update | payment | The message contains important account or payment information from a v |
| msg_027 | digest | mute | promotion | promotion | The user has opted out of or repeatedly dismissed similar marketing me |
| msg_032 | digest | notify | personal | urgent | The message is a request for important academic materials that the use |
| msg_035 | digest | mute | business_update | promotion | The user has previously dismissed similar promotional messages from th |
| msg_037 | digest | notify | personal | urgent | A trusted group admin sent a time-sensitive update that requires immed |
| msg_040 | notify | mute | personal | forward | The message is a repetitive forward that the user has previously ignor |
| msg_041 | digest | mute | unknown | spam | The message is a repetitive survey request from a business with a doma |
| msg_045 | digest | notify | personal | urgent | The message is a time-sensitive delivery update that requires immediat |
| msg_048 | notify | mute | urgent | spam | The message is a repetitive admin notice that resembles previous spam- |
| msg_049 | digest | notify | promotion | urgent | The message contains important details about a scheduled return pickup |
| msg_050 | mute | notify | spam | urgent | The message is a health-related update from a pharmacy that the user h |
| msg_053 | mute | digest | forward | event | The message contains useful market information relevant to the group b |
| msg_055 | digest | notify | personal | urgent | The message indicates an urgent need for a response within a short tim |
| msg_059 | digest | mute | personal | scam | The message is a suspicious request for personal information with a se |

…and 17 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.888** (123 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 8.3% (2/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.958**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 96/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 1 rows
- Evidence column populated: 98.2% of matched rows
- Confidence: mean 0.877, range 0.50–0.96

- Sample reason: `The message contains important account or payment information from a verified bank, which requires immediate attention.`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Has prompt-injection defense
- ✅ Handles media (images/voice)
