# Rival Report — pai05

**Source:** `my-reseach/rivalprojectsandothersuchdata/pai05.zip`
**Output found at:** `pai05/HackerRank_Hackathon-main/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: False · injection defense: False · sklearn/ML: False
**Main code files:** main.py, evaluate.py, test_router.py, main.py
**Main entry:** `HackerRank_Hackathon-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 49.1% (54/110) |
| Type agreement | 37.3% (41/110) |
| **Joint (action+type)** | **24.5% (27/110)** |
| Evidence used | 76.4% (84/110) |
| Mean confidence | 0.722 |
| Confidence range | 0.42–0.98 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 40 · digest 44 · mute 26 |
| Rival type labels | urgent:30, scam:18, unknown:15, payment:12, business_update:10, promotion:10, forward:7, personal:6 |

## 2. Gold-reference (unique twins)

**3/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | mute | ❌ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | notify | ❌ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | notify | ❌ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**56 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | notify | digest | urgent | urgent | Useful group or event update without an immediate escalation signal. |
| msg_004 | notify | digest | event | business_update | Safe update without a strong urgency, safety, or relationship signal. |
| msg_005 | digest | notify | promotion | urgent | The message contains an explicit direct request that warrants attentio |
| msg_008 | digest | notify | promotion | urgent | Trusted context and time-sensitive information require attention now. |
| msg_011 | mute | notify | greeting | urgent | Trusted context and time-sensitive information require attention now. |
| msg_012 | mute | digest | forward | forward | Useful group or event update without an immediate escalation signal. |
| msg_013 | digest | mute | promotion | promotion | Promotion has weak trust or a pattern of low engagement. |
| msg_014 | mute | notify | promotion | promotion | The message contains an explicit direct request that warrants attentio |
| msg_018 | mute | digest | forward | urgent | Useful group or event update without an immediate escalation signal. |
| msg_019 | mute | digest | spam | business_update | Safe update without a strong urgency, safety, or relationship signal. |
| msg_020 | mute | notify | scam | urgent | The message contains an explicit direct request that warrants attentio |
| msg_023 | digest | notify | business_update | payment | Trusted context and time-sensitive information require attention now. |
| msg_024 | mute | notify | promotion | promotion | The message contains an explicit direct request that warrants attentio |
| msg_026 | mute | notify | scam | urgent | The message contains an explicit direct request that warrants attentio |
| msg_027 | digest | mute | promotion | promotion | Promotion has weak trust or a pattern of low engagement. |
| msg_030 | mute | digest | forward | unknown | User has muted this group; retain the update for a later digest. |
| msg_033 | digest | notify | greeting | urgent | The message contains an explicit direct request that warrants attentio |
| msg_034 | mute | notify | greeting | urgent | Trusted context and time-sensitive information require attention now. |
| msg_036 | mute | digest | scam | business_update | Safe update without a strong urgency, safety, or relationship signal. |
| msg_038 | mute | notify | forward | urgent | The message contains an explicit direct request that warrants attentio |

…and 36 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.856** (158 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 16.7% (4/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.917**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 10/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 76.4% of matched rows
- Confidence: mean 0.722, range 0.42–0.98

- Sample reason: `Trusted context and time-sensitive information require attention now.`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
