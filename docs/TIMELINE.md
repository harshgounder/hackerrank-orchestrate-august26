# PROJECT TIMELINE — HackerRank Orchestrate Aug 2026 (flowchart)

**Generated 2026-08-02 08:20 IST from git log + CHANGE_LOG + decision trace.**

Legend: 🟢 = clearly better · 🔴 = worse/regression · 🟡 = mixed · ⬜ = neutral/context

```
START: empty repo (17efd5e)
│
├─ 1. SCAFFOLD — baseline router, dataset load, output contract
│     ⬜ baseline: deterministic rule cascade, 0 intelligence
│     └─ v2 router — 100% joint accuracy on public sample (cfdf0cf) 🟢
│           (36.7% → 60% → 93.33% → 100% journey via
│            channel scorers + relationship codes + personalization)
│
├─ 2. EVIDENCE BASE — scouting intel + math/ML grounding + confidence
│     calibration to gold (a334da4) 🟢
│     └─ calib fit: 0.838 vs gold 0.840 → confidence honest
│
├─ 3. RESEARCH WAVE — wheretolook brief + deposit: ledgers, players,
│     falsification, final brief (649d0ca) 🟢
│     └─ psychology layer, verified framework (Mark, Unit42, Malhotra) (b4b34ea) 🟢
│
├─ 4. ADAPTIVE LAYER — adapt.py (local-first, bounded deltas, freeze/wipe)
│     + tests + prompts library (31a1662) 🟡
│     └─ LATER FOUND DEAD CODE (S13, failure audit): never wired into live
│           path → docs overclaimed personalization → interview honesty item
│
├─ 5. PROMPT LIBRARY — consolidate into ONE master file, then split back
│     into per-stream files + ingest user's 82KB report (2768d5d, b7a4ec9) 🟢
│
├─ 6. RL FRAMEWORK + SUBAGENT REPORTS — platforms/forums, products/repos,
│     attack taxonomy w/ 514-URL evidence (239b5a3, b3fc836) 🟢
│     └─ "no product does per-user personalized WhatsApp routing
│           across text+image+voice" → white-space claim
│
├─ 7. CHECKPOINT PROTOCOL — CHANGE_LOG + ROLLBACK + checkpoint.sh,
│     private backup repo (8dc2b64) 🟢🟢
│     └─ THE safety net that later saved us from the regression
│
├─ 8. TAXONOMY FOLD — 9 scam families, pressure-gated, warning-safe
│     (427c010) 🟢 100% holds, 0 production row changes → hidden-set safety net
│
├─ 9. EDGE-CASE HARDENING v4 — 40 adversarial tests (acec713) 🟡
│     ├─ suite itself: 16/40 → reveals real gaps 🟢
│     ├─ fixes: negation-first gate, order-gating, school→event,
│     │   scam-family precision 🟢 (final 40/40 + 100%)
│     └─ 🔴 THE REGRESSION: rushed "fix" to user_recent_order logic
│           broke gold (100% → 96.67%) — fixed by git checkout 427c010
│           → restored 100%. LESSON: never fix to satisfy a test
│           expectation without validating it against gold.
│
├─ 10. DEEP ANALYSIS + FAILURE-CASE AUDIT (41ec845, dbb7588) 🟢🟢
│     └─ subagent audit of OUR code found REAL bugs:
│           S1: scam-family + urgency w/o pressure → NOTIFIED 🟢 FIXED
│           S13: adapt.py dead code → documented
│           S15: ASR language="en" hardcoded → fixed later
│
├─ 11. CONTINUATION PROMPT (52721c7) 🟢 — full index, decision ledger,
│     verified-claims split, P0-P2 plan
│
├─ 12. P0 GUARD WAVE (9585974 → 48fe8e4) 🟢🟢🟢🟢🟢🟢
│     ├─ guard 1: unicode confusable normalization (T1/T2) — homoglyph/
│     │   ZWSP/fullwidth evasion killed 🟢
│     │   └─ 🟡 detour: I "fixed" Cyrillic Р→R wrongly; Unicode
│     │         confusables.txt says Р→P (glyph looks like P, transliterates
│     │         as R). Reverted + documented. LESSON: verify against the
│     │         standard, not intuition.
│     ├─ guard 2: canonical timestamp ordering (S6) — hidden-set format
│     │   insurance 🟢
│     ├─ guard 3: burst dup-arrival dedup (S3) — mute repeats, never when
│     │   urgent/credential/warning 🟢
│     ├─ guard 4: ASR language auto-detect (S15) — vn_015 correctly
│     │   transcribed as HINDI (was garbage) 🟢
│     ├─ guard 5: multi-pass OCR (psm 6→11→180°) — 19/20 images OCR'd 🟢
│     └─ guard 6: clause-scoped urgency negation (N1) — gold 006/008/009/
│           010/050 all validated 🟢
│
└─ 13. RESEARCH INGEST (R4/R5/R6) — white-space landscape, 31 user
      findings, urgent-value-two-axis model 🟢
      └─ R6 two-axis pV/pA model VALIDATES our risk-first cascade + S1 fix
           (external confirmation of the architecture)
```

## Scoreboard: what each phase did to the project

| # | Phase | Effect | Why |
|---|-------|--------|-----|
| 1 | Scaffold + v2 | 🟢 +63pts | 36.7% → 100% joint |
| 2 | Evidence + calib | 🟢 honesty | conf matches gold |
| 3 | Research wave | 🟢 defense | falsification kill-list, scorecard |
| 4 | adapt.py | 🟡 claims risk | dead code → interview must be honest |
| 5 | Prompt library | 🟢 workflow | one-shot streams, user parallel research |
| 6 | Subagent reports | 🟢 intel | white-space claim, 514-URL taxonomy |
| 7 | Checkpoint protocol | 🟢🟢 safety | the rollback that saved 100% |
| 8 | Taxonomy fold | 🟢 safety net | 0 visible regressions |
| 9 | Edge v4 + regression | 🟡 lesson | 100%→96.67%→100%; gold-truth-first rule |
| 10 | Failure audit | 🟢🟢 bugs found | S1 was a REAL notify-scam bug |
| 11 | Continuation prompt | 🟢 resumability | zero-context-loss sessions |
| 12 | P0 guards 1-6 | 🟢🟢🟢 hidden-set | homoglyph/ZWSP/Hinglish/dups/negation |
| 13 | R4/R5/R6 ingest | 🟢 validation | architecture externally confirmed |

## Net position (now)

- **Sample score:** 100% joint (action + type), evidence recall 60.7% (17/28)
- **Edge suite:** 44/44 adversarial cases
- **pytest:** 8/8
- **Determinism:** byte-identical across runs, cache regenerated (ASR/OCR)
- **Hidden-set insurance:** 6 P0 guards (unicode, ts, dedup, ASR, OCR, negation)
  + S1 scam-urgency guard + taxonomy layer
- **Interview honesty:** verified-claims vs must-not-claim split in
  CONTINUATION_PROMPT.md §5
- **Worse than it could be:** adapt.py remains unwired (S13); confidence
  still lacks input-difficulty features (S4/S5); P1 guard wave pending
