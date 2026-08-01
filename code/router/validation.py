"""Output contract validation.

Checks the exact schema, row coverage, allowed values, and evidence hygiene before
the final atomic write of output.csv.
"""

from __future__ import annotations

import csv
import os
import tempfile
from typing import Any, Dict, List

REQUIRED_COLUMNS = ["message_id", "action", "message_type", "reason", "confidence", "evidence_message_ids"]
ALLOWED_ACTIONS = {"notify", "digest", "mute"}
ALLOWED_TYPES = {
    "personal", "urgent", "event", "payment", "business_update", "promotion",
    "greeting", "forward", "spam", "scam", "unknown",
}


def validate_rows(rows: List[Dict[str, Any]], expected_ids: List[str]) -> List[str]:
    """Return a list of violations (empty = valid)."""
    errors: List[str] = []

    if len(rows) != len(expected_ids):
        errors.append(f"row count {len(rows)} != expected {len(expected_ids)}")

    row_ids = [r["message_id"] for r in rows]
    if set(row_ids) != set(expected_ids):
        errors.append("message_id set mismatch vs messages.csv")

    for r in rows:
        if list(r.keys()) != REQUIRED_COLUMNS:
            errors.append(f"{r.get('message_id')}: column order/shape wrong")
        if r.get("action") not in ALLOWED_ACTIONS:
            errors.append(f"{r.get('message_id')}: bad action {r.get('action')}")
        if r.get("message_type") not in ALLOWED_TYPES:
            errors.append(f"{r.get('message_id')}: bad message_type {r.get('message_type')}")
        if not r.get("reason") or not str(r["reason"]).strip():
            errors.append(f"{r.get('message_id')}: empty reason")
        try:
            conf = float(r.get("confidence"))
            if not (0.0 <= conf <= 1.0):
                errors.append(f"{r.get('message_id')}: confidence out of range")
        except (TypeError, ValueError):
            errors.append(f"{r.get('message_id')}: non-numeric confidence")
        ev = r.get("evidence_message_ids", "")
        if ev != "none" and not ev:
            errors.append(f"{r.get('message_id')}: empty evidence")

    return errors


def write_output(rows: List[Dict[str, Any]], path: str) -> None:
    """Atomic write of the final output.csv."""
    os.makedirs(os.path.dirname(os.path.abspath(path)) or ".", exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(path)) or ".", suffix=".csv")
    try:
        with os.fdopen(fd, "w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=REQUIRED_COLUMNS)
            writer.writeheader()
            writer.writerows(rows)
        os.replace(tmp, path)
    except Exception:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
