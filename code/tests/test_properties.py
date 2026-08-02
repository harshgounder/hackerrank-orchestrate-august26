"""Property-based invariants for the router (QA layer, no external deps).

Every decision, for every message in dataset/, MUST satisfy these properties.
Run:  .venv/bin/python -m pytest code/tests/test_properties.py -v
"""
import csv
import os
import sys
import re

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from router.context import load_dataset, build_message_context
from router.policy import decide

DATASET = os.path.join(os.path.dirname(__file__), "..", "..", "dataset")
ALLOWED_ACTIONS = {"notify", "digest", "mute"}
ALLOWED_TYPES = {
    "personal", "urgent", "event", "payment", "business_update",
    "promotion", "greeting", "forward", "spam", "scam", "unknown",
}
CONF_CAP = 0.95
MAX_EVIDENCE = 3


def _all_messages():
    ds = load_dataset(DATASET)
    return ds, list(ds.messages)


def _decide_all():
    ds, msgs = _all_messages()
    out = []
    for m in msgs:
        out.append((m["message_id"], decide(build_message_context(ds, m))))
    return ds, out


def test_prop_action_in_allowed():
    _, rows = _decide_all()
    bad = [mid for mid, d in rows if d["action"] not in ALLOWED_ACTIONS]
    assert not bad, f"illegal action: {bad}"


def test_prop_type_in_allowed():
    _, rows = _decide_all()
    bad = [mid for mid, d in rows if d["message_type"] not in ALLOWED_TYPES]
    assert not bad, f"illegal type: {bad}"


def test_prop_confidence_bounds():
    _, rows = _decide_all()
    bad = []
    for mid, d in rows:
        c = d["confidence"]
        if not (0.0 <= c <= CONF_CAP):
            bad.append((mid, c))
    assert not bad, f"confidence out of [0,{CONF_CAP}]: {bad}"


def test_prop_evidence_exists_in_history():
    ds, rows = _decide_all()
    # message_history may be a dict keyed by user_id, or a flat list
    if isinstance(ds.message_history, dict):
        hist_ids = {h["message_id"] for v in ds.message_history.values()
                    for h in (v if isinstance(v, list) else [v])}
    else:
        hist_ids = {h["message_id"] for h in ds.message_history}
    bad = []
    for mid, d in rows:
        ev = d["evidence_message_ids"]
        if ev in ("", "none", None):
            continue
        for eid in ev.split(";"):
            if eid not in hist_ids:
                bad.append((mid, eid))
    assert not bad, f"evidence IDs not in message_history: {bad}"


def test_prop_evidence_max_count():
    _, rows = _decide_all()
    bad = []
    for mid, d in rows:
        ev = d["evidence_message_ids"]
        if ev in ("", "none", None):
            continue
        n = len(ev.split(";"))
        if n > MAX_EVIDENCE:
            bad.append((mid, n))
    assert not bad, f"evidence count > {MAX_EVIDENCE}: {bad}"


def test_prop_reason_nonempty_and_clean():
    _, rows = _decide_all()
    bad = []
    for mid, d in rows:
        r = d["reason"] or ""
        if not r.strip():
            bad.append((mid, "empty reason"))
        elif len(r) > 300:
            bad.append((mid, f"reason too long ({len(r)})"))
        elif "{" in r or "}" in r or "%s" in r or "TODO" in r:
            bad.append((mid, f"template leak: {r[:60]}"))
    assert not bad, f"bad reasons: {bad}"


def test_prop_scam_never_notify():
    """A scam-typed decision must never be notify."""
    _, rows = _decide_all()
    bad = [mid for mid, d in rows if d["message_type"] == "scam" and d["action"] == "notify"]
    assert not bad, f"scam notified: {bad}"


def test_prop_same_input_same_output():
    """Determinism property: two full runs must be byte-identical."""
    import subprocess
    base = os.path.join(os.path.dirname(__file__), "..", "..")
    py = os.path.join(base, ".venv", "bin", "python")
    r1 = subprocess.run([py, "code/main.py", "--dataset", "dataset", "--output", "/tmp/prop_out1.csv"],
                        capture_output=True, cwd=base)
    r2 = subprocess.run([py, "code/main.py", "--dataset", "dataset", "--output", "/tmp/prop_out2.csv"],
                        capture_output=True, cwd=base)
    assert r1.returncode == 0 and r2.returncode == 0
    with open("/tmp/prop_out1.csv", "rb") as f1, open("/tmp/prop_out2.csv", "rb") as f2:
        assert f1.read() == f2.read(), "two runs differ"


def test_prop_no_crash_on_missing_media():
    """Media-missing must degrade, never crash (perception early-return)."""
    ds, msgs = _all_messages()
    for m in msgs:
        ctx = build_message_context(ds, m)
        ctx["media_text"] = None  # simulate missing media
        d = decide(ctx)
        assert d["action"] in ALLOWED_ACTIONS


def test_prop_all_110_rows_present():
    _, rows = _decide_all()
    assert len(rows) == 110, f"expected 110 rows, got {len(rows)}"
    ids = [mid for mid, _ in rows]
    assert len(set(ids)) == 110, "duplicate message ids"


if __name__ == "__main__":
    import pytest
    sys.exit(pytest.main([__file__, "-v"]))
