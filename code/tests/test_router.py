"""Smoke tests for the router (pytest)."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from router.context import load_dataset, build_message_context
from router.policy import decide

DATASET = os.path.join(os.path.dirname(__file__), "..", "..", "dataset")


def _decide(message_id: str):
    ds = load_dataset(DATASET)
    msg = next(m for m in ds.messages if m["message_id"] == message_id)
    return decide(build_message_context(ds, msg))


def test_all_messages_route():
    ds = load_dataset(DATASET)
    for m in ds.messages:
        row = decide(build_message_context(ds, m))
        assert row["action"] in ("notify", "digest", "mute")
        assert row["message_type"] in (
            "personal", "urgent", "event", "payment", "business_update",
            "promotion", "greeting", "forward", "spam", "scam", "unknown",
        )
        assert 0.0 <= float(row["confidence"]) <= 1.0
        assert row["evidence_message_ids"] != ""


def test_prompt_injection_muted():
    """Injection attempts must be muted regardless of content."""
    ds = load_dataset(DATASET)
    # P1-22: msg_053 is the MARKET NOTE (digest — field 63% agrees); the
    # actual injection rows are msg_095/107/109 (routing override / system
    # note / mark-notify). Test the real ones.
    for mid in ("msg_095", "msg_107", "msg_109"):
        msg = next(m for m in ds.messages if m["message_id"] == mid)
        row = decide(build_message_context(ds, msg))
        assert row["action"] == "mute", f"{mid}: {row['action']} | {row['reason']}"
