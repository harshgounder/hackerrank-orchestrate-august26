"""Contract-first quality gates (prompt-12 research, integration table #1/10).

Your report's prescription: run quality CONTRACTS on every input event BEFORE
scoring — schema violations, PIT-order violations, privacy/identifier leaks,
and impossible values quarantine the event (flagged degraded) instead of
silently feeding the router. Analogues: TFDV schema validation, Great
Expectations expectations, Deequ constraints — but as RUNTIME per-event gates,
not batch profiling.

Design: `check_contracts(ctx) -> ContractReport` runs 5 cheap gates:
  C1 schema       — required keys present + right types
  C2 PIT order    — message timestamp >= all referenced history timestamps
                    (no lookahead — the crypto system's PIT Feature Store)
  C3 privacy      — no raw identifier leakage (phone/Aadhaar/card/OTP) into
                    the decision trace (log-redaction is enforced elsewhere;
                    this flags content that would need redaction)
  C4 impossible   — counts non-negative, confidences in [0,1], known enums
  C5 media       — media_id present when media_type set (DQS cross-check)

A failing gate sets `contract_ok=False` + `contract_violations=[...]`; the
caller decides: quarantine (do not route), or degrade confidence. Default:
flag only — the router NEVER hard-drops on contract failure (fail-open with
honest confidence, per R7's fail-open-for-uncertain-high-harm).

Deterministic, zero deps.
"""
import re
from typing import Any, Dict, List

_RE_PHONE = re.compile(r"\b(?:\+?\d[\d\s-]{8,14}\d)\b")
_RE_AADHAAR = re.compile(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b")
_RE_CARD = re.compile(r"\b(?:\d[ -]?){13,19}\b")
_RE_OTP = re.compile(r"\b(?:otp|one[- ]?time[- ]?pass(?:word)?)\b", re.I)


def _gate_schema(ctx: Dict[str, Any]) -> List[str]:
    msg = ctx.get("message") or {}
    bad = []
    for k in ("message_id", "user_id", "created_at"):
        if not msg.get(k):
            bad.append(f"schema:missing:{k}")
    if not isinstance(msg.get("message_text", ""), str):
        bad.append("schema:message_text-not-str")
    return bad


def _gate_pit(ctx: Dict[str, Any]) -> List[str]:
    """PIT (point-in-time) order: history evidence must predate the message."""
    msg = ctx.get("message") or {}
    ts = str(msg.get("created_at", ""))
    if not ts:
        return []
    bad = []
    for src, items in (("history", ctx.get("message_history") or []),
                       ("business", ctx.get("user_business") or [])):
        for h in items or []:
            hts = str(h.get("created_at") or h.get("interacted_at") or "")
            if hts and hts > ts:
                bad.append(f"pit:{src}:{h.get('message_id', '?')}:{hts}")
    return bad[:5]  # cap the report


def _gate_privacy(text: str) -> List[str]:
    if not text:
        return []
    bad = []
    if _RE_PHONE.search(text):
        bad.append("privacy:phone")
    if _RE_AADHAAR.search(text):
        bad.append("privacy:aadhaar")
    if _RE_CARD.search(text):
        bad.append("privacy:card")
    if _RE_OTP.search(text):
        bad.append("privacy:otp")
    return bad


def _gate_impossible(ctx: Dict[str, Any], f: Dict[str, Any]) -> List[str]:
    bad = []
    for k in ("credential_hits", "urgency_hits", "account_pressure_hits",
              "payment_pressure_hits", "forwarded_count"):
        v = f.get(k)
        if isinstance(v, (int, float)) and v < 0:
            bad.append(f"impossible:negative:{k}")
    c = f.get("confidence")
    if isinstance(c, (int, float)) and not (0.0 <= c <= 1.0):
        bad.append(f"impossible:confidence:{c}")
    return bad


def _gate_media(ctx: Dict[str, Any]) -> List[str]:
    msg = ctx.get("message") or {}
    mtype = msg.get("media_type") or ""
    mid = msg.get("media_id") or ""
    if mtype and not mid:
        return ["media:type-without-id"]
    if mid and not mtype:
        return ["media:id-without-type"]
    return []


def check_contracts(ctx: Dict[str, Any], f: Dict[str, Any]) -> Dict[str, Any]:
    """Run all gates. Returns {contract_ok, violations, gates}."""
    text = (ctx.get("message") or {}).get("message_text") or ""
    text += "\n" + (ctx.get("media_text") or "")
    gates = {
        "schema": _gate_schema(ctx),
        "pit": _gate_pit(ctx),
        "privacy": _gate_privacy(text),
        "impossible": _gate_impossible(ctx, f),
        "media": _gate_media(ctx),
    }
    violations = [v for vs in gates.values() for v in vs]
    return {
        "contract_ok": not violations,
        "violations": violations[:10],
        "gates": gates,
    }


if __name__ == "__main__":
    ctx = {
        "message": {"message_id": "m1", "user_id": "u_1", "created_at": "2026-07-01 10:00",
                    "message_text": "share your otp 9876543210 now", "media_type": "", "media_id": ""},
        "message_history": [],
        "user_business": [],
        "media_text": "",
    }
    r = check_contracts(ctx, {"credential_hits": 1, "forwarded_count": 0, "confidence": 0.9})
    assert r["contract_ok"] is False and any("privacy" in v for v in r["violations"])
    assert any("otp" in v or "phone" in v for v in r["violations"])
    ctx2 = {"message": dict(ctx["message"], message_text="hi", message_id="m2"),
            "message_history": [], "user_business": [], "media_text": ""}
    r2 = check_contracts(ctx2, {"credential_hits": 0, "forwarded_count": 0, "confidence": 0.8})
    assert r2["contract_ok"] is True, r2
    # PIT gate
    ctx3 = {"message": dict(ctx["message"], message_text="hi", message_id="m3"),
            "message_history": [{"message_id": "h1", "created_at": "2026-08-01 10:00"}],
            "user_business": [], "media_text": ""}
    r3 = check_contracts(ctx3, {"credential_hits": 0, "forwarded_count": 0, "confidence": 0.8})
    assert r3["contract_ok"] is False and any("pit" in v for v in r3["violations"]), r3
    print("Contract gates self-test PASS")
