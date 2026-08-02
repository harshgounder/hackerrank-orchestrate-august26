# AI-USAGE AUDIT — who shipped API-dependent code (and who can't run)

**2026-08-02 19:30 IST · 684 repos scanned (545 rival repos + OURS) · every .py/.env/config, import-statement-level matching (no prose false-positives)**
*Cross-referenced with TOURNAMENT 2.0 DNFs and the official judging rubric (docs/scouting/data-deposit/past-editions/JUDGING_INTEL.md)*

## Distribution

| bucket | count | meaning |
|---|---|---|
| rule-only | 470 (69%) | no LLM/API/ML imports — static logic |
| **api-llm** | **81 (12%)** | imports openai/anthropic/gemini/groq/mistral… → **needs keys + network** |
| local-ml | 78 (11%) | torch/sklearn/transformers/whisper — offline-capable |
| api-other | 55 (8%) | generic HTTP clients / external API calls |
| **★ OURS** | **local-ml** | **mods=[] env=0 leaks=0 http=0 — numpy only, in shadow/eval layers, decision path is zero-dep** |

## The killer correlation — judge-infeasibility is measurable

```
81 api-llm repos → 74 DNF'd (91%) when run offline on the hidden arena
7 scored — ALL have offline fallback paths (archiik04's sentinel --no-llm is the right hybrid)
```

- The rubric (staff-verified): **"No API keys provided — you will have to use your own AI credits/models"** → every API-loop submission dies at the judge.
- Rate limits were already visible in the community chat: "gemini daily api calls limit is 20", "only 10 lines" outputs, model-hopping.
- **Surface titans caught with LLM imports**: smishraa30 (anthropic), Thesilentprogramer (openai), xucenying (anthropic), ronaksarda (groq+openai), Nikhil-Kotte (openai), malithjd (anthropic), deshanekanayaka (openai), Elsh22 (anthropic+openai), Aqureshi106's peers — their output.csv may have been LLM-assisted, but their code cannot execute at judging. **Their surface ranks are unreproducible.**

## Secret leaks (rubric dimension: "secrets from env" / "remove all API keys from the ZIP")

4 repos with hardcoded key patterns:
- Ayushkumar2212__Orchestrate-Whatsapp-Notification-…
- ThawSoe__NiogenNews__main
- mdsajidalam0559__SMSBridge__main
- singhprime__prime__master

⚠️ Caveat: 1 verified as an UNRELATED project swept in by the harvest (google-services.json in a MediBook app — not the challenge solution). The others need manual review, but ANY key in the shipped ZIP = automatic hygiene deduction per the rubric.

## Harness / agentic builds

- Shiva-Sirimalla__Agentic-AI-Assistant (autogen + crewai + openai), yfge__orion (autogen+openai), TobyMacDonald28__AgenticMessageClassifier (groq), TJCoppess (langchain+openai) — agent-orchestration frameworks; all DNF offline (need API).

## Where WE stand (the interview answer)

- **AI used AS a co-pilot, never shipped as a dependency**: zero model calls at predict time, zero network, zero keys, byte-identical reruns, offline media understanding (tesseract/faster-whisper = LOCAL models), numpy-only ML in shadow layers that never touch the decision path (D8).
- **Rubric alignment**: determinism & reproducibility ✅ · engineering hygiene (no secrets) ✅ · AI Fluency (log.txt: user visibly steering, scoped prompts, red-teams) ✅ — versus a field where 12% shipped code that literally cannot run.
- The "archiik04 pattern" (offline-capable core + optional LLM flag) is the only rival architecture worth crediting — and we beat even that on hidden tests (59.5% vs 51.2%).

## Artifacts

- `audit_ai.py` — rerunnable scanner (import-statement-level, .env + key patterns)
- `audit_ai_results.txt` — full 684-repo classification + leak list
