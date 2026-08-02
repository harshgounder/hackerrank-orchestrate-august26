# Rival Report — raashikumar

**Source:** `my-reseach/rivalprojectsandothersuchdata/raashikumar.zip`
**Output found at:** `raashikumar/hackerrank_orchestrate_august26-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** rules/heuristic — LLM: False · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, router.py, retriever.py, extractor.py
**Main entry:** `hackerrank_orchestrate_august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 50.0% (55/110) |
| Type agreement | 27.3% (30/110) |
| **Joint (action+type)** | **25.5% (28/110)** |
| Evidence used | 100.0% (110/110) |
| Mean confidence | 0.809 |
| Confidence range | 0.78–0.91 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 16 · digest 78 · mute 16 |
| Rival type labels | event:58, business_update:15, personal:14, scam:8, promotion:7, urgent:4, spam:3, forward:1 |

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

**55 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_006 | notify | digest | urgent | event | Routine message evaluated using user preferences and engagement histor |
| msg_011 | mute | digest | greeting | event | Routine message evaluated using user preferences and engagement histor |
| msg_015 | mute | digest | scam | event | Routine message evaluated using user preferences and engagement histor |
| msg_016 | mute | digest | scam | event | Routine message evaluated using user preferences and engagement histor |
| msg_018 | mute | digest | forward | event | Routine message evaluated using user preferences and engagement histor |
| msg_020 | mute | notify | scam | event | Routine message evaluated using user preferences and engagement histor |
| msg_021 | notify | digest | urgent | event | Routine message evaluated using user preferences and engagement histor |
| msg_024 | mute | digest | promotion | business_update | Routine message evaluated using user preferences and engagement histor |
| msg_026 | mute | digest | scam | business_update | Routine message evaluated using user preferences and engagement histor |
| msg_028 | mute | digest | promotion | business_update | Routine message evaluated using user preferences and engagement histor |
| msg_029 | mute | digest | forward | promotion | The message matches the user's known interests but is still low priori |
| msg_031 | notify | digest | urgent | event | Routine message evaluated using user preferences and engagement histor |
| msg_033 | digest | notify | greeting | event | Routine message evaluated using user preferences and engagement histor |
| msg_034 | mute | notify | greeting | event | Routine message evaluated using user preferences and engagement histor |
| msg_038 | mute | notify | forward | event | Routine message evaluated using user preferences and engagement histor |
| msg_039 | notify | digest | urgent | event | Routine message evaluated using user preferences and engagement histor |
| msg_040 | notify | digest | personal | event | Routine message evaluated using user preferences and engagement histor |
| msg_041 | digest | mute | unknown | scam | Unverified sender domain or suspicious security claim from business ac |
| msg_042 | notify | digest | urgent | event | Routine message evaluated using user preferences and engagement histor |
| msg_043 | notify | digest | urgent | event | Routine message evaluated using user preferences and engagement histor |

…and 35 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.892** (119 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 4.2% (1/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.979**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 15/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 80 rows
- Evidence column populated: 100.0% of matched rows
- Confidence: mean 0.809, range 0.78–0.91

- Sample reason: `Routine message evaluated using user preferences and engagement history.`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
- ⚠️ Reason strings look templated/generic — weak for the 'reason quality' judging axis
