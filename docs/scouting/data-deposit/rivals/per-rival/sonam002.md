# Rival Report — sonam002

**Source:** `my-reseach/rivalprojectsandothersuchdata/sonam002.zip`
**Output found at:** `sonam002/hackerrank-orchestrate-august26-master/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: False · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, utils.py, scoring.py, explore.py
**Main entry:** `hackerrank-orchestrate-august26-master/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 47.3% (52/110) |
| Type agreement | 28.2% (31/110) |
| **Joint (action+type)** | **20.0% (22/110)** |
| Evidence used | 38.2% (42/110) |
| Mean confidence | 0.813 |
| Confidence range | 0.50–0.99 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 65 · digest 10 · mute 35 |
| Rival type labels | event:37, personal:20, urgent:17, scam:9, greeting:8, forward:7, spam:5, payment:4 |

## 2. Gold-reference (unique twins)

**3/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | notify | ❌ |
| sample_msg_011 | msg_010 | digest | notify | ❌ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | notify | ❌ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**58 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | event | An event or schedule update that is useful but not necessarily immedia |
| msg_007 | digest | notify | event | personal | General conversation that is likely worth showing now. |
| msg_008 | digest | notify | promotion | urgent | Urgent or time-sensitive content. |
| msg_010 | digest | notify | business_update | greeting | A greeting or friendly note that can be read later. |
| msg_013 | digest | notify | promotion | event | An event or schedule update that is useful but not necessarily immedia |
| msg_015 | mute | notify | scam | urgent | Urgent or time-sensitive content. |
| msg_017 | digest | notify | personal | event | An event or schedule update that is useful but not necessarily immedia |
| msg_020 | mute | notify | scam | event | An event or schedule update that is useful but not necessarily immedia |
| msg_022 | digest | notify | personal | event | An event or schedule update that is useful but not necessarily immedia |
| msg_023 | digest | notify | business_update | payment | Payment, banking, or verification content that should be handled caref |
| msg_027 | digest | notify | promotion | promotion | Promotional content that can be batched later. |
| msg_029 | mute | digest | forward | event | An event or schedule update that is useful but not necessarily immedia |
| msg_033 | digest | notify | greeting | greeting | A greeting or friendly note that can be read later. |
| msg_035 | digest | mute | business_update | business_update | Similar messages were previously reported. |
| msg_037 | digest | notify | personal | personal | General conversation that is likely worth showing now. |
| msg_040 | notify | mute | personal | forward | A frequently forwarded message that is likely low-value noise. |
| msg_041 | digest | notify | unknown | event | An event or schedule update that is useful but not necessarily immedia |
| msg_043 | notify | mute | urgent | forward | A frequently forwarded message that is likely low-value noise. |
| msg_044 | mute | notify | scam | event | An event or schedule update that is useful but not necessarily immedia |
| msg_045 | digest | notify | personal | personal | General conversation that is likely worth showing now. |

…and 38 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.755** (270 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 54.2% (13/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.729**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 12/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 20 rows
- Evidence column populated: 38.2% of matched rows
- Confidence: mean 0.813, range 0.50–0.99

- Sample reason: `Payment, banking, or verification content that should be handled carefully.`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
