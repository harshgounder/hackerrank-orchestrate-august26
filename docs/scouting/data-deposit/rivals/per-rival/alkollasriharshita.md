# Rival Report — alkollasriharshita

**Source:** `my-reseach/rivalprojectsandothersuchdata/alkollasriharshita.zip`
**Output found at:** `alkollasriharshita/hackerrank-message-notification-router-main/code/output/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, loader.py, reasoner.py, retriever.py
**Main entry:** `hackerrank-message-notification-router-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 37.3% (41/110) |
| Type agreement | 20.9% (23/110) |
| **Joint (action+type)** | **6.4% (7/110)** |
| Evidence used | 92.7% (102/110) |
| Mean confidence | 0.741 |
| Confidence range | 0.56–0.95 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 62 · digest 31 · mute 17 |
| Rival type labels | unknown:27, promotion:20, urgent:17, spam:17, personal:16, business_update:6, scam:4, payment:2 |

## 2. Gold-reference (unique twins)

**2/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | notify | ❌ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | digest | ❌ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | notify | ❌ |
| sample_msg_052 | msg_091 | mute | notify | ❌ |

## 3. Where we differ (action-level)

**69 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_003 | notify | digest | business_update | promotion | User opted out of promotions from 'business_001' on nan. |
| msg_004 | notify | digest | event | promotion | User opted out of promotions from 'business_004' on nan. |
| msg_005 | digest | notify | promotion | urgent | No suppression rules matched. Delivering notification. |
| msg_007 | digest | notify | event | unknown | No suppression rules matched. Delivering notification. |
| msg_008 | digest | notify | promotion | business_update | No suppression rules matched. Delivering notification. |
| msg_013 | digest | notify | promotion | urgent | No suppression rules matched. Delivering notification. |
| msg_014 | mute | digest | promotion | promotion | User opted out of promotions from 'business_094' on 2026-07-17 23:55. |
| msg_015 | mute | notify | scam | unknown | No suppression rules matched. Delivering notification. |
| msg_016 | mute | digest | scam | scam | Medium scam risk (score=0.40). Holding for digest. Rules: urgent_money |
| msg_019 | mute | digest | spam | promotion | No prior interaction history with 'business_062'. Routing to digest to |
| msg_020 | mute | notify | scam | urgent | No suppression rules matched. Delivering notification. |
| msg_022 | digest | notify | personal | urgent | No suppression rules matched. Delivering notification. |
| msg_023 | digest | notify | business_update | payment | Verified bank business (HDFC Bank) with matching domain and active use |
| msg_024 | mute | digest | promotion | promotion | User opted out of promotions from 'business_003' on 2026-07-17 23:55. |
| msg_026 | mute | digest | scam | scam | Medium scam risk (score=0.40). Holding for digest. Rules: fake_payment |
| msg_027 | digest | notify | promotion | business_update | No suppression rules matched. Delivering notification. |
| msg_028 | mute | digest | promotion | promotion | User opted out of promotions from 'business_092' on 2026-07-17 23:55. |
| msg_030 | mute | digest | forward | unknown | User has muted group 'group_005'. Delivering silently. |
| msg_032 | digest | notify | personal | unknown | No suppression rules matched. Delivering notification. |
| msg_033 | digest | notify | greeting | urgent | No suppression rules matched. Delivering notification. |

…and 49 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.735** (291 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 54.2% (13/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.729**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 39/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 92.7% of matched rows
- Confidence: mean 0.741, range 0.56–0.95

- Sample reason: `Verified bank business (HDFC Bank) with matching domain and active user relationship (active_bank_account).`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
