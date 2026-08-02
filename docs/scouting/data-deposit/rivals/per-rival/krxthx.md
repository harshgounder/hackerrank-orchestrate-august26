# Rival Report — krxthx

**Source:** `my-reseach/rivalprojectsandothersuchdata/krxthx.zip`
**Output found at:** `krxthx/hackerrank-orchestrate-august26-main/dataset/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: False · injection defense: False · sklearn/ML: False
**Main code files:** main.py, run_eval.py, test_tools.py, data.py
**Main entry:** `hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 72.7% (80/110) |
| Type agreement | 43.6% (48/110) |
| **Joint (action+type)** | **40.9% (45/110)** |
| Evidence used | 93.6% (103/110) |
| Mean confidence | 0.887 |
| Confidence range | 0.55–0.99 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 33 · digest 21 · mute 56 |
| Rival type labels | scam:34, urgent:20, business_update:15, personal:11, spam:11, promotion:8, forward:7, event:2 |

## 2. Gold-reference (unique twins)

**4/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | mute | ❌ |
| sample_msg_011 | msg_010 | digest | mute | ❌ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | notify | ✅ |
| sample_msg_050 | msg_097 | digest | digest | ✅ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**30 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_005 | digest | notify | promotion | personal | Time-sensitive directed offer from a known marketplace seller u_048 wi |
| msg_010 | digest | mute | business_update | business_update | Identical templated feedback request sent 4+ times to a user who opens |
| msg_013 | digest | mute | promotion | spam | Off-topic reseller ad (recliner/cash pickup) in a University of Toront |
| msg_017 | digest | mute | personal | scam | Classic urgency-based payment scam ('pay now or service stops') from s |
| msg_022 | digest | mute | personal | scam | Sender u_044 has a history of posting suspicious payment-link/screensh |
| msg_027 | digest | mute | promotion | scam | Sender uses link.wame.pro redirect instead of verified thrillophilia.c |
| msg_033 | digest | notify | greeting | personal | Direct warm check-in from a close family member (uses 'beta') asking u |
| msg_037 | digest | notify | personal | urgent | Time-sensitive 10-minute deadline for water tanker pickup from sender  |
| msg_040 | notify | mute | personal | forward | Classic chain message ('forward to ten for blessings') from a sender u |
| msg_048 | notify | mute | urgent | scam | Same QR-payment / fake-admin-urgency scam pattern that u_011 previousl |
| msg_049 | digest | notify | promotion | business_update | Verified Shopee business with active return-pickup relationship; same- |
| msg_050 | mute | digest | spam | business_update | Identical generic template previously opened and replied to from this  |
| msg_053 | mute | digest | forward | forward | Sender's consistent pattern of 'no intraday call, read when free' mark |
| msg_055 | digest | notify | personal | urgent | Sender u_041 has a strong history of time-sensitive requests that u_03 |
| msg_059 | digest | mute | personal | scam | Classic phishing pattern (requesting account number under artificial ' |
| msg_060 | mute | notify | scam | urgent | Faculty advising deadline reminder from a sender the user has opened a |
| msg_062 | notify | digest | urgent | forward | Routine fire alarm test text plus a heavily forwarded (7x) unrelated m |
| msg_063 | digest | mute | personal | scam | Classic urgency/QR-payment scam from sender u_049, who previously sent |
| msg_065 | digest | mute | promotion | scam | Upstream provider/proxy rejected the request via a safety/content filt |
| msg_067 | digest | notify | promotion | payment | Trusted society sender with strong engagement history; real 5 PM deadl |

…and 10 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.918** (90 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 4.2% (1/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.979**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 110/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 2 rows
- Evidence column populated: 93.6% of matched rows
- Confidence: mean 0.887, range 0.55–0.99

- Sample reason: `Verified HDFC Bank the user actively banks with, but the message is a generic templated account/card update directing re`

## 5. Assessment

**Moderate agreement** — agrees on obvious cases, diverges on hard edges (scam/urgency/personal).
- ✅ Handles media (images/voice)
