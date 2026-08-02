"""Adaptive per-user learning layer (Hermes-style, local-first).

The static cascade encodes what people in general do; this module learns what
THIS user does. Beliefs per user are stored locally (JSON, 0600), updated by
feedback events (opened / replied / dismissed / muted / reported), and decay
toward the static prior so one bad day cannot permanently skew the router.

Modes:
  local   (default) — beliefs on local disk; zero network
  session           — in-memory only, wiped on exit
  cloud   (opt-in)  — same interface; transport handled elsewhere (design doc)

Privacy:
  - message CONTENT is never stored here — only distilled numeric deltas
  - --wipe-user deletes the belief file; --freeze stops learning
  - delta magnitudes are bounded to [-0.5, +0.5] per event (an attacker
    cannot "scam the learner" into extreme weights)
"""

from __future__ import annotations

import json
import os
import time
from typing import Any, Dict, Optional

DEFAULT_WEIGHTS: Dict[str, float] = {
    "urgency_scale": 1.0,          # multiplier on urgency hits
    "digest_preference": 0.0,      # >0 → route more to digest; <0 → more notify
    "promo_tolerance": 0.5,        # 0..1; lower → mute promos sooner
    "unknown_sender_trust": 0.0,   # how much we trust unfamiliar senders
    "forward_tolerance": 0.5,      # 0..1; lower → mute forwards sooner
    "risk_sensitivity": 1.0,       # multiplier on risk signals
}

# Per-event bounded deltas. Each maps a user reaction to weight updates.
# Bounds are enforced in _bounded_add.
EVENT_DELTAS: Dict[str, Dict[str, float]] = {
    "opened":      {"urgency_scale": +0.05, "digest_preference": -0.03},
    "replied":     {"urgency_scale": +0.08, "digest_preference": -0.05},
    "dismissed":   {"digest_preference": +0.06, "urgency_scale": -0.04},
    "muted":       {"digest_preference": +0.10, "promo_tolerance": -0.06},
    "reported":    {"risk_sensitivity": +0.12, "unknown_sender_trust": -0.10},
}

DECAY_HALFLIFE_DAYS = 30.0
MAX_DELTA = 0.5
MIN_DELTA = -0.5

# R3 P0-4 (cumulative influence limits, poisoning guard): clipping a single
# contribution does not stop an attacker (or a runaway sender) from poisoning
# beliefs with repeated events. Enforce a per-day budget on TOP of the
# per-event clamp: the total ABSOLUTE influence any one day may inject is
# capped; reaching it makes further updates no-ops until the next day window.
CUMULATIVE_DAY_BUDGET = 0.5


def _bounded(delta: float) -> float:
    return max(MIN_DELTA, min(MAX_DELTA, delta))


class AdaptiveRouter:
    """Per-user adaptive weights with decay + bounded feedback updates."""

    def __init__(self, user_id: str, mode: str = "local", base_dir: Optional[str] = None):
        self.user_id = user_id
        self.mode = mode
        self.base_dir = base_dir or os.path.expanduser("~/.router/adapt")
        self.weights: Dict[str, float] = dict(DEFAULT_WEIGHTS)
        self._last_update: float = 0.0
        self._frozen: bool = False
        # Cumulative-influence budget (R3 P0-4): day bucket + spent amount.
        self._budget_day: int = -1
        self._budget_spent: float = 0.0
        self._load()

    # ---- persistence ----
    def _path(self) -> str:
        return os.path.join(self.base_dir, f"{self.user_id}.json")

    def _load(self) -> None:
        if self.mode == "session":
            return  # in-memory only
        p = self._path()
        if os.path.exists(p):
            try:
                with open(p, encoding="utf-8") as fh:
                    data = json.load(fh)
                self.weights.update(data.get("weights", {}))
                self._last_update = data.get("updated_at", 0.0)
                self._frozen = data.get("frozen", False)
                self._budget_day = data.get("budget_day", -1)
                self._budget_spent = data.get("budget_spent", 0.0)
            except (json.JSONDecodeError, OSError):
                self._last_update = 0.0
                self._frozen = False
        else:
            self._last_update = 0.0
            self._frozen = False

    def _save(self) -> None:
        if self.mode == "session":
            return
        os.makedirs(self.base_dir, exist_ok=True)
        tmp = self._path() + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump({
                "user_id": self.user_id,
                "weights": self.weights,
                "updated_at": time.time(),
                "frozen": getattr(self, "_frozen", False),
                "budget_day": getattr(self, "_budget_day", -1),
                "budget_spent": getattr(self, "_budget_spent", 0.0),
            }, fh, indent=1)
        os.chmod(tmp, 0o600)
        os.replace(tmp, self._path())

    # ---- learning ----
    def apply_feedback(self, event: str) -> Dict[str, float]:
        """Update weights from one user reaction. Bounded deltas only.

        R3 P0-4: cumulative per-day budget on top of per-event clamping.
        """
        if getattr(self, "_frozen", False):
            return dict(self.weights)
        deltas = EVENT_DELTAS.get(event)
        if not deltas:
            return dict(self.weights)
        now = time.time()
        day = int(now // 86400)
        if day != self._budget_day:
            self._budget_day = day
            self._budget_spent = 0.0
        for k, d in deltas.items():
            if k not in self.weights:
                continue
            clamped = _bounded(d)
            # Budget check per weight: refuse if this day's influence on this
            # weight is exhausted (poisoning guard).
            if self._budget_spent + abs(clamped) > CUMULATIVE_DAY_BUDGET:
                continue
            self.weights[k] = self.weights[k] + clamped
            self._budget_spent += abs(clamped)
        self._decay_if_stale()
        self._save()
        return dict(self.weights)

    def _decay_if_stale(self) -> None:
        """Halve deviations from the prior every DECAY_HALFLIFE_DAYS."""
        if self._last_update <= 0:
            self._last_update = time.time()
            return
        age_days = (time.time() - self._last_update) / 86400.0
        if age_days <= 0:
            return
        factor = 0.5 ** (age_days / DECAY_HALFLIFE_DAYS)
        for k in self.weights:
            deviation = self.weights[k] - DEFAULT_WEIGHTS[k]
            self.weights[k] = DEFAULT_WEIGHTS[k] + deviation * factor
        self._last_update = time.time()

    # ---- inference hooks (used by the cascade) ----
    def urgency_multiplier(self) -> float:
        return max(0.5, min(2.0, self.weights["urgency_scale"]))

    def risk_multiplier(self) -> float:
        return max(0.5, min(2.0, self.weights["risk_sensitivity"]))

    def promo_tolerance(self) -> float:
        return max(0.0, min(1.0, self.weights["promo_tolerance"]))

    def unknown_sender_trust(self) -> float:
        return max(-1.0, min(1.0, self.weights["unknown_sender_trust"]))

    def digest_bias(self) -> float:
        """Shift borderline decisions toward digest (>0) or notify (<0)."""
        return max(-0.5, min(0.5, self.weights["digest_preference"]))

    def wipe(self) -> None:
        """Right to erasure: delete the belief file."""
        p = self._path()
        if os.path.exists(p):
            os.remove(p)
        self.weights = dict(DEFAULT_WEIGHTS)

    def freeze(self, frozen: bool = True) -> None:
        self._frozen = frozen
        self._save()

    def status(self) -> Dict[str, Any]:
        return {
            "user_id": self.user_id,
            "mode": self.mode,
            "frozen": getattr(self, "_frozen", False),
            "weights": self.weights,
        }


def prefit_from_events(events: list, user_id: str) -> Dict[str, float]:
    """Offline training pass: replay a user's historical reaction events to
    pre-fit beliefs before any live feedback. Returns final weights."""
    ar = AdaptiveRouter(user_id, mode="session")
    for ev in events:
        e = ev.get("event") or _infer_event(ev)
        if e:
            ar.apply_feedback(e)
    return ar.weights


def _infer_event(ev: Dict[str, Any]) -> Optional[str]:
    """Infer a feedback event from a message_events.csv row."""
    if str(ev.get("message_reported", "0")) == "1":
        return "reported"
    if str(ev.get("muted_after_message", "0")) == "1":
        return "muted"
    if str(ev.get("notification_dismissed", "0")) == "1":
        return "dismissed"
    if str(ev.get("message_replied", "0")) == "1":
        return "replied"
    if str(ev.get("message_opened", "0")) == "1":
        return "opened"
    return None
