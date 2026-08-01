"""Research wave 2b — Parallel extract, ONE url per call, read excerpts."""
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
    "truecaller_whatsapp": "https://www.truecaller.com/blog/truecaller-for-whatsapp",
    "ios_notification_summary": "https://support.apple.com/guide/iphone/summarize-notifications-reduce-interruptions-iphd9b3d98e5/ios",
    "sanebox_tracxn": "https://platform.tracxn.com/a/d/company/531acf0fe4b0f7e16618b212/sanebox",
}

def extract(key, url):
    body = json.dumps({"urls": [url]}).encode()
    req = urllib.request.Request("https://api.parallel.ai/v1/extract", data=body, headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

results = {}
for i, (name, url) in enumerate(URLS.items()):
    for attempt in range(4):
        key = KEYS[(i + attempt) % len(KEYS)]
        try:
            data = extract(key, url)
            res = data.get("results", [])
            excerpt = res[0].get("excerpts", []) if res else []
            text = " ".join(excerpt) if isinstance(excerpt, list) else str(excerpt)
            results[name] = {"url": url, "title": res[0].get("title","") if res else "", "text": text}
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

with open(os.path.join(OUT, "wave2b_extract.json"), "w") as f:
    json.dump(results, f, indent=1)

for name, r in results.items():
    if "error" in r:
        print(f"  ✗ {name}: {r['error'][:60]}")
    else:
        print(f"  ✓ {name}: {len(r['text'])} chars | {r['title'][:60]}")
