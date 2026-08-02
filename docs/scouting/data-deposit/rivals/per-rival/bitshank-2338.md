# Rival Report — bitshank-2338

**Source:** `my-reseach/rivalprojectsandothersuchdata/bitshank-2338.zip`
**Output found at:** `bitshank-2338/hackerrank-orchestrate-august26-main/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: False · multimodal: True · evidence retrieval: True · rules: True · injection defense: True · sklearn/ML: False
**Main code files:** main.py, data.py, policy.py, models.py
**Main entry:** `hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 72.7% (80/110) |
| Type agreement | 60.9% (67/110) |
| **Joint (action+type)** | **55.5% (61/110)** |
| Evidence used | 94.5% (104/110) |
| Mean confidence | 0.856 |
| Confidence range | 0.77–0.94 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 34 · digest 22 · mute 54 |
| Rival type labels | scam:30, event:17, urgent:15, promotion:13, personal:8, forward:7, business_update:6, payment:6 |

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

**30 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | event | A trusted sender provided an actionable schedule or booking update tha |
| msg_009 | digest | mute | personal | personal | The user muted this group and the message has no urgent directed signa |
| msg_013 | digest | mute | promotion | promotion | Similar low-value messages were ignored, dismissed, or muted by this u |
| msg_017 | digest | mute | personal | scam | The message uses suspicious account or payment pressure and should not |
| msg_022 | digest | mute | personal | scam | The message uses suspicious account or payment pressure and should not |
| msg_023 | digest | notify | business_update | payment | A verified sender update matches the user's recent transaction or acco |
| msg_037 | digest | notify | personal | urgent | The message contains a direct, time-sensitive request that should inte |
| msg_040 | notify | mute | personal | greeting | Similar forwards or greetings were repeatedly ignored, dismissed, or m |
| msg_045 | digest | notify | personal | urgent | The message contains a direct, time-sensitive request that should inte |
| msg_048 | notify | mute | urgent | scam | The message uses suspicious account or payment pressure and should not |
| msg_049 | digest | notify | promotion | event | A trusted sender provided an actionable schedule or booking update tha |
| msg_050 | mute | notify | spam | event | A trusted sender provided an actionable schedule or booking update tha |
| msg_053 | mute | digest | forward | forward | The forwarded material matches a group the user follows, but it can be |
| msg_055 | digest | notify | personal | urgent | The message contains a direct, time-sensitive request that should inte |
| msg_059 | digest | mute | personal | scam | The message uses suspicious account or payment pressure and should not |
| msg_060 | mute | notify | scam | event | A trusted sender provided an actionable schedule or booking update tha |
| msg_062 | notify | digest | urgent | event | The message contains useful event information, but no immediate respon |
| msg_063 | digest | mute | personal | scam | The message uses suspicious account or payment pressure and should not |
| msg_067 | digest | notify | promotion | payment | A trusted group admin sent a time-sensitive payment or account update. |
| msg_075 | digest | notify | business_update | event | A trusted sender provided an actionable schedule or booking update tha |

…and 10 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.915** (94 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 4.2% (1/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.979**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 19/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 94.5% of matched rows
- Confidence: mean 0.856, range 0.77–0.94

- Sample reason: `A verified sender update matches the user's recent transaction or account activity.`

## 5. Assessment

**Close to our routing** — aligns on the majority of decisions; diverges mainly on edge cases.
- ✅ Has prompt-injection defense
- ✅ Handles media (images/voice)
