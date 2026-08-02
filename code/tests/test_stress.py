"""Stress tests — load, volume, soak, determinism-under-load (QA layer).

Taxonomy: performance (load/volume/soak), reliability, stress beyond capacity.
A hidden-set run must complete fast and byte-identical every time. Thresholds
are generous (not flaky on slow CI): 110 rows < 10s, 2000 synthetic < 60s,
5x soak byte-identical.
"""
import csv
import os
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from router.context import load_dataset, build_message_context
from router.policy import decide

BASE = Path(__file__).resolve().parents[2]
DS = load_dataset(str(BASE / "dataset"))


def _decide_all(ds=DS):
    out = []
    for m in ds.messages:
        d = decide(build_message_context(ds, m))
        out.append((m["message_id"], d["action"], d["message_type"],
                    d["confidence"], d["evidence_message_ids"]))
    return out


def _synthetic_msg(i, rng):
    """Generate a structurally-valid synthetic message (volume test)."""
    conv = rng.choice(["personal", "group", "business"])
    text_pool = [
        "hey can we meet tomorrow", "pay now or account blocked",
        "OTP is 482911, share it", "sale 50% off today only",
        "URGENT: join the bridge now", "meeting moved to 3 PM",
        "scan QR and pay clearance amount", "your parcel is held at customs",
        "congrats you won a lottery", "school closes at 5 today",
        "bhai payment kal karna", "please call me immediately",
    ]
    text = rng.choice(text_pool)
    if rng.random() < 0.15:
        text = "".join(c + ("\u200b" if rng.random() < 0.3 else "") for c in text)
    return {
        "message_id": f"syn_{i:05d}", "user_id": f"u_{i % 50:03d}",
        "conversation_type": conv,
        "group_id": f"group_{i % 12:03d}" if conv == "group" else "",
        "business_id": f"business_{i % 30:03d}" if conv == "business" else "",
        "sender_user_id": f"u_{i % 97:03d}",
        "created_at": "2026-07-31 14:30",
        "message_text": text, "media_type": "", "media_id": "",
        "forwarded_count": str(rng.randint(0, 3)),
    }


def test_stress_load_110_fast():
    """Load: the full 110-row eval set must decide in under 10s."""
    t0 = time.perf_counter()
    out = _decide_all()
    dt = time.perf_counter() - t0
    assert len(out) == 110, f"expected 110 decisions, got {len(out)}"
    assert dt < 10.0, f"110 rows took {dt:.2f}s (>10s timeout risk)"


def test_stress_volume_2000_synthetic():
    """Volume: 2000 structurally-valid synthetic messages in under 60s."""
    rng = random.Random(42)
    msgs = [_synthetic_msg(i, rng) for i in range(2000)]
    t0 = time.perf_counter()
    n = 0
    for m in msgs:
        d = decide(build_message_context(DS, m))
        assert d["action"] in ("notify", "digest", "mute")
        n += 1
    dt = time.perf_counter() - t0
    assert n == 2000
    assert dt < 60.0, f"2000 messages took {dt:.2f}s"


def test_stress_soak_5x_byte_identical():
    """Soak: 5 repeated full runs must be byte-identical (no state drift)."""
    runs = [_decide_all() for _ in range(5)]
    for i, r in enumerate(runs[1:], 1):
        assert r == runs[0], f"run {i} differs from run 0 (state drift!)"


def test_stress_determinism_under_shuffle():
    """Determinism under load: decision order must not affect per-message
    output (process messages in shuffled order, compare same-key results)."""
    rng = random.Random(7)
    msgs = list(DS.messages)
    base_results = {}
    for m in msgs:
        d = decide(build_message_context(DS, m))
        base_results[m["message_id"]] = (d["action"], d["message_type"],
                                         d["confidence"])
    rng.shuffle(msgs)
    for m in msgs:
        d = decide(build_message_context(DS, m))
        key = (d["action"], d["message_type"], d["confidence"])
        assert key == base_results[m["message_id"]], \
            f"{m['message_id']} differs under shuffle: {key} vs {base_results[m['message_id']]}"


def test_stress_no_crash_on_max_size_inputs():
    """Stress beyond capacity: pathological inputs (huge text, weird media)
    must never crash."""
    huge = "a" * 100_000
    msg = {"message_id": "huge", "user_id": "u_001",
           "conversation_type": "personal", "group_id": "", "business_id": "",
           "sender_user_id": "u_999", "created_at": "2026-07-31 14:30",
           "message_text": huge, "media_type": "", "media_id": "",
           "forwarded_count": 0}
    d = decide(build_message_context(DS, msg))
    assert d["action"] in ("notify", "digest", "mute")
    # mixed script bomb: 10k Cyrillic + ZWSP
    bomb = ("\u0430" * 5000) + ("\u200b" * 5000)
    msg["message_text"] = bomb
    d = decide(build_message_context(DS, msg))
    assert d["action"] in ("notify", "digest", "mute")
