#!/usr/bin/env python3
"""Parallel.ai search sweep for the message-router taxonomy. Saves raw JSON, prints compact summaries."""
import json, time, urllib.request, urllib.error, sys, os

KEYFILE = "/home/liebert511/Desktop/parallel spams"
OUT = "/home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/taxonomy/raw_search_results.jsonl"

with open(KEYFILE) as f:
    keys = [l.strip() for l in f if l.strip()]

def _is_alive(i):
    """Search-alive from key-status.json (fresh source of truth)."""
    try:
        status = json.load(open("/home/liebert511/parallel-ai-stack/run-ledger/key-status.json"))
        return status.get(f"key#{i:02d}", {}).get("alive", True)
    except Exception:
        return True

keys = [k for i, k in enumerate(keys, 1) if _is_alive(i)]
print(f"using {len(keys)} search-alive keys", file=sys.stderr)

QUERIES = [
    # --- attack side ---
    "types of whatsapp scams list",
    "OTP fraud scam india how it works",
    "courier parcel pending scam india fedex blue dart",
    "KYC fraud bank account blocked scam india",
    "digital arrest scam india cyber crime",
    "job offer scam whatsapp india fake recruitment",
    "investment trading scam telegram whatsapp india",
    "romance scam whatsapp dating fraud",
    "lottery prize scam KBC whatsapp india",
    "fake customer support scam refund",
    "bank impersonation UPI fraud message india",
    "sextortion blackmail scam whatsapp",
    "loan app scam india instant loan fraud",
    "phishing link sms whatsapp click",
    "malware APK whatsapp android banking trojan",
    "crypto scam india whatsapp telegram",
    "electricity bill scam sms payment link india",
    "family emergency scam relative in trouble",
    "grandparent scam emergency money",
    "gold plated gold bar WhatsApp scam india",
    "task scam telegram earn money liking videos",
    "mule account recruitment scam india",
    "friend hacked whatsapp message send otp",
    "UPI collect request scam pay request",
    "QR code scam india payment",
    "SIM swap scam india mobile number",
    "vishing scam bank call fake employee",
    "deepfake voice call scam india",
    "fake police customs CBI arrest scam",
    "fastag toll scam sms india",
    "gas cylinder booking scam sms india",
    "matrimonial website scam india",
    "crypto recovery scam victim second fraud",
    "pig butchering scam investment romance",
    "tech support scam popup phone",
    "fake shopping website scam whatsapp order",
    "cash on delivery scam fake order",
    "visa work permit scam whatsapp",
    "insurance policy surrender scam india",
    "KBC lottery whatsapp message scam",
    "SBI HDFC bank sms phishing scam",
    "whatsapp number hacked warning",
    # --- value side ---
    "Gloria Mark interruption cost attention research",
    "notification interruption productivity research study",
    "alert fatigue notification overload research",
    "Unit 42 persuasion toolkit social engineering techniques",
    "Cialdini principles phishing social engineering research",
    "urgent SMS medical appointment reminder flight delay bank alert",
    "school emergency notification system parents",
    "severity scoring cybersecurity prioritization CVSS",
]

BATCH = 5
calls = []
for i in range(0, len(QUERIES), BATCH):
    calls.append(QUERIES[i:i+BATCH])

def do_search(batch, key):
    body = json.dumps({"search_queries": batch}).encode()
    req = urllib.request.Request("https://api.parallel.ai/v1/search", data=body,
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

ki = 0
fails = 0
with open(OUT, "w") as out:
    for c in calls:
        for attempt in range(4):  # try up to 4 keys
            try:
                res = do_search(c, keys[ki % 4])
                for q, r in zip(c, res.get("results", [])):
                    rec = {"query": q, "key_idx": ki % 4, "results": r}
                    out.write(json.dumps(rec) + "\n")
                    out.flush()
                    if isinstance(r, list):
                        print(f"[{q}] -> {len(r)} results")
                        for item in r[:3]:
                            print(f"    - {item.get('title','')[:90]} | {item.get('url','')[:100]}")
                    else:
                        print(f"[{q}] -> {str(r)[:120]}")
                ki += 1
                fails = 0
                break
            except urllib.error.HTTPError as e:
                msg = ""
                try: msg = e.read().decode()[:200]
                except Exception: pass
                print(f"HTTP {e.code} on key {ki%4}: {msg}", file=sys.stderr)
                if e.code in (402, 429) or "Insufficient credit" in msg or "credit" in msg.lower():
                    ki += 1; fails += 1
                    time.sleep(1)
                    continue
                time.sleep(1.5)
                continue
            except Exception as e:
                print(f"ERR {e} on key {ki%4}", file=sys.stderr)
                ki += 1; time.sleep(1.5)
        time.sleep(0.3)
print("DONE", file=sys.stderr)
