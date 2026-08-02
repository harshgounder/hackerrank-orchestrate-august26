# Rival Report — vinayakmish95

**Source:** `my-reseach/rivalprojectsandothersuchdata/vinayakmish95.zip`
**Output found at:** `vinayakmish95/Hackerrank_Message_Router-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** rules/heuristic — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, qwen_vlm_router.py, main.py, audio_ml_transcriber.py
**Main entry:** `Hackerrank_Message_Router-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 74.5% (82/110) |
| Type agreement | 60.0% (66/110) |
| **Joint (action+type)** | **55.5% (61/110)** |
| Evidence used | 97.3% (107/110) |
| Mean confidence | 0.837 |
| Confidence range | 0.75–0.91 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 26 · digest 37 · mute 47 |
| Rival type labels | personal:24, scam:22, forward:13, promotion:12, urgent:11, unknown:11, business_update:9, event:4 |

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

**28 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_006 | notify | digest | urgent | personal | The message is safe casual chat with no urgent action required. |
| msg_007 | digest | notify | event | urgent | A trusted group admin sent a time-sensitive update that should interru |
| msg_016 | mute | notify | scam | urgent | The message is from a work context and contains a direct deadline or m |
| msg_017 | digest | mute | personal | promotion | Similar historical messages were ignored, dismissed, or muted by this  |
| msg_021 | notify | digest | urgent | personal | The message is safe casual chat with no urgent action required. |
| msg_027 | digest | mute | promotion | scam | The message uses fake support language and account-blocking pressure t |
| msg_033 | digest | notify | greeting | personal | The sender directly asks this user for a response or action. |
| msg_034 | mute | notify | greeting | personal | The sender directly asks this user for a response or action. |
| msg_041 | digest | mute | unknown | scam | The message uses fake support language and account-blocking pressure t |
| msg_049 | digest | notify | promotion | business_update | A verified business is sending an update that matches the user's recen |
| msg_050 | mute | notify | spam | event | A verified business is sending a reminder that matches the user's rece |
| msg_054 | mute | digest | scam | personal | The message is safe casual chat with no urgent action required. |
| msg_055 | digest | notify | personal | personal | The sender directly asks this user for a response or action. |
| msg_060 | mute | digest | scam | promotion | The offer is potentially relevant, but it does not need immediate atte |
| msg_062 | notify | mute | urgent | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_075 | digest | notify | business_update | business_update | A verified business is sending an update that matches the user's recen |
| msg_081 | notify | digest | event | personal | The sender is trusted, but the message has no urgent action or safety  |
| msg_082 | notify | digest | urgent | personal | The sender is trusted, but the message has no urgent action or safety  |
| msg_086 | notify | mute | event | scam | The message uses fake support language and account-blocking pressure t |
| msg_087 | digest | mute | promotion | promotion | Similar historical messages were ignored, dismissed, or muted by this  |

…and 8 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.928** (79 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 4.2% (1/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.979**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 18/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 97.3% of matched rows
- Confidence: mean 0.837, range 0.75–0.91

- Sample reason: `A verified business is sending a legitimate but non-urgent update.`

## 5. Assessment

**Close to our routing** — aligns on the majority of decisions; diverges mainly on edge cases.
- ✅ Handles media (images/voice)
