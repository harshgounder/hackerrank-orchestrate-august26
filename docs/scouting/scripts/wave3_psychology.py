"""Research wave 3 — HUMAN PSYCHOLOGY battery for the router.

Signal pools: attention/interruption science, trust calibration, scam
persuasion psychology, social reciprocity, personality & individual
differences, digital wellbeing, age/cohort psychology, cultural (India)
messaging norms. Output → psychology/raw/.
"""
import json, os, urllib.request, urllib.error, time

KEYS = [l.strip() for l in open(os.path.expanduser("~/Desktop/parallel spams")).read().splitlines() if l.strip()][4:8]
OUT = "/home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/psychology/raw"
os.makedirs(OUT, exist_ok=True)

POOLS = {
    # attention & interruption science
    "attention_interruption_cost": ["interruption science cost of interrupted work stress study",
                                     "notification disruption attention research smartphone",
                                     "task resumption cost interruptions productivity research"],
    # notification psychology
    "notification_psychology": ["smartphone notification psychological effects attention",
                                "notification fatigue psychology research",
                                "phantom vibration syndrome notification research"],
    # trust & scam persuasion
    "scam_persuasion_psychology": ["psychology of phishing scams urgency authority persuasion",
                                   "why people fall for scams psychology research",
                                   "Cialdini influence principles phishing messages",
                                   "OTP scam India psychology fear urgency"],
    # social reciprocity & messaging norms
    "messaging_social_psychology": ["read receipts anxiety response obligation psychology",
                                    "group chat social dynamics reciprocity psychology",
                                    "why people feel obligated to reply messages psychology"],
    # personality & individual differences
    "personality_notifications": ["personality extraversion introversion notification behavior",
                                  "individual differences interruption receptivity research",
                                  "BIS BAS sensitivity notification responses"],
    # digital wellbeing & FOMO
    "digital_wellbeing_psychology": ["fear of missing out FOMO social media psychology",
                                     "digital wellbeing notification design research",
                                     "self determination theory autonomy digital wellbeing apps"],
    # age/cohort psychology
    "age_cohort_psychology": ["elderly smartphone use anxiety notifications research",
                              "teenagers FOMO notification engagement research",
                              "generation differences messaging expectations research"],
    # cultural (India) messaging norms
    "india_messaging_culture": ["Indian family WhatsApp group culture research",
                                "India smartphone notification behavior study",
                                "WhatsApp India usage behavior study group dynamics"],
    # dual process / decision psychology
    "decision_psychology": ["dual process theory system 1 system 2 scams deception",
                            "decision fatigue notification choices research",
                            "loss aversion urgency marketing psychology"],
    # persuasion & marketing psychology (promo detection)
    "marketing_persuasion": ["scarcity urgency marketing psychology research",
                             "social proof persuasion marketing messages",
                             "reciprocity authority marketing communication psychology"],
}

def search(key, query):
    body = json.dumps({"search_queries": [query]}).encode()
    req = urllib.request.Request("https://api.parallel.ai/v1/search", data=body, headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode())

results = {}
qidx = 0
for pool, queries in POOLS.items():
    results[pool] = []
    for q in queries:
        ok = False
        for attempt in range(4):
            key = KEYS[(qidx + attempt) % len(KEYS)]
            try:
                data = search(key, q)
                res = data.get("results", [])
                results[pool].append({"query": q, "key_used": f"key{(qidx+attempt)%len(KEYS)+5}", "results": res})
                ok = True
                break
            except urllib.error.HTTPError as e:
                err = e.read().decode()[:60]
                if "credit" in err or "Insufficient" in err:
                    continue
                results[pool].append({"query": q, "error": err})
                ok = True
                break
            except Exception as e:
                results[pool].append({"query": q, "error": str(e)[:60]})
                ok = True
                break
        if not ok:
            results[pool].append({"query": q, "error": "all keys failed"})
        qidx += 1
        time.sleep(0.2)

with open(os.path.join(OUT, "wave3_psychology.json"), "w") as f:
    json.dump(results, f, indent=1)

n_ok = 0
n_total = 0
for pool, entries in results.items():
    for e in entries:
        n_total += 1
        if e.get("results"):
            n_ok += 1
print(f"OK={n_ok}/{n_total}")
for pool, entries in results.items():
    top = []
    for e in entries[:1]:
        for r in (e.get("results") or [])[:3]:
            top.append(r.get("url", "")[:60])
    print(f"  ✓ {pool}: {[t for t in top]}")
