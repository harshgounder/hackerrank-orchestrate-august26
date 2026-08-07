#!/usr/bin/env python3
"""Mini value-side sweep + extract remaining key pages."""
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

def api(url, body, key):
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode())

def call(url, body, ki):
    for attempt in range(4):
        try:
            return api(url, body, keys[ki % 4]), ki + 1
        except urllib.error.HTTPError as e:
            msg = ""
            try: msg = e.read().decode()[:150]
            except Exception: pass
            if e.code in (402, 429) or "credit" in msg.lower():
                ki += 1; time.sleep(1); continue
            time.sleep(1.5)
        except Exception as e:
            print(f"ERR {e}", file=sys.stderr); ki += 1; time.sleep(1.5)
    return None, ki

def find_url(qprefix):
    for fn in ["raw_search_results.jsonl", "raw_search2.jsonl"]:
        with open(os.path.join(BASE, fn)) as f:
            for line in f:
                rec = json.loads(line)
                if rec["query"].startswith(qprefix) and isinstance(rec.get("results"), dict):
                    u = rec["results"].get("url")
                    if u: return u
    return None

ki = 0
# --- mini value sweep ---
VQ = [
    "appointment reminder text message healthcare no show",
    "airline flight delay cancellation notification passenger",
    "court notice summons sms india ecourts",
    "bank fraud alert transaction notification sms importance",
    "school emergency lockdown alert parents text",
    "medical lab test result notification sms patient",
    "Pielot mobile notification attentiveness research",
    "gas leak evacuation emergency alert notification",
    "hospital discharge family caregiver notification",
    "business whatsapp api order confirmation delivery update",
]
body = {"search_queries": VQ}
res, ki = call("https://api.parallel.ai/v1/search", body, ki)
if res:
    for q, r in zip(VQ, res.get("results", [])):
        if isinstance(r, dict):
            print(f"[V] {q} -> {r.get('title','')[:70]} | {r.get('url','')[:100]}")
        else:
            print(f"[V] {q} -> {str(r)[:130]}")
time.sleep(0.3)

# --- extract remaining pages ---
URLS = [
    find_url("fake police video call digital arrest"),
    find_url("KYC update scam bank account link"),
    find_url("SIM swap fraud how criminals"),
    "https://mhcyber.gov.in/w/otp-frauds",
    "https://unit42.paloaltonetworks.com/2025-unit-42-global-incident-response-report-social-engineering-edition/",
    "https://ics.uci.edu/~gmark/chi08-mark.pdf",
    find_url("whatsapp scams on the rise"),
    find_url("fake social media profiles, video call trap"),
]
URLS = [u for u in URLS if u]
print("\nExtract URLs:")
for u in URLS: print(" ", u)
for i in range(0, len(URLS), 4):
    batch = URLS[i:i+4]
    res, ki = call("https://api.parallel.ai/v1/extract", {"urls": batch}, ki)
    if not res: continue
    for item in res.get("results", []):
        url = item.get("url", "?")
        ex = item.get("excerpts")
        text = "\n".join(ex) if isinstance(ex, list) else str(ex)
        slug = url.replace("https://", "").replace("/", "_")[:70]
        with open(os.path.join(OUTDIR, slug + ".txt"), "w") as f:
            f.write(text)
        print(f"\n===== {url} ({len(text)} chars) =====")
        print(text[:1200].replace("\n", " "))
    time.sleep(0.3)
print("\nDONE4", file=sys.stderr)
