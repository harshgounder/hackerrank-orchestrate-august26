# Rival Report — thorodinson16

**Source:** `my-reseach/rivalprojectsandothersuchdata/thorodinson16.zip`
**Output found at:** `thorodinson16/OrchestNotifRoute-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** hybrid (LLM + rules) — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: True · sklearn/ML: False
**Main code files:** main.py, main.py
**Main entry:** `OrchestNotifRoute-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 70.9% (78/110) |
| Type agreement | 54.5% (60/110) |
| **Joint (action+type)** | **46.4% (51/110)** |
| Evidence used | 56.4% (62/110) |
| Mean confidence | 0.848 |
| Confidence range | 0.60–0.95 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 29 · digest 27 · mute 54 |
| Rival type labels | scam:29, personal:16, forward:13, business_update:12, promotion:12, event:12, urgent:10, spam:2 |

## 2. Gold-reference (unique twins)

**4/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | mute | ❌ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | digest | ❌ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**32 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_006 | notify | digest | urgent | event | The message is a routine reminder about maintenance payment deadlines  |
| msg_009 | digest | mute | personal | personal | The message is a casual conversation about starting a thread for crick |
| msg_013 | digest | mute | promotion | promotion | The message is a promotional offer unrelated to the group's purpose an |
| msg_017 | digest | mute | personal | scam | The message urges immediate payment with a threat of service stoppage, |
| msg_022 | digest | mute | personal | scam | The message requests payment through a link and screenshot submission, |
| msg_023 | digest | notify | business_update | business_update | The message is a verified business update from the user's active bank  |
| msg_027 | digest | mute | promotion | scam | The message contains a domain mismatch from a verified business, which |
| msg_031 | notify | digest | urgent | event | The message is a calendar event notification for an incident review me |
| msg_037 | digest | notify | personal | urgent | The message is time-critical, requiring immediate action to collect wa |
| msg_040 | notify | mute | personal | forward | The message is a chain-style forward with high forwarded count, and th |
| msg_045 | digest | notify | personal | urgent | The message is time-critical as it involves a delivery that requires i |
| msg_048 | notify | mute | urgent | scam | The message urges immediate payment via a QR code with a threat of blo |
| msg_050 | mute | digest | spam | business_update | The message is a health-related update from a known pharmacy with whic |
| msg_053 | mute | digest | forward | forward | The message is a forwarded chart analysis in an investment group, whic |
| msg_055 | digest | notify | personal | urgent | The message indicates an urgent need for a decision within a short tim |
| msg_059 | digest | mute | personal | scam | The message requests sensitive account information urgently, which is  |
| msg_060 | mute | digest | scam | event | The message is about a research internship opportunity, which is relev |
| msg_062 | notify | digest | urgent | forward | The message is a forwarded missing person poster with a high forward c |
| msg_063 | digest | mute | personal | scam | The message requests urgent payment through a QR code to avoid account |
| msg_067 | digest | notify | promotion | event | The message is a time-sensitive reminder about a maintenance payment d |

…and 12 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.931** (76 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 102/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 1 rows
- Evidence column populated: 56.4% of matched rows
- Confidence: mean 0.848, range 0.60–0.95

- Sample reason: `The message contains a time-critical update about water supply, which is essential for residents and requires immediate `

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Has prompt-injection defense
- ✅ Handles media (images/voice)
