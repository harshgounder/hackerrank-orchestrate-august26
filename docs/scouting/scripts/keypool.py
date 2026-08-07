"""Shared key-pool helper for hackerrank-orchestrate scouting scripts.

Loads search-alive keys from parallel-ai-stack key-status.json (fresh source
of truth). Falls back to all keys if the status file is missing.
"""
import json, os

def load_search_alive_keys():
    try:
        status = json.load(open("/home/liebert511/parallel-ai-stack/run-ledger/key-status.json"))
        all_keys = [l.strip() for l in open(os.path.expanduser("~/Desktop/parallel spams")).read().splitlines() if l.strip()]
        alive = [k for i, k in enumerate(all_keys, 1)
                 if status.get(f"key#{i:02d}", {}).get("alive")]
        if alive:
            return alive
    except Exception:
        pass
    return [l.strip() for l in open(os.path.expanduser("~/Desktop/parallel spams")).read().splitlines() if l.strip()]
