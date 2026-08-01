# RL & Learning Framework — beyond heuristic weights

*From wave4 (18 searches) + wave4b (5 deep extracts). Sources verified.*

## 1. The scientific anchor: Gmail Priority Inbox (Google)
"Aberdeen, Pacovsky & Slater — The Learning Behind Gmail Priority Inbox":
- **"importance is highly personal"** — the entire premise of per-user routing
- Ranks by **P(user will perform an action on this mail)** — a behavioral
  proxy, not content class
- **Per-user statistical model, updated as frequently as possible** —
  online learning, not batch
- Transfer to us: our `adapt.py` weights ARE a per-user online model; the
  missing piece is a proper objective — `P(user acts | message)` instead of
  ad-hoc weight deltas. (URL: research.google.com/pubs/archive/36955.pdf)

## 2. Contextual bandits — the right formalization
- **Amazon Science 2022** (Wen, Zeng, Liu): *Nonparametric contextual bandit
  with arm-level eligibility control for customer service routing* — routes
  users to actions with eligibility constraints per arm. Directly analogous:
  arms = {notify, digest, mute}, context = message+user features, eligibility =
  safety gate (a scam must NEVER notify regardless of what the bandit wants).
- **Thompson sampling for mobile/UI** (IUI 2018, ACM 3172944.3172967):
  explore/exploit over notification responses.
- Key design point: **safety-first eligibility control overrides exploration**
  — exactly our cascade's gate-1 design, now with a principled bandit layer
  beneath it for the NON-risk decisions.

## 3. Cost-sensitive classification (asymmetric error)
- **arXiv:2012.14951** (Li, Tong, Li): bridges cost-sensitive & Neyman-Pearson
  paradigms for asymmetric binary classification — formalizes unequal error
  costs. Our loss ordering (from user's research): missed-emergency > scam-
  notify > uncertain-mute > benign-interrupt > delayed-non-urgent. This paper
  gives the math (constrained optimization at fixed false-negative level) to
  set our digest/notify threshold.

## 4. Calibrated abstention
- **NeurIPS 2025: Selective Omniprediction and Fair Abstention** — abstain
  when uncertain; abstention as a first-class output. Maps to: low-confidence
  → digest (reversible) not mute (irreversible). Our cascade already does this
  (unknown → digest/unknown); the citation legitimizes it.

## 5. Implementation path (what we'd build next)
1. Replace heuristic deltas in `adapt.py` with a lightweight **logistic
   "action probability" model per user**: `P(open | features)` fit online.
2. Wrap the non-risk gates in a **contextual bandit with eligibility
   control**: explore with small ε on borderline messages; safety gate
   hard-blocks arms for scam signals.
3. Use **Neyman-Pearson-style threshold** on the action probability to decide
   notify vs digest (fix FNR on emergencies at e.g. 1%), mute only when
   probability of value < floor.
4. Evaluate offline with **logged feedback** (the dataset's message_events)
   using importance sampling — no live deployment needed for validation.

## Files
- raw: `wave4_rl_learning.json`, `wave4b_rl_extracts.json`
- scripts: `wave4_rl_learning.py`, `wave4b_rl_extract.py`
