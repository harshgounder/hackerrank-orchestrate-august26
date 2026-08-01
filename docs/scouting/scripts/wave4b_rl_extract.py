"""Wave 4b — deep extract of the RL/decision-theory papers."""
import json, os, urllib.request, urllib.error, time

KEYS = [l.strip() for l in open(os.path.expanduser("~/Desktop/parallel spams")).read().splitlines() if l.strip()][4:8]
OUT = "/home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/raw"
os.makedirs(OUT, exist_ok=True)

URLS = {
    "horvitz_interruption": "https://www.researchgate.net/publication/221105995_A_method_system_and_tools_for_intelligent_interruption_management",
    "amazon_bandit_routing": "https://www.amazon.science/publications/a-nonparametric-contextual-bandit-with-arm-level-eligibility-control-for-customer-service-routing",
    "thompson_mobile": "https://dl.acm.org/doi/10.1145/3172944.3172967",
    "offline_bandit_eval": "https://arxiv.org/abs/2012.14951",
    "abstention_neurips": "https://neurips.cc/virtual/2025/poster/119346",
    "gmail_priority_pdf": "https://research.google.com/pubs/archive/36955.pdf",
}

def extract(url: str, key: str):
    body = json.dumps({"urls": [url]}).encode()
    req = urllib.request.Request("https://api.parallel.ai/v1/extract",
                                 data=body, headers={"Authorization": f"Bearer {key}",
                                                     "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

results = {}
for name, url in URLS.items():
    for attempt, key in enumerate(KEYS):
        try:
            data = extract(url, key)
            results[name] = {"url": url, "key_used": f"key{5+attempt}", "data": data}
            res = data.get("results", [{}])[0]
            txt = (res.get("content") or res.get("excerpts") or [""])
            if isinstance(txt, list):
                txt = " ".join(txt)
            print(f"✓ {name}: {len(txt)} chars")
            break
        except urllib.error.HTTPError as e:
            if e.code == 402 and attempt < len(KEYS) - 1:
                continue
            results[name] = {"url": url, "error": str(e)}
            print(f"✗ {name}: {e}")
            break
        except Exception as e:
            results[name] = {"url": url, "error": str(e)}
            print(f"✗ {name}: {e}")
            break
    time.sleep(0.3)

with open(os.path.join(OUT, "wave4b_rl_extracts.json"), "w") as f:
    json.dump(results, f, indent=1)
