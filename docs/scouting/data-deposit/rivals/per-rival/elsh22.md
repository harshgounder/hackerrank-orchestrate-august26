# Rival Report — elsh22

**Source:** `my-reseach/rivalprojectsandothersuchdata/elsh22.zip`
**Output found at:** `elsh22/hackerrank-orchestrate-august26-main/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** hybrid (LLM + rules) — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** llm.py, main.py, load.py, media.py
**Main entry:** `hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 74.5% (82/110) |
| Type agreement | 52.7% (58/110) |
| **Joint (action+type)** | **46.4% (51/110)** |
| Evidence used | 94.5% (104/110) |
| Mean confidence | 0.849 |
| Confidence range | 0.78–0.91 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 33 · digest 24 · mute 53 |
| Rival type labels | scam:29, business_update:15, promotion:14, personal:13, event:11, urgent:9, forward:9, payment:7 |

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

**28 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | event | A school admin sent a same-day operational update that the user is lik |
| msg_009 | digest | mute | personal | personal | Similar historical messages were ignored, dismissed, or muted by this  |
| msg_013 | digest | mute | promotion | promotion | Similar historical messages were ignored, dismissed, or muted by this  |
| msg_017 | digest | mute | personal | scam | The message asks for urgent OTP or account verification through a susp |
| msg_022 | digest | mute | personal | payment | The payment request does not match any trusted relationship for this u |
| msg_023 | digest | notify | business_update | payment | A verified business is sending a payment reminder that matches the use |
| msg_029 | mute | digest | forward | business_update | A verified business is sending a legitimate but non-urgent update. |
| msg_037 | digest | notify | personal | urgent | A trusted group admin sent a time-sensitive update that should interru |
| msg_040 | notify | digest | personal | forward | The forwarded message is harmless and can be reviewed later. |
| msg_045 | digest | mute | personal | scam | The message asks for urgent OTP or account verification through a susp |
| msg_048 | notify | mute | urgent | payment | The payment request uses an unofficial link or QR that this user has r |
| msg_049 | digest | notify | promotion | business_update | A verified business is sending an update that matches the user's recen |
| msg_050 | mute | notify | spam | event | A school admin sent a same-day operational update that the user is lik |
| msg_053 | mute | digest | forward | forward | The forwarded message is harmless and can be reviewed later. |
| msg_055 | digest | notify | personal | urgent | A trusted group admin sent a time-sensitive update that should interru |
| msg_059 | digest | mute | personal | scam | The message asks for urgent OTP or account verification through a susp |
| msg_060 | mute | digest | scam | promotion | The offer is potentially relevant, but it does not need immediate atte |
| msg_062 | notify | digest | urgent | forward | The forwarded message is harmless and can be reviewed later. |
| msg_063 | digest | mute | personal | scam | The message asks for urgent OTP or account verification through a susp |
| msg_067 | digest | notify | promotion | payment | A verified business is sending a payment reminder that matches the use |

…and 8 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.935** (72 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 21/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 94.5% of matched rows
- Confidence: mean 0.849, range 0.78–0.91

- Sample reason: `A verified business is sending a payment reminder that matches the user's existing account relationship.`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Handles media (images/voice)
