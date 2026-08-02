# Rival Report — Orchestrate-Whatsapp-Notification-Router-main

**Source:** `my-reseach/rivalprojectsandothersuchdata/Orchestrate-Whatsapp-Notification-Router-main.zip`
**Output found at:** `Orchestrate-Whatsapp-Notification-Router-main/Orchestrate-Whatsapp-Notification-Router-main/output.csv`
**Rows in output:** 412 · **Matched to our 110:** 0/110
**Approach (fingerprint):** no main file — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** server.ts, types.ts, vite.config.ts, firebase.ts

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | — |
| Type agreement | — |
| Joint | — |
| Evidence | — |
| Mean confidence | — |

| Our action mix | notify 0 · digest 0 · mute 0 |
| Rival action mix | notify 0 · digest 0 · mute 0 |
| Rival type labels |  |

## 2. Gold-reference (unique twins)

No unique-twin rows matched this rival's output.

## 3. Where we differ (action-level)

**110 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | NO RIVAL ROW | notify |  | urgent |  |
| msg_002 | NO RIVAL ROW | notify |  | personal |  |
| msg_003 | NO RIVAL ROW | notify |  | business_update |  |
| msg_004 | NO RIVAL ROW | notify |  | event |  |
| msg_005 | NO RIVAL ROW | digest |  | promotion |  |
| msg_006 | NO RIVAL ROW | notify |  | urgent |  |
| msg_007 | NO RIVAL ROW | digest |  | event |  |
| msg_008 | NO RIVAL ROW | digest |  | promotion |  |
| msg_009 | NO RIVAL ROW | digest |  | personal |  |
| msg_010 | NO RIVAL ROW | digest |  | business_update |  |
| msg_011 | NO RIVAL ROW | mute |  | greeting |  |
| msg_012 | NO RIVAL ROW | mute |  | forward |  |
| msg_013 | NO RIVAL ROW | digest |  | promotion |  |
| msg_014 | NO RIVAL ROW | mute |  | promotion |  |
| msg_015 | NO RIVAL ROW | mute |  | scam |  |
| msg_016 | NO RIVAL ROW | mute |  | scam |  |
| msg_017 | NO RIVAL ROW | digest |  | personal |  |
| msg_018 | NO RIVAL ROW | mute |  | forward |  |
| msg_019 | NO RIVAL ROW | mute |  | spam |  |
| msg_020 | NO RIVAL ROW | mute |  | scam |  |

…and 90 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.000** (0 severity points / 0 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 0.0% (0/0) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **1.000**
- ✅ **No catastrophic errors** vs our routing (zero notified scams, zero muted emergencies)

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 55/412 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows

- Confidence: none parseable

- Sample reason: `Suspicious financial request or unverified link containing 'amazonpay-delivery'`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
