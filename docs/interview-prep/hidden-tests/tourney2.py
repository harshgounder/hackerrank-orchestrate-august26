#!/usr/bin/env python3
"""TOURNAMENT 2.0 runner — rival code vs the merged hidden suite."""
import csv, os, shutil, subprocess, sys, time

ROOT = os.path.expanduser("~/hackerrank-orchestrate-august26")
EX = os.path.join(ROOT, "my-reseach/gh-rival-repos/_extracted")
HID = os.path.join(ROOT, "docs/interview-prep/hidden-tests")
DS = os.path.join(ROOT, "dataset")
ARENA = "/tmp/hidden-bench/arena-dataset"
RUN = "/tmp/hidden-bench/runs"
OUTLOG = "/tmp/hidden-bench/logs"
os.makedirs(ARENA, exist_ok=True); os.makedirs(RUN, exist_ok=True); os.makedirs(OUTLOG, exist_ok=True)

# build arena dataset: participant files from real dataset + hidden messages.csv
for f in os.listdir(DS):
    if f in ("messages.csv", "output.csv"):
        continue
    s, d = os.path.join(DS, f), os.path.join(ARENA, f)
    if os.path.isdir(s):
        if os.path.exists(d): shutil.rmtree(d)
        shutil.copytree(s, d)
    else:
        shutil.copy2(s, d)
shutil.copy2(os.path.join(HID, "final_messages.csv"), os.path.join(ARENA, "messages.csv"))
print(f"arena ready: {ARENA} (messages.csv = {sum(1 for _ in open(os.path.join(ARENA,'messages.csv')))-1} hidden rows)", flush=True)

# labels (168 hard-scoreable rows)
labels = {r["message_id"]: r for r in csv.DictReader(open(os.path.join(HID, "final_labels.csv"), newline="", encoding="utf-8"))}
scoreable = {mid for mid, l in labels.items() if l["action"] != "unknown"}
print(f"scoreable rows: {len(scoreable)}", flush=True)

def score(out_csv, name):
    try:
        rows = {r["message_id"]: r for r in csv.DictReader(open(out_csv, newline="", encoding="utf-8", errors="replace"))}
    except Exception as e:
        return None, f"unreadable:{e}"
    if not rows:
        return None, "empty"
    hits = tot = 0
    for mid in scoreable:
        r = rows.get(mid)
        if not r or not (r.get("action") or "").strip():
            continue
        tot += 1
        hits += (r["action"].strip().lower() == labels[mid]["action"])
    if tot == 0:
        return None, "no-match"
    return hits / tot, f"{hits}/{tot}"

# candidate list (same discovery logic)
def candidates():
    out = []
    for d in sorted(os.listdir(EX)):
        p = os.path.join(EX, d)
        if not os.path.isdir(p): continue
        inner = sorted(os.listdir(p))
        if not inner: continue
        repo = os.path.join(p, inner[0])
        for cand in (os.path.join(repo, "code", "main.py"), os.path.join(repo, "main.py")):
            if os.path.exists(cand):
                src = open(cand, encoding="utf-8", errors="replace").read()
                if "--dataset" in src and "--output" in src:
                    out.append((d, cand))
                    break
        else:
            import glob
            for cand in sorted(glob.glob(os.path.join(repo, "*", "main.py"))):
                src = open(cand, encoding="utf-8", errors="replace").read()
                if "--dataset" in src and "--output" in src:
                    out.append((d, cand)); break
    return out

# OURS first
import sys as _s
_s.path.insert(0, os.path.join(ROOT, "code"))
from router.context import load_dataset, build_message_context
from router.policy import decide
ds_ = load_dataset(ARENA)
our_hits = our_tot = 0
with open(os.path.join(RUN, "OURS.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["message_id","action","message_type","reason","confidence","evidence_message_ids"])
    w.writeheader()
    for m in ds_.messages:
        d = decide(build_message_context(ds_, m))
        w.writerow({"message_id": m["message_id"], "action": d["action"], "message_type": d["message_type"],
                    "reason": d["reason"], "confidence": d["confidence"], "evidence_message_ids": d["evidence_message_ids"]})
        if m["message_id"] in scoreable:
            our_tot += 1; our_hits += (d["action"] == labels[m["message_id"]]["action"])
print(f"OURS: {our_hits}/{our_tot} = {our_hits/our_tot:.1%}", flush=True)

results = []
for name, main in candidates():
    t0 = time.time()
    outp = os.path.join(RUN, name.replace("/", "_") + ".csv")
    log = os.path.join(OUTLOG, name.replace("/", "_") + ".log")
    try:
        r = subprocess.run([os.path.join(ROOT, ".venv", "bin", "python"), main,
                            "--dataset", ARENA, "--output", outp],
                           cwd=os.path.dirname(main), capture_output=True, text=True,
                           timeout=120)
        if r.returncode != 0:
            results.append((name, None, f"exit-{r.returncode}"))
            with open(log, "w") as f: f.write(r.stderr[-2000:])
            continue
        if not os.path.exists(outp):
            alt = os.path.join(os.path.dirname(main), "output.csv")
            outp = alt if os.path.exists(alt) else outp
        acc, note = score(outp, name)
        results.append((name, acc, note))
    except subprocess.TimeoutExpired:
        results.append((name, None, "timeout>120s"))
    except Exception as e:
        results.append((name, None, f"err:{e}"))
    print(f"  {name[:50]:52s} {str(results[-1][1]):>8s} {results[-1][2]} ({time.time()-t0:.0f}s)", flush=True)

# report
scored = [r for r in results if r[1] is not None]
dnf = [r for r in results if r[1] is None]
print("\n" + "=" * 70)
print(f"TOURNAMENT 2.0 — {len(scored)} scored / {len(dnf)} DNF, {len(scoreable)} scoreable rows")
print("=" * 70)
print(f"{'rank':>4s} {'acc':>7s}  submission")
tbl = sorted(scored, key=lambda r: -r[1])
for i, (name, acc, note) in enumerate(tbl, 1):
    print(f"{i:4d} {acc:7.1%}  {name[:60]}")
print("\nDNF:")
for name, _, why in dnf:
    print(f"  {name[:50]:52s} {why}")
