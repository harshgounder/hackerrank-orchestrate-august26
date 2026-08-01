"""Research wave 3b — deep extract of psychology sources."""
import json, os, urllib.request, urllib.error, time

KEYS = [l.strip() for l in open(os.path.expanduser("~/Desktop/parallel spams")).read().splitlines() if l.strip()][4:8]
OUT = "/home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/psychology/raw"
os.makedirs(OUT, exist_ok=True)

URLS = {
    "mark_interruption_cost": "https://www.ics.uci.edu/~gmark/chi08-mark.pdf",
    "notification_psych": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9671478/",
    "phishing_psychology_paloalto": "https://unit42.paloaltonetworks.com/psychology-of-phishing/",
    "read_receipts_scispace": "https://scispace.com/pdf/exploring-the-impact-of-read-receipts-on-communication-dynamics-and-message-response-4f7k8g.pdf",
    "notification_wellbeing": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5403814/",
    "fomo_cleveland": "https://health.clevelandclinic.org/understanding-fomo",
    "decision_psych": "https://pmc.ncbi.nlm.nih.gov/articles/PMC12489987/",
    "india_whatsapp_culture": "https://doi.org/10.1080/21670811.2023.2213731",
}

def extract(key, url):
    body = json.dumps({"urls": [url]}).encode()
    req = urllib.request.Request("https://api.parallel.ai/v1/extract", data=body, headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode())

results = {}
for i, (name, url) in enumerate(URLS.items()):
    for attempt in range(4):
        key = KEYS[(i + attempt) % len(KEYS)]
        try:
            data = extract(key, url)
            res = data.get("results", [])
            ex = res[0].get("excerpts", []) if res else []
            text = " ".join(ex) if isinstance(ex, list) else str(ex)
            results[name] = {"url": url, "title": res[0].get("title", "") if res else "", "text": text}
            break
        except urllib.error.HTTPError as e:
            err = e.read().decode()[:80]
            if "credit" in err or "Insufficient" in err:
                continue
            results[name] = {"url": url, "error": err}
            break
        except Exception as e:
            results[name] = {"url": url, "error": str(e)[:80]}
            break
    else:
        results[name] = {"url": url, "error": "all keys failed"}
    time.sleep(0.3)

with open(os.path.join(OUT, "wave3b_psych_extracts.json"), "w") as f:
    json.dump(results, f, indent=1)

for name, r in results.items():
    if "error" in r:
        print(f"  ✗ {name}: {r['error'][:60]}")
    else:
        print(f"  ✓ {name}: {len(r['text'])} chars | {r['title'][:55]}")
