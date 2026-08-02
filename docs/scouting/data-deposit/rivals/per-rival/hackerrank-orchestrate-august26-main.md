# Rival Report — hackerrank-orchestrate-august26-main

**Source:** `my-reseach/rivalprojectsandothersuchdata/hackerrank-orchestrate-august26-main.zip`
**Output found at:** `hackerrank-orchestrate-august26-main/hackerrank-orchestrate-august26-main/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** hybrid (LLM + rules) — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** main.py, utils.py, router.py, prompts.py
**Main entry:** `hackerrank-orchestrate-august26-main/code/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 48.2% (53/110) |
| Type agreement | 21.8% (24/110) |
| **Joint (action+type)** | **10.9% (12/110)** |
| Evidence used | 81.8% (90/110) |
| Mean confidence | 0.833 |
| Confidence range | 0.82–0.93 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 16 · digest 54 · mute 40 |
| Rival type labels | event:60, business_update:19, personal:17, scam:14 |

## 2. Gold-reference (unique twins)

**1/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | mute | ❌ |
| sample_msg_011 | msg_010 | digest | mute | ❌ |
| sample_msg_015 | msg_014 | mute | mute | ✅ |
| sample_msg_046 | msg_077 | notify | digest | ❌ |
| sample_msg_050 | msg_097 | digest | notify | ❌ |
| sample_msg_052 | msg_091 | mute | notify | ❌ |

## 3. Where we differ (action-level)

**57 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | notify | digest | urgent | event | General group discussion batched for digest. |
| msg_002 | notify | digest | personal | event | General group discussion batched for digest. |
| msg_003 | notify | mute | business_update | business_update | Promotional messages from business accounts muted by user preference. |
| msg_004 | notify | mute | event | business_update | Promotional messages from business accounts muted by user preference. |
| msg_006 | notify | digest | urgent | event | General group discussion batched for digest. |
| msg_009 | digest | mute | personal | event | Message received from a group chat muted by the user. |
| msg_010 | digest | mute | business_update | business_update | Promotional messages from business accounts muted by user preference. |
| msg_012 | mute | digest | forward | event | General group discussion batched for digest. |
| msg_017 | digest | mute | personal | event | Message received from a group chat muted by the user. |
| msg_018 | mute | digest | forward | event | General group discussion batched for digest. |
| msg_020 | mute | digest | scam | event | General group discussion batched for digest. |
| msg_021 | notify | digest | urgent | event | General group discussion batched for digest. |
| msg_023 | digest | mute | business_update | business_update | Promotional messages from business accounts muted by user preference. |
| msg_025 | notify | mute | business_update | business_update | Promotional messages from business accounts muted by user preference. |
| msg_027 | digest | mute | promotion | scam | Suspicious domain mismatch: sender domain 'link.wame.pro' does not mat |
| msg_029 | mute | digest | forward | event | General group discussion batched for digest. |
| msg_031 | notify | digest | urgent | event | General group discussion batched for digest. |
| msg_038 | mute | digest | forward | event | General group discussion batched for digest. |
| msg_039 | notify | digest | urgent | event | General group discussion batched for digest. |
| msg_040 | notify | mute | personal | event | Message received from a group chat muted by the user. |

…and 37 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.834** (183 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 16.7% (4/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.917**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 15/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 48 rows
- Evidence column populated: 81.8% of matched rows
- Confidence: mean 0.833, range 0.82–0.93

- Sample reason: `Promotional messages from business accounts muted by user preference.`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
- ⚠️ Reason strings look templated/generic — weak for the 'reason quality' judging axis
