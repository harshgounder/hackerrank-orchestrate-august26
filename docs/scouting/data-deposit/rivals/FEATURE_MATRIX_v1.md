# FEATURE & QUALITY MATRIX — OURS vs prism (shreyaskamath) — 2026-08-03

Source: full read of both codebases. OURS = code/router/ + code/tests/ (verified: 79 pytest pass).
prism = prism-hackerrank-orchestrate-2026-main/code/prism/ (48 tests, unrun by us).

| category | OURS (evidence) | prism (evidence) | winner |
|---|---|---|---|
| **decision architecture** | 5-level first-match cascade RISK→URGENCY→BUSINESS→GROUP→PERSONAL→FALLBACK; safety runs FIRST, always overrides engagement; 0.70 conf floor fallback (policy.py) | least-harm cost model: interruption/delay/missed/safety costs computed, min wins; 4-rule safety veto; policy-shaped promo/forward/spam/greeting semantics (policy.py) | **tie** — cascade = spec-traceable triage; cost model = utility-grounded |
| **safety depth** | clause-scoped negation P1-18 (negation can't cancel a later ask), 24 scam families, 20+ injection patterns, URL whitelist gov.in/bank.co.in, India fraud taxonomy (exam/insurance/job fees, kyc, apk, arrest, kin_medical), persuasion (cialdini.py) + darktriad.py scoring | 4 veto rules (secret disclosure, coercive payment, high-conf phishing, impersonation), SAFE_SECRET, quoted/reported/hypothetical secret SCOPE, deictic links count as real links, pressure/urgency sets | **OURS** — negation + leet + fraud taxonomy broader |
| **text robustness** | 4 variants: normalized / zero-width-stripped / punctuation-compacted / LEET (features.py) | NFKC+casefold+URL-mask (zero-width stripped only incidentally by punct regex; NO leet) (text.py) | **OURS** — explicit leet + zero-width passes |
| **media / multimodal** | media observations in context only (has_media_text) | media_cache with hash-integrity (corrupt cache ignored), cross-modal relationship states (complementary/unrelated/conflict), low-reliability audio rows, code-switched audio kept, voice pipeline (Yaps) (media.py, perception.py) | **prism** — real multimodal pipeline, we barely touch media |
| **context modeling** | DND windows, business verified/domain-match/impersonation-style/account-age, group size/type, similarity-weighted history + reactions, direct-question detection | notification_load, user_dismiss_rate, quiet_hours, group_muted, temporal_state (expired/uncertain), allows_promotions, opted_out, sender_trust, verified_business, recent_relationship | **prism** (slightly) — reaction events + temporal expiry + load |
| **evidence / retrieval** | prior-only, 0.4 similarity threshold, MAX 2 ids, lowest-id tiebreak, "none" fallback, fails hard | causal acceptance (strict prior), entity-FAMILY compatibility (business/group/personal), intent-compat matrix, scam/secret gating, limit 6, evidence MUTATES context (reactions move engagement/unwanted/trust) | **prism** — family+intent+reaction semantics richer; ours stricter/conservative |
| **calibration** | ridge-fitted on 30 gold rows, cap 0.95, honest underconfidence, audit tests | transparent joint-reliability estimate — explicitly "NOT a statistically calibrated probability" (policy.py comment) | **OURS** — only statistically calibrated router in the field |
| **learning / adaptation** | adapt.py per-user beliefs (feedback→bounded ±0.5 deltas, decay to prior, privacy: no content stored, --freeze/--wipe-user) + nn_layer v1-v3 deterministic shadow MLP (safety-constrained re-rank; SHADOW, not wired) | none — evidence mutation only | **OURS** (engineering richness; honest caveat: shadow, not in decision path) |
| **testing** | 79 tests / 11 files: adversarial 29, properties 10, boundary 8, stress, fuzz, mutation, calibration audit, retrieval, adapt, learning layer — VERIFIED 79 passed | 48 tests / 2 files: 25 breakers (quotation scope, spelling obfuscation, code-switched audio, deictic links) + 23 core | **OURS** — breadth + volume; prism breakers are high-quality |
| **validation / output contract** | exact 6-col schema, coverage, allowed values, evidence hygiene, ATOMIC write (validation.py) | exact 6-col, order+dupe rejection, evidence-effect hygiene (MIN_EVIDENCE_EFFECT), raises hard | **tie** |
| **packaging / ops** | exhaustive docs + scouting + judge recon; NO package/verify scripts | package.py, verify_package.py, PACKAGE_MANIFEST.json, config/, demo_app.py, code.zip in repo | **prism** — product-shaped |
| **measured submission** | safety **1.000** (0 violations, 32 scam labels, 110/110) | safety **0.9727** (3 urgent→mute violations, 31 scam labels) | **OURS** — zero catastrophic cells vs 3 |

## SCORES (0-5 per category)
| | OURS | prism |
|---|---|---|
| decision architecture | 5 | 5 |
| safety depth | 5 | 4.5 |
| text robustness | 5 | 3.5 |
| media/multimodal | 2.5 | 5 |
| context modeling | 4.5 | 5 |
| evidence | 3.5 | 5 |
| calibration | 5 | 3 |
| learning | 4.5 | 1 |
| testing | 5 | 4 |
| validation | 5 | 5 |
| packaging | 3 | 5 |
| measured output | 5 | 4 |
| **TOTAL /60** | **52.5** | **49.5** |

## HONEST VERDICT
- **prism is the strongest rival in the field by a mile** — real engineering, real tests, real evidence semantics.
- Their edge: **multimodal** (the problem is multimodal and they attacked it), context richness (reaction events, temporal), evidence mutation, packaging polish.
- Our edge: **statistical calibration** (they explicitly don't have it), text robustness (leet/zero-width), safety depth (negation + fraud taxonomy), learning layers, test breadth, and the measured submission (0 violations vs their 3).
- The 3-point margin is REAL but category-weight dependent: if the judge's code-zip rubric rewards multimodal architecture heavily, prism closes it. If it rewards calibration + safety + testing rigor, we hold it.
- Both beat the rest of the field (LLM wrappers) structurally: deterministic, offline, fails-hard, no API keys needed.
