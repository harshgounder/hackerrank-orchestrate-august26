# DEEP ANALYSIS — Prompt-11 research (Evidence-Calibrated Constants) + Prompt-10 research (Precedents)

Analyzed 2026-08-02 13:00 IST. Both files read in full to EOF (572L / 526L).

===

## PART A — Evidence-Calibrated Constants (your prompt-11 deliverable)

The 15-point executive summary + 7 sections are genuinely deep (193 refs,
primary sources throughout). What it CHANGES for our code:

### A1. 🔴 K&T NOTATION TRAP — my v3 had this wrong
- TK 1992 triple is `(alpha=0.88, beta=0.88, lambda=2.25)` for the VALUE
  function — NOT "alpha/gamma/lambda".
- The router transform `u_perceived = sigmoid(gamma_u * logit(u) - log(lambda_u))`
  with `lambda_u = 2.25` is a **strong global urgency suppression** (0.5→0.308,
  0.9→0.754). That is NOT a defensible default.
- **ACTION**: default `gamma_u=0.88, lambda_u=1.0`; keep 2.25 only as an
  explicit sensitivity arm. This is a real bug in nn_layer_v3's `_prospect`
  (KT_LAMBDA=2.25 applied by default).

### A2. 🟡 Deadline pressure ≠ loss aversion
- Young et al.: time pressure raises risk attractiveness for gains; it does
  NOT change outcome-utility curvature. → model deadline as a SEPARATE
  monotone log-odds shift: `u_deadline = sigmoid(logit(u_base) + b_deadline*d)`
  with `b_deadline_start = log(2) = 0.693`.
- **ACTION**: add deadline odds-shift feature; do not claim urgency IS loss aversion.

### A3. 🟡 No canonical hour curve — but the seed table is usable
- Field studies (Mehrotra: partner 3.3s decision vs extended family 11.9s vs
  service 8.1s; Iqbal: breakpoint deferral cuts reaction 4.08→3.07s) support
  hour/sender/message-class features, NOT a transferable 24h curve.
- Their 24-hour seed table (00:00=0.95 … 22:00=0.72) is an ENGINEERING prior.
- **ACTION**: adopt their auditable seed table as the shared intercept; learn
  sender-class residuals. Replaces my ad-hoc `_attention_weights`.

### A4. 🟡 DND is a HARD GATE, not +0.2
- "DND should make notify infeasible or assign effectively infinite cost,
  except explicitly specified exception classes."
- **ACTION**: DND → hard notify gate in the action mask (matches our cascade's
  existing `in_dnd` handling for the LIVE path; v3's utility should mirror).

### A5. 🟡 Beta-binomial prior: fit from 40 users, kappa fallback 10
- `E[p|data] = (x+alpha0)/(n+alpha0+beta0)`; fit alpha0,beta0 by MML across
  40 users; fallback `mu = pooled rate, kappa=10` → Beta(10μ, 10(1-μ)).
- **ACTION**: fit the hyperprior from data instead of hardcoded Beta(1,1).
  This validates + upgrades the beta_binomial in nn_layer_v3.

### A6. 🟡 Hard shield removes actions BEFORE softmax (preemptive)
- Safe-RL shielding (Alshiekh et al.): present only safe actions. For our
  router: scam_ask → **remove notify** from the feasible set pre-softmax;
  DND → remove notify. Soft loss stays only as defense-in-depth alignment.
- **ACTION**: v3's `_feasible` should implement preemptive removal, matching
  the cascade's hard mask. (The user's spec says "remove mute for scam_ask" —
  that appears to be an inverted typo vs their own math research §5 which
  says "remove notify"; our cascade never-notifies-scam is the correct
  interpretation, matching gold.)

### A7. 🟡 Loss weights — my v3 differs from the recommended starts
| Term | User start | My v3 | ACTION |
|---|---|---|---|
| lambda_s | 1.0 | 5.0 | align to 1.0 (mask enforces; hinge aligns) |
| lambda_i | 0.25 | 0.8 | align to 0.25 |
| lambda_c | 0.10 | 2.0 | align to 0.10; train on Brier/soft-calib NOT binned ECE |
| lambda_r | 0.0001 | 1e-3 | align to 1e-4 |

### A8. 🟢 Verification gates (pre-registered, user §6)
- ECE <= 0.03 overall, <= 0.05 scam/urgent/sender slices, bootstrap upper
  bound <= 0.05; IPS ESS >= 10% of N; 5-fold user-block-bootstrap utility.
- Poisoning: 1/3/5/10% contamination; zero masked-action violations; at 5%
  clean log-loss degradation < 5%.

### A9. 🟢 "Meta TS-with-safety" attribution — DROP
- "No primary Meta source was found for that phrase." Our docs must not cite it.

### A10. 🟢 Constant registry + 9-stage staged ablation (their §5)
- 9-stage order: baseline → linear+mask → MLP → censored gate → ECI →
  deadline+prospect → relations → calibration → dual constraints. Each
  relation must pass add-one AND leave-one-out AND within-block permutation,
  5 seeds, paired bootstrap CI excludes 0.

## PART B — Precedents/Failures/Design Lessons (your prompt-10 deliverable)

### B1. 🟢 "No verified historical exact match; contemporary cohort exists"
- 3 repos created Aug 1 2026 implement the SAME brief (code-paul-creator,
  elli1216, Thamizhmathi477 — verified in refs [49][102][52]). We MUST NOT
  claim "first implementation after Aug 1".
- **Interview framing (verbatim-adapted)**: "Personalized notification
  ranking is not new (Gmail 2010, Focus modes, Meta timing). Our contribution
  is the specific ARCHITECTURE: per-user WhatsApp attention router,
  multimodal normalization, notify/digest/mute, deterministic safety
  precedence, evidence-bearing reasons, bounded personalization, closed-loop
  learning. We differentiate on safety invariants, source-grounded
  explanations, privacy, longitudinal evaluation."

### B2. 🟢 Gmail durability model = CORRECTION IS PART OF INFERENCE
- 31% personalized-model error vs 45% global; 6% less reading time.
- **ACTION**: our docs should frame the explicit-feedback path (R3/adapt.py)
  as the Gmail-style correction loop — the differentiator, not a footnote.

### B3. 🟢 Apple BBC summary incident — details CORRECTED
- Mangione self-shot false summary (Dec 2024), Littler premature champion
  (Jan 3 2025), Nadal misstatement; Apple disabled News/Entertainment
  summaries (Jan 17). **NO lawsuit specifically tied to the BBC incident was
  verified** — the earlier "Apple $250M lawsuit over summaries" claim is
  CONFLATED with unrelated Siri-AI litigation. Our docs must say "not verified".

### B4. 🟢 ASMR / Google patent corrections
- "ASMR Smart Message Ranking" is NOT an official Android subsystem name —
  drop it. US7716225B1 is web-link ranking (excluded); the on-point
  notification patent US8751636B2 is FACEBOOK's, not Google's.

### B5. 🟢 52-feature taxonomy → our priority additions
- Frequency cap (10), quiet hours/DND gate (10), bounded deferral (10),
  availability gate (10), priority people (10), deterministic safety cascade
  (10), deadline-aware escalation (10), fail-open critical classes (10),
  notification history/recoverability (10), reason codes (10), source-linked
  digest (10), multimodal normalization (10), confidence/abstention (10),
  per-category quotas (9), diversity penalty (9), causal incremental value (9).

### B6. 🟢 Novelty claim — the defensible 4-part answer (their §Synthesis)
1. One personal-attention action space across modalities (text/image/voice
   comparable before choosing).
2. Two-layer control architecture (deterministic safety/consent/abuse/deadline
   BEFORE learned utility).
3. Evidence-bearing routing (reason codes, confidence, source IDs, recoverable
   history — the Apple-attribution fix).
4. Constrained longitudinal learning (explicit correction drives; engagement
   noisy secondary; exploration blocked in critical classes).

## PART C — CODE CHANGES QUEUED (nn_layer_v3 → v3.1)

1. K&T: split KT_ALPHA (gains) / KT_BETA (losses); default lambda_u=1.0,
   gamma_u=0.88; 2.25 as sensitivity arm only. Fix `_prospect` to the
   sigmoid(logit) transform form.
2. Deadline odds shift: `u_deadline = sigmoid(logit(u) + 0.693*d)`.
3. Hour seed table: adopt their 24-value table (shared intercept).
4. DND → hard gate (remove notify from feasible set).
5. Beta-binomial: fit (alpha0,beta0) by MML across 40 users; kappa=10 fallback.
6. Loss weights: lambda_s=1.0, lambda_i=0.25, lambda_c=0.10, lambda_r=1e-4;
   calibration term trains on Brier (soft), ECE reserved for evaluation.
7. Preemptive action mask (scam_ask/DND remove notify pre-softmax).
8. Pre-register verification gates (ECE 0.03/0.05; IPS ESS 10%).
9. Drop "Meta TS-with-safety" attribution everywhere.
10. Docs: correct the Apple-lawsuit conflation + ASMR claim; adopt the
    4-part novelty framing + Gmail-correction framing.
