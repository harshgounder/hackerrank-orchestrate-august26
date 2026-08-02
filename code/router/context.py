"""Relational context builder.

Loads every participant CSV and joins them into a per-message context dict so the
feature extractor and policy only ever work on one clean structure.
"""

from __future__ import annotations

import csv
import os
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class Dataset:
    root: str
    messages: List[Dict[str, Any]] = field(default_factory=list)
    users: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    groups: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    group_members: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    businesses: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    user_business_history: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    message_history: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)  # user_id -> msgs
    message_events: Dict[str, Dict[str, Dict[str, Any]]] = field(default_factory=dict)  # user_id -> msg_id -> event
    images: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    voice_notes: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    daily_summary: Dict[str, List[Dict[str, Any]]] = field(default_factory=dict)
    sample_labels: Dict[str, Dict[str, Any]] = field(default_factory=dict)

    def history_for(self, user_id: str, before_ts: Optional[str] = None) -> List[Dict[str, Any]]:
        """Same-user prior-only historical messages (chronological).

        before_ts is compared via a canonical sortable key, not raw string
        compare: all dataset timestamps are 'YYYY-MM-DD HH:MM' today, but a
        hidden-set variant (seconds, 'T' separator, timezone suffix) would
        silently break lexicographic ordering. Parse when possible; fall back
        to the raw string so behaviour stays deterministic either way.
        """
        msgs = self.message_history.get(user_id, [])
        if before_ts is not None:
            key = _sortable_ts(before_ts)
            msgs = [m for m in msgs if _sortable_ts(m.get("created_at", "")) < key]
        return sorted(msgs, key=lambda m: _sortable_ts(m.get("created_at", "")))


def _sortable_ts(ts: str) -> str:
    """Canonical sortable timestamp key (defensive; see history_for).

    Accepts 'YYYY-MM-DD HH:MM[:SS]', 'YYYY-MM-DDTHH:MM[:SS]', optional
    timezone suffix (strip it), or bare 'YYYY-MM-DD'. On any unexpected
    shape, returns the raw string so ordering degrades to lexicographic
    rather than crashing — deterministic either way.
    """
    if not ts:
        return ""
    t = ts.strip()
    # Strip trailing timezone offsets (+05:30, +0530, Z) — not sortable naively
    import re as _re
    t = _re.sub(r"(Z|[+-]\d{2}:?\d{2})\s*$", "", t)
    t = t.replace("T", " ")
    # Normalize seconds + separators away to a uniform 16-char key
    if _re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}(:\d{2})?", t):
        return t[:16]
    return ts.strip()  # unknown shape → raw string fallback


def _read_csv(path: str) -> List[Dict[str, Any]]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def load_dataset(root: str, with_media: bool = True) -> Dataset:
    ds = Dataset(root=root)
    ds.messages = _read_csv(os.path.join(root, "messages.csv"))
    ds.users = {r["user_id"]: r for r in _read_csv(os.path.join(root, "users.csv"))}
    ds.groups = {r["group_id"]: r for r in _read_csv(os.path.join(root, "groups.csv"))}

    for r in _read_csv(os.path.join(root, "group_members.csv")):
        ds.group_members.setdefault(r["group_id"], []).append(r)

    ds.businesses = {r["business_id"]: r for r in _read_csv(os.path.join(root, "business_accounts.csv"))}

    for r in _read_csv(os.path.join(root, "user_business_history.csv")):
        ds.user_business_history.setdefault(r["user_id"], []).append(r)

    for r in _read_csv(os.path.join(root, "message_history.csv")):
        ds.message_history.setdefault(r["user_id"], []).append(r)

    for r in _read_csv(os.path.join(root, "message_events.csv")):
        ds.message_events.setdefault(r["user_id"], {})[r["message_id"]] = r

    ds.images = {r["image_id"]: r for r in _read_csv(os.path.join(root, "images.csv"))}
    ds.voice_notes = {r["voice_note_id"]: r for r in _read_csv(os.path.join(root, "voice_notes.csv"))}

    for r in _read_csv(os.path.join(root, "daily_notification_summary.csv")):
        ds.daily_summary.setdefault(r["user_id"], []).append(r)

    sample_path = os.path.join(root, "sample_messages.csv")
    if os.path.exists(sample_path):
        for r in _read_csv(sample_path):
            ds.sample_labels[r["message_id"]] = r

    return ds


def build_message_context(ds: Dataset, msg: Dict[str, Any]) -> Dict[str, Any]:
    """Join all relevant context for one incoming message."""
    user_id = msg["user_id"]
    ctx: Dict[str, Any] = {
        "_dataset": ds.root,
        "message": msg,
        "user": ds.users.get(user_id),
        "group": None,
        "member": None,
        "business": None,
        "user_business": [],
        "all_user_business": [],
        "history": [],
        "event": None,
        "image": None,
        "voice": None,
        "daily": [],
        "media_text": "",
        "events_by_user": ds.message_events.get(user_id, {}),
        "group_members": [],
    }

    if msg.get("group_id") and msg["group_id"] in ds.groups:
        ctx["group"] = ds.groups[msg["group_id"]]
        members = ds.group_members.get(msg["group_id"], [])
        ctx["group_members"] = members
        ctx["member"] = next((m for m in members if m.get("user_id") == user_id), None)

    if msg.get("business_id") and msg["business_id"] in ds.businesses:
        ctx["business"] = ds.businesses[msg["business_id"]]
        ctx["user_business"] = [
            r for r in ds.user_business_history.get(user_id, [])
            if r.get("business_id") == msg["business_id"]
        ]

    # All user-business history with category attached (for category-level opt-outs)
    for r in ds.user_business_history.get(user_id, []):
        b = ds.businesses.get(r.get("business_id") or "")
        rr = dict(r)
        rr["_category"] = b.get("category", "") if b else ""
        ctx["all_user_business"].append(rr)

    ctx["history"] = ds.history_for(user_id, before_ts=msg.get("created_at"))

    if msg.get("media_type") == "image" and msg.get("media_id") in ds.images:
        ctx["image"] = ds.images[msg["media_id"]]
        ctx["media_text"] = _media_observation(ds, ds.images[msg["media_id"]].get("file_path"), "image")
    elif msg.get("media_type") == "voice" and msg.get("media_id") in ds.voice_notes:
        ctx["voice"] = ds.voice_notes[msg["media_id"]]
        ctx["media_text"] = _media_observation(ds, ds.voice_notes[msg["media_id"]].get("file_path"), "voice")

    ctx["daily"] = ds.daily_summary.get(user_id, [])
    return ctx


def _media_observation(ds: Dataset, rel_path: Optional[str], kind: str) -> str:
    """Look up the cached media observation (OCR/transcript) for a file."""
    if not rel_path:
        return ""
    from .perception import _load_cache, sha256
    full = os.path.join(ds.root, rel_path)
    if not os.path.exists(full):
        return ""
    h = sha256(full)
    obs = _load_cache().get(h)
    if not obs:
        return ""
    return obs.get("ocr") or obs.get("transcript") or ""
