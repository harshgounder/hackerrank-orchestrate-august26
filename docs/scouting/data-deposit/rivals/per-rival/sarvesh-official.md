# Rival Report — sarvesh-official

**Source:** `my-reseach/rivalprojectsandothersuchdata/sarvesh-official.zip`
**Output found at:** `sarvesh-official/whatsapp-notification-router-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: False · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, agent.py, config.py, __init__.py
**Main entry:** `whatsapp-notification-router-main/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 71.8% (79/110) |
| Type agreement | 52.7% (58/110) |
| **Joint (action+type)** | **50.9% (56/110)** |
| Evidence used | 99.1% (109/110) |
| Mean confidence | 0.842 |
| Confidence range | 0.70–0.88 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 32 · digest 22 · mute 56 |
| Rival type labels | scam:33, urgent:20, promotion:18, business_update:12, event:9, forward:6, personal:5, greeting:5 |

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

**31 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | urgent | A trusted group admin sent a time-sensitive update that should interru |
| msg_017 | digest | mute | personal | scam | The message demands immediate payment ('Scan and pay pending charge no |
| msg_021 | notify | mute | urgent | scam | The message sets a clear deadline ('due today', 'before 5 PM') for pay |
| msg_022 | digest | mute | personal | scam | The message demands immediate action ('due today', 'before 5 PM') for  |
| msg_023 | digest | notify | business_update | payment | A verified business is sending a payment-related update that matches t |
| msg_029 | mute | digest | forward | promotion | The offer is potentially relevant, but it does not need immediate atte |
| msg_037 | digest | notify | personal | urgent | A trusted group admin sent a time-sensitive update that should interru |
| msg_040 | notify | mute | personal | greeting | The sender has a pattern of repeated forwards or greetings that the us |
| msg_043 | notify | mute | urgent | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_045 | digest | mute | personal | scam | The message creates immediate time pressure ('next 10 minutes') and de |
| msg_048 | notify | mute | urgent | scam | Uses fake account-blocking pressure to force immediate action. |
| msg_049 | digest | notify | promotion | business_update | A verified business is sending an update that matches the user's recen |
| msg_050 | mute | digest | spam | business_update | A business update from an unverified sender; safe to review later. |
| msg_053 | mute | digest | forward | promotion | The offer is potentially relevant, but it does not need immediate atte |
| msg_055 | digest | notify | personal | urgent | A trusted group admin sent a time-sensitive update that should interru |
| msg_059 | digest | mute | personal | scam | The message uses urgency ('closes today', 'send details quickly') and  |
| msg_060 | mute | notify | scam | urgent | A trusted group admin sent a time-sensitive update that should interru |
| msg_062 | notify | mute | urgent | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_063 | digest | mute | personal | scam | The message demands immediate payment ('Pay today') to avoid account l |
| msg_067 | digest | mute | promotion | scam | The message sets a clear deadline ('aaj 5 baje tak') for maintenance p |

…and 11 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.886** (125 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 8.3% (2/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.958**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 45/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 99.1% of matched rows
- Confidence: mean 0.842, range 0.70–0.88

- Sample reason: `A verified business is sending a payment-related update that matches the user's recent activity.`

## 5. Assessment

**Close to our routing** — aligns on the majority of decisions; diverges mainly on edge cases.
- ✅ Handles media (images/voice)
