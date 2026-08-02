# Rival Report — mohammadomar

**Source:** `my-reseach/rivalprojectsandothersuchdata/mohammadomar.zip`
**Output found at:** `mohammadomar/Message-Notification-Router-Hackerrank-main/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: False · multimodal: True · evidence retrieval: True · rules: True · injection defense: True · sklearn/ML: False
**Main code files:** main.py, router.py, solution.py, features.py
**Main entry:** `Message-Notification-Router-Hackerrank-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 64.5% (71/110) |
| Type agreement | 39.1% (43/110) |
| **Joint (action+type)** | **36.4% (40/110)** |
| Evidence used | 96.4% (106/110) |
| Mean confidence | 0.824 |
| Confidence range | 0.55–0.95 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 41 · digest 12 · mute 57 |
| Rival type labels | scam:24, urgent:21, spam:16, payment:12, personal:11, business_update:10, event:8, forward:6 |

## 2. Gold-reference (unique twins)

**3/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | mute | ❌ |
| sample_msg_011 | msg_010 | digest | notify | ❌ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | notify | ❌ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**39 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | urgent | Direct mention requiring attention |
| msg_007 | digest | notify | event | event | Time-sensitive update from important group |
| msg_008 | digest | notify | promotion | business_update | Verified business update matching user history |
| msg_009 | digest | mute | personal | promotion | Message from muted group without direct mention |
| msg_010 | digest | notify | business_update | payment | Payment update from trusted business |
| msg_013 | digest | mute | promotion | payment | Repeated message type ignored 4 times before |
| msg_017 | digest | mute | personal | payment | Message from muted group without direct mention |
| msg_022 | digest | notify | personal | payment | Payment reminder from admin in important group |
| msg_023 | digest | notify | business_update | payment | Payment update from trusted business |
| msg_027 | digest | mute | promotion | spam | Classified as spam - muted for safety |
| msg_032 | digest | notify | personal | urgent | Urgent content for highly engaged user |
| msg_033 | digest | notify | greeting | urgent | Urgent keyword with emphasis |
| msg_035 | digest | notify | business_update | payment | Payment update from trusted business |
| msg_040 | notify | mute | personal | spam | Multiple spam indicators (4 spam keywords) |
| msg_041 | digest | mute | unknown | business_update | Repeated message type ignored 8 times before |
| msg_042 | notify | mute | urgent | scam | Classified as scam - muted for safety |
| msg_045 | digest | notify | personal | urgent | Urgent content for highly engaged user |
| msg_048 | notify | mute | urgent | scam | Classified as scam - muted for safety |
| msg_049 | digest | notify | promotion | business_update | Verified business update matching user history |
| msg_053 | mute | notify | forward | urgent | Direct mention requiring attention |

…and 19 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.890** (121 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 39/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 96.4% of matched rows
- Confidence: mean 0.824, range 0.55–0.95

- Sample reason: `Payment update from trusted business`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Has prompt-injection defense
- ✅ Handles media (images/voice)
