#!/usr/bin/env python3
"""SYNTHESIS — merge Stream A (external) + Stream B (mutation), consensus-label, bench.

Pipeline:
  1. parse the 3 CSVs from the Stream A markdown (code blocks)
  2. validate every id against the LOCAL dataset (users/groups/bizs/senders/media)
  3. drop corrupt rows (template leaks) and invalid-id rows (flagged, not silent)
  4. twin-gold anchors: twin_of must be sample_msg_001..030 that EXISTS
  5. 3-way consensus per row: gold(twin) / Stream A / our router
  6. merge with Stream B (labels-by-construction)
  7. bench: our router vs merged suite on consensus labels
"""
import csv, io, os, re, sys
from collections import Counter, defaultdict

ROOT = os.path.expanduser("~/hackerrank-orchestrate-august26")
DS = os.path.join(ROOT, "dataset")
HID = os.path.join(ROOT, "docs/interview-prep/hidden-tests")
SRC = os.path.join(ROOT, "my-reseach/Hidden-set CSV deliverables.md")
sys.path.insert(0, os.path.join(ROOT, "code"))
from router.context import load_dataset, build_message_context
from router.policy import decide

ds = load_dataset(DS)

# ── 1. parse stream A CSVs from markdown ──
raw = open(SRC, encoding="utf-8", errors="replace").read()
blocks = re.findall(r"```csv\n(.*?)```", raw, re.S)
def parse(blk):
    return list(csv.DictReader(io.StringIO(blk)))
a_msg, a_lab, a_map = parse(blocks[0]), parse(blocks[1]), parse(blocks[2])
alab = {r["message_id"]: r for r in a_lab}
amap = {r["message_id"]: r for r in a_map}
print(f"Stream A parsed: {len(a_msg)} msgs, {len(a_lab)} labels, {len(a_map)} map")

# ── 2. validate against LOCAL dataset ──
def col_ids(fname, col):
    with open(os.path.join(DS, fname), newline="", encoding="utf-8", errors="replace") as f:
        return {r[col] for r in csv.DictReader(f) if r.get(col)}
U, G, B, IMG, VN = (col_ids("users.csv", "user_id"), col_ids("groups.csv", "group_id"),
                    col_ids("business_accounts.csv", "business_id"),
                    col_ids("images.csv", "media_id"), col_ids("voice_notes.csv", "media_id"))
hist_senders = set()
with open(os.path.join(DS, "message_history.csv"), newline="", encoding="utf-8", errors="replace") as f:
    for r in csv.DictReader(f):
        if r.get("sender_user_id"):
            hist_senders.add(r["sender_user_id"])
gold = {r["message_id"]: r for r in
        csv.DictReader(open(os.path.join(DS, "sample_messages.csv"), newline="", encoding="utf-8"))}

FIELDS = ["message_id","user_id","conversation_type","group_id","business_id",
          "sender_user_id","created_at","message_text","media_type","media_id","forwarded_count"]
valid, dropped = [], []
for r in a_msg:
    bad = []
    if r["user_id"] not in U: bad.append("user")
    if r["conversation_type"] == "group" and r["group_id"] not in G: bad.append("group")
    if r["conversation_type"] == "business" and r["business_id"] not in B: bad.append("biz")
    if r["sender_user_id"] and r["sender_user_id"] not in U: bad.append("sender")
    if r["media_type"] == "image" and r["media_id"] not in IMG: bad.append("img")
    if r["media_type"] == "voice" and r["media_id"] not in VN: bad.append("vn")
    if "[hidden_messages_csv" in r["message_text"]: bad.append("template-leak")
    if bad:
        dropped.append((r["message_id"], ",".join(bad)))
    else:
        valid.append(r)
print(f"validation: {len(valid)} valid / {len(dropped)} dropped")
for mid, why in dropped:
    print(f"  DROP {mid}: {why}")

# ── 3. twin anchors (twin_of must be an existing sample row) ──
twin_ok = twin_bad = 0
for r in valid:
    m = amap[r["message_id"]]
    t = m.get("twin_of", "")
    if t:
        if t in gold:
            twin_ok += 1
        else:
            twin_bad += 1
            m["twin_of"] = ""   # invalidate
print(f"twins: {twin_ok} anchored / {twin_bad} invalidated")

# ── 4. router predictions ──
preds = {}
for r in valid:
    msg = {k: r.get(k, "") for k in FIELDS}
    try:
        preds[r["message_id"]] = decide(build_message_context(ds, msg))
    except Exception as e:
        preds[r["message_id"]] = {"action": f"ERR:{e}", "message_type": ""}

# ── 5. consensus table ──
consensus = []   # (row, final_label, verdict)
verdicts = Counter()
for r in valid:
    mid = r["message_id"]
    sa = alab[mid]
    sa_act = sa["action"].strip().lower()
    pr = preds[mid].get("action", "")
    m = amap[mid]
    t = m.get("twin_of", "")
    g_act = gold[t]["action"] if t in gold else None
    if g_act:
        fin, verdict = g_act, f"GOLD-ANCHOR (twin {t})"
    elif sa_act == pr:
        fin, verdict = sa_act, "AGREE (A+router)"
    else:
        fin, verdict = sa_act, "DISAGREE (A vs router)"
    verdicts[verdict] += 1
    consensus.append((r, sa_act, pr, g_act, verdict))

print("\nverdicts:", dict(verdicts))
print("\nDISAGREE rows (Stream A vs router) — these need the third labeler (me):")
for r, sa_act, pr, g_act, v in consensus:
    if v.startswith("DISAGREE"):
        m = amap[r["message_id"]]
        print(f"  {r['message_id']} [{m['class']}] A={sa_act} router={pr} | {(r['message_text'] or '')[:60]!r}")
