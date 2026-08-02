# Rival Report — yashhh710

**Source:** `my-reseach/rivalprojectsandothersuchdata/yashhh710.zip`
**Output found at:** `yashhh710/InboxIQ-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: False · multimodal: False · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, main.py, main.py, __init__.py
**Main entry:** `InboxIQ-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 66.4% (73/110) |
| Type agreement | 48.2% (53/110) |
| **Joint (action+type)** | **43.6% (48/110)** |
| Evidence used | 94.5% (104/110) |
| Mean confidence | 0.919 |
| Confidence range | 0.56–0.97 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 38 · digest 30 · mute 42 |
| Rival type labels | urgent:21, scam:18, personal:17, promotion:16, forward:15, payment:10, business_update:8, event:4 |

## 2. Gold-reference (unique twins)

**5/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | digest | ✅ |
| sample_msg_011 | msg_010 | digest | notify | ❌ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**37 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_004 | notify | digest | event | business_update | The verified business message is legitimate but does not require immed |
| msg_007 | digest | notify | event | event | A school admin sent a same-day operational update that the user is lik |
| msg_008 | digest | notify | promotion | urgent | The verified business is sending a time-sensitive update that matches  |
| msg_010 | digest | notify | business_update | payment | The verified business reminder matches an active user bill or subscrip |
| msg_015 | mute | digest | scam | personal | The sender is trusted, but the message has no urgent action or safety  |
| msg_016 | mute | digest | scam | personal | The sender is trusted, but the message has no urgent action or safety  |
| msg_020 | mute | digest | scam | personal | The sender is trusted, but the message has no urgent action or safety  |
| msg_022 | digest | notify | personal | payment | A payment reminder contains a near-term deadline or late-fee risk that |
| msg_023 | digest | notify | business_update | payment | A payment reminder contains a near-term deadline or late-fee risk that |
| msg_033 | digest | notify | greeting | personal | The user is directly mentioned in a group message with a personal time |
| msg_035 | digest | notify | business_update | payment | The verified business reminder matches an active user bill or subscrip |
| msg_037 | digest | notify | personal | urgent | A trusted group admin sent a time-sensitive update that should interru |
| msg_040 | notify | mute | personal | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_043 | notify | mute | urgent | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_046 | mute | notify | scam | personal | The user is directly mentioned in a group message with a personal time |
| msg_048 | notify | mute | urgent | scam | The message asks for urgent OTP or account verification through a susp |
| msg_049 | digest | notify | promotion | business_update | A verified business is sending an update that matches the user's recen |
| msg_053 | mute | digest | forward | forward | Forwarded content does not need immediate attention; offer is potentia |
| msg_054 | mute | digest | scam | personal | The sender is trusted, but the message has no urgent action or safety  |
| msg_055 | digest | notify | personal | personal | The user is directly mentioned in a group message with a personal time |

…and 17 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.882** (130 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 8.3% (2/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.958**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 22/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 94.5% of matched rows
- Confidence: mean 0.919, range 0.56–0.97

- Sample reason: `A payment reminder contains a near-term deadline or late-fee risk that the user should see now.`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
