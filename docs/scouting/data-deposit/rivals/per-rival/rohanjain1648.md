# Rival Report — rohanjain1648

**Source:** `my-reseach/rivalprojectsandothersuchdata/rohanjain1648.zip`
**Output found at:** `rohanjain1648/hackerrank_orchestrate_august-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: True · sklearn/ML: False
**Main code files:** main.py, prompts.py, main.py, data_models.py
**Main entry:** `hackerrank_orchestrate_august-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 59.1% (65/110) |
| Type agreement | 24.5% (27/110) |
| **Joint (action+type)** | **24.5% (27/110)** |
| Evidence used | 32.7% (36/110) |
| Mean confidence | 0.806 |
| Confidence range | 0.75–0.90 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 0 · digest 66 · mute 44 |
| Rival type labels | unknown:66, scam:28, forward:10, promotion:6 |

## 2. Gold-reference (unique twins)

**5/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | digest | ✅ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | digest | ❌ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**45 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | notify | digest | urgent | unknown | Fallback routing due to processing error. |
| msg_002 | notify | digest | personal | unknown | Fallback routing due to processing error. |
| msg_003 | notify | digest | business_update | unknown | Fallback routing due to processing error. |
| msg_004 | notify | digest | event | unknown | Fallback routing due to processing error. |
| msg_006 | notify | digest | urgent | unknown | Fallback routing due to processing error. |
| msg_017 | digest | mute | personal | scam | scam (sender has history of reported messages) |
| msg_019 | mute | digest | spam | unknown | Fallback routing due to processing error. |
| msg_021 | notify | digest | urgent | unknown | Fallback routing due to processing error. |
| msg_025 | notify | digest | business_update | unknown | Fallback routing due to processing error. |
| msg_030 | mute | digest | forward | unknown | Fallback routing due to processing error. |
| msg_031 | notify | digest | urgent | unknown | Fallback routing due to processing error. |
| msg_036 | mute | digest | scam | unknown | Fallback routing due to processing error. |
| msg_039 | notify | digest | urgent | unknown | Fallback routing due to processing error. |
| msg_040 | notify | digest | personal | unknown | Fallback routing due to processing error. |
| msg_042 | notify | digest | urgent | unknown | Fallback routing due to processing error. |
| msg_043 | notify | mute | urgent | forward | forward (highly forwarded chain message) |
| msg_046 | mute | digest | scam | unknown | Fallback routing due to processing error. |
| msg_047 | notify | digest | urgent | unknown | Fallback routing due to processing error. |
| msg_048 | notify | mute | urgent | scam | scam (sender has history of reported messages) |
| msg_050 | mute | digest | spam | unknown | Fallback routing due to processing error. |

…and 25 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.930** (77 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 7/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 32.7% of matched rows
- Confidence: mean 0.806, range 0.75–0.90

- Sample reason: `Fallback routing due to processing error.`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Has prompt-injection defense
- ✅ Handles media (images/voice)
