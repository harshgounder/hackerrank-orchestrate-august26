#!/usr/bin/env python3
"""Second Parallel.ai sweep: one targeted query per scam/value type."""
import json, time, urllib.request, urllib.error, sys

KEYFILE = "/home/liebert511/Desktop/parallel spams"
OUT = "/home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/taxonomy/raw_search2.jsonl"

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

QUERIES = [
    "otp scam fraudster asks otp whatsapp trick",
    "courier scam india rs 500 parcel delivery fee",
    "KYC update scam bank account link sms",
    "digital arrest scam script video call police uniform",
    "fake job offer telegram interview whatsapp india salary",
    "share trading investment scam whatsapp group stock tips",
    "romance scam dating app asks money emergency",
    "KBC lottery winner scam whatsapp message crores",
    "fake customer care number refund scam india",
    "bank employee call card block scam india RBI",
    "sextortion video call scam blackmail money",
    "instant loan app scam harassment RBI india",
    "smishing sms phishing link bank account blocked",
    "malware APK scam whatsapp android install",
    "cryptocurrency investment scam india whatsapp group",
    "electricity bill payment scam link disconnection",
    "family emergency scam money transfer urgent relative",
    "grandparent scam call grandson accident money",
    "gold bar scam whatsapp gift delivery fee",
    "task scam telegram earn money youtube likes daily payout",
    "bank account mule job scam telegram money laundering",
    "hacked whatsapp account message ask otp friend",
    "UPI collect request scam how it works avoid",
    "QR code scam payment scanner fraud",
    "SIM swap fraud how criminals take over number",
    "vishing bank call otp fraud fake rbi employee",
    "deepfake AI voice clone scam india money",
    "fake police video call digital arrest cyber crime",
    "FASTag scam sms link toll recharge",
    "gas cylinder booking scam APK indane bharat",
    "matrimonial scam profile asks money visa",
    "crypto recovery scam victims defrauded twice",
    "pig butchering scam timeline how it works",
    "tech support scam remote access anydesk teamviewer",
    "fake ecommerce website scam whatsapp link order",
    "COD cash on delivery fake parcel scam",
    "visa job scam whatsapp uk free visa",
    "insurance policy surrender scam call lapsed policy",
    "KBC whatsapp lottery message fake",
    "parcel pending scam sms india customs",
    "whatsapp gold plated coin scam",
    "fake gas delivery whatsapp scam cylinder",
    "bank transaction alert sms urgent important",
    "flight delay cancellation notification airline sms",
    "medical appointment reminder sms hospital",
    "school emergency alert parents notification shooting",
    "on-call incident alert work escalation sms",
    "courier delivery pickup notification sms",
    "court summons sms legal notice india",
    "legitimate OTP verification sms banking",
    "unit42 persuasion toolkit social engineering",
    "CVSS v4.0 severity scoring specification",
]

BATCH = 5
calls = [QUERIES[i:i+BATCH] for i in range(0, len(QUERIES), BATCH)]

def do_search(batch, key):
    body = json.dumps({"search_queries": batch}).encode()
    req = urllib.request.Request("https://api.parallel.ai/v1/search", data=body,
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())

ki = 0
with open(OUT, "w") as out:
    for c in calls:
        for attempt in range(4):
            try:
                res = do_search(c, keys[ki % 4])
                for q, r in zip(c, res.get("results", [])):
                    rec = {"query": q, "key_idx": ki % 4, "results": r}
                    out.write(json.dumps(rec) + "\n"); out.flush()
                    if isinstance(r, dict):
                        print(f"[{q}] -> {r.get('title','')[:80]} | {r.get('url','')[:105]}")
                    else:
                        print(f"[{q}] -> {str(r)[:150]}")
                ki += 1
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
print("DONE2", file=sys.stderr)
