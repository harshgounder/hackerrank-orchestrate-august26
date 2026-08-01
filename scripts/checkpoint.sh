#!/usr/bin/env bash
# checkpoint.sh — snapshot current state, push to main + backup repo
# Usage: ./scripts/checkpoint.sh <name>
# Example: ./scripts/checkpoint.sh green-30of30
# Creates: tag checkpoint-<UTC timestamp>-<name>, pushes main + tag to both
# repos (origin = working repo, backup = snapshots repo).

set -euo pipefail
cd "$(dirname "$0")/.."

NAME="${1:?usage: checkpoint.sh <name>}"
TS=$(date -u +%Y%m%d-%H%M)
TAG="checkpoint-${TS}-${NAME}"

# 1. Working tree must be clean before snapshotting
if [ -n "$(git status --porcelain)" ]; then
  echo "!! working tree NOT clean — commit or stash first:"
  git status --porcelain
  exit 1
fi

# 2. Snapshot the output artifacts (they're part of the state)
.venv/bin/python code/main.py --dataset dataset --output output.csv --trace artifacts/decision_trace.jsonl
.venv/bin/python scripts/final_validate.py

# 3. Tag + push to both repos
git add -A
git -c user.name="harshgounder" -c user.email="harshgounder@users.noreply.github.com" commit -q -m "checkpoint: ${NAME}" || true
git tag -f "${TAG}"
git push -q origin main "${TAG}"
git push -q backup main "${TAG}"

echo "✅ checkpoint ${TAG} pushed to origin + backup"
git log --oneline -1
