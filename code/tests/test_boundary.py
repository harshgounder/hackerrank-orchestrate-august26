"""Boundary-value tests — numeric thresholds, at/below/above the edge.

Taxonomy: boundary value analysis. Every threshold the router uses must
behave correctly just below, at, and just above the edge.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from router.context import load_dataset, build_message_context
from router.policy import decide
from router.calibration import CONF_CAP, CONF_FALLBACK_FLOOR, DIFFICULTY_PENALTIES

DATASET = os.path.join(os.path.dirname(__file__), "..", "..", "dataset")


def _decide(text, **over):
    ds = load_dataset(DATASET)
    msg = {
        "message_id": "bnd_test", "user_id": "u_001",
        "conversation_type": "personal", "group_id": "", "business_id": "",
        "sender_user_id": "u_999", "created_at": "2026-07-31 14:30",
        "message_text": text, "media_type": "", "media_id": "",
        "forwarded_count": 0,
    }
    msg.update(over)
    return decide(build_message_context(ds, msg))


# ---- confidence bounds ----
def test_conf_cap_is_095():
    assert CONF_CAP == 0.95, f"cap changed: {CONF_CAP}"


def test_conf_never_exceeds_cap():
    ds = load_dataset(DATASET)
    for m in ds.messages:
        d = decide(build_message_context(ds, m))
        assert d["confidence"] <= CONF_CAP, m["message_id"]


def test_conf_fallback_floor():
    # fallback digest/unknown should read as abstention, >= floor
    d = _decide("completely random unrelated text with no signal anywhere")
    if d["action"] == "digest" and d["message_type"] == "unknown":
        assert d["confidence"] >= CONF_FALLBACK_FLOOR, d["confidence"]


def test_difficulty_penalties_present():
    assert "no_evidence" in DIFFICULTY_PENALTIES
    assert "fallback" in DIFFICULTY_PENALTIES


# ---- forwarded_count boundaries (forward family) ----
def test_forwarded_heavy_is_mute_or_digest():
    # very heavy forwarding is spam/forward-like -> never notify
    d = _decide("Forwarded: amazing offer", forwarded_count=50)
    assert d["action"] != "notify", d["action"]


def test_forwarded_zero_is_normal():
    d = _decide("hey, are you free for lunch?", forwarded_count=0)
    assert d["action"] in ("notify", "digest"), d["action"]


# ---- evidence count boundaries ----
def test_evidence_max_three():
    ds = load_dataset(DATASET)
    for m in ds.messages:
        d = decide(build_message_context(ds, m))
        ev = d["evidence_message_ids"]
        if ev not in ("", "none"):
            assert len(ev.split(";")) <= 3, m["message_id"]


# ---- action-mix sanity on the full set ----
def test_action_mix_reasonable():
    ds = load_dataset(DATASET)
    from collections import Counter
    acts = Counter(decide(build_message_context(ds, m))["action"] for m in ds.messages)
    # 110 rows must contain a meaningful mix (not all one action)
    assert len(acts) == 3, f"action mix collapsed: {dict(acts)}"
    assert acts["notify"] >= 15, f"notify collapsed: {dict(acts)}"
    assert acts["mute"] >= 30, f"mute collapsed: {dict(acts)}"


if __name__ == "__main__":
    import pytest
    sys.exit(pytest.main([__file__, "-v"]))
