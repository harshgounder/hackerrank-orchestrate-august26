"""S13 safety-constrained learning layer tests (shadow mode).

Covers:
  - eligibility invariant: cascade_action ALWAYS in eligible (by construction)
  - mask-constrained learner: shadow_action respects a narrow eligible set
  - determinism: same dataset -> byte-identical shadow log + identical scores
  - behavioral prefit: u_032 vs u_033 posteriors diverge (R3 contrast pair)
  - live path untouched: deciding with the shadow layer changes nothing
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from router.context import load_dataset
from router.policy import decide
from router.learning_layer import (
    ShadowLog,
    build_shadow_record,
    eligible_actions,
    prefit_posteriors,
    shadow_notify_score,
)

DATASET = os.path.join(os.path.dirname(__file__), "..", "..", "dataset")


def _all_records():
    ds = load_dataset(DATASET)
    posteriors = prefit_posteriors(ds)
    recs = []
    for msg in ds.messages:
        ctx = _build_ctx(ds, msg)
        row = decide(ctx)
        recs.append(build_shadow_record(ctx, row, posteriors.get(msg.get("user_id", ""))))
    return ds, recs


def _build_ctx(ds, msg):
    from router.context import build_message_context
    return build_message_context(ds, msg)


def test_eligibility_invariant():
    """The cascade's action must always be inside the eligible mask."""
    _ds, recs = _all_records()
    assert len(recs) == 110
    for r in recs:
        assert r["cascade_action"] in r["eligible"], (
            f"{r['message_id']}: cascade={r['cascade_action']} not in eligible={r['eligible']}"
        )


def test_shadow_action_respects_mask():
    """A narrow eligible set must force the learner's pick (K-Boot)."""
    _ds, recs = _all_records()
    for r in recs:
        if len(r["eligible"]) == 1:
            assert r["shadow_action"] == r["eligible"][0], (
                f"{r['message_id']}: shadow={r['shadow_action']} outside mask={r['eligible']}"
            )


def test_learner_never_overrides():
    """Shadow mode must never claim an override."""
    _ds, recs = _all_records()
    assert all(r["learner_override"] is False for r in recs)
    assert all(r["propensity_cascade"] == 1.0 for r in recs)


def test_shadow_log_determinism(tmp_path):
    """Same dataset -> byte-identical shadow log across two runs."""
    ds = load_dataset(DATASET)
    posteriors = prefit_posteriors(ds)
    log1 = tmp_path / "s1.jsonl"
    log2 = tmp_path / "s2.jsonl"
    for log in (log1, log2):
        sl = ShadowLog(str(log))
        for msg in ds.messages:
            ctx = _build_ctx(ds, msg)
            row = decide(ctx)
            sl.record(build_shadow_record(ctx, row, posteriors.get(msg.get("user_id", ""))))
        sl.close()
    assert log1.read_bytes() == log2.read_bytes(), "shadow log not deterministic"
    assert sum(1 for _ in open(log1)) == 110


def test_contrast_pair_diverge():
    """u_032 (engaged) and u_033 (avoidant) must learn opposite directions."""
    ds = load_dataset(DATASET)
    posteriors = prefit_posteriors(ds)
    p32 = posteriors.get("u_032")
    p33 = posteriors.get("u_033")
    assert p32 is not None and p33 is not None
    assert p32 != p33, "contrast pair did not diverge"
    # The engagement direction: u_032 opens/replies (notify-leaning),
    # u_033 mutes sellers (digest/mute-leaning). Compare urgency scale.
    assert p32["urgency_scale"] > p33["urgency_scale"], (
        f"expected u_032 notify-leaning, got {p32['urgency_scale']} vs {p33['urgency_scale']}"
    )


def test_live_path_untouched():
    """Building shadow records must not change the decided row."""
    ds = load_dataset(DATASET)
    posteriors = prefit_posteriors(ds)
    for msg in ds.messages:
        ctx = _build_ctx(ds, msg)
        row_before = decide(ctx)
        row_again = decide(ctx)
        _ = build_shadow_record(ctx, row_again, posteriors.get(msg.get("user_id", "")))
        assert row_before == row_again
