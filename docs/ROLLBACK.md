# ROLLBACK — how to restore any checkpoint

## The rule
NEVER start a risky change without an uncommitted-free green tree + a
checkpoint tag pushed to the backup repo.

## List checkpoints
```bash
git tag -l "checkpoint-*" --sort=-creatordate | head
```

## Restore a checkpoint (3 commands, from repo root)
```bash
git fetch origin --tags
git checkout -b rollback-<name> checkpoint-20260802-0420-green-30of30
git reset --hard checkpoint-20260802-0420-green-30of30   # working tree to snapshot
```

Then run the verification:
```bash
.venv/bin/python code/evaluation/main.py --dataset dataset   # expect 100% joint
.venv/bin/python scripts/final_validate.py                   # expect PASS
.venv/bin/python -m pytest code/tests -q                     # expect 8 passed
```

## If the main repo is corrupted / gone entirely
```bash
git clone git@github.com:harshgounder/hackerrank-orchestrate-august26-backups.git
git checkout <checkpoint-name>
```

## The checkpoints
| Tag | When | State | Restore cmd |
|---|---|---|---|
| `checkpoint-20260802-0420-green-30of30` | 2026-08-02 04:20 | 30/30 joint, 8 tests, output.csv + code.zip built, all research committed | `git checkout checkpoint-20260802-0420-green-30of30` |

## Notes
- output.csv and code.zip are committed at each checkpoint (they're small and
  part of the snapshot).
- The AGENTS.md log (~/hackerrank_orchestrate_august26/log.txt) is NOT in git
  and is not part of checkpoints — it lives outside per challenge rules.
