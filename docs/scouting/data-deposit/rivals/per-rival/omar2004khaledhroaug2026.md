# Rival Report — omar2004khaledhroaug2026

**Source:** `my-reseach/rivalprojectsandothersuchdata/omar2004khaledhroaug2026.zip`
**Output found at:** `omar2004khaledhroaug2026/hackerrank-orchestrate-august26-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: True
**Main code files:** setup.py, ocr.py, main.py, utils.py
**Main entry:** `hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 48.2% (53/110) |
| Type agreement | 35.5% (39/110) |
| **Joint (action+type)** | **26.4% (29/110)** |
| Evidence used | 91.8% (101/110) |
| Mean confidence | 0.598 |
| Confidence range | 0.40–0.95 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 12 · digest 70 · mute 28 |
| Rival type labels | event:40, scam:16, personal:16, business_update:13, promotion:13, urgent:7, greeting:3, payment:2 |

## 2. Gold-reference (unique twins)

**3/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | notify | ❌ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | digest | ❌ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | digest | ❌ |

## 3. Where we differ (action-level)

**57 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | notify | digest | urgent | event | Weighted multimodal evidence favors a digest decision. Urgency=0.00, s |
| msg_002 | notify | digest | personal | event | R43: Scheduled event or meeting notice. |
| msg_004 | notify | digest | event | event | R50: Verified healthcare business — routed by category. |
| msg_006 | notify | digest | urgent | event | Weighted multimodal evidence favors a digest decision. Urgency=0.00, s |
| msg_011 | mute | digest | greeting | greeting | Casual greeting pattern with low urgency and low risk. |
| msg_012 | mute | digest | forward | event | Weighted multimodal evidence favors a digest decision. Urgency=0.00, s |
| msg_013 | digest | mute | promotion | promotion | Promotion-like signal is present but the message is not urgent and the |
| msg_015 | mute | digest | scam | event | Weighted multimodal evidence favors a digest decision. Urgency=0.00, s |
| msg_016 | mute | digest | scam | event | Weighted multimodal evidence favors a digest decision. Urgency=0.20, s |
| msg_017 | digest | mute | personal | promotion | Promotion-like signal is present but the message is not urgent and the |
| msg_018 | mute | digest | forward | event | Weighted multimodal evidence favors a digest decision. Urgency=0.00, s |
| msg_020 | mute | digest | scam | event | Weighted multimodal evidence favors a digest decision. Urgency=0.20, s |
| msg_021 | notify | mute | urgent | scam | R11: Known bad entity (0 reports) with suspicious payment/security lin |
| msg_022 | digest | mute | personal | scam | R11: Known bad entity (0 reports) with suspicious payment/security lin |
| msg_026 | mute | digest | scam | business_update | Weighted multimodal evidence favors a digest decision. Urgency=0.00, s |
| msg_027 | digest | notify | promotion | business_update | R41: Verified business Thrillophilia — active delivery/order update. |
| msg_029 | mute | digest | forward | event | Weighted multimodal evidence favors a digest decision. Urgency=0.00, s |
| msg_030 | mute | digest | forward | event | Weighted multimodal evidence favors a digest decision. Urgency=0.00, s |
| msg_031 | notify | digest | urgent | event | R43: Scheduled event or meeting notice. |
| msg_033 | digest | notify | greeting | urgent | R04: Urgent family emergency communication. |

…and 37 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.889** (122 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 62/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 91.8% of matched rows
- Confidence: mean 0.598, range 0.40–0.95

- Sample reason: `R50: Verified bank business — routed by category.`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
