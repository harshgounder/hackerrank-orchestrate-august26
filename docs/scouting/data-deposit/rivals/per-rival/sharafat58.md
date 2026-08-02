# Rival Report — sharafat58

**Source:** `my-reseach/rivalprojectsandothersuchdata/sharafat58.zip`
**Output found at:** `sharafat58/orchestrate-message-router-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, router.py, data_loader.py, context_builder.py
**Main entry:** `orchestrate-message-router-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 70.9% (78/110) |
| Type agreement | 50.0% (55/110) |
| **Joint (action+type)** | **46.4% (51/110)** |
| Evidence used | 94.5% (104/110) |
| Mean confidence | 0.929 |
| Confidence range | 0.80–1.00 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 20 · digest 38 · mute 52 |
| Rival type labels | scam:32, promotion:15, personal:13, urgent:12, business_update:12, event:10, greeting:8, forward:3 |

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

**32 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_003 | notify | digest | business_update | business_update | Verified business sending order update matching user's recent activity |
| msg_004 | notify | digest | event | business_update | Verified business with matching domain sending a routine update |
| msg_005 | digest | notify | promotion | personal | Direct mention of the user in a group conversation |
| msg_006 | notify | digest | urgent | event | Group admin sent a non-urgent update in a society group |
| msg_009 | digest | mute | personal | greeting | User has muted, dismissed, or opted out of this sender's messages. |
| msg_013 | digest | mute | promotion | promotion | User has muted, dismissed, or opted out of this sender's messages. |
| msg_017 | digest | mute | personal | scam | Sender's domain mismatch and urgent payment request |
| msg_021 | notify | digest | urgent | business_update | Verified group admin sending a legitimate business update |
| msg_022 | digest | mute | personal | scam | Unverified sender asks for payment verification with a link, indicatin |
| msg_025 | notify | digest | business_update | business_update | Verified business with matching domain sending order update |
| msg_029 | mute | digest | forward | promotion | Promotion from a familiar sender in a marketplace group |
| msg_037 | digest | notify | personal | urgent | trusted group admin sending a time-sensitive update |
| msg_040 | notify | mute | personal | forward | High forwarded_count chain message from a muted group |
| msg_041 | digest | mute | unknown | scam | Domain mismatch between sender's domain and official domain |
| msg_048 | notify | mute | urgent | scam | Admin notice with urgent payment demand from an unverified sender |
| msg_050 | mute | digest | spam | business_update | Verified business with matching domain sending a legitimate update |
| msg_053 | mute | digest | forward | promotion | investment tips from a trusted group admin |
| msg_055 | digest | notify | personal | urgent | Direct urgent request from a group member |
| msg_059 | digest | mute | personal | scam | Domain mismatch and urgent payment request from unverified sender |
| msg_060 | mute | notify | scam | event | Trusted group admin sending a time-sensitive update |

…and 12 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.925** (82 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 4.2% (1/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.979**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 92/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 3 rows
- Evidence column populated: 94.5% of matched rows
- Confidence: mean 0.929, range 0.80–1.00

- Sample reason: `Verified business account update from an active bank account`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Handles media (images/voice)
