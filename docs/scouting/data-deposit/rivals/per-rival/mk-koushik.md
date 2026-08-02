# Rival Report — mk-koushik

**Source:** `my-reseach/rivalprojectsandothersuchdata/mk-koushik.zip`
**Output found at:** `mk-koushik/hackerrank-orchestrate-august26-main/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: False · injection defense: False · sklearn/ML: False
**Main code files:** run.py, rules.py, main.py, scorer.py
**Main entry:** `hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 72.7% (80/110) |
| Type agreement | 53.6% (59/110) |
| **Joint (action+type)** | **48.2% (53/110)** |
| Evidence used | 94.5% (104/110) |
| Mean confidence | 0.858 |
| Confidence range | 0.78–0.94 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 22 · digest 38 · mute 50 |
| Rival type labels | personal:34, scam:14, promotion:13, business_update:11, greeting:11, urgent:7, spam:7, event:6 |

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

**30 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | mute | promotion | promotion | Similar historical messages were ignored, dismissed, or muted by this  |
| msg_006 | notify | digest | urgent | personal | The group message is safe but does not require immediate notification. |
| msg_013 | digest | mute | promotion | promotion | Similar historical messages were ignored, dismissed, or muted by this  |
| msg_016 | mute | digest | scam | personal | The group message is safe but does not require immediate notification. |
| msg_020 | mute | digest | scam | personal | The group message is safe but does not require immediate notification. |
| msg_021 | notify | digest | urgent | personal | The message is safe casual chat with no urgent action required. |
| msg_032 | digest | notify | personal | urgent | The message is from a work context and contains a direct deadline or m |
| msg_033 | digest | notify | greeting | personal | The sender directly asks this user for a response or action. |
| msg_040 | notify | mute | personal | greeting | The sender has a pattern of repeated forwards or greetings that the us |
| msg_042 | notify | digest | urgent | personal | The group message is safe but does not require immediate notification. |
| msg_043 | notify | mute | urgent | forward | The sender has a pattern of repeated forwards or greetings that the us |
| msg_047 | notify | digest | urgent | personal | The group message is safe but does not require immediate notification. |
| msg_048 | notify | mute | urgent | scam | The message uses fake support language and account-blocking pressure t |
| msg_049 | digest | notify | promotion | business_update | A verified travel or ride service is sending a time-sensitive update. |
| msg_054 | mute | digest | scam | personal | The group message is safe but does not require immediate notification. |
| msg_055 | digest | notify | personal | personal | The sender directly asks this user for a response or action. |
| msg_060 | mute | notify | scam | event | A school admin sent a same-day operational update that the user is lik |
| msg_062 | notify | mute | urgent | greeting | The sender has a pattern of repeated forwards or greetings that the us |
| msg_064 | mute | digest | scam | personal | The group message is safe but does not require immediate notification. |
| msg_065 | digest | mute | promotion | promotion | The user has opted out of or repeatedly dismissed similar marketing me |

…and 10 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.910** (99 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 4.2% (1/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.979**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 25/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 94.5% of matched rows
- Confidence: mean 0.858, range 0.78–0.94

- Sample reason: `A business account message with standard priority.`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Handles media (images/voice)
