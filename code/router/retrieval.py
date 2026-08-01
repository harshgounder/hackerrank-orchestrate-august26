"""Same-user, prior-only evidence retrieval.

The `evidence_message_ids` column must point at RELEVANT HISTORICAL messages of the
SAME user that strictly predate the incoming message. This module finds them by
sender, text similarity, and event signals (opened / replied / dismissed / muted /
reported), returning at most a few ids joined by ';' or 'none'.
"""

from __future__ import annotations

import re
from difflib import SequenceMatcher
from typing import Any, Dict, List

STOP = re.compile(r"[^a-z0-9 ]")


def _norm(text: str) -> str:
    return STOP.sub(" ", (text or "").lower())


def _tokens(text: str) -> set:
    return set(_norm(text).split())


def similarity(a: str, b: str) -> float:
    ta, tb = _tokens(a), _tokens(b)
    if not ta or not tb:
        return 0.0
    inter = len(ta & tb)
    if inter == 0:
        return 0.0
    return inter / max(len(ta), len(tb), 1)


def retrieve_evidence(ctx: Dict[str, Any], max_ids: int = 3, sim_threshold: float = 0.25) -> List[str]:
    """Return historical message_ids that justify this routing decision."""
    msg = ctx["message"]
    history = ctx.get("history") or []
    if not history:
        return []

    text = msg.get("message_text") or ""
    sender = msg.get("sender_user_id") or ""
    business = msg.get("business_id") or ""
    group = msg.get("group_id") or ""

    scored: List[tuple] = []
    for h in history:
        htext = h.get("message_text") or ""
        score = 0.0

        # Sender match is the strongest prior
        if sender and h.get("sender_user_id") == sender:
            score += 0.4
        if business and h.get("business_id") == business:
            score += 0.4
        if group and h.get("group_id") == group:
            score += 0.2

        # Text similarity
        if text and htext:
            score += 0.5 * similarity(text, htext)

        if score <= 0.0:
            continue

        # Event signals: opened/replied → useful; dismissed/muted/reported → noise/risk
        ev = (ctx.get("events") or {}).get(h["message_id"]) if isinstance(ctx.get("events"), dict) else None
        if ev is None and "events_by_user" in ctx:
            ev = (ctx["events_by_user"] or {}).get(h["message_id"])

        if ev:
            if str(ev.get("message_replied", "0")) == "1":
                score += 0.25  # user engaged → relevant evidence
            if str(ev.get("notification_dismissed", "0")) == "1":
                score += 0.15
            if str(ev.get("message_reported", "0")) == "1":
                score += 0.2  # risk evidence
            if str(ev.get("muted_after_message", "0")) == "1":
                score += 0.15

        scored.append((score, h["message_id"]))

    scored.sort(key=lambda x: -x[0])
    top = [mid for s, mid in scored[:max_ids] if s >= sim_threshold]
    return top
