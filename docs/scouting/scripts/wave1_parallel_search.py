"""Research wave 1 — Parallel API search battery.

Queries mapped to the Field Manual's signal pools, adapted to the
message-notification-router problem. Rotates 4 live keys, saves raw JSON.
"""
import json, time, urllib.request, urllib.error, os, sys

KEYS = [l.strip() for l in open(os.path.expanduser("~/Desktop/parallel spams")).read().splitlines() if l.strip()][4:8]
ENDPOINT = "https://api.parallel.ai/v1/search"
OUT = "/home/liebert511/hackerrank-orchestrate-august26/docs/scouting/data-deposit/raw"
os.makedirs(OUT, exist_ok=True)

QUERIES = {
    # Signal pool 1: repeated complaints (direct)
    "complaints_whatsapp_annoying": "WhatsApp too many notifications annoying complaints",
    "complaints_group_spam": "WhatsApp group messages spam overwhelming complaints",
    "complaints_otp_scam": "WhatsApp OTP scam payment fraud messages",
    "complaints_promotions": "WhatsApp business promotional message spam unwanted",
    # Signal pool 2: feature-request graveyards
    "featurereq_whatsapp_notifications": "WhatsApp feature request notification management mute smarter",
    "featurereq_priority": "WhatsApp request important messages priority filter",
    # Signal pool 3: homemade workarounds
    "workaround_mute_everything": "why I mute all WhatsApp groups notifications workaround",
    "workaround_second_number": "separate WhatsApp number for family work personal notifications",
    "workaround_notification_rules": "notification rules app automate dismiss notifications android",
    # Signal pool 4: paid human services / labor
    "paid_va_whatsapp": "virtual assistant manage WhatsApp messages service",
    "paid_inbox_zero_service": "personal concierge inbox zero notification management service",
    # Signal pool 5: indirect — platforms suffering
    "platform_android_notification_management": "Android notification management app rules automate",
    "platform_ios_summary": "iOS notification summary AI Apple intelligent interruptions",
    "platform_google_notification_insights": "Google notification insights pixel feature",
    # Signal pool 6: solved-adjacent products (email analogy)
    "solved_email_priority": "Gmail priority inbox AI email prioritization how it works",
    "solved_email_triage": "AI email triage startup Superhuman SaneBox notification fatigue",
    # Signal pool 7: direct competitors/products
    "product_notification_router": "notification router app prioritize apps notifications startup",
    "product_whatsapp_filter": "WhatsApp message filter app sort important",
    "product_daywise": "Daywise notification scheduling app India",
    "product_truecaller_spam": "Truecaller spam detection WhatsApp integration",
    # Signal pool 8: patents/research
    "research_notification_prioritization": "machine learning notification prioritization research paper",
    "research_interruption_management": "mobile notification interruption management study attention",
    "patent_notification_router": "patent notification routing prioritization system",
    # Signal pool 9: regulation/structural change (INDIA)
    "reg_trai_whatsapp": "TRAI new rules commercial messages WhatsApp spam regulation",
    "reg_digital_personal_data": "DPDP act WhatsApp spam consent India",
    # Signal pool 10: ecosystem white space
    "ecosystem_whatsapp_business_api": "WhatsApp Business API notification routing tools",
    "ecosystem_chat_os": "chat operating system notification triage AI inbox",
}

def search(key, query):
    body = json.dumps({"search_queries": [query]}).encode()
    req = urllib.request.Request(ENDPOINT, data=body, headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

results = {}
ok = fail = 0
for name, q in QUERIES.items():
    for attempt in range(3):
        key = KEYS[(list(QUERIES).index(name) + attempt) % len(KEYS)]
        try:
            data = search(key, q)
            results[name] = {"query": q, "key_used": f"key{5+(list(QUERIES).index(name)+attempt)%4}", "data": data}
            ok += 1
            break
        except urllib.error.HTTPError as e:
            fail += 1
            err = e.read().decode()[:100]
            if "credit" in err or "Insufficient" in err:
                continue  # rotate
            results[name] = {"query": q, "error": err}
            break
        except Exception as e:
            fail += 1
            time.sleep(1)
    else:
        results[name] = {"query": q, "error": "all keys failed"}

with open(os.path.join(OUT, "wave1_parallel.json"), "w") as f:
    json.dump(results, f, indent=1)

print(f"OK={ok} FAIL={fail}")
for name, r in results.items():
    if "error" in r:
        print(f"  ✗ {name}: {r['error'][:60]}")
    else:
        n = len(r["data"].get("results", []))
        urls = [x.get("url","")[:70] for x in r["data"].get("results", [])[:2]]
        print(f"  ✓ {name} ({r['key_used']}): {n} results | {urls}")
