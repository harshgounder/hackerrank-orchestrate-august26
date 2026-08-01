"""Final pre-submission validation.

Checks output.csv row count, exact columns, allowed values, no empties, and
message_id coverage vs dataset/messages.csv. Exit code 0 = ready to submit.
"""

from __future__ import annotations

import csv
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQUIRED = ["message_id", "action", "message_type", "reason", "confidence", "evidence_message_ids"]


def main() -> int:
    dataset = os.path.join(ROOT, "dataset")
    out_path = os.path.join(ROOT, "output.csv")

    with open(os.path.join(dataset, "messages.csv"), newline="", encoding="utf-8-sig") as fh:
        msgs = list(csv.DictReader(fh))
    with open(out_path, newline="", encoding="utf-8-sig") as fh:
        out = list(csv.DictReader(fh))

    problems = []
    if list(out[0].keys()) != REQUIRED:
        problems.append(f"columns: {list(out[0].keys())}")
    if len(out) != len(msgs):
        problems.append(f"rows: {len(out)} vs {len(msgs)}")
    if set(r["message_id"] for r in out) != set(m["message_id"] for m in msgs):
        problems.append("message_id coverage mismatch")
    if out[0]["action"] not in ("notify", "digest", "mute"):
        problems.append("bad action value")
    for r in out:
        for col in ("action", "message_type", "reason", "confidence"):
            if r[col] is None or str(r[col]).strip() == "":
                problems.append(f"empty {col} in {r['message_id']}")
        try:
            c = float(r["confidence"])
            if not 0 <= c <= 1:
                problems.append(f"confidence out of range in {r['message_id']}")
        except ValueError:
            problems.append(f"non-numeric confidence in {r['message_id']}")

    if problems:
        print("FAIL")
        for p in problems:
            print("  -", p)
        return 1
    print(f"PASS: {len(out)} rows, exact schema, all values valid -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
