# Rival Report — himanshu90909

**Source:** `my-reseach/rivalprojectsandothersuchdata/himanshu90909.zip`
**Output found at:** `himanshu90909/hackerrank-orchestrate-august26-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** rules/heuristic — LLM: False · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, main.py
**Main entry:** `hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 73.6% (81/110) |
| Type agreement | 55.5% (61/110) |
| **Joint (action+type)** | **52.7% (58/110)** |
| Evidence used | 100.0% (110/110) |
| Mean confidence | 0.798 |
| Confidence range | 0.70–0.91 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 20 · digest 48 · mute 42 |
| Rival type labels | personal:33, promotion:16, forward:11, business_update:10, urgent:9, scam:9, spam:9, event:6 |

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

**29 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | urgent | The message contains urgent or time-sensitive content that the user li |
| msg_013 | digest | mute | promotion | promotion | Similar historical messages were ignored, dismissed, or muted by this  |
| msg_016 | mute | digest | scam | personal | The message is safe but does not require immediate attention. |
| msg_021 | notify | digest | urgent | personal | The message is safe but does not require immediate attention. |
| msg_023 | digest | notify | business_update | payment | A verified business is sending a payment reminder that matches the use |
| msg_029 | mute | digest | forward | promotion | The message matches the user's known interests but is still low priori |
| msg_040 | notify | mute | personal | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_041 | digest | mute | unknown | spam | The business sender is unverified or uses a mismatched domain and has  |
| msg_042 | notify | digest | urgent | personal | The message is safe but does not require immediate attention. |
| msg_044 | mute | digest | scam | personal | The message is safe but does not require immediate attention. |
| msg_048 | notify | digest | urgent | personal | The message is safe but does not require immediate attention. |
| msg_049 | digest | notify | promotion | business_update | A verified business is sending an update that matches the user's recen |
| msg_050 | mute | digest | spam | business_update | A verified business is sending a legitimate but non-urgent update. |
| msg_054 | mute | digest | scam | personal | The message is safe but does not require immediate attention. |
| msg_056 | notify | digest | urgent | event | The message is useful group information, but it is not urgent enough t |
| msg_060 | mute | notify | scam | urgent | The message contains urgent or time-sensitive content that the user li |
| msg_072 | mute | digest | scam | personal | The message is safe but does not require immediate attention. |
| msg_079 | mute | digest | scam | personal | The message is safe but does not require immediate attention. |
| msg_081 | notify | digest | event | personal | The message is safe but does not require immediate attention. |
| msg_086 | notify | mute | event | spam | The business sender is unverified or uses a mismatched domain and has  |

…and 9 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.921** (87 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 4.2% (1/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.979**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 24/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 100.0% of matched rows
- Confidence: mean 0.798, range 0.70–0.91

- Sample reason: `A verified business is sending a payment reminder that matches the user's recent activity.`

## 5. Assessment

**Close to our routing** — aligns on the majority of decisions; diverges mainly on edge cases.
- ✅ Handles media (images/voice)
