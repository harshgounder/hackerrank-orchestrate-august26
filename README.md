# HackerRank Orchestrate Aug 2026 — Message Notification Router

AI-powered WhatsApp message router: decides `notify` / `digest` / `mute` for every
incoming message, personalized per user, reasoning over text, images, and voice notes.

Built for the **HackerRank Orchestrate (August 2026)** 24-hour hackathon.
Official starter repo: https://github.com/interviewstreet/hackerrank-orchestrate-august26
Contest page: https://www.hackerrank.com/contests/hackerrank-orchestrate-august26/challenges/message-notification-router

## Problem

WhatsApp streams mix family chats, society notices, school updates, coworker messages,
business promotions, image posters, voice notes, and scams. The router must decide,
per message and per user:

- `notify` — interrupt the user now
- `digest` — useful but can wait
- `mute` — low-value, repetitive, unwanted, suspicious, or unsafe

Decisions are personalized: same-looking message → different action for different users,
based on user behavior, sender trust, group dynamics, business relationship, media
content, and historical interactions.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate        # fish: source .venv/bin/activate.fish
pip install -r code/requirements.txt
python code/main.py --dataset dataset --output output.csv
```

Generate an auditable decision trace:

```bash
python code/main.py --dataset dataset --output output.csv --trace artifacts/decision_trace.jsonl
```

Evaluate on the 30 solved sample rows + run validation:

```bash
python code/evaluation/main.py --json
python scripts/final_validate.py
python -m pytest code/tests -q
```

Build the submission archive (code.zip for the HackerRank portal):

```bash
python scripts/build_portal_zip.py
```

## Repository layout

```text
.
├── AGENTS.md                  # challenge rules for AI coding tools (official)
├── problem_statement.md       # full challenge spec (official)
├── dataset/                   # participant-facing data + media (official)
├── code/
│   ├── main.py                # CLI entry point
│   ├── requirements.txt
│   ├── router/                # context, features, retrieval, policy, perception, validation
│   ├── evaluation/            # public-sample evaluator + ablations
│   └── tests/                 # regression + adversarial tests
├── scripts/                   # profiling, validation, packaging
├── docs/                      # architecture, dataset analysis, safety, interview prep
├── artifacts/                 # traces, ablations, validation reports (gitignored)
└── output.csv                 # final predictions
```

## Design (v1)

1. **Relational context builder** — joins messages, users, groups, memberships,
   businesses, history, and events into a per-message feature row.
2. **Perception** — image OCR/caption + voice transcription where media is present
   (SHA-256-verified observations, cached under `code/router/data/`).
3. **Feature extraction** — interpretable signals: urgency cues, sender trust,
   group type/role, business verification + relationship, repetition, quiet hours,
   notification load, scam-risk lexicon, prompt-injection guard.
4. **Retrieval** — same-user, prior-only historical evidence for
   `evidence_message_ids` (mirrors the hidden-ground-truth semantics).
5. **Safety-first policy** — risk signals (credentials, OTP, account-takeover,
   payment fraud, prompt injection) override engagement; then urgency, then
   personalization, then digest/mute.
6. **Validation** — exact schema, row coverage, allowed values, evidence hygiene;
   atomic output write.

## Submission checklist

- [ ] `dataset/output.csv` — 110 rows, exact columns, no empties
- [ ] `code.zip` — no `.env`, no secrets, entry point + README inside
- [ ] `~/hackerrank_orchestrate_august26/log.txt` — chat transcript (per AGENTS.md)
- [ ] AI Judge interview prep in `docs/INTERVIEW_PREP.md`

## Notes

- This repo is private (hackathon work). Official starter is public and identical
  to the local `dataset/` snapshot (commit `b2c4b904`).
- The router is deterministic and runnable offline; no secrets required.
