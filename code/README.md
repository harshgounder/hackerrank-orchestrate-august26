# Message Notification Router — runnable code

Safety-first, deterministic, fully offline router for the HackerRank Orchestrate
Aug 2026 challenge. Routes every message in `dataset/messages.csv` to
`notify` / `digest` / `mute` with a message type, reason, confidence, and
same-user historical evidence.

## Requirements

```text
pandas>=2.0
numpy>=1.26
```

Only these two are needed to RUN the router. Image OCR (tesseract) and voice
transcription (faster-whisper) are only required to REBUILD the media
observation cache; the shipped cache (`router/data/media_observations.json`,
SHA-256-keyed per media file) already contains every observation, so a plain
`pip install pandas numpy` is enough.

## Run

```bash
python main.py --dataset ../dataset --output ../output.csv
```

The router is deterministic and makes **no network or API calls** at predict
time. Media understanding is precomputed and cached; to rebuild the cache:

```bash
python router/perception.py ../dataset
```

## Evaluation

```bash
python evaluation/main.py --dataset ../dataset
```

Scores action / message_type / joint accuracy plus evidence recall against the
30 solved rows in `sample_messages.csv` (currently 100% joint). The full
validation suite:

```bash
python -m pytest tests -q          # 79 tests (incl. 29 adversarial exploits)
python tests/test_edge_cases.py    # 74 edge cases
python tests/test_mutation.py      # 7/7 mutation kill rate
scripts/verify.sh                  # 5 canonical gates incl. determinism
```

## Approach

A **safety-first routing cascade** — no ML at predict time, no network calls,
every decision reproducible byte-for-byte:

1. **Context** (`router/context.py`) — joins users, groups, memberships,
   business accounts, user-business history, prior messages, and interaction
   events into one feature row per incoming message.
2. **Perception** (`router/perception.py`) — offline image OCR + voice
   transcription, precomputed and SHA-256-cached per media file (determinism).
3. **Features** (`router/features.py`) — 120+ interpretable signals: scam
   families (job fees, QR-payment threats, coercion), credential asks with
   clause-scoped negation (never mute a warning, never leak an ask), prompt-
   injection detection over 3 canonical text variants, Unicode/confusable
   evasion handling, sender trust, group role, business verification +
   relationship, urgency/time-sensitivity, repetition, quiet hours.
4. **Evidence** (`router/retrieval.py`) — same-user, strictly-prior historical
   messages ranked by sender/business/group context + text similarity, with a
   deterministic lowest-id tie-break (canonical thread-root preference).
5. **Policy** (`router/policy.py`) — ordered cascade: risk/safety first
   (credentials, fraud, injection → mute/scam), then urgency (deadlines,
   time-critical actions, direct asks), then business/group/personal
   personalization, then digest fallback. Safety gates can never be bypassed
   by urgency.
6. **Calibration** (`router/calibration.py`) — confidence fitted to the public
   sample, then adjusted for decision difficulty (weak evidence, unknown
   sender, fallback paths all lower it; nothing claims > 0.95).

## Layout

```text
main.py                 CLI entry point
router/
  context.py            relational context builder (joins all participant CSVs)
  features.py           interpretable feature extraction (120+ signals)
  retrieval.py          same-user, prior-only evidence retrieval
  policy.py             safety-first personalized routing cascade
  perception.py         offline OCR + ASR with SHA-256-verified cache
  calibration.py        difficulty-adjusted confidence
  validation.py         output contract validation
  data/                 precomputed media observations (SHA-256-keyed)
evaluation/             public-sample evaluator, benchmarks, calibration audit
tests/                  regression, property, fuzz, boundary, stress, adversarial
prompts/                external research prompts used during development
```
