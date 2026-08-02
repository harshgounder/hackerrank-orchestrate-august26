# Rival Report — 16A9DAzip

**Source:** `my-reseach/rivalprojectsandothersuchdata/16A9DAzip.zip`
**Output found at:** `16A9DAzip/whatsapp-notification-router-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** LLM-API — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** llm.py, main.py, utils.py, rules.py
**Main entry:** `whatsapp-notification-router-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 67.3% (74/110) |
| Type agreement | 47.3% (52/110) |
| **Joint (action+type)** | **43.6% (48/110)** |
| Evidence used | 100.0% (110/110) |
| Mean confidence | 0.693 |
| Confidence range | 0.46–0.98 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 39 · digest 23 · mute 48 |
| Rival type labels | scam:27, urgent:22, promotion:15, business_update:14, personal:9, event:6, greeting:5, spam:5 |

## 2. Gold-reference (unique twins)

**5/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | digest | ✅ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | digest | ❌ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**36 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | urgent | Time-sensitive pickup request |
| msg_009 | digest | mute | personal | greeting | User has muted this group |
| msg_013 | digest | mute | promotion | promotion | Message appears to be a repetitive sales pitch. |
| msg_017 | digest | mute | personal | scam | Message contains high-risk phishing language ("clearance amount"). |
| msg_023 | digest | notify | business_update | payment | Verified business sending a payment update |
| msg_029 | mute | digest | forward | promotion | Message is a repeated sales post in a marketplace group. |
| msg_037 | digest | notify | personal | urgent | Message indicates a time-sensitive issue with the water tank. |
| msg_040 | notify | mute | personal | spam | User has muted this group and message appears spammy. |
| msg_043 | notify | digest | urgent | forward | Heavily forwarded chain message with no urgent or personalized content |
| msg_045 | digest | notify | personal | urgent | Time-sensitive delivery confirmation required |
| msg_048 | notify | mute | urgent | scam | Message contains high-risk phishing language ("clearance amount"). |
| msg_049 | digest | notify | promotion | urgent | Time-sensitive return pickup today |
| msg_050 | mute | notify | spam | event | Health update is personally relevant |
| msg_053 | mute | digest | forward | business_update | Message is relevant to the group topic but not urgent. |
| msg_054 | mute | digest | scam | business_update | Message is a routine business update with a clear call to action, but  |
| msg_055 | digest | notify | personal | urgent | Message requests urgent call |
| msg_059 | digest | mute | personal | scam | Asks for sensitive info |
| msg_060 | mute | notify | scam | urgent | Time-sensitive internship approval deadline |
| msg_062 | notify | digest | urgent | business_update | Message is a routine fire alarm test notice, and the user is within qu |
| msg_063 | digest | mute | personal | scam | Similar messages from same sender were previously reported. |

…and 16 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.894** (117 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 12.5% (3/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.938**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 83/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 10 rows
- Evidence column populated: 100.0% of matched rows
- Confidence: mean 0.693, range 0.46–0.98

- Sample reason: `Verified business sending a payment update`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Handles media (images/voice)
