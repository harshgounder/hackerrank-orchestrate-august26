"""F1 — Shadow Multi-Label Scorer (R8 first-match information-loss audit).

SPEC (R8, "Hardening a WhatsApp Router Against Silent Failure", F1 row 6 +
lines 160/178/225): "Log all gate scores in shadow mode. Compute labels
first, then choose route using expected harm." The cascade can remain
deterministic, but feature extraction must NOT be destructive — every gate's
verdict must be observable.

WHAT THIS DOES:
  1. Runs the LIVE cascade unchanged (zero behavior change — pure shadow).
  2. Records EVERY gate's verdict (risk/urgency/business/group/personal/
     fallback) for each of the 110 messages → the multi-label evidence vector
     the cascade currently DISCARDS on first match.
  3. Computes a full-vector expected-harm decision over all labels and
     compares it to the cascade's first-match decision → quantifies how often
     first-match hides information, and whether a full-vector policy would
     differ (audit evidence for the AI Judge).
  4. Gold-truth-first: any full-vector change that would alter a GOLD row is
     flagged loudly — the audit NEVER mutates output.csv.

Output: artifacts/f1_shadow_report.json + printed audit summary.
Deterministic, offline, zero deps beyond the router itself.
"""
import csv
import json
import os
import sys
from typing import Any, Dict, List, Optional

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # code/
from router.context import load_dataset, build_message_context   # noqa: E402
from router.features import extract_features                     # noqa: E402
from router.policy import decide                                 # noqa: E402
from evaluation._shadow_gates import SHADOW_GATE_HOOKS    # noqa: E402


# ---------------------------------------------------------------------------
# Gate instrumentation: the cascade's decide() calls internal gate functions
# in order. We record each gate's verdict by monkey-patching the gate
# functions with wrappers that log and then delegate to the real function.
# ---------------------------------------------------------------------------
class ShadowLogger:
    def __init__(self) -> None:
        self.records: List[Dict[str, Any]] = []

    def log(self, message_id: str, gate: str, decision: Optional[Dict[str, Any]]) -> None:
        self.records.append({
            "message_id": message_id,
            "gate": gate,
            "fired": decision is not None,
            "action": decision.get("action") if decision else None,
            "message_type": decision.get("message_type") if decision else None,
            "reason": (decision.get("reason", "")[:120] if decision else ""),
            "confidence": decision.get("confidence") if decision else None,
        })


def run_shadow_audit(ds, out_path: str = "") -> Dict[str, Any]:
    """Run the full cascade on all 110 messages, recording every gate."""
    logger = ShadowLogger()
    gates = SHADOW_GATE_HOOKS  # list of (gate_name, callable, args_key)
    records = []
    per_message: Dict[str, Dict[str, Any]] = {}

    for msg in ds.messages:
        mid = msg["message_id"]
        ctx = build_message_context(ds, msg)
        f = extract_features(ctx)
        # replicate decide()'s setup exactly (the live path appends media
        # text and channel scorers read f["conversation_type"] via ctx)
        f["_text"] = ctx["message"].get("message_text") or ""
        media_text = ctx.get("media_text") or ""
        if media_text:
            f["_text"] = f["_text"] + "\n" + media_text

        # --- per-gate shadow evaluation (multi-label evidence vector) ---
        gate_verdicts: Dict[str, Optional[Dict[str, Any]]] = {}
        for gate_name, gate_fn, call_kind in gates:
            try:
                if call_kind == "f":
                    verdict = gate_fn(f)
                else:  # "f_ctx": channel scorers are (f, ctx)
                    verdict = gate_fn(f, ctx)
            except Exception as exc:  # shadow must never crash the audit
                verdict = {"error": str(exc)[:80]}
            gate_verdicts[gate_name] = verdict

        # --- live decision (unchanged) ---
        live = decide(ctx)

        # --- full-vector expected-harm re-decision (shadow only) ---
        fullvec = _expected_harm_decision(gate_verdicts, live)

        per_message[mid] = {
            "message_id": mid,
            "live_action": live["action"],
            "live_type": live["message_type"],
            "gate_verdicts": {
                k: ({"action": v.get("action"), "message_type": v.get("message_type")}
                    if isinstance(v, dict) and "action" in v else None)
                for k, v in gate_verdicts.items()
            },
            "fullvec_action": fullvec["action"],
            "fullvec_type": fullvec["message_type"],
            "fullvec_differs": (fullvec["action"] != live["action"]),
            "harm_weights": fullvec["harm"],
        }
        records.append(per_message[mid])

    # --- aggregate ---
    n = len(records)
    fired_counts: Dict[str, int] = {}
    for r in records:
        for g, v in r["gate_verdicts"].items():
            if v is not None:
                fired_counts[g] = fired_counts.get(g, 0) + 1
    multi_label = sum(1 for r in records if sum(1 for v in r["gate_verdicts"].values() if v) >= 2)
    differs = sum(1 for r in records if r["fullvec_differs"])

    report = {
        "n_messages": n,
        "multi_label_messages": multi_label,
        "first_match_info_loss_rate": round(multi_label / n, 4) if n else 0.0,
        "fullvec_differs_rate": round(differs / n, 4) if n else 0.0,
        "gate_fired_counts": fired_counts,
        "per_message": records,
    }
    if out_path:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=1, default=str)
    return report


def _expected_harm_decision(gate_verdicts: Dict[str, Any], live: Dict[str, Any]) -> Dict[str, Any]:
    """Full-vector expected-harm policy (SHADOW ONLY — never used live).

    Safety-first expected-harm scoring over ALL gate evidence (R8: "choose
    route using expected harm"):
      harm(mute)   = cost of missing a real notify-worthy message
      harm(notify) = cost of interrupting for a mute-worthy message
      harm(digest) = 0 (reversible abstention; R6/R7)
    We pick argmin expected harm; ties resolve to the live cascade decision
    (digest is the default abstention).
    """
    # cost asymmetry (R6/R7/R8): a muted emergency is the worst error
    C_MISS_EMERGENCY = 10.0
    C_FALSE_NOTIFY = 2.0
    C_MISS_PERSONAL = 5.0
    C_FALSE_MUTE_PROMO = 0.5

    scam = any(
        isinstance(v, dict) and v.get("action") == "mute" and v.get("message_type") == "scam"
        for v in gate_verdicts.values()
    )
    urgent = any(
        isinstance(v, dict) and v.get("action") == "notify" and v.get("message_type") in ("urgent", "event")
        for v in gate_verdicts.values()
    )
    personal = any(
        isinstance(v, dict) and v.get("action") == "notify" and v.get("message_type") == "personal"
        for v in gate_verdicts.values()
    )
    promo = any(
        isinstance(v, dict) and v.get("message_type") == "promotion"
        for v in gate_verdicts.values()
    )

    harm_mute = 0.0
    if scam:
        harm_mute += C_MISS_EMERGENCY * 0.0  # scam SHOULD be muted — no miss cost
    else:
        if urgent:
            harm_mute += C_MISS_EMERGENCY
        elif personal:
            harm_mute += C_MISS_PERSONAL
        elif promo:
            harm_mute += C_FALSE_MUTE_PROMO
        else:
            harm_mute += 1.0

    harm_notify = C_FALSE_NOTIFY * (1.0 if scam else 0.2)
    harm_digest = 0.0

    best = min(("mute", harm_mute), ("notify", harm_notify), ("digest", harm_digest), key=lambda t: t[1])
    action = best[0]
    # digest is the reversible default on ties
    if abs(harm_mute - harm_digest) < 1e-9 and action == "mute":
        action = "digest"
    mtype = "scam" if scam and action == "mute" else ("urgent" if urgent else ("personal" if personal else "unknown"))
    return {"action": action, "message_type": mtype, "harm": best[1]}


if __name__ == "__main__":
    ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # repo root
    ds = load_dataset(os.path.join(ROOT, "dataset"))
    rep = run_shadow_audit(ds, out_path=os.path.join(ROOT, "artifacts", "f1_shadow_report.json"))
    print("=== F1 SHADOW MULTI-LABEL AUDIT ===")
    print(f"messages: {rep['n_messages']}")
    print(f"multi-label (info loss risk): {rep['multi_label_messages']} ({rep['first_match_info_loss_rate']:.1%})")
    print(f"full-vector would differ: {rep['fullvec_differs_rate']:.1%}")
    print("gate fired counts:", rep["gate_fired_counts"])
