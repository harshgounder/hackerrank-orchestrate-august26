"""Research wave 2 — Parallel extract on high-value URLs, saved to deposit."""
import json, time, urllib.request, urllib.error, os

KEYS = [l.strip() for l in open(os.path.expanduser("~/Desktop/parallel spams")).read().splitlines() if l.strip()][4:8]
OUT = "/home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/raw"
os.makedirs(OUT, exist_ok=True)

URLS = {
    "rutgers_whatsapp_junk": "https://comminfo.rutgers.edu/news/solution-moderating-junk-senders-whatsapp",
    "acm_notification_prio": "https://dl.acm.org/doi/10.1145/3695462",
    "patent_us20140195620": "https://patents.google.com/patent/US20140195620A1/en",
    "trai_advice_senders": "https://trai.gov.in/advice-to-senders",
    "daywise_apkmirror": "https://www.apkmirror.com/apk/synapse-inc/daywise-schedule-notifications/",
    "inboxzero_ai": "https://www.getinboxzero.com/ai-automation",
    "pixel_notification_organizer": "https://www.androidauthority.com/google-pixel-notification-organizer-3534689/",
    "thehindu_otp_scam": "https://www.thehindu.com/sci-tech/technology/what-is-the-whatsapp-otp-scam/article67715367.ece",
    "llamalab_notification_rules": "https://llamalab.com/automate/doc/block/notification_show.html",
    "whatsapp_chat_filters": "https://about.fb.com/news/2024/04/whatsapp-chat-filters/",
}

def extract(key, urls):
    body = json.dumps({"urls": urls}).encode()
    req = urllib.request.Request("https://api.parallel.ai/v1/extract", data=body, headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

results = {}
urls_list = list(URLS.values())
names = list(URLS.keys())
# batch 3 at a time
for i in range(0, len(urls_list), 3):
    batch = urls_list[i:i+3]
    for attempt, key in enumerate(KEYS):
        try:
            data = extract(key, batch)
            for j, name in enumerate(names[i:i+3]):
                results[name] = {"url": batch[j], "data": data}
            break
        except urllib.error.HTTPError as e:
            err = e.read().decode()[:80]
            if "credit" in err or "Insufficient" in err:
                continue
            results[names[i]] = {"url": batch[0], "error": err}
            break
        except Exception as e:
            results[names[i]] = {"url": batch[0], "error": str(e)[:80]}
            break

with open(os.path.join(OUT, "wave2_extract.json"), "w") as f:
    json.dump(results, f, indent=1)

for name, r in results.items():
    if "error" in r:
        print(f"  ✗ {name}: {r['error'][:70]}")
    else:
        res = r["data"].get("results", [])
        content = res[0].get("content", "") if res else ""
        print(f"  ✓ {name}: {len(content)} chars | {r['url'][:60]}")
