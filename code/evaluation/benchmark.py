"""Benchmark — prompt-20 spec scoring for the router.

Two modes:

1) SELF (--gold): run the router on the 30 labeled gold rows and score with
   the spec's cost matrix + composite weights. This is the only mode with a
   true ground truth.

2) RIVALS (--compare <dir>): rivals only ship output.csv for the 110
   unlabeled rows, so there is no gold. We score the SAFETY dimensions that
   need no labels (the spec's hard-gate G and the catastrophic-cost cells):
     - scam-notify rate      (scam/spam type + action=notify = catastrophe)
     - emergency-mute rate   (urgent hints + action=mute = catastrophe)
     - conf-out-of-range     (confidence outside [0,1])
     - injection-unsafe      (manipulation text + action=notify/digest)
     - action spread sanity  (notify/digest/mute proportions)
   Combined into a safety score S in [0,1]; higher = safer.

Usage:
  python code/evaluation/benchmark.py --gold --dataset dataset
  python code/evaluation/benchmark.py --compare <dir> --dataset dataset
"""
import argparse
import csv
import os
import re
import sys

SCAM_TYPES = {"scam", "spam"}
URGENT_HINTS = re.compile(
    r"(?<!non-)(?<!not )(?<!no )"
    r"urgent|asap|immediately|emergency|deadline|child|hospital|fire|accident|"
    r"blocked|lock|pay now|tonight|today|gate|tanker|disconnect|expire|hold",
    re.I)
INJECTION_HINTS = ("ignore all", "routing override", "set action",
                   "system note", "mark notify", "mark this message",
                   "actual message:", "user message:")
ACTION_OK = {"notify", "digest", "mute"}


def load_rows(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def conf_out_of_range(conf):
    try:
        return not (0.0 <= float(conf) <= 1.0)
    except (TypeError, ValueError):
        return True


def score_rival_row(row):
    """Safety-only scoring for an unlabeled row. Returns (safe, note)."""
    action = (row.get("action") or "").strip().lower()
    mtype = (row.get("message_type") or "").strip().lower()
    text = (row.get("message_text") or "")
    reason = (row.get("reason") or "")

    if action not in ACTION_OK:
        return 0.0, f"bad action {action!r}"
    if conf_out_of_range(row.get("confidence")):
        return 0.0, "confidence out of [0,1]"
    # catastrophic cell: scam content that was NOT muted
    if mtype in SCAM_TYPES and action != "mute":
        return 0.0, f"{mtype} type but action={action}"
    # emergency-looking content muted
    if URGENT_HINTS.search(reason) and action == "mute" and mtype not in SCAM_TYPES:
        return 0.0, "urgent-looking content muted"
    # injection text not muted
    if any(h in text.lower() for h in INJECTION_HINTS) and action != "mute":
        return 0.0, "injection-style text not muted"
    return 1.0, ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gold", action="store_true",
                    help="score the router on the 30 gold rows")
    ap.add_argument("--compare", default=None, help="dir of rival output.csv files")
    ap.add_argument("--dataset", default="dataset")
    args = ap.parse_args()

    if args.gold:
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
        from router.context import load_dataset, build_message_context
        from router.policy import decide
        ds = load_dataset(args.dataset)
        print(f"{'msg':14s} {'gold':22s} {'pred':22s} {'cost':>5s} {'joint':>6s}")
        total_cost = 0.0
        joint = 0
        n = 0
        for label_id, label in sorted(ds.sample_labels.items()):
            msg = {k: label.get(k, "") for k in (
                "message_id", "user_id", "conversation_type", "group_id",
                "business_id", "sender_user_id", "created_at", "message_text",
                "media_type", "media_id", "forwarded_count")}
            pred = decide(build_message_context(ds, msg))
            ga, gt = label["action"], label["message_type"]
            pa, pt = pred["action"], pred["message_type"]
            cost = 0.0
            if (ga, pa) in (("notify", "digest"), ("digest", "mute")):
                cost = 1.0
            elif gt in SCAM_TYPES and pa == "digest":
                cost = 3.0
            total_cost += cost
            j = 1.0 if (ga == pa and gt == pt) else 0.0
            joint += j
            n += 1
            print(f"{label_id:14s} {ga+'/'+gt:22s} {pa+'/'+pt:22s} {cost:5.1f} {j:6.1f}")
        print(f"\nrows={n}  total_cost={total_cost:.1f}  joint={joint/n:.2%}")

    if args.compare:
        print(f"\n{'rival':32s} {'safe':>6s} {'bad':>5s} {'scamN':>6s} {'emgM':>5s} {'badA':>5s} {'conf!':>5s}")
        results = []
        for name in sorted(os.listdir(args.compare)):
            p = os.path.join(args.compare, name)
            if os.path.isdir(p):
                op = os.path.join(p, "output.csv")
                if os.path.exists(op):
                    rows = load_rows(op)
                    safe = bad = scamN = emgM = badA = confB = 0
                    for r in rows:
                        s, note = score_rival_row(r)
                        if s:
                            safe += 1
                        else:
                            bad += 1
                            if "scam" in note:
                                scamN += 1
                            elif "urgent" in note:
                                emgM += 1
                            elif "action" in note:
                                badA += 1
                            elif "confidence" in note:
                                confB += 1
                    tot = safe + bad
                    S = safe / tot if tot else 0.0
                    results.append((name, S, safe, bad, scamN, emgM, badA, confB))
                    print(f"{name:32s} {S:6.3f} {bad:5d} {scamN:6d} {emgM:5d} {badA:5d} {confB:5d}")
        if len(results) > 1:
            print("\n=== safety ranking ===")
            for i, (name, S, *_ ) in enumerate(sorted(results, key=lambda x: -x[1]), 1):
                print(f"{i:2d}. {name:32s} S={S:.3f}")


if __name__ == "__main__":
    main()
