# Rival Report — kingsterzgaming

**Source:** `my-reseach/rivalprojectsandothersuchdata/kingsterzgaming.zip`
**Output found at:** `kingsterzgaming/whatsapp_notification_router-main/output.csv`
**Rows in output:** 110 · **Matched to our 110:** 110/110
**Approach (fingerprint):** unclear/simple — LLM: True · multimodal: True · evidence retrieval: True · rules: True · injection defense: False · sklearn/ML: False
**Main code files:** server.ts, main.py, types.ts, base.py
**Main entry:** `whatsapp_notification_router-main/src/main.py`

## 1. Agreement with our routing

| Metric | Value |
|---|---|
| Action agreement | 55.5% (61/110) |
| Type agreement | 20.9% (23/110) |
| **Joint (action+type)** | **15.5% (17/110)** |
| Evidence used | 94.5% (104/110) |
| Mean confidence | 0.775 |
| Confidence range | 0.60–0.89 |
| Our action mix | notify 25 · digest 39 · mute 46 |
| Rival action mix | notify 20 · digest 42 · mute 48 |
| Rival type labels | spam:27, payment:20, greeting:14, promotion:13, event:9, personal:9, urgent:7, business_update:6 |

## 2. Gold-reference (unique twins)

**2/6 gold actions matched** on messages whose text/media uniquely matches a sample row:

| sample row | msg | gold | rival | match |
|---|---|---|---|---|
| sample_msg_007 | msg_027 | digest | mute | ❌ |
| sample_msg_011 | msg_010 | digest | digest | ✅ |
| sample_msg_015 | msg_014 | mute | digest | ❌ |
| sample_msg_046 | msg_077 | notify | digest | ❌ |
| sample_msg_050 | msg_097 | digest | notify | ❌ |
| sample_msg_052 | msg_091 | mute | mute | ✅ |

## 3. Where we differ (action-level)

**49 messages where rival action ≠ our action:**

| msg | ours | rival | our type | rival type | rival reason |
|---|---|---|---|---|---|
| msg_001 | notify | digest | urgent | greeting | Low urgency informational update routed to daily digest. |
| msg_003 | notify | digest | business_update | greeting | Low urgency informational update routed to daily digest. |
| msg_004 | notify | digest | event | event | Calendar invitation or scheduled event update. |
| msg_008 | digest | mute | promotion | business_update | Low priority message muted to minimize user distraction. |
| msg_009 | digest | mute | personal | greeting | Group 'Match Night Crew' is muted by user. |
| msg_014 | mute | digest | promotion | promotion | Promotional message muted per user opt-out preference for Swish. |
| msg_016 | mute | notify | scam | urgent | High semantic urgency requiring immediate user attention. |
| msg_017 | digest | mute | personal | payment | Group 'Myntra Marketplace' is muted by user. |
| msg_020 | mute | digest | scam | urgent | High semantic urgency requiring immediate user attention. |
| msg_021 | notify | mute | urgent | spam | Likely phishing/scam attempt (High semantic spam indicator (0.60)). |
| msg_022 | digest | notify | personal | payment | Financial transaction or payment reminder. |
| msg_023 | digest | notify | business_update | payment | Trusted transaction or payment alert from HDFC Bank. |
| msg_025 | notify | digest | business_update | greeting | Low urgency informational update routed to daily digest. |
| msg_027 | digest | mute | promotion | promotion | Likely phishing/scam attempt (Official domain 'thrillophilia.com' does |
| msg_032 | digest | mute | personal | spam | Likely phishing/scam attempt (High semantic spam indicator (0.60)). |
| msg_035 | digest | notify | business_update | payment | Trusted transaction or payment alert from RazorpayX. |
| msg_040 | notify | mute | personal | spam | Likely phishing/scam attempt (High semantic spam indicator (0.60)). |
| msg_041 | digest | mute | unknown | spam | Likely phishing/scam attempt (High semantic spam indicator (0.60)). |
| msg_042 | notify | digest | urgent | urgent | High semantic urgency requiring immediate user attention. |
| msg_043 | notify | mute | urgent | spam | Likely phishing/scam attempt (High semantic spam indicator (0.60)). |

…and 29 more (see raw_matrix.csv).
## 4. Benchmark assessment (prompt-20 spec cost matrix, 10:3:1)

Cost-matrix action utility against our routing as reference ideal: **U_action = 0.835** (181 severity points / 110 rows; matrix from benchmark report lines 74-80)

- **Scam-notify rate** (rival notifies a scam we mute): 25.0% (6/24) — cost 10/row
- **Emergency-mute rate** (rival mutes an emergency we notify): 0.0% (0/0) — cost 10/row
- **Safety score** = 1 - mean(scam-notify, emerg-mute): **0.875**
- ⚠️ **Notified scams** (rival notifies messages we mute as scam) — release-failure class

*Note: only cost-utility and safety terms are computable without gold labels on the 110 rows; F1/calibration/evidence terms are N/A for rivals (partial diagnostic, per benchmark report line 104 — no renormalization).*

## 5. Output quality

- Unique reason strings: 29/110 (low = generic/duplicated reasons)
- Generic boilerplate reasons: 0 rows
- Evidence column populated: 94.5% of matched rows
- Confidence: mean 0.775, range 0.60–0.89

- Sample reason: `Trusted transaction or payment alert from HDFC Bank.`

## 5. Assessment

**Low agreement** — substantially different routing philosophy (likely LLM over-notify or coarse rules).
- ✅ Handles media (images/voice)
