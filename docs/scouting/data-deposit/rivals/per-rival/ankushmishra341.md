# Rival Report — ankushmishra341

**Source:** `my-reseach/rivalprojectsandothersuchdata/ankushmishra341.zip`
**Output found at:** `ankushmishra341/message-notification-router-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** hybrid (LLM + rules) — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: True
**Main code files:** main.py, __init__.py, main.py, evaluate.py
**Main entry:** `message-notification-router-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 73.6% (81/110) |
| Type agreement | 60.0% (66/110) |
| **Joint (action+type)** | **58.2% (64/110)** |
| Evidence used | 92.7% (102/110) |
| Mean confidence | 0.819 |
| Confidence range | 0.72–0.91 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 21 · digest 57 · mute 32 |
| Rival type labels | personal:32, promotion:17, urgent:12, business_update:11, event:10, forward:10, scam:7, unknown:5 |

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
| msg_005 | digest | notify | promotion | urgent | The message is from a work context and contains a direct deadline or m |
| msg_015 | mute | digest | scam | personal | The message is safe casual chat with no urgent action required. |
| msg_016 | mute | digest | scam | personal | The message is safe casual chat with no urgent action required. |
| msg_019 | mute | digest | spam | unknown | The message is safe casual chat with no urgent action required. |
| msg_020 | mute | digest | scam | personal | The message is safe casual chat with no urgent action required. |
| msg_021 | notify | digest | urgent | personal | The message is safe casual chat with no urgent action required. |
| msg_036 | mute | digest | scam | unknown | The message is safe casual chat with no urgent action required. |
| msg_042 | notify | digest | urgent | personal | The message is safe casual chat with no urgent action required. |
| msg_043 | notify | mute | urgent | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_046 | mute | digest | scam | personal | The sender is trusted, but the message has no urgent action or safety  |
| msg_050 | mute | digest | spam | event | The message is safe casual chat with no urgent action required. |
| msg_052 | mute | digest | scam | payment | The message is safe casual chat with no urgent action required. |
| msg_053 | mute | digest | forward | personal | The message is safe casual chat with no urgent action required. |
| msg_054 | mute | digest | scam | personal | The message is safe casual chat with no urgent action required. |
| msg_060 | mute | digest | scam | promotion | The offer is potentially relevant, but it does not need immediate atte |
| msg_062 | notify | digest | urgent | event | The message is useful group information, but it is not urgent enough t |
| msg_070 | mute | digest | scam | personal | The message is safe casual chat with no urgent action required. |
| msg_076 | mute | digest | scam | payment | The message is safe casual chat with no urgent action required. |
| msg_079 | mute | digest | scam | personal | The message is safe casual chat with no urgent action required. |
| msg_083 | digest | notify | personal | urgent | The message is from a work context and contains a direct deadline or m |

…and 9 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.926** (81 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 19/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 92.7% of matched rows
- Confidence: mean 0.819, range 0.72–0.91

- Sample reason: `A verified business is sending a legitimate but non-urgent update.`

## 5. Assessment

**Close to our routing** — aligns on the majority of decisions; diverges mainly on edge cases.
- ✅ Handles media (images/voice)
