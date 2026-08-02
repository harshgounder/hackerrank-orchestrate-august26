# GitHub Hunt — Message Notification Router / HackerRank Orchestrate Aug 2026

Status: **harvest in progress** (2026-08-02 ~15:00 IST)

## The hunt

- **GitHub search API**: 11 query forms (message notification router, message-notification-router,
  hackerrank-orchestrate-august26, "notification router" whatsapp, whatsapp notification router,
  hackerrank orchestrate message router, orchestrate august26, "message router" hackerrank whatsapp,
  interviewstreet orchestrate, "orchestrate" "august 2026" router), paginated → **272 unique repos**
- **User research** (`my-reseach/githubreposifound.txt`): GitHub API fork network → **578 repos**
  (1 official parent + 424 direct forks + 153 standalone/renamed, incl. branded: AegisRoute,
  PulseRoute-AI, NexusNotify)
- **Merged: 741 unique repo full-names** → `/tmp/gh_repos_merged.json`

## Harvest

- Target: `my-reseach/gh-rival-repos/` (gitignored — `_zips/` raw zips + `_extracted/` unpacked)
- 4-worker parallel, resumable (skips existing zips), main→master branch fallback
- ETA ~30-60 min for all 741; failures (renamed/empty repos) logged, non-fatal

## Interim findings (first ~15 repos)

- **Many repos = starter fork + blank output.csv** (12fahed: 0/110 filled) — these were
  never real submissions; the scan filters them (`looks_like_submission`: >=50 filled rows)
- **Real submissions carry filled output.csv** (10-Mohan: 110/110, safety 1.000 on the
  prompt-20 heuristic; 16A9DA: 110/110, safety 1.000)
- output.csv lives at `_extracted/{owner}/{repo}-{branch}/dataset/output.csv` — the s4 scan
  handles the nested path

## Next

- s4: scan all extracted repos → full farm (script `/tmp/gh_bench_all.py` ready)
- s5: SAFETY_BENCHMARK_v2.csv — ours + every harvested rival, prompt-20 spec
- s6: report + commit + verify
