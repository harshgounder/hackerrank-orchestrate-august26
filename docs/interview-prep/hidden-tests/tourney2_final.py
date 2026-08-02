#!/usr/bin/env python3
"""TOURNAMENT 2.0 FINAL — full field, deps installed, subcommand-CLI adapted."""
import csv, glob, os, subprocess
from collections import defaultdict

ROOT = os.path.expanduser("~/hackerrank-orchestrate-august26")
EX = os.path.join(ROOT, "my-reseach/gh-rival-repos/_extracted")
HID = os.path.join(ROOT, "docs/interview-prep/hidden-tests")
ARENA = "/tmp/hidden-bench/arena-dataset"
RUN = "/tmp/hidden-bench/runs"
OUTLOG = "/tmp/hidden-bench/logs3"
os.makedirs(OUTLOG, exist_ok=True)

labels = {r["message_id"]: r for r in csv.DictReader(open(os.path.join(HID, "final_labels.csv"), newline="", encoding="utf-8"))}
scoreable = {mid for mid, l in labels.items() if l["action"] != "unknown"}

def score(out_csv):
    try:
        rows = {r["message_id"]: r for r in csv.DictReader(open(out_csv, newline="", encoding="utf-8", errors="replace"))}
    except Exception:
        return None, "unreadable"
    hits = tot = 0
    for mid in scoreable:
        r = rows.get(mid)
        if not r or not (r.get("action") or "").strip():
            continue
        tot += 1
        hits += (r["action"].strip().lower() == labels[mid]["action"])
    return (hits/tot, f"{hits}/{tot}") if tot else (None, "no-match")

def find_main(name):
    p = os.path.join(EX, name)
    if not os.path.isdir(p):
        # partial-name match (truncated dirs)
        cands = [d for d in os.listdir(EX) if d.startswith(name)]
        p = os.path.join(EX, cands[0]) if cands else None
    if not p or not os.path.isdir(p):
        return None
    inner = sorted(os.listdir(p))
    if not inner: return None
    repo = os.path.join(p, inner[0])
    for c in (os.path.join(repo, "code", "main.py"), os.path.join(repo, "main.py")):
        if os.path.exists(c): return c
    g = sorted(glob.glob(os.path.join(repo, "*", "main.py")))
    return g[0] if g else None

# candidates: forks with code/main.py (custom-router) + root/deep mains
cands = {}
for d in sorted(os.listdir(EX)):
    m = find_main(d)
    if m:
        src = open(m, encoding="utf-8", errors="replace").read()
        if "argparse" in src and ("--dataset" in src or "--output" in src):
            cands[d] = m
        elif "run" in src and "argparse" in src:
            cands[d] = m  # subcommand CLIs
print(f"candidates: {len(cands)}")

py = os.path.join(ROOT, ".venv", "bin", "python")
results = {}
for name, main in cands.items():
    outp = os.path.join(RUN, "f_" + name[:40] + ".csv")
    log = os.path.join(OUTLOG, name[:40] + ".log")
    done = False
    for argv in (["--dataset", ARENA, "--output", outp],
                 ["run", "--dataset", ARENA, "--output", outp],
                 ["run", ARENA, outp],
                 ["--dataset", ARENA]):
        try:
            r = subprocess.run([py, main] + argv, cwd=os.path.dirname(main),
                               capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired:
            continue
        candidates_out = [outp, os.path.join(os.path.dirname(main), "output.csv"),
                          os.path.join(os.getcwd(), "output.csv")]
        for cand in candidates_out:
            if os.path.exists(cand) and os.path.getsize(cand) > 100:
                acc, note = score(cand)
                if acc is not None:
                    results[name] = (acc, note, " ".join(argv))
                    done = True
                    break
        if done: break
        with open(log, "w") as f:
            f.write("ARGS: " + " ".join(argv) + "\nRC:" + str(r.returncode) + "\n" + r.stderr[-800:])
    if not done:
        results[name] = (None, "DNF", "")

# merge the original 11 (from tourney2 run) that may have been skipped here
orig = {"AarushVarma00__orchestrate-message-router__main": (0.4702, "79/168"),
        "Aqureshi106__hackerrank-orchestrate-august26__main": (0.4524, "76/168"),
        "DiyaVj__hackerrank-orchestrate-august26__main": (0.3452, "58/168"),
        "Pranjal360Agarwal__hackerrank-orchestrate-august26__main": (0.4821, "81/168"),
        "Shiva-Preetham__Message-Notification-Router__main": (0.4643, "78/168"),
        "Venkat-Kolasani__hackerrank-orchestrate-august26__main": (0.4048, "68/168"),
        "anshurishabh__Hackerrank-orchestrate-august26__main": (0.4821, "81/168"),
        "haydenmlh__hackerrank-orchestrate-august26__main": (0.3155, "53/168"),
        "lilre11__hackerrank-orchestrate-august26__main": (0.1310, "22/168"),
        "patilll83__hackerrank-orchestrate-august26__main": (0.4821, "81/168"),
        "pulkitgxrg__hackerrank-orchestrate-august26__main": (0.3869, "65/168")}
for n, (a, note) in orig.items():
    if n not in results:
        results[n] = (a, note, "orig-run")

scored = [(n, r) for n, r in results.items() if r[0] is not None]
dnf = [(n, r) for n, r in results.items() if r[0] is None]
print("=" * 74)
print(f"TOURNAMENT 2.0 FINAL — {len(scored)} scored / {len(dnf)} DNF")
print("=" * 74)
for i, (n, (a, note, args)) in enumerate(sorted(scored, key=lambda x: -x[1][0]), 1):
    print(f"{i:3d} {a:7.1%} {n[:52]:54s} {note}")
print(f"\nDNF ({len(dnf)}):")
for n, r in dnf:
    print(f"  {n[:52]:54s} {r[1]}")
