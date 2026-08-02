# Per-Rival Reports — Index

40 rivals with filled `output.csv` have a dedicated report each (generated 2026-08-02, ~12:45 IST).
Read `RIVALS_COMPARISON.md` for the cross-rival analysis and `raw_matrix.csv` / `summary_matrix.csv` for data.

## Ranking by joint agreement with our routing

| Joint | Rival | Approach | Notes |
|---|---|---|---|
| 58.2% | [ankushmishra341](ankushmishra341.md) | hybrid LLM+rules | Top overall; safety rules + personalization + evidence + ASR/OCR |
| 55.5% | [bitshank-2338](bitshank-2338.md) | rules + multimodal | Type-agreement leader (60.9%) |
| 55.5% | [vinayakmish95](vinayakmish95.md) | rules + local ML | Qwen-VL + audio ML transcriber |
| 52.7% | [himanshu90909](himanshu90909.md) | rules/heuristic | Pure deterministic cascade, 1235-line main.py |
| 51.8% | [thanusreesomareddy](thanusreesomareddy.md) | rules (controller-vote) | Closest architecture to ours; mutes msg_048 QR-threat (we notify — their call is safer) |
| 50.9% | [praju120056](praju120056.md) | LLM+rules+injection | Balanced; injection defense present |
| 50.9% | [sarvesh-official](sarvesh-official.md) | hybrid | |
| 48.2% | [mk-koushik](mk-koushik.md) | csv-only+LLM | |
| 48.2% | [shubhanprakash26](shubhanprakash26.md) | LLM-API | |
| 47.3% | [balakoyyamani](balakoyyamani.md) | LLM-API | Highest mean confidence (0.94) |
| 40-47% | [elsh22](elsh22.md), [garvnanda](garvnanda.md), [sharafat58](sharafat58.md), [suryajanardhan](suryajanardhan.md), [bsrikumar855-dot](bsrikumar855-dot.md), [diogomoitamera](diogomoitamera.md), [thorodinson16](thorodinson16.md), [shankar7055](shankar7055.md), [aryanjumde](aryanjumde.md), [16A9DAzip](16A9DAzip.md), [yashhh710](yashhh710.md), [mohammadomar](mohammadomar.md), [agautam367](agautam367.md), [antrika02](antrika02.md), [elli1216](elli1216.md), [krxthx](krxthx.md), [rohanjain1648](rohanjain1648.md) | mixed | |
| <40% | [mimjk](mimjk.md), [raashikumar](raashikumar.md), [sonam002](sonam002.md), [omar2004khaledhroaug2026](omar2004khaledhroaug2026.md), [pai05](pai05.md), [deepmajumdar2516](deepmajumdar2516.md), [hackerrank-orchestrate-august26-main](hackerrank-orchestrate-august26-main.md), [kingsterzgaming](kingsterzgaming.md), [devil1716](devil1716.md), [alkollasriharshita](alkollasriharshita.md), [srivastavsamiksha](srivastavsamiksha.md) (10 rows), [anshurishab](anshurishab.md) (5 rows), [Orchestrate-Whatsapp…](Orchestrate-Whatsapp-Notification-Router-main.md) (412 rows, dup) | LLM-heavy | Worst is alkollasriharshita at 6.4% (notify 62/110 — LLM over-notify extreme) |

## Rivals with NO filled output.csv (14)

These either shipped the blank template, only have dataset copies, or partial rows:

ambujsigh, anoushka1717, code-paul-creator, devtajasx, gedarrafi, ishikabhisnoi,
karshree7694, kattannandakishore05-source, riteshkoirala, shlokchauhan1627-ai, shlokshah,
walter342, hackerrank-orchestrate-august26-main 2 (the official blank starter),
16A9DAzip (dedup).

Likely explanation: many participants hit Gemini/Groq daily rate limits (per Discord:
"gemini daily api calls limit is 20") and could not produce a complete output before
submission. This matches the chat logs — several teams reported partial outputs.

## Benchmark ranking (prompt-20 spec cost matrix + safety gates)

Scored with the cost matrix from `my-reseach/Defensible Benchmarks for a Hidden-Test
Message Router.md` (THE prompt-20 spec: missed critical 10 > unwanted interruption 3 >
wrong delay 1; zero notified scams / zero muted emergencies = hard release gates) against
our routing as reference ideal. Full table in `RIVALS_COMPARISON.md` §2b.

- **Us: safety 1.000 — the only COMPLETE submission with zero catastrophic errors**
- 2/39 rivals reach safety 1.000 but are broken (dup 412-row / 10-row partial)
- Worst: devil1716 notifies 58% of scams; deepmajumdar2516 46%; alkollasriharshita + sonam002 54%
- Emergency-mute: 12 rivals mute ≥12% of our urgent-notify set
- Cost-sensitivity: bottom cohort stable under 20:5:1 / 5:2:1; mid-field mildly sensitive (disclosed)

Every rival report has its own §4 Benchmark assessment with the exact per-rival numbers.
