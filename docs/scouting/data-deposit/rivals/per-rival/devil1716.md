# Rival Report — devil1716

**Source:** `my-reseach/rivalprojectsandothersuchdata/devil1716.zip`
**Output found at:** `devil1716/HackerRank-Orchestrator-main/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: False · multimodal: True · evidence retrieval: True · rules: False · injection defense: False · sklearn/ML: False
**Main code files:** cli.py, base.py, main.py, time.py
**Main entry:** `HackerRank-Orchestrator-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 31.8% (35/110) |
| Type agreement | 19.1% (21/110) |
| **Joint (action+type)** | **13.6% (15/110)** |
| Evidence used | 0.0% (0/110) |
| Mean confidence | 0.833 |
| Confidence range | 0.78–0.92 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 87 · digest 13 · mute 10 |
| Rival type labels | event:75, promotion:13, payment:12, scam:10 |

## 2. Gold-reference (unique twins)

**0/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | notify | ❌ |
| sample_msg_011 | msg_010 | digest | notify | ❌ |
| sample_msg_015 | msg_014 | mute | digest | ❌ |
| sample_msg_046 | msg_077 | notify | digest | ❌ |
| sample_msg_050 | msg_097 | digest | notify | ❌ |
| sample_msg_052 | msg_091 | mute | notify | ❌ |

## 3. Where we differ (action-level)

**75 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | event | A time-sensitive event or schedule update may require attention. |
| msg_007 | digest | notify | event | event | A time-sensitive event or schedule update may require attention. |
| msg_008 | digest | notify | promotion | event | A time-sensitive event or schedule update may require attention. |
| msg_009 | digest | notify | personal | event | A time-sensitive event or schedule update may require attention. |
| msg_010 | digest | notify | business_update | event | A time-sensitive event or schedule update may require attention. |
| msg_011 | mute | notify | greeting | event | A time-sensitive event or schedule update may require attention. |
| msg_012 | mute | notify | forward | event | A time-sensitive event or schedule update may require attention. |
| msg_014 | mute | digest | promotion | promotion | Promotional content can wait for a digest. |
| msg_016 | mute | notify | scam | event | A time-sensitive event or schedule update may require attention. |
| msg_017 | digest | notify | personal | event | A time-sensitive event or schedule update may require attention. |
| msg_018 | mute | notify | forward | event | A time-sensitive event or schedule update may require attention. |
| msg_019 | mute | notify | spam | event | A time-sensitive event or schedule update may require attention. |
| msg_020 | mute | notify | scam | event | A time-sensitive event or schedule update may require attention. |
| msg_022 | digest | notify | personal | payment | A payment-related update may require timely attention. |
| msg_023 | digest | mute | business_update | scam | Suspicious or unsafe language was detected. |
| msg_024 | mute | digest | promotion | promotion | Promotional content can wait for a digest. |
| msg_027 | digest | notify | promotion | event | A time-sensitive event or schedule update may require attention. |
| msg_028 | mute | digest | promotion | promotion | Promotional content can wait for a digest. |
| msg_029 | mute | notify | forward | event | A time-sensitive event or schedule update may require attention. |
| msg_030 | mute | notify | forward | event | A time-sensitive event or schedule update may require attention. |

…and 55 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.723** (305 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 58.3% (14/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.708**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 4/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 0.0% of matched rows
- Confidence: mean 0.833, range 0.78–0.92

- Sample reason: `Suspicious or unsafe language was detected.`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
