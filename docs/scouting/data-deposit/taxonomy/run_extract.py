#!/usr/bin/env python3
"""Extract key evidence pages via Parallel extract; save full text, print condensed."""
import json, time, urllib.request, urllib.error, sys, os

KEYFILE = "/home/liebert511/Desktop/parallel spams"
BASE = "/home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/taxonomy"
OUTDIR = os.path.join(BASE, "extracted")
os.makedirs(OUTDIR, exist_ok=True)

with open(KEYFILE) as f:
    keys = [l.strip() for l in f if l.strip()]

def _is_alive(i):
    """Search-alive from key-status.json (fresh source of truth)."""
    try:
        import json as _json
        status = _json.load(open("/home/liebert511/parallel-ai-stack/run-ledger/key-status.json"))
        return status.get(f"key#{i:02d}", {}).get("alive", True)
    except Exception:
        return True
keys = [k for i, k in enumerate(keys, 1) if _is_alive(i)]
print(f"using {len(keys)} search-alive keys", file=sys.stderr)

# pull exact URLs from jsonl for queries whose output was truncated
def find_url(qprefix):
    for fn in ["raw_search_results.jsonl", "raw_search2.jsonl"]:
        with open(os.path.join(BASE, fn)) as f:
            for line in f:
                rec = json.loads(line)
                if rec["query"].startswith(qprefix) and isinstance(rec.get("results"), dict):
                    u = rec["results"].get("url")
                    if u: return u
    return None

URLS = [
    "https://cyberscamcheck.com/whatsapp-scams-guide.html",
    "https://www.bitdefender.com/en-us/blog/hotforsecurity/whatsapp-scams",
    "https://mhcyber.gov.in/w/otp-frauds",
    "https://scamcheck.tech/scams/job-scam-india",
    "https://scamwise.com/scam-trends/task-job-scams",
    "https://www.ndtvprofit.com/personal-finance/upi-frauds-on-the-rise-in-india-types-of-scams-and-how-to-avoid-them",
    "https://consumer.ftc.gov/articles/what-know-about-romance-scams",
    "https://www.ncsc.gov.uk/guidance/scam-missed-parcel-sms-messages",
    "https://www.newindianexpress.com/lifestyle/tech/2025/Oct/08/whatsapp-scams-on-the-rise-how-hackers-exploi",
    find_url("digital arrest scam script"),
    find_url("task scam telegram earn"),
    find_url("unit42 persuasion toolkit"),
    "https://consumer.ftc.gov/consumer-alerts/2025/08/how-spot-avoid-task-scams",
    "https://www.bbc.com/news/world-asia-india-66964510",
]
URLS = [u for u in URLS if u]
print("URLs to extract:")
for u in URLS: print(" ", u)

def do_extract(urls, key):
    body = json.dumps({"urls": urls}).encode()
    req = urllib.request.Request("https://api.parallel.ai/v1/extract", data=body,
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode())

ki = 0
for i in range(0, len(URLS), 5):
    batch = URLS[i:i+5]
    for attempt in range(4):
        try:
            res = do_extract(batch, keys[ki % 4])
            ki += 1
            for item in res.get("results", []):
                url = item.get("url", "?")
                ex = item.get("excerpts")
                if isinstance(ex, list): text = "\n".join(ex)
                else: text = str(ex)
                slug = url.replace("https://", "").replace("/", "_")[:70]
                with open(os.path.join(OUTDIR, slug + ".txt"), "w") as f:
                    f.write(text)
                print(f"\n===== {url}  ({len(text)} chars) =====")
                print(text[:1600].replace("\n", " ")[:1600])
            break
        except urllib.error.HTTPError as e:
            msg = ""
            try: msg = e.read().decode()[:150]
            except Exception: pass
            print(f"HTTP {e.code} key{ki%4}: {msg}", file=sys.stderr)
            if e.code in (402, 429) or "credit" in msg.lower():
                ki += 1; time.sleep(1); continue
            time.sleep(1.5)
        except Exception as e:
            print(f"ERR {e}", file=sys.stderr); ki += 1; time.sleep(1.5)
    time.sleep(0.3)
print("\nDONE3", file=sys.stderr)
