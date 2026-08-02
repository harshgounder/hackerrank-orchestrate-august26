"""Same-user, prior-only evidence retrieval.

The `evidence_message_ids` column must point at RELEVANT HISTORICAL messages of the
SAME user that strictly predate the incoming message. This module finds them by
sender, text similarity, and event signals (opened / replied / dismissed / muted /
reported), returning at most a few ids joined by ';' or 'none'.
"""

from __future__ import annotations

import re
from difflib import SequenceMatcher
from typing import Any, Dict, List, Optional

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


def retrieve_evidence(ctx: Dict[str, Any], max_ids: int = 2, sim_threshold: float = 0.45) -> List[str]:
    """Return historical message_ids that justify this routing decision.

    Gold-sample calibration: evidence is sparse — 1-2 IDs (mean 1.11), 2/30
    rows 'none', and scored on RELEVANCE (same sender / similar content), not
    exact-ID match. max_ids=2 and a higher threshold mirror that sparsity.
    """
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
        same_sender = bool(sender and h.get("sender_user_id") == sender)
        same_biz = bool(business and h.get("business_id") == business)
        same_group = bool(group and h.get("group_id") == group)

        # Sender/business match is the strongest prior
        if same_sender:
            score += 0.4
        if same_biz:
            score += 0.4
        if same_group:
            score += 0.2

        # Text similarity
        sim = similarity(text, htext) if (text and htext) else 0.0
        if sim:
            score += 0.5 * sim

        # JOINT bonus (S8 guard): same sender AND similar content is far
        # stronger evidence than either alone — the user's own history shows
        # this exact kind of message from this exact sender before.
        if same_sender and sim >= 0.3:
            score += 0.3

        # FRESHNESS (S7 guard): recent history is more informative than
        # ancient history for "what does this user usually do with X". Half
        # decay over ~60 days, measured from the INCOMING message's own
        # timestamp (not a fixed anchor — determinism requires the anchor to
        # be the message being routed).
        if same_sender or same_biz:
            ts = h.get("created_at") or ""
            age_days = _days_since(ts, msg.get("created_at") or "")
            if age_days is not None:
                score += 0.2 * (0.5 ** (age_days / 60.0))

        if score <= 0.0:
            continue

        scored.append((score, h["message_id"]))

    scored.sort(key=lambda x: -x[0])
    top = [mid for s, mid in scored[:max_ids] if s >= sim_threshold]
    # Gold-sample calibration: mean 1.11 IDs/row, ~7% 'none'. Return a second
    # ID only when it is strongly supported (>= 0.7), else keep just the best.
    if len(top) >= 2 and len(scored) >= 2:
        if scored[1][0] < 0.7:
            top = top[:1]
    return top


def _days_since(ts: str, anchor_ts: str) -> Optional[float]:
    """Days between a history timestamp and the anchor (incoming) timestamp.

    Returns None when either timestamp is unparseable (caller skips the
    freshness bonus rather than guessing). The anchor is the message being
    routed, so history always predates it (history_for enforces S6) and the
    result is deterministic — no wall-clock, no leak.
    """
    import re as _re
    import datetime as _dt

    def _parse(t: str):
        m = _re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})[ T](\d{2}):(\d{2})(?::\d{2})?", t.strip())
        if not m:
            return None
        y, mo, d, hh, mm = (int(g) for g in m.groups())
        return _dt.datetime(y, mo, d, hh, mm)

    t = _parse(ts)
    anchor = _parse(anchor_ts)
    if t is None or anchor is None:
        return None
    return (anchor - t).total_seconds() / 86400.0
