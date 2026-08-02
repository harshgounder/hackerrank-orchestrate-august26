# Rival Report — thanusreesomareddy

**Source:** `my-reseach/rivalprojectsandothersuchdata/thanusreesomareddy.zip`
**Output found at:** `thanusreesomareddy/tower-message-router-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** rules/heuristic — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, app.js, server.py, paths.py
**Main entry:** `tower-message-router-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 77.3% (85/110) |
| Type agreement | 57.3% (63/110) |
| **Joint (action+type)** | **51.8% (57/110)** |
| Evidence used | 99.1% (109/110) |
| Mean confidence | 0.842 |
| Confidence range | 0.78–0.91 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 21 · digest 41 · mute 48 |
| Rival type labels | promotion:23, personal:14, scam:13, event:12, forward:12, urgent:10, business_update:9, greeting:6 |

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

**25 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_015 | mute | digest | scam | promotion | The message matches the user's known interests but is still low priori |
| msg_020 | mute | digest | scam | promotion | The message matches the user's known interests but is still low priori |
| msg_021 | notify | digest | urgent | event | The message is useful group information, but it is not urgent enough t |
| msg_022 | digest | mute | personal | spam | Similar historical messages were ignored, dismissed, or muted by this  |
| msg_023 | digest | notify | business_update | business_update | A verified business is sending an update that matches the user's recen |
| msg_035 | digest | notify | business_update | business_update | A verified business is sending an update that matches the user's recen |
| msg_040 | notify | mute | personal | greeting | The sender has a pattern of repeated forwards or greetings that the us |
| msg_042 | notify | digest | urgent | event | The message is useful group information, but it is not urgent enough t |
| msg_043 | notify | mute | urgent | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_046 | mute | digest | scam | personal | The message is safe casual chat with no urgent action required. |
| msg_047 | notify | digest | urgent | event | The message is useful group information, but it is not urgent enough t |
| msg_048 | notify | mute | urgent | scam | The message asks for urgent OTP or account verification through a susp |
| msg_050 | mute | notify | spam | business_update | A verified business is sending an update that matches the user's recen |
| msg_060 | mute | digest | scam | promotion | The offer is potentially relevant, but it does not need immediate atte |
| msg_062 | notify | mute | urgent | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_075 | digest | notify | business_update | business_update | A verified business is sending an update that matches the user's recen |
| msg_083 | digest | notify | personal | urgent | The message is from a work context and contains a direct deadline or m |
| msg_085 | mute | digest | scam | business_update | The verified business message is legitimate but does not require immed |
| msg_086 | notify | digest | event | promotion | The message is promotional but matches a topic or business the user ha |
| msg_087 | digest | mute | promotion | promotion | Similar historical messages were ignored, dismissed, or muted by this  |

…and 5 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.925** (83 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 23/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 99.1% of matched rows
- Confidence: mean 0.842, range 0.78–0.91

- Sample reason: `A verified business is sending an update that matches the user's recent order history.`

## 5. Assessment

**Close to our routing** — aligns on the majority of decisions; diverges mainly on edge cases.
- ✅ Handles media (images/voice)
