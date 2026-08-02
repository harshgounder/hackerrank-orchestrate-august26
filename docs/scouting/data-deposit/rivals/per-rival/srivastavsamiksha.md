# Rival Report — srivastavsamiksha

**Source:** `my-reseach/rivalprojectsandothersuchdata/srivastavsamiksha.zip`
**Output found at:** `srivastavsamiksha/hackerrank-orchestrate-august26-whatsapp-notification-router-main/dataset/output.csv`
**Rows in output:** 10 · **Matched to our 110:** 10/110
**Approach (fingerprint):** no main file — LLM: True · multimodal: True · evidence retrieval: True · rules: False · injection defense: False · sklearn/ML: False

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 40.0% (4/10) |
| Type agreement | 10.0% (1/10) |
| **Joint (action+type)** | **10.0% (1/10)** |
| Evidence used | 0.0% (0/10) |
| Mean confidence | 0.300 |
| Confidence range | 0.30–0.30 |
| Our action mix | notify 3 · digest 4 · mute 3 |
| Rival action mix | notify 0 · digest 10 · mute 0 |
| Rival type labels | unknown:10 |

## 2. Gold-reference (unique twins)

**0/1 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_052 | msg_091 | mute | digest | ❌ |

## 3. Where we differ (action-level)

**106 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | NO RIVAL ROW | notify |  | urgent |  |
| msg_002 | NO RIVAL ROW | notify |  | personal |  |
| msg_003 | NO RIVAL ROW | notify |  | business_update |  |
| msg_004 | NO RIVAL ROW | notify |  | event |  |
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
| msg_021 | NO RIVAL ROW | notify |  | urgent |  |

…and 86 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.900** (10 severity points / 10 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/2) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 4/10 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 0.0% of matched rows
- Confidence: mean 0.300, range 0.30–0.30

- Sample reason: `LLM call failed, defaulted to safe digest. (404 NOT_FOUND. {'error': {'code': 404, 'message': 'This model models/gemini-`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
