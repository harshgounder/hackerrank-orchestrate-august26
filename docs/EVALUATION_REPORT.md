# Evaluation Report

## Public sample (30 solved rows in `dataset/sample_messages.csv`)

| Metric | v1 | v2.1 |
|---|---|---|
| Action accuracy | 70.0% | **100.0%** |
| Message-type accuracy | 46.7% | **100.0%** |
| Joint accuracy | 36.7% | **100.0%** |
| Evidence recall | 78.6% | 75.0% |

Perfect joint accuracy on every visible sample row. The remaining gap is
`evidence_message_ids` recall — the independent evidence scorer. Current
retrieval is lexical/contextual; a semantic-retrieval pass would lift it.

## What moved the needle (v1 → v2)

1. **Media perception** — tesseract OCR on all images + faster-whisper
   transcription of all voice notes, fused into the text pipeline (worth ~30 pts
   on its own: voice notes went from `unknown` to correctly routed urgent/scam).
2. **Same-sender repetition only** — group-wide similarity was muting messages
   the user actually engages with (u_032 opens seller msgs → digest; u_033
   dismisses them → mute).
3. **Relationship codes** — `why_user_knows_account` values drive routing:
   `recent_grocery_delivery`/`upcoming_clinic_appointment` → notify;
   `food_promotions_opted_out`/`ignored_loan_message` → mute; `travel_package_interest`
   → digest/promotion.
4. **Category-level opt-out** — user opted out of one finance business → all
   finance promos muted.
5. **Risk negation** — "never ask for OTP" is a safety advisory, not a scam.
6. **Urgency negation** — "nothing urgent" is not urgent.
7. **Business trust ordering** — verified + domain-match businesses never get
   generic-risk-muted for words like "delivery".

## Production output (`output.csv`, 110 rows)

| Action | Count | | Message type | Count |
|---|---|---|---|---|
| mute | 46 | | personal | 25 |
| digest | 38 | | scam | 21 |
| notify | 26 | | promotion | 17 |
| | | | urgent | 16 |
| | | | business_update | 7 |
| | | | forward | 7 |
| | | | greeting | 6 |
| | | | event | 5 |
| | | | unknown | 4 |
| | | | spam | 2 |

## Validation

- `scripts/final_validate.py` — PASS (110 rows, exact schema, all values valid)
- `pytest code/tests` — 2 passed
- `code.zip` — 15 files, no secrets, entry point + README + requirements at root
