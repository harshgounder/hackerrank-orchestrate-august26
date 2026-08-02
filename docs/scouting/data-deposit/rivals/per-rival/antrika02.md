# Rival Report — antrika02

**Source:** `my-reseach/rivalprojectsandothersuchdata/antrika02.zip`
**Output found at:** `antrika02/hackerrank-orchestrate-ai-router-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: False · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, config.py, constants.py, explore_data.py
**Main entry:** `hackerrank-orchestrate-ai-router-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 56.4% (62/110) |
| Type agreement | 40.0% (44/110) |
| **Joint (action+type)** | **38.2% (42/110)** |
| Evidence used | 100.0% (110/110) |
| Mean confidence | 0.512 |
| Confidence range | 0.05–0.99 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 44 · digest 12 · mute 54 |
| Rival type labels | urgent:35, scam:32, forward:18, business_update:12, promotion:6, event:4, personal:3 |

## 2. Gold-reference (unique twins)

**5/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | digest | ✅ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | notify | ❌ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**48 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_004 | notify | mute | event | scam | Message requests sensitive verification through a suspicious flow. |
| msg_005 | digest | notify | promotion | urgent | Direct time-sensitive request requiring immediate attention. |
| msg_008 | digest | notify | promotion | business_update | Verified business sent a legitimate account update. |
| msg_009 | digest | notify | personal | urgent | Direct time-sensitive request requiring immediate attention. |
| msg_013 | digest | notify | promotion | urgent | Direct time-sensitive request requiring immediate attention. |
| msg_014 | mute | notify | promotion | business_update | Verified business sent a legitimate account update. |
| msg_017 | digest | notify | personal | urgent | Direct time-sensitive request requiring immediate attention. |
| msg_021 | notify | mute | urgent | forward | Repeated forwarded content similar to previous messages. |
| msg_022 | digest | notify | personal | urgent | Direct time-sensitive request requiring immediate attention. |
| msg_023 | digest | notify | business_update | business_update | Verified business sent a legitimate account update. |
| msg_030 | mute | notify | forward | urgent | Direct time-sensitive request requiring immediate attention. |
| msg_032 | digest | mute | personal | forward | Repeated forwarded content similar to previous messages. |
| msg_033 | digest | mute | greeting | forward | Repeated forwarded content similar to previous messages. |
| msg_037 | digest | notify | personal | urgent | Direct time-sensitive request requiring immediate attention. |
| msg_040 | notify | mute | personal | forward | Repeated forwarded content similar to previous messages. |
| msg_041 | digest | mute | unknown | forward | Repeated forwarded content similar to previous messages. |
| msg_043 | notify | mute | urgent | forward | Repeated forwarded content similar to previous messages. |
| msg_045 | digest | mute | personal | business_update | Business update appears legitimate. |
| msg_049 | digest | mute | promotion | forward | Repeated forwarded content similar to previous messages. |
| msg_053 | mute | notify | forward | event | Upcoming event or schedule change may affect the user. |

…and 28 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.847** (168 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 12.5% (3/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.938**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 9/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 100.0% of matched rows
- Confidence: mean 0.512, range 0.05–0.99

- Sample reason: `Verified business sent a legitimate account update.`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Handles media (images/voice)
