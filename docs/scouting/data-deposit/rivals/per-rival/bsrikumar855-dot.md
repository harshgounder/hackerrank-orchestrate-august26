# Rival Report — bsrikumar855-dot

**Source:** `my-reseach/rivalprojectsandothersuchdata/bsrikumar855-dot.zip`
**Output found at:** `bsrikumar855-dot/Hackerrank-Orchestrate-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, eval.py, media.py, ladder.py
**Main entry:** `Hackerrank-Orchestrate-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 68.2% (75/110) |
| Type agreement | 51.8% (57/110) |
| **Joint (action+type)** | **46.4% (51/110)** |
| Evidence used | 42.7% (47/110) |
| Mean confidence | 0.837 |
| Confidence range | 0.78–0.90 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 22 · digest 44 · mute 44 |
| Rival type labels | scam:21, personal:18, event:17, promotion:14, business_update:10, urgent:8, spam:7, forward:7 |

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

**35 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | notify | digest | urgent | personal | The sender is trusted, but the message has no urgent action or safety  |
| msg_005 | digest | notify | promotion | urgent | The sender directly asks this user for a response or action. |
| msg_006 | notify | digest | urgent | event | The message is useful group information, but it is not urgent enough t |
| msg_008 | digest | notify | promotion | personal | The sender directly asks this user for a response or action. |
| msg_009 | digest | mute | personal | spam | Similar historical messages were ignored, dismissed, or muted by this  |
| msg_016 | mute | digest | scam | event | The sender is unfamiliar, but the message does not show urgency, payme |
| msg_017 | digest | mute | personal | scam | The message offers loans, prizes, or refunds requiring an upfront paym |
| msg_018 | mute | digest | forward | promotion | The sender is unfamiliar, but the message does not show urgency, payme |
| msg_020 | mute | digest | scam | unknown | The sender is unfamiliar, but the message does not show urgency, payme |
| msg_029 | mute | digest | forward | promotion | The sender is unfamiliar, but the message does not show urgency, payme |
| msg_031 | notify | digest | urgent | event | The message is useful group information, but it is not urgent enough t |
| msg_033 | digest | notify | greeting | personal | The sender directly asks this user for a response or action. |
| msg_040 | notify | mute | personal | greeting | The sender has a pattern of repeated forwards or greetings that the us |
| msg_047 | notify | digest | urgent | event | The message is useful group information, but it is not urgent enough t |
| msg_048 | notify | mute | urgent | scam | The message offers loans, prizes, or refunds requiring an upfront paym |
| msg_049 | digest | notify | promotion | business_update | A verified business is sending an update that matches the user's recen |
| msg_053 | mute | digest | forward | personal | The sender is unfamiliar, but the message does not show urgency, payme |
| msg_055 | digest | notify | personal | personal | The sender directly asks this user for a response or action. |
| msg_059 | digest | mute | personal | scam | The message offers loans, prizes, or refunds requiring an upfront paym |
| msg_060 | mute | digest | scam | event | The message is useful group information, but it is not urgent enough t |

…and 15 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.926** (81 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 14/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 42.7% of matched rows
- Confidence: mean 0.837, range 0.78–0.90

- Sample reason: `A verified business is sending an update that matches the user's recent activity.`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Handles media (images/voice)
