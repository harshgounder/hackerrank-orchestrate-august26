# Message Notification Router — runnable code

Safety-first, deterministic, fully offline router for the HackerRank Orchestrate
Aug 2026 challenge. Routes every message in `dataset/messages.csv` to
`notify` / `digest` / `mute` with a message type, reason, confidence, and
same-user historical evidence.

## Requirements

```text
pandas>=2.0
numpy>=1.26
faster-whisper>=1.0    # only needed to (re)build the media observation cache
```

## Run

```bash
python main.py --dataset ../dataset --output ../output.csv
```

The router is deterministic and makes **no network or API calls** at predict time.
Media understanding (image OCR via tesseract, voice transcription via
faster-whisper) is precomputed once and cached in
`data/media_observations.json`, keyed by SHA-256 of each media file. To rebuild:

```bash
python router/perception.py ../dataset
```

## Evaluation

```bash
python evaluation/main.py --dataset ../dataset
```

Scores action / message_type / joint accuracy plus evidence recall against the
30 solved rows in `sample_messages.csv` (currently 100% joint).

## Layout

```text
main.py                 CLI entry point
router/
  context.py            relational context builder (joins all participant CSVs)
  features.py           interpretable feature extraction (120+ signals)
  retrieval.py          same-user, prior-only evidence retrieval
  policy.py             safety-first personalized routing cascade
  perception.py         offline OCR + ASR with SHA-256-verified cache
  validation.py         output contract validation
evaluation/main.py      public-sample evaluator
```
