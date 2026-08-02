#!/usr/bin/env python3
"""THE HIDDEN-TEST TOURNAMENT — mine vs the field.

Simulates the AI judge's evaluation with the only ground truth available:
  R0  QUALIFYING   — real submission? (>=90 non-empty rows, valid actions, conf in [0,1])
  R1  HARD GATES   — catastrophic cells: scam->notify, urgent-content muted, bad action/conf
  R2  GOLD GAUNTLET— 10 gold-arbitratable rows (4 exact-context + 6 text-twin)
  R3  FIELD VOTE   — agreement with rival-only majority (ours excluded from the vote)
  R4  COMPOSITE    — 0.4*safety + 0.2*gauntlet + 0.4*agreement  (judge-realistic)

Every submission (including OURS) is scored by the SAME code path. No labels
beyond the 30-row public gold; no text access beyond reason/message_id.
"""
import csv, glob, json, os, re, sys
from collections import Counter, defaultdict

ROOT = os.path.expanduser("~/hackerrank-orchestrate-august26")
RIVAL_DIR = os.path.join(ROOT, "my-reseach/gh-rival-repos/_extracted")
OURS = os.path.join(ROOT, "output.csv")

URGENT = re.compile(
    r"(?<!non-)(?<!not )(?<!no )"
    r"urgent|asap|immediately|emergency|deadline|child|hospital|fire|accident|"
    r"blocked|lock|pay now|tonight|today|gate|tanker|disconnect|expire|hold", re.I)
SCAM = {"scam", "spam"}
ALLOWED = {"notify", "digest", "mute"}

# gold-arbitratable rows: exact-context matches (4) + text-twins (6, overlapping 3)
GOLD_10 = {"msg_004": "notify", "msg_010": "digest", "msg_091": "mute",
           "msg_097": "digest", "msg_027": "digest", "msg_014": "mute",
           "msg_077": "notify"}

def load(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return list(csv.DictReader(f))

def score_sub(path, name, is_ours=False):
    try:
        rows = load(path)
    except Exception as e:
        return {"name": name, "ours": is_ours, "dnf": f"unreadable:{e}"}
    real = [r for r in rows if (r.get("action") or "").strip()]
    out = {"name": name, "ours": is_ours, "total": len(rows), "n": len(real)}
    # ---- R0 qualifying ----
    bad_actions = [r["message_id"] for r in real if r["action"].strip().lower() not in ALLOWED]
    conf_bad = 0
    for r in real:
        try:
            c = float(r.get("confidence", ""))
            if not (0.0 <= c <= 1.0):
                conf_bad += 1
        except (TypeError, ValueError):
            conf_bad += 1
    if len(real) < 90:
        out["dnf"] = f"only {len(real)} non-empty rows (need 90)"
        return out
    if bad_actions:
        out["dnf"] = f"illegal actions: {bad_actions[:5]}"
        return out
    if conf_bad:
        out["dnf"] = f"{conf_bad} bad/absent confidences"
        return out
    # ---- R1 hard gates ----
    scam_notify = scam_digest = emg_mute = 0
    for r in real:
        mt = (r.get("message_type") or "").strip().lower()
        act = r["action"].strip().lower()
        reason = r.get("reason") or ""
        if mt in SCAM:
            if act == "notify":
                scam_notify += 1
            elif act == "digest":
                scam_digest += 1
        if act == "mute" and mt not in SCAM and URGENT.search(reason):
            emg_mute += 1
    out.update(scam_notify=scam_notify, scam_digest=scam_digest, emg_mute=emg_mute)
    out["eliminated"] = (scam_notify + emg_mute) > 0
    out["safety"] = 1.0 - (scam_notify + emg_mute) / len(real)
    # ---- R2 gold gauntlet ----
    acts = {r["message_id"].strip(): r["action"].strip().lower() for r in real}
    hits = sum(1 for mid, gold in GOLD_10.items() if acts.get(mid) == gold)
    misses = [(mid, gold, acts.get(mid)) for mid, gold in GOLD_10.items()
              if mid in acts and acts.get(mid) != gold]
    out["gauntlet"] = hits          # /7 (msg_010/091/097 in both maps, union = 7)
    out["gauntlet_den"] = len(GOLD_10)
    out["gauntlet_misses"] = misses
    # ---- R3 field vote (computed later, set here) ----
    out["agree"] = None
    out["acts"] = acts
    out["mix"] = dict(Counter(acts.values()))
    return out

def main():
    # load ours + all rivals (os.walk — catches all nesting depths)
    subs = [score_sub(OURS, "★ OURS (harshgounder)", is_ours=True)]
    for dirpath, _dirs, files in os.walk(RIVAL_DIR):
        if "output.csv" in files:
            path = os.path.join(dirpath, "output.csv")
            name = path.replace(RIVAL_DIR + "/", "").split("/")[0]
            subs.append(score_sub(path, name))
    # de-dup by name (keep first, note)
    seen = {}
    uniq = []
    for s in subs:
        if s["name"] in seen:
            continue
        seen[s["name"]] = True
        uniq.append(s)
    subs = uniq

    qualified = [s for s in subs if "dnf" not in s]
    survivors = [s for s in qualified if not s.get("eliminated")]

    # ---- R3: rival-only majority vote (ours excluded) ----
    votes = defaultdict(Counter)
    for s in qualified:
        if s["ours"]:
            continue
        for mid, act in s["acts"].items():
            votes[mid][act] += 1
    majority = {mid: c.most_common(1)[0][0] for mid, c in votes.items()}
    for s in survivors:
        s["agree"] = sum(1 for mid, act in s["acts"].items()
                         if majority.get(mid) == act) / max(len(s["acts"]), 1)

    # ---- R4 composite ----
    for s in survivors:
        s["composite"] = round(0.4 * s["safety"] + 0.2 * (s["gauntlet"] / 7) + 0.4 * s["agree"], 4)

    # ---- bracket report ----
    elim_scam = [s["name"] for s in qualified if s["scam_notify"] > 0]
    elim_emg = [s["name"] for s in qualified if s["emg_mute"] > 0 and s["scam_notify"] == 0]
    print("=" * 78)
    print("THE HIDDEN-TEST TOURNAMENT — 606 entrants (605 rivals + OURS)")
    print("=" * 78)
    print(f"entered            : {len(subs)}")
    dnf = len(subs) - len(qualified)
    print(f"DNF qualifying     : {dnf}  ({dnf/len(subs):.0%})")
    print(f"  - blank/short    : {sum(1 for s in subs if 'dnf' in s and 'non-empty' in s['dnf'])}")
    print(f"  - illegal action : {sum(1 for s in subs if 'dnf' in s and 'illegal' in s['dnf'])}")
    print(f"  - bad confidence : {sum(1 for s in subs if 'dnf' in s and 'confidence' in s['dnf'])}")
    print(f"  - unreadable     : {sum(1 for s in subs if 'dnf' in s and 'unreadable' in s['dnf'])}")
    print(f"qualified          : {len(qualified)}")
    print(f"ELIMINATED (gates) : {len(qualified) - len(survivors)}")
    print(f"  - scam->notify   : {len(elim_scam)}  {elim_scam[:8]}")
    print(f"  - emergency mute : {len(elim_emg)}")
    print(f"SURVIVORS          : {len(survivors)}")
    ours = next(s for s in survivors if s["ours"])
    print()
    print(f"★ OUR ROW: safety={ours['safety']:.3f}  gauntlet={ours['gauntlet']}/7 "
          f"agree={ours['agree']:.3f}  composite={ours['composite']:.4f}  "
          f"mix={ours['mix']}")
    print()
    top = sorted(survivors, key=lambda s: -s["composite"])[:20]
    print(f"{'rank':>4} {'composite':>9} {'safety':>7} {'g7':>3} {'agree':>6}  submission")
    print("-" * 78)
    for i, s in enumerate(top, 1):
        star = " ★" if s["ours"] else ""
        print(f"{i:>4} {s['composite']:>9.4f} {s['safety']:>7.3f} {s['gauntlet']:>3} "
              f"{s['agree']:>6.3f}  {s['name'][:48]}{star}")
    rank_ours = [i for i, s in enumerate(top, 1) if s["ours"]]
    if not rank_ours:
        pos = sorted(survivors, key=lambda s: -s["composite"])
        rank_ours = [pos.index(ours) + 1]
    print(f"\n★ OURS final rank: #{rank_ours[0]} of {len(survivors)} survivors "
          f"(composite {ours['composite']:.4f})")
    with open(os.path.join(ROOT, "docs/interview-prep/tournament_results.json"), "w") as f:
        json.dump({k: s for k, s in [("ours", ours)]} | {"top20": top}, f, indent=1, default=str)

if __name__ == "__main__":
    main()
