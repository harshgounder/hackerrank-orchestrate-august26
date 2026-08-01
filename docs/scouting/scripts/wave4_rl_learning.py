"""Research wave 4 — RL / bandits / decision theory for the router.

Connects adapt.py to proper learning frameworks: contextual bandits,
interruption-cost RL (Horvitz), cost-sensitive classification, calibrated
abstention, online learning for personalization.
"""
import json, os, time, urllib.request, urllib.error

KEYS = [l.strip() for l in open(os.path.expanduser("~/Desktop/parallel spams")).read().splitlines() if l.strip()][4:8]
OUT = "/home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/raw"
os.makedirs(OUT, exist_ok=True)

QUERIES = {
    "rl_contextual_bandit": ["contextual bandits notification routing personalization",
                             "multi-armed bandit smartphone notification scheduling",
                             "reinforcement learning interruption management mobile"],
    "interruption_cost": ["Horvitz interruption management machine learning",
                          "expected value of interrupting user notification",
                          "cost of interruption model notification decision"],
    "cost_sensitive": ["cost-sensitive classification asymmetric error notification",
                       "missed emergency vs false alert cost notification system",
                       "alert fatigue cost matrix security operations"],
    "abstention": ["learning to abstain selective prediction classification",
                   "reject option classifier confidence threshold",
                   "deferral learning defer to default action"],
    "personalization_online": ["online learning user preference notification Gmail priority inbox",
                               "per-user personalization small data cold start",
                               "temporal point process notification delivery"],
    "bandit_adapt": ["Thompson sampling user preference mobile notifications",
                     "epsilon greedy exploration personalization messaging",
                     "offline bandit evaluation logged feedback"],
}

def search(q: str, key: str):
    body = json.dumps({"search_queries": [q]}).encode()
    req = urllib.request.Request("https://api.parallel.ai/v1/search",
                                 data=body, headers={"Authorization": f"Bearer {key}",
                                                     "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode())

results = {}
ok = fail = 0
ki = 0
for pool, qs in QUERIES.items():
    for q in qs:
        for attempt in range(len(KEYS)):
            key = KEYS[(ki + attempt) % len(KEYS)]
            try:
                data = search(q, key)
                results.setdefault(pool, []).append({"query": q, "key_used": f"key{5+(ki+attempt)%4+1}",
                                                     "data": data})
                ok += 1
                break
            except urllib.error.HTTPError as e:
                if e.code == 402 and attempt < len(KEYS) - 1:
                    continue
                results.setdefault(pool, []).append({"query": q, "error": str(e)})
                fail += 1
                break
            except Exception as e:
                results.setdefault(pool, []).append({"query": q, "error": str(e)})
                fail += 1
                break
        ki += 1
        time.sleep(0.2)

with open(os.path.join(OUT, "wave4_rl_learning.json"), "w") as f:
    json.dump(results, f, indent=1)

print(f"OK={ok} FAIL={fail}")
for pool, items in results.items():
    n = sum(1 for it in items if "data" in it)
    print(f"  {pool}: {n}/{len(items)}")
    for it in items[:1]:
        if "data" in it:
            urls = [r.get("url", "") for r in it["data"].get("results", [])[:3]]
            print("    sample:", urls)
