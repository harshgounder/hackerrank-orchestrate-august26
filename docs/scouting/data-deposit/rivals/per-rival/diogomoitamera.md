# Rival Report — diogomoitamera

**Source:** `my-reseach/rivalprojectsandothersuchdata/diogomoitamera.zip`
**Output found at:** `diogomoitamera/diogo-hackerrank-orchestrate-august26-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: True
**Main code files:** main.py, router.py, classifier.py, train_ml_model.py
**Main entry:** `diogo-hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 62.7% (69/110) |
| Type agreement | 39.1% (43/110) |
| **Joint (action+type)** | **29.1% (32/110)** |
| Evidence used | 70.0% (77/110) |
| Mean confidence | 0.746 |
| Confidence range | 0.37–1.00 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 26 · digest 47 · mute 37 |
| Rival type labels | personal:25, urgent:24, promotion:18, spam:16, forward:10, event:7, greeting:4, business_update:3 |

## 2. Gold-reference (unique twins)

**5/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | digest | ✅ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | digest | ❌ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**41 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_006 | notify | digest | urgent | personal | Routine group chat message aggregated for scheduled digest delivery. |
| msg_014 | mute | digest | promotion | promotion | Promotional offer saved for scheduled digest summary. |
| msg_015 | mute | digest | scam | urgent | Routine group chat message aggregated for scheduled digest delivery. |
| msg_019 | mute | digest | spam | spam | Standard message saved for scheduled notification digest. |
| msg_021 | notify | digest | urgent | urgent | Routine group chat message aggregated for scheduled digest delivery. |
| msg_026 | mute | digest | scam | spam | Standard message saved for scheduled notification digest. |
| msg_031 | notify | digest | urgent | personal | Scheduled calendar event or meeting invitation aggregated for digest. |
| msg_037 | digest | notify | personal | greeting | High priority direct notification. |
| msg_040 | notify | mute | personal | promotion | Message from an explicitly muted group according to user preferences. |
| msg_042 | notify | digest | urgent | urgent | Routine group chat message aggregated for scheduled digest delivery. |
| msg_043 | notify | mute | urgent | forward | Broadcast chain message forwarded 11 times. |
| msg_046 | mute | digest | scam | urgent | Routine group chat message aggregated for scheduled digest delivery. |
| msg_047 | notify | digest | urgent | personal | Routine group chat message aggregated for scheduled digest delivery. |
| msg_048 | notify | mute | urgent | urgent | Suppressed as low-value or promotional notification. |
| msg_049 | digest | notify | promotion | spam | High priority direct notification. |
| msg_050 | mute | notify | spam | event | Health or medical appointment notification. |
| msg_054 | mute | digest | scam | personal | Routine group chat message aggregated for scheduled digest delivery. |
| msg_059 | digest | notify | personal | personal | High priority direct notification. |
| msg_060 | mute | digest | scam | personal | Routine group chat message aggregated for scheduled digest delivery. |
| msg_062 | notify | mute | urgent | promotion | Broadcast chain message forwarded 7 times. |

…and 21 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.854** (161 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 20.8% (5/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.896**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 25/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 31 rows
- Evidence column populated: 70.0% of matched rows
- Confidence: mean 0.746, range 0.37–1.00

- Sample reason: `Standard message saved for scheduled notification digest.`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
