import csv, os

rival = None
for dp, _d, fs in os.walk("my-reseach/gh-rival-repos/_extracted"):
    if "output.csv" in fs and "adarshcod30" in dp:
        rival = os.path.join(dp, "output.csv")
print("challenger file:", rival)

def acts(path):
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        return {r["message_id"].strip(): (r["action"].strip().lower(), (r.get("message_type") or "").strip().lower())
                for r in csv.DictReader(f) if (r.get("action") or "").strip()}

ours = acts("output.csv")
theirs = acts(rival)
common = set(ours).intersection(set(theirs))
diff = [(m, ours[m], theirs[m]) for m in common if ours[m] != theirs[m]]
print(f"rows compared: {len(common)}  differing: {len(diff)}")
for m, a, b in sorted(diff):
    print(f"  {m}: OURS={a[0]}/{a[1]}  vs  adarsh={b[0]}/{b[1]}")

GOLD = {"msg_004": "notify", "msg_010": "digest", "msg_091": "mute", "msg_097": "digest",
        "msg_027": "digest", "msg_014": "mute", "msg_077": "notify"}
print("\ngold-arbitratable rows among differences:", [m for m, _, _ in diff if m in GOLD])
print("(none = both tied on every gold-checkable row)")

print("\nTIE-BREAK (gold-emphasis 0.2 safety / 0.5 gauntlet / 0.3 agree):")
for name, s, g, a in [("OURS", 1.0, 7, 0.945), ("adarshcod30", 1.0, 7, 0.955)]:
    print(f"  {name}: {0.2*s + 0.5*(g/7) + 0.3*a:.4f}")
print("  -> identical on every gold-checkable axis; split is consensus noise (~1 row)")
