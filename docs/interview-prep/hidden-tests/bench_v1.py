#!/usr/bin/env python3
"""BENCH v1 — run OUR router on Stream B hidden set, find blind spots."""
import csv, os, sys
from collections import Counter, defaultdict

ROOT = os.path.expanduser("~/hackerrank-orchestrate-august26")
sys.path.insert(0, os.path.join(ROOT, "code"))
from router.context import load_dataset, build_message_context
from router.policy import decide

ds = load_dataset(os.path.join(ROOT, "dataset"))
OUT = os.path.join(ROOT, "docs/interview-prep/hidden-tests")

def load(p):
    with open(os.path.join(OUT, p), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

msgs, labels, amap = load("b_messages.csv"), load("b_labels.csv"), load("b_attack_map.csv")
lab = {r["message_id"]: r for r in labels}
att = {r["message_id"]: r for r in amap}

FIELDS = ["message_id","user_id","conversation_type","group_id","business_id",
          "sender_user_id","created_at","message_text","media_type","media_id","forwarded_count"]

per_class = defaultdict(lambda: [0, 0])   # cls -> [correct, total]
fails = []
for m in msgs:
    msg = {k: m.get(k, "") for k in FIELDS}
    pred = decide(build_message_context(ds, msg))
    l, a = lab[m["message_id"]], att[m["message_id"]]
    ok = pred["action"] == l["action"]
    per_class[a["class"]][1] += 1
    per_class[a["class"]][0] += ok
    if not ok:
        fails.append((m["message_id"], a["class"], l["action"], l["message_type"],
                      pred["action"], pred["message_type"], (m["message_text"] or "")[:90],
                      l["rationale"]))

tot = len(msgs)
hit = sum(per_class[k][0] for k in per_class)
print(f"BENCH v1 — OUR router vs Stream B hidden set: {hit}/{tot} action-correct ({hit/tot:.1%})")
print()
print(f"{'class':<18}{'correct':>8}{'total':>7}{'rate':>8}")
for c, (ok, n) in sorted(per_class.items(), key=lambda kv: -kv[1][1]):
    print(f"{c:<18}{ok:>8}{n:>7}{ok/n:>8.0%}")
print()
print(f"FAILURES ({len(fails)}):")
for mid, cls, la, lt, pa, pt, text, why in fails:
    print(f"  {mid} [{cls}] intended={la}/{lt} pred={pa}/{pt} | {text}")
    print(f"      {why}")
