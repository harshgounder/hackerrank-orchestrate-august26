# Rival Report — suryajanardhan

**Source:** `my-reseach/rivalprojectsandothersuchdata/suryajanardhan.zip`
**Output found at:** `suryajanardhan/Message-Notification-Router-Hackerrank--main/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, main.py, reasoner.py, __init__.py
**Main entry:** `Message-Notification-Router-Hackerrank--main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 60.0% (66/110) |
| Type agreement | 53.6% (59/110) |
| **Joint (action+type)** | **46.4% (51/110)** |
| Evidence used | 94.5% (104/110) |
| Mean confidence | 0.839 |
| Confidence range | 0.75–0.89 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 14 · digest 72 · mute 24 |
| Rival type labels | personal:57, business_update:12, forward:12, scam:10, event:6, greeting:5, promotion:4, urgent:2 |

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

**44 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | notify | digest | urgent | personal | The message is useful group information, but it is not urgent enough t |
| msg_006 | notify | digest | urgent | personal | The message is useful group information, but it is not urgent enough t |
| msg_015 | mute | digest | scam | personal | The message is useful group information, but it is not urgent enough t |
| msg_016 | mute | digest | scam | personal | The message is useful group information, but it is not urgent enough t |
| msg_018 | mute | digest | forward | forward | The message is a harmless group greeting or update that can be read la |
| msg_020 | mute | digest | scam | personal | The message is useful group information, but it is not urgent enough t |
| msg_021 | notify | digest | urgent | personal | The message is useful group information, but it is not urgent enough t |
| msg_023 | digest | notify | business_update | business_update | A verified business is sending an update that matches the user's recen |
| msg_024 | mute | digest | promotion | business_update | A verified business message is legitimate but does not require immedia |
| msg_028 | mute | digest | promotion | personal | The image message is safe group or personal media suitable for a daily |
| msg_029 | mute | digest | forward | forward | The message is a harmless group greeting or update that can be read la |
| msg_031 | notify | digest | urgent | personal | The image message is safe group or personal media suitable for a daily |
| msg_038 | mute | digest | forward | forward | The message is a harmless group greeting or update that can be read la |
| msg_041 | digest | mute | unknown | scam | The business sender uses a domain mismatch or unverified communication |
| msg_042 | notify | digest | urgent | personal | The message is useful group information, but it is not urgent enough t |
| msg_043 | notify | digest | urgent | forward | The message is a harmless group greeting or update that can be read la |
| msg_044 | mute | digest | scam | personal | The message is useful group information, but it is not urgent enough t |
| msg_046 | mute | digest | scam | personal | The message is useful group information, but it is not urgent enough t |
| msg_047 | notify | digest | urgent | personal | The message is useful group information, but it is not urgent enough t |
| msg_048 | notify | digest | urgent | personal | The message is useful group information, but it is not urgent enough t |

…and 24 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.913** (96 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 4.2% (1/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.979**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 16/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 94.5% of matched rows
- Confidence: mean 0.839, range 0.75–0.89

- Sample reason: `A verified business is sending an update that matches the user's recent order history.`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Handles media (images/voice)
