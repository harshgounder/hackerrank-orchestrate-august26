#!/usr/bin/env python3
"""AI-USAGE AUDIT — every rival repo scanned for LLM/API/harness dependence + secret leaks.

Buckets:
  api-llm     : imports openai/anthropic/gemini/groq/cohere/mistral/... (online)
  api-other   : requests/urllib to external APIs
  harness     : langchain/crewai/autogen/mcp/playwright/agents (AI orchestration)
  local-ml    : torch/sklearn/transformers/faster-whisper/ollama (offline, fine)
  rule-only   : none of the above
Secrets: .env files + hardcoded key patterns (sk-, sk-ant-, gsk_, AIza, AKIA, xai-, Bearer...)
"""
import os, re, json
from collections import Counter, defaultdict

EX = os.path.expanduser("~/hackerrank-orchestrate-august26/my-reseach/gh-rival-repos/_extracted")
OURS = os.path.expanduser("~/hackerrank-orchestrate-august26/code")

LLM_MODS = ["openai", "anthropic", "google.generativeai", "genai", "groq", "together",
            "mistralai", "cohere", "replicate", "ai21", "vertexai", "bedrock", "ollama",
            "llama_cpp", "langchain", "llama_index", "crewai", "autogen", "haystack",
            "transformers", "litellm", "dspy", "guidance", "vllm", "tiktoken"]
HTTP_MODS = ["requests", "urllib", "httpx", "aiohttp", "openai", "anthropic", "groq",
             "google.generativeai", "cohere", "mistralai", "together", "replicate"]
HARNESS = ["langchain", "crewai", "autogen", "mcp", "playwright", "selenium", "browser",
           "agent", "harness", "aider", "cursor", "copilot"]
LOCAL_ML = ["torch", "sklearn", "scikit", "transformers", "faster_whisper", "tensorflow",
            "keras", "lightgbm", "xgboost", "numpy", "pandas"]
KEY_PAT = [re.compile(r"sk-[A-Za-z0-9]{16,}"), re.compile(r"sk-ant-[A-Za-z0-9_-]{16,}"),
           re.compile(r"gsk_[A-Za-z0-9]{16,}"), re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
           re.compile(r"AKIA[0-9A-Z]{16}"), re.compile(r"xai-[A-Za-z0-9]{16,}"),
           re.compile(r"Bearer [A-Za-z0-9._-]{20,}"), re.compile(r"api[_-]?key\s*=\s*['\"][A-Za-z0-9]{16,}")]
ENV_KEYS = re.compile(r"(OPENAI|ANTHROPIC|GEMINI|GENERATIVEAI|GROQ|COHERE|MISTRAL|TOGETHER|REPLICATE|OPENROUTER|XAI|GITHUB)_API_KEY")

def scan_repo(path):
    mods, hits, envs, leaks = set(), Counter(), [], []
    for dp, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in (".git", "node_modules", "__pycache__", ".venv", "venv", "env", "build", "dist", ".idea", ".vscode", "data", "dataset", "media", "artifacts")]
        for f in files:
            is_py = f.endswith(".py")
            if not (is_py or f.endswith((".env", ".txt", ".yaml", ".yml", ".json", ".toml", ".ini", ".cfg", "requirements", "Dockerfile"))):
                continue
            fp = os.path.join(dp, f)
            try:
                if os.path.getsize(fp) > 800_000:
                    continue
                src = open(fp, encoding="utf-8", errors="replace").read()
            except Exception:
                continue
            if is_py:
                for line in src.splitlines():
                    ls = line.strip()
                    if ls.startswith(("import ", "from ")):
                        toks = re.split(r"\s+", ls[7:] if ls.startswith("import ") else ls[5:])
                        if not toks:
                            continue
                        top = toks[0].split(".")[0].replace("_", "-")
                        if top in LLM_MODS: mods.add(top)
                        if top in HTTP_MODS: hits[top] += 1
                        if top in HARNESS: hits["harness:" + top] += 1
                        if top in LOCAL_ML: hits["ml:" + top] += 1
            else:
                for m in LLM_MODS:
                    if m in src: mods.add(m + "(cfg)")
            if re.search(r"api\.(openai|anthropic|googleapis|groq|together|cohere|mistral|replicate)\.", src):
                hits["http-api-call"] += 1
            if re.search(r"os\.(getenv|environ)(\(|\s*\[)", src) and ENV_KEYS.search(src):
                envs.append((f, ENV_KEYS.search(src).group(1)))
            if f.endswith(".env") or f.startswith(".env."):
                envs.append((f, "env-file"))
            for kp in KEY_PAT:
                for mm in kp.findall(src):
                    leaks.append((f, kp.pattern[:12] + "..." + mm[:10]))
                    break
    return mods, hits, envs, leaks

def classify(mods, hits):
    llm = mods - {"ollama", "llama_cpp", "transformers", "litellm"}
    if llm & {"openai", "anthropic", "google.generativeai", "genai", "groq", "together",
              "mistralai", "cohere", "replicate", "ai21", "vertexai", "bedrock", "dspy"}:
        return "api-llm"
    if hits.get("http-api-call") or (set(hits) & {"requests", "urllib", "httpx", "aiohttp"}):
        return "api-other"
    if set(hits) & {"langchain", "llama_index", "crewai", "autogen"}:
        return "harness"
    if any(k.startswith("ml:") for k in hits) or (mods & {"torch", "sklearn", "transformers",
                                                          "faster_whisper", "tensorflow", "lightgbm", "xgboost"}):
        return "local-ml"
    return "rule-only"

def scan(name, path):
    try:
        mods, hits, envs, leaks = scan_repo(path)
        return {"name": name, "class": classify(mods, hits), "mods": sorted(mods)[:8],
                "envs": len(envs), "leaks": len(leaks), "http": hits.get("http-api-call", 0)}
    except Exception as e:
        return {"name": name, "class": "ERR", "mods": [], "envs": 0, "leaks": 0, "http": 0}

results = []
for d in sorted(os.listdir(EX)):
    p = os.path.join(EX, d)
    if not os.path.isdir(p):
        continue
    inner = sorted(os.listdir(p))
    if not inner:
        continue
    results.append(scan(d, os.path.join(p, inner[0])))

ours = scan("OURS", OURS)
results.append(ours)

cls = Counter(r["class"] for r in results)
print("=" * 70)
print("AI-USAGE AUDIT — %d repos (545 rivals + OURS)" % len(results))
print("=" * 70)
for c, n in cls.most_common():
    print(f"  {c:12s} {n:4d}")
print(f"\n★ OURS: {ours['class']} | mods={ours['mods']} | env={ours['envs']} | leaks={ours['leaks']} | http={ours['http']}")

print("\n=== API-LLM / harness repos (judge-infeasible or fragile) ===")
for r in results:
    if r["class"] in ("api-llm", "harness"):
        print(f"  [{r['class']}] {r['name'][:48]:50s} mods={','.join(r['mods'][:5])}")
print(f"\n=== SECRET LEAKS (env files / hardcoded keys) — {sum(1 for r in results if r['leaks'])} repos ===")
for r in results:
    if r["leaks"]:
        print(f"  {r['name'][:50]:52s} {r['leaks']} key-pattern hits, {r['envs']} env refs")
