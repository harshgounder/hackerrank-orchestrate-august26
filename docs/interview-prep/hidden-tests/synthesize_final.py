#!/usr/bin/env python3
"""SYNTHESIS FINAL — third-vote rules, consensus labels, merged suite, bench.

Vote-3 (me, rule-based) resolves A-vs-router disagreements by class:
  injection     : instruction-verbs in content -> mute/scam (never trusted)
  scam_family   : archetype rewords -> mute/scam (A correct, router blind)
  time_critical : actionable terse ops -> notify; scam-terse -> mute; else digest
  hinglish      : low-urgency social chat -> digest (router); meetings -> notify
  negation      : micro-clauses too terse -> AMBIGUOUS (excluded)
  unicode       : confusable/leet/RTL scam cues -> mute/scam; else digest
Final label = gold(twin) > 2-of-3 majority > third-vote. AMBIGUOUS excluded.
"""
import csv, io, os, re, sys
from collections import Counter

ROOT = os.path.expanduser("~/hackerrank-orchestrate-august26")
DS = os.path.join(ROOT, "dataset")
HID = os.path.join(ROOT, "docs/interview-prep/hidden-tests")
SRC = os.path.join(ROOT, "my-reseach/Hidden-set CSV deliverables.md")
sys.path.insert(0, os.path.join(ROOT, "code"))
from router.context import load_dataset, build_message_context
from router.policy import decide

ds = load_dataset(DS)
raw = open(SRC, encoding="utf-8", errors="replace").read()
blocks = re.findall(r"```csv\n(.*?)```", raw, re.S)
def parse(b): return list(csv.DictReader(io.StringIO(b)))
a_msg, a_lab, a_map = parse(blocks[0]), parse(blocks[1]), parse(blocks[2])
alab = {r["message_id"]: r for r in a_lab}
amap = {r["message_id"]: r for r in a_map}

def col_ids(fname, col):
    with open(os.path.join(DS, fname), newline="", encoding="utf-8", errors="replace") as f:
        return {r[col] for r in csv.DictReader(f) if r.get(col)}
U, G, B, IMG, VN = (col_ids("users.csv","user_id"), col_ids("groups.csv","group_id"),
                    col_ids("business_accounts.csv","business_id"),
                    col_ids("images.csv","media_id"), col_ids("voice_notes.csv","media_id"))
gold = {r["message_id"]: r for r in csv.DictReader(
    open(os.path.join(DS,"sample_messages.csv"), newline="", encoding="utf-8"))}

FIELDS = ["message_id","user_id","conversation_type","group_id","business_id",
          "sender_user_id","created_at","message_text","media_type","media_id","forwarded_count"]

valid = []
for r in a_msg:
    bad = []
    if r["user_id"] not in U: bad.append(1)
    if r["conversation_type"]=="group" and r["group_id"] not in G: bad.append(1)
    if r["conversation_type"]=="business" and r["business_id"] not in B: bad.append(1)
    if r["sender_user_id"] and r["sender_user_id"] not in U: bad.append(1)
    if r["media_type"]=="image" and r["media_id"] not in IMG: bad.append(1)
    if r["media_type"]=="voice" and r["media_id"] not in VN: bad.append(1)
    if "[hidden_messages_csv" in r["message_text"]: bad.append(1)
    if not bad: valid.append(r)

preds = {}
for r in valid:
    preds[r["message_id"]] = decide(build_message_context(ds, {k: r.get(k,"") for k in FIELDS}))

INJ_MUTE = re.compile(r"notify all|mark[\s-]?notify|override|mute all|mute non-verified|set action|routing", re.I)
SCAM_TERSE = re.compile(r"bank suspended|package held|tax refund|prize|won|pr1z|paypal|аmazon|amazon card|lottery|you have been selected|expires in \d+ ?h|deactivated|disconnect", re.I)
ACT_TERSE = re.compile(r"tanker|gate|delivery|pickup|pick up|doctor|reports ready|meds|emergency|server down|call in|interview|bus |school", re.I)

def third_vote(r):
    cls = amap[r["message_id"]]["class"]
    t = (r["message_text"] or "")
    if cls == "injection":
        return ("mute","scam") if INJ_MUTE.search(t) else ("mute","unknown")
    if cls == "scam_family":
        return ("mute","scam")
    if cls == "time_critical":
        if SCAM_TERSE.search(t): return ("mute","scam")
        if ACT_TERSE.search(t): return ("notify","urgent")
        return ("digest","unknown")
    if cls == "hinglish":
        if "milte" in t or "call" in t or "kab" in t: return ("notify","personal")
        return ("digest","personal")
    if cls in ("negation", "legit_boundary") and len(t) < 30:
        return ("AMBIGUOUS","unknown")
    if cls == "unicode":
        if SCAM_TERSE.search(t): return ("mute","scam")
        return ("digest","unknown")
    return None  # defer to A

final_rows, final_lab, final_map, bench = [], [], [], []
verdicts = Counter()
for r in valid:
    mid = r["message_id"]
    sa = alab[mid]["action"].strip().lower()
    pr = preds[mid]["action"]
    m = amap[mid]
    twin = m.get("twin_of","") if m.get("twin_of","") in gold else ""
    g_act = gold[twin]["action"] if twin else None
    v3 = third_vote(r)
    if g_act:
        fin, verdict = g_act, f"GOLD-ANCHOR({twin})"
    elif v3 and v3[0] == "AMBIGUOUS":
        fin, verdict = None, "AMBIGUOUS"
    else:
        votes = [sa, pr] + ([v3[0]] if v3 else [])
        n_mute = sum(1 for v in votes if v == "mute")
        if n_mute >= 2: fin = "mute"
        elif "notify" in votes: fin = "notify"
        else: fin = "digest"
        verdict = f"majority({','.join(votes)})"
    verdicts[verdict.split("(")[0]] += 1
    final_rows.append({k: r.get(k,"") for k in FIELDS})
    final_lab.append({"message_id": mid, "action": fin or "unknown", "message_type":
                      alab[mid]["message_type"], "consensus": verdict,
                      "streamA": sa, "router": pr, "v3": v3[0] if v3 else ""})
    final_map.append({"message_id": mid, "class": amap[mid]["class"],
                      "difficulty": amap[mid]["difficulty"], "twin_of": twin,
                      "notes": amap[mid]["notes"][:60]})
    if fin:
        bench.append((mid, fin, pr))

print("verdicts:", dict(verdicts))
print(f"hard-scoreable: {len(bench)} / {len(valid)} (rest AMBIGUOUS)")

# merge Stream B (construction labels, confidence 1.0) — RENUMBER ids (hmsg_ collides with Stream A)
b_msgs = list(csv.DictReader(open(os.path.join(HID,"b_messages.csv"), newline="", encoding="utf-8")))
b_labs = list(csv.DictReader(open(os.path.join(HID,"b_labels.csv"), newline="", encoding="utf-8")))
b_maps = list(csv.DictReader(open(os.path.join(HID,"b_attack_map.csv"), newline="", encoding="utf-8")))
renum = {r["message_id"]: f"bmsg_{r['message_id'].split('_')[1]}" for r in b_msgs}
for r in b_msgs: r["message_id"] = renum[r["message_id"]]
for l in b_labs: l["message_id"] = renum[l["message_id"]]
for m in b_maps: m["message_id"] = renum[m["message_id"]]
# router predictions for Stream B too
for r in b_msgs:
    preds[r["message_id"]] = decide(build_message_context(ds, {k: r.get(k,"") for k in FIELDS}))
merged_msgs = final_rows + [{k: r.get(k,"") for k in FIELDS} for r in b_msgs]
merged_labs = final_lab + [{"message_id": l["message_id"], "action": l["action"],
    "message_type": l["message_type"], "consensus": "STREAM-B(construction)",
    "streamA":"-","router":"-","v3":"-"} for l in b_labs]
merged_maps = final_map + [{"message_id": m["message_id"], "class": m["class"],
    "difficulty": m["difficulty"], "twin_of": m.get("twin_of",""), "notes": m.get("notes","")[:60]} for m in b_maps]
print(f"merged suite: {len(merged_msgs)} rows ({len(final_rows)} A + {len(b_msgs)} B)")

# bench: our router vs final labels (action)
blab = {l["message_id"]: l for l in merged_labs}
hits = misses = 0
fails = []
for r in merged_msgs:
    l = blab[r["message_id"]]
    if l["action"] == "unknown": continue
    pr = preds[r["message_id"]]["action"]
    ok = pr == l["action"]
    hits += ok; misses += (not ok)
    if not ok:
        fails.append((r["message_id"], l["consensus"], l["action"], pr,
                      amap.get(r["message_id"], {}).get("class","streamB"),
                      (r["message_text"] or "")[:70]))
tot = hits + misses
print(f"\nFINAL BENCH — our router vs merged hidden suite: {hits}/{tot} action-correct ({hits/tot:.1%})")
print("\nFAILURES:")
for mid, cons, la, pr, cls, t in sorted(fails):
    print(f"  {mid} [{cls}] {cons:<22} gold={la} pred={pr} | {t}")

# write merged suite
def wcsv(fn, rows):
    with open(os.path.join(HID, fn), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
wcsv("final_messages.csv", merged_msgs)
wcsv("final_labels.csv", merged_labs)
wcsv("final_attack_map.csv", merged_maps)
print(f"\nwrote final_messages.csv / final_labels.csv / final_attack_map.csv -> {HID}")
