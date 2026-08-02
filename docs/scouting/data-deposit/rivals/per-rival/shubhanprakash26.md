# Rival Report — shubhanprakash26

**Source:** `my-reseach/rivalprojectsandothersuchdata/shubhanprakash26.zip`
**Output found at:** `shubhanprakash26/hackerrank-orchestrate-august26-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** LLM-API — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: True · sklearn/ML: False
**Main code files:** main.py, llm.py, data.py, media.py
**Main entry:** `hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 71.8% (79/110) |
| Type agreement | 52.7% (58/110) |
| **Joint (action+type)** | **48.2% (53/110)** |
| Evidence used | 94.5% (104/110) |
| Mean confidence | 0.868 |
| Confidence range | 0.55–0.99 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 36 · digest 19 · mute 55 |
| Rival type labels | scam:30, business_update:18, promotion:18, personal:16, urgent:11, forward:6, event:4, greeting:3 |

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

**31 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | personal | This is a direct, time-bound reservation for the user from a marketpla |
| msg_009 | digest | mute | personal | event | User has explicitly muted this large sports group and the message is a |
| msg_013 | digest | mute | promotion | promotion | This is an off-topic personal sale post in a university faculty advisi |
| msg_017 | digest | mute | personal | scam | Classic payment-pressure scam pattern in a muted marketplace group, ma |
| msg_022 | digest | mute | personal | payment | Non-admin sender in a large society group pushing an urgent off-channe |
| msg_029 | mute | digest | forward | promotion | Routine marketplace listing with no urgency or safety concerns; user h |
| msg_033 | digest | notify | greeting | personal | A family member is personally checking on the user's safety and asking |
| msg_037 | digest | notify | personal | urgent | Time-sensitive society notice (water tank arrival, 10-min window) from |
| msg_040 | notify | mute | personal | forward | This is a chain-forward "luck/blessing" message in a group the user ha |
| msg_041 | digest | mute | unknown | promotion | Despite a plausible business history, the sender's domain (weurl.co) m |
| msg_045 | digest | notify | personal | urgent | Time-sensitive delivery request in a residents group from a sender the |
| msg_048 | notify | mute | urgent | scam | This QR-scan payment demand with urgency pressure matches a repeated p |
| msg_049 | digest | notify | promotion | business_update | Verified Shopee account with matching domain, no scam signals, and a s |
| msg_050 | mute | notify | spam | business_update | This is a genuine prescription/health update from Green Cross Pharmacy |
| msg_053 | mute | digest | forward | business_update | Non-urgent market research note explicitly flagged as no intraday call |
| msg_055 | digest | notify | personal | urgent | A trusted family member with a consistent history of genuine time-sens |
| msg_059 | digest | mute | personal | scam | This is a classic phishing pattern in a large marketplace group asking |
| msg_060 | mute | notify | scam | business_update | Time-sensitive deadline reminder from a trusted faculty advising group |
| msg_062 | notify | digest | urgent | business_update | This is a legitimate, non-urgent society admin notice about a schedule |
| msg_063 | digest | mute | personal | scam | This is an unsolicited urgency-pressure payment/QR scam in a food-find |

…and 11 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.914** (95 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 4.2% (1/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.979**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 110/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 2 rows
- Evidence column populated: 94.5% of matched rows
- Confidence: mean 0.868, range 0.55–0.99

- Sample reason: `Verified HDFC Bank sender with no domain mismatch or scam signals, matching prior legitimate account update messages the`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Has prompt-injection defense
- ✅ Handles media (images/voice)
