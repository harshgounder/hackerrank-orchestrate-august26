# Rival Report — deepmajumdar2516

**Source:** `my-reseach/rivalprojectsandothersuchdata/deepmajumdar2516.zip`
**Output found at:** `deepmajumdar2516/1hackerrank-orchestrate-august26-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: False · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: True
**Main code files:** main.py, __init__.py, loader.py, test_pipeline.py
**Main entry:** `1hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 42.7% (47/110) |
| Type agreement | 18.2% (20/110) |
| **Joint (action+type)** | **16.4% (18/110)** |
| Evidence used | 100.0% (110/110) |
| Mean confidence | 0.784 |
| Confidence range | 0.56–0.99 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 63 · digest 17 · mute 30 |
| Rival type labels | event:38, payment:27, scam:23, urgent:12, promotion:6, personal:3, business_update:1 |

## 2. Gold-reference (unique twins)

**4/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | mute | ❌ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | notify | ❌ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**63 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_003 | notify | mute | business_update | scam | the user's mute tendency is high and phishing indicators were detected |
| msg_005 | digest | notify | promotion | payment | banking or payment terms were detected and the sender is a frequent co |
| msg_008 | digest | mute | promotion | scam | the user's mute tendency is high and phishing indicators were detected |
| msg_011 | mute | digest | greeting | event | Send this event update to the digest because announcement wording was  |
| msg_012 | mute | notify | forward | urgent | family-urgency terms were detected and the group is important to this  |
| msg_013 | digest | mute | promotion | payment | This payment-related message should be muted because the user's mute t |
| msg_017 | digest | notify | personal | payment | Notify now: banking or payment terms were detected and the group is im |
| msg_018 | mute | notify | forward | event | announcement wording was detected and the group is important to this u |
| msg_019 | mute | notify | spam | payment | Notify now: banking or payment terms were detected and the user has st |
| msg_020 | mute | notify | scam | payment | Notify now: banking or payment terms were detected and the group is im |
| msg_022 | digest | notify | personal | payment | banking or payment terms were detected and the group is important to t |
| msg_023 | digest | notify | business_update | payment | banking or payment terms were detected and there is prior interaction  |
| msg_025 | notify | mute | business_update | scam | This potential scam should be muted because the user's mute tendency i |
| msg_027 | digest | mute | promotion | scam | This potential scam should be muted because the user's mute tendency i |
| msg_029 | mute | notify | forward | urgent | An alert is appropriate for this urgent message because family-urgency |
| msg_030 | mute | notify | forward | urgent | Notify now: family-urgency terms were detected and the sender is a fre |
| msg_032 | digest | notify | personal | urgent | An alert is appropriate for this urgent message because family-urgency |
| msg_033 | digest | notify | greeting | promotion | Notify now: emergency keywords were detected and the sender is a frequ |
| msg_036 | mute | notify | scam | event | Notify now: workplace-related details were detected and the user has s |
| msg_037 | digest | notify | personal | event | An alert is appropriate for this event update because announcement wor |

…and 43 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.758** (266 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 45.8% (11/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.771**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 51/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 100.0% of matched rows
- Confidence: mean 0.784, range 0.56–0.99

- Sample reason: `banking or payment terms were detected and there is prior interaction with this business support an immediate notificati`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
