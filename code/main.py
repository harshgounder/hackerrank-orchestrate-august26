"""HackerRank Orchestrate Aug 2026 — Message Notification Router CLI.

Usage:
    python code/main.py [--dataset dataset] [--output output.csv] [--trace trace.jsonl]
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Dict, List

sys.path.insert(0, __file__.rsplit("/", 2)[0])

from router.context import load_dataset, build_message_context
from router.policy import decide
from router.validation import validate_rows, write_output
from router.learning_layer import ShadowLog, build_shadow_record, prefit_posteriors


def main() -> int:
    ap = argparse.ArgumentParser(description="Message Notification Router")
    ap.add_argument("--dataset", default="dataset", help="path to dataset/ directory")
    ap.add_argument("--output", default="output.csv", help="output csv path")
    ap.add_argument("--trace", default=None, help="optional JSONL decision trace path")
    ap.add_argument("--shadow", default=None, help="optional shadow-log JSONL path (S13 learning layer)")
    args = ap.parse_args()

    ds = load_dataset(args.dataset)
    expected_ids = [m["message_id"] for m in ds.messages]

    # S13 Phase 2: evidence-based per-user posteriors (bounded, chronological).
    posteriors = prefit_posteriors(ds) if args.shadow else {}
    shadow = ShadowLog(args.shadow)

    rows: List[Dict[str, Any]] = []
    trace_lines: List[Dict[str, Any]] = []
    for msg in ds.messages:
        ctx = build_message_context(ds, msg)
        row = decide(ctx)
        rows.append(row)
        if args.shadow:
            beliefs = posteriors.get(msg.get("user_id", ""))
            shadow.record(build_shadow_record(ctx, row, beliefs))
        if args.trace:
            trace_lines.append({
                "message_id": msg["message_id"],
                "decision": row,
                "context_snapshot": {
                    "conversation_type": msg.get("conversation_type"),
                    "sender": msg.get("sender_user_id"),
                    "group": msg.get("group_id"),
                    "business": msg.get("business_id"),
                    "media": msg.get("media_type"),
                    "history_count": len(ctx.get("history") or []),
                },
            })

    errors = validate_rows(rows, expected_ids)
    if errors:
        print(f"[FAIL] validation errors ({len(errors)}):", file=sys.stderr)
        for e in errors[:20]:
            print(f"  - {e}", file=sys.stderr)
        return 1

    write_output(rows, args.output)
    print(f"[OK] wrote {len(rows)} rows -> {args.output}")

    if args.shadow:
        shadow.close()
        print(f"[OK] shadow log -> {args.shadow}")

    if args.trace:
        with open(args.trace, "w", encoding="utf-8") as fh:
            for line in trace_lines:
                fh.write(json.dumps(line) + "\n")
        print(f"[OK] trace -> {args.trace}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
