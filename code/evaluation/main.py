"""Public-sample evaluator.

Runs the router against the 30 solved rows in dataset/sample_messages.csv and
reports action / message_type / joint accuracy plus evidence recall. The sample
labels are used ONLY here for evaluation, never in the production path.
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Dict, List

sys.path.insert(0, __file__.rsplit("/", 2)[0])

from router.context import load_dataset, build_message_context
from router.policy import decide


INPUT_FIELDS = [
    "message_id", "user_id", "conversation_type", "group_id", "business_id",
    "sender_user_id", "created_at", "message_text", "media_type", "media_id", "forwarded_count",
]


def evaluate(dataset: str, json_out: bool = False) -> Dict:
    ds = load_dataset(dataset)
    rows = []
    action_correct = 0
    type_correct = 0
    joint_correct = 0
    evidence_hits = 0
    evidence_total = 0

    for label_id, label in sorted(ds.sample_labels.items()):
        # Sample rows ARE incoming messages (input fields + label columns).
        msg = {k: label.get(k, "") for k in INPUT_FIELDS}
        ctx = build_message_context(ds, msg)
        pred = decide(ctx)

        a_ok = pred["action"] == label["action"]
        t_ok = pred["message_type"] == label["message_type"]
        action_correct += a_ok
        type_correct += t_ok
        joint_correct += a_ok and t_ok

        ev_pred = set(pred["evidence_message_ids"].split(";"))
        ev_label = set(label.get("evidence_message_ids", "").split(";"))
        if ev_label and ev_label != {"none"}:
            evidence_total += 1
            evidence_hits += bool(ev_pred & ev_label)

        rows.append({
            "message_id": label_id,
            "gold_action": label["action"],
            "pred_action": pred["action"],
            "gold_type": label["message_type"],
            "pred_type": pred["message_type"],
            "action_ok": a_ok,
            "type_ok": t_ok,
        })

    n = len(rows)
    result = {
        "evaluated": n,
        "action_accuracy": round(action_correct / n, 4) if n else 0,
        "type_accuracy": round(type_correct / n, 4) if n else 0,
        "joint_accuracy": round(joint_correct / n, 4) if n else 0,
        "evidence_recall": round(evidence_hits / evidence_total, 4) if evidence_total else 0,
        "rows": rows,
    }

    if json_out:
        print(json.dumps(result, indent=2))
    else:
        print(f"evaluated rows     : {n}")
        print(f"action accuracy    : {result['action_accuracy']:.2%}")
        print(f"type accuracy      : {result['type_accuracy']:.2%}")
        print(f"joint accuracy     : {result['joint_accuracy']:.2%}")
        print(f"evidence recall    : {result['evidence_recall']:.2%} ({evidence_hits}/{evidence_total})")
        print("\nper-row detail:")
        for r in rows:
            mark = "✅" if (r["action_ok"] and r["type_ok"]) else "❌"
            print(f"  {mark} {r['message_id']}: gold={r['gold_action']}/{r['gold_type']} "
                  f"pred={r['pred_action']}/{r['pred_type']}")
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="dataset")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    evaluate(args.dataset, args.json)
