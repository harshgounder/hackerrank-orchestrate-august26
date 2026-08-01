"""Tests for the adaptive learning layer (adapt.py)."""

import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from router.adapt import AdaptiveRouter, prefit_from_events


def test_positive_feedback_raises_urgency():
    ar = AdaptiveRouter("u_t1", mode="session")
    ar.apply_feedback("replied")
    ar.apply_feedback("replied")
    assert ar.urgency_multiplier() > 1.0
    assert ar.digest_bias() < 0.0


def test_negative_feedback_raises_digest_bias():
    ar = AdaptiveRouter("u_t2", mode="session")
    for _ in range(5):
        ar.apply_feedback("muted")
    assert ar.digest_bias() > 0.0
    assert ar.promo_tolerance() < 0.5


def test_reports_raise_risk_sensitivity():
    ar = AdaptiveRouter("u_t3", mode="session")
    for _ in range(3):
        ar.apply_feedback("reported")
    assert ar.risk_multiplier() > 1.0
    assert ar.unknown_sender_trust() < 0.0


def test_bounds_hold():
    ar = AdaptiveRouter("u_t4", mode="session")
    for _ in range(100):
        ar.apply_feedback("replied")
    assert ar.urgency_multiplier() <= 2.0
    assert ar.urgency_multiplier() >= 0.5


def test_local_persist_wipe_freeze():
    td = tempfile.mkdtemp()
    ar = AdaptiveRouter("u_t5", mode="local", base_dir=td)
    ar.apply_feedback("muted")
    assert os.path.exists(ar._path())
    assert oct(os.stat(ar._path()).st_mode & 0o777) == "0o600"
    ar.wipe()
    assert not os.path.exists(ar._path())
    ar.apply_feedback("muted")
    ar.freeze(True)
    w = dict(ar.weights)
    ar.apply_feedback("muted")
    assert w == ar.weights  # frozen: no change


def test_prefit_from_events():
    events = [
        {"message_opened": "1", "message_replied": "1"},
        {"notification_dismissed": "1"},
        {"muted_after_message": "1"},
    ]
    w = prefit_from_events(events, "u_t6")
    assert w["digest_preference"] > 0.0  # net of +dismiss -reply
