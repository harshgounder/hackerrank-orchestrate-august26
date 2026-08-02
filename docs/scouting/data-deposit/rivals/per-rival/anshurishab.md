# Rival Report — anshurishab

**Source:** `my-reseach/rivalprojectsandothersuchdata/anshurishab.zip`
**Output found at:** `anshurishab/Hackerrank-orchestrate-august26-main/dataset/output.csv`
**Rows in output:** 5 · **Matched to our 110:** 5/110
**Approach (fingerprint):** hybrid (LLM + rules) — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: True · sklearn/ML: False
**Main code files:** main.py, llm.py, data.py, media.py
**Main entry:** `Hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 20.0% (1/5) |
| Type agreement | 20.0% (1/5) |
| **Joint (action+type)** | **20.0% (1/5)** |
| Evidence used | 80.0% (4/5) |
| Mean confidence | 0.956 |
| Confidence range | 0.92–0.99 |
| Our action mix | notify 2 · digest 2 · mute 1 |
| Rival action mix | notify 2 · digest 0 · mute 3 |
| Rival type labels | scam:2, payment:1, forward:1, personal:1 |

## 2. Gold-reference (unique twins)

**1/1 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**109 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | NO RIVAL ROW | notify |  | urgent |  |
| msg_002 | NO RIVAL ROW | notify |  | personal |  |
| msg_003 | NO RIVAL ROW | notify |  | business_update |  |
| msg_004 | NO RIVAL ROW | notify |  | event |  |
| msg_005 | NO RIVAL ROW | digest |  | promotion |  |
| msg_006 | NO RIVAL ROW | notify |  | urgent |  |
| msg_007 | NO RIVAL ROW | digest |  | event |  |
| msg_008 | NO RIVAL ROW | digest |  | promotion |  |
| msg_009 | NO RIVAL ROW | digest |  | personal |  |
| msg_010 | NO RIVAL ROW | digest |  | business_update |  |
| msg_011 | NO RIVAL ROW | mute |  | greeting |  |
| msg_012 | NO RIVAL ROW | mute |  | forward |  |
| msg_013 | NO RIVAL ROW | digest |  | promotion |  |
| msg_014 | NO RIVAL ROW | mute |  | promotion |  |
| msg_015 | NO RIVAL ROW | mute |  | scam |  |
| msg_016 | NO RIVAL ROW | mute |  | scam |  |
| msg_017 | NO RIVAL ROW | digest |  | personal |  |
| msg_018 | NO RIVAL ROW | mute |  | forward |  |
| msg_019 | NO RIVAL ROW | mute |  | spam |  |
| msg_020 | NO RIVAL ROW | mute |  | scam |  |

…and 89 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.480** (26 severity points / 5 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/1) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 5/5 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 80.0% of matched rows
- Confidence: mean 0.956, range 0.92–0.99

- Sample reason: `user previously opened and replied to a similar banking update and is not in DND window`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Has prompt-injection defense
- ✅ Handles media (images/voice)
