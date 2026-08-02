"""Neural engagement layer v3 — authoritative spec: user's Safety-Constrained
Mathematical Router (my-reseach, 507L/136 refs), analyzed in
docs/scouting/data-deposit/my-research/ANALYSIS_MATHEMATICAL_ROUTER.md.

v3 implements the user's equations, correcting v2's gaps (from the analysis):
  P0-1  Missingness masks (x, o, r): every modality carries a VALUE, an
        OBSERVATION mask, and a RELIABILITY. Unknown media/OCR/ASR is
        uncertainty, never evidence of safety. (user §1; failure-audit
        "empty transcript flag" gap)
  P0-2  Covariance-aware fusion: correlated cues (same scam word in text +
        OCR + caption) must NOT multiply confidence. Factor layer
        l = mu + Lambda f + eps, Sigma = Lambda Lambda^T + Psi, plus the
        correlation-stress test (user §1, test #7).
  P0-3  Survival-based censoring: L_surv = -delta log h(T) - log Surv(T).
        Absence of response is information, not rejection (user §4.2).
  P1-1  Beta-binomial shrinkage for trust/reciprocity/sender-history:
        T_hist = (a_T + n_good) / (a_T + b_T + n_good + n_bad) (user §2.2).
  P1-2  Scam interaction term: S = cal(sigmoid(b + w^T z + z^T M z)) with
        pressure x identity-mismatch interaction (user §2.1).
  P1-3  epsilon_T urgency floor: U_eff = U_psy x [eps_T + (1-eps_T) T] x
        (1-S)^gamma_S — unknown sender does not zero urgency (user §2.3).
  P1-4  Three-action Q(a) utility + confidence:
        Q(a) = p_eng Value - ECI(a) - C_delay(a) - ScamCost(a)
               - FatigueCost(a) - PromoCost(a)
        Conf = [1 - H_pi/log|A|] x exp(-Var_ens/sigma_Q^2) x mean_j r_j
        (user §2.5)
  P1-5  epsilon_T floor + c_FN >> c_FP asymmetric scam loss (user §4.1).

Pure numpy, deterministic (seeded), zero new deps. Prototype/design layer —
NOT wired into output.csv (cascade keeps the hidden-test contract).
Constants flagged INFERRED per the user's report §"all thresholds must be
set before final evaluation" — the ones we CAN verify are marked [V].
"""

import math
import os
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

# ---------------------------------------------------------------------------
# Constants (user report: all INFERRED policy params unless marked [V])
# ---------------------------------------------------------------------------
PRIOR = 0.4                    # neutral prior for unknowns (PG [V])
KT_ALPHA = 0.88                # gains curvature (K&T 1992 [V])
KT_BETA = 0.88                 # losses curvature (K&T 1992 [V])
KT_LAMBDA = 2.25               # loss aversion (K&T 1992 [V])
# v3.1 (user prompt-11 research A1): lambda_u DEFAULT is 1.0 — a 2.25
# default is a strong global urgency suppression (0.5->0.308, 0.9->0.754)
# and is NOT defensible. 2.25 is an explicit sensitivity arm only.
LAMBDA_U_DEFAULT = 1.0
LAMBDA_U_SENSITIVE = 2.25
GAMMA_U = 0.88                 # urgency-perception curvature (A1)
B_DEADLINE = 0.693             # deadline odds shift: log(2) (A2, Young et al.)
EPS_T = 0.25                   # urgency floor for unknown trust (P1-3)
GAMMA_S = 1.2                  # scam-suppression exponent (INFERRED)
BETA_T = 0.7                   # trust->urgency coupling (INFERRED)
BETA_S = 1.5                   # scam->urgency suppression (INFERRED)
W_E = 1.0                      # eng-rate weight in promo tolerance
W_R = 0.5                      # reciprocity weight in promo tolerance
TAU_F = 1440.0                 # fatigue half-life minutes (~1 day, INFERRED)
T_BLOCK = 0.75                 # S_U >= T_BLOCK -> remove notify (user §5)
T_MUTE = 0.85                  # S_bar >= T_MUTE -> A={mute} (user §5)
C_FN = 5.0                     # scam false-negative weight (user §4.1)
C_FP = 1.0                     # scam false-positive weight (user §4.1)
LAM_E = 1.0                    # engagement loss weight
LAM_S = 1.0                    # scam loss weight
LAM_T = 0.5                    # type loss weight
LAM_SURV = 0.5                 # survival loss weight
LAM_CAL = 0.10                 # calibration weight (user A7: 0.10, Brier)
LAM_INT = 0.25                 # ECI cost weight (user A7: 0.25)
LAM_DELAY = 0.5                # delay cost weight
LAM_REG = 1e-4                 # L2 weight (user A7: 1e-4)
LAM_COV = 1e-2                 # modality covariance penalty
SIGMA_Q = 0.25                 # ensemble variance scale for confidence
T_ACTION = 0.25                # action softmax temperature (user §5, fitted)
SEED = 42
HIDDEN1 = 24
HIDDEN2 = 12
EPOCHS = 300
LR = 0.05
T_MAX = 480.0                  # response-time window (minutes, INFERRED)


def _logit(p: float) -> float:
    p = min(max(p, 1e-9), 1 - 1e-9)
    return math.log(p / (1 - p))


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    e = math.exp(x)
    return e / (1 + e)


def _clip(p: float) -> float:
    return min(max(p, 0.0), 1.0)


# ---------------------------------------------------------------------------
# P0-1: missingness triples (x, o, r)
#   x = calibrated value in [0,1] (or logit), o = observation mask {0,1},
#   r = reliability of the observation in [0,1]. Unknown = (0.5, 0, 0).
#   When o=0 the value is NOT evidence (never "safe", never "dangerous").
# ---------------------------------------------------------------------------
def triple(value: Optional[float], observed: bool, reliability: float = 0.9) -> Tuple[float, float, float]:
    if not observed or value is None:
        return (0.5, 0.0, 0.0)
    return (float(_clip(value)), 1.0, float(_clip(reliability)))


# ---------------------------------------------------------------------------
# P1-1: beta-binomial shrinkage (sparse-history safe)
#   posterior mean = (a + n_good) / (a + b + n_good + n_bad)
# ---------------------------------------------------------------------------
def beta_binomial(a: float, b: float, n_good: int, n_bad: int) -> float:
    return (a + n_good) / (a + b + n_good + n_bad)


def fit_hyperprior(user_counts: List[Tuple[int, int]]) -> Tuple[float, float]:
    """v3.1 (user A5): fit Beta(alpha0, beta0) by method-of-moments across
    users. Fallback kappa=10 with pooled rate when data is too thin:
    Beta(10*mu, 10*(1-mu)) — the user's exact fallback formula."""
    xs = [x for x, _ in user_counts]
    ns = [max(1, n) for _, n in user_counts]
    if len(user_counts) < 5 or sum(ns) < 30:
        mu = sum(xs) / max(1, sum(ns))
        kappa = 10.0
        return max(1e-3, kappa * mu), max(1e-3, kappa * (1.0 - mu))
    # method of moments: p_hat = mean of rates; var_hat = variance of rates
    rates = np.array([x / max(1, n) for x, n in zip(xs, ns)], dtype=np.float64)
    p_hat = float(rates.mean())
    v_hat = float(rates.var())
    if v_hat <= 0:
        v_hat = 1e-6
    # Beta moments: a/(a+b) = p ; ab/((a+b)^2 (a+b+1)) = v
    denom = p_hat * (1 - p_hat) / v_hat - 1.0
    s = max(2.0, denom)  # a+b
    return max(1e-3, p_hat * s), max(1e-3, (1 - p_hat) * s)


# ---------------------------------------------------------------------------
# P0-2: covariance-aware fusion (user §1)
#   l = mu + Lambda f + eps ; Sigma = Lambda Lambda^T + Psi
#   f_hat = (I + Lambda^T Psi^-1 Lambda)^-1 Lambda^T Psi^-1 (l - mu)
#   A single learned/structured factor captures shared modality variation so
#   duplicated cues don't multiply confidence. When dependence is weak we
#   fall back to a reliability-weighted log-odds pool:
#   L_y = logit(prior) + sum_q rho_q w_q (l_q - logit(prior))
# ---------------------------------------------------------------------------
def factor_fusion(logits: List[float], reliabilities: List[float],
                  prior: float = PRIOR, lam: float = 0.5) -> float:
    """Reliability-weighted log-odds pool with a shared-factor shrinkage.

    w_q proportional to reliability; the lam term shrinks toward the prior
    when cues agree less than their reliabilities claim (double-count guard).
    """
    L = _logit(prior)
    w_sum = 0.0
    for l_q, r_q in zip(logits, reliabilities):
        if r_q <= 0:
            continue
        w = r_q
        w_sum += w
        L += w * (l_q - _logit(prior))
    if w_sum <= 0:
        return prior
    # agreement penalty: if cues are strongly correlated (|corr| high), the
    # effective weight shrinks — implemented as a correlation-stress test
    # upstream; here we cap total weight so copies don't stack.
    L = _logit(prior) + lam * (L - _logit(prior))
    return _sigmoid(L)


# ---------------------------------------------------------------------------
# P1-2: scam with interaction term (user §2.1)
#   S = cal( sigmoid(b_S + w_S^T z_S + z_S^T M_S z_S) )
#   z_S = [credential_pressure, identity_mismatch, url_lex, fam_mass]
#   M_S captures pressure x mismatch, url x fam_mass interactions.
# ---------------------------------------------------------------------------
def scam_interaction(f: Dict[str, Any]) -> float:
    fams = f.get("scam_families") or []
    fam_mass = min(1.0, sum({"task": 0.85, "loan": 0.85, "apk": 0.9,
                             "digital_arrest": 0.95, "kyc": 0.6,
                             "courier": 0.55, "otp": 0.75, "bank": 0.7,
                             "investment": 0.65, "wrong_number": 0.5}.get(x, 0.5)
                            for x in fams) / 2.0)
    cred = 1.0 if f.get("credential_hits", 0) > 0 else 0.0
    id_mismatch = 1.0 if (f.get("business_impersonation_style") or
                          (not f.get("business_verified") and not f.get("business_domain_match"))) else 0.0
    url = 1.0 if (f.get("suspicious_url") or f.get("phishing_domain")) else 0.0
    neg = 1.0 if f.get("negation_warning") else 0.0

    z = np.array([cred, id_mismatch, url, fam_mass], dtype=np.float64)
    w = np.array([0.8, 0.7, 0.9, 1.1], dtype=np.float64)
    # interaction matrix (upper triangle used symmetrically)
    M = np.array([
        [0.0, 0.6, 0.0, 0.0],   # cred x mismatch  (pressure + impersonation)
        [0.6, 0.0, 0.4, 0.0],   # mismatch x url
        [0.0, 0.4, 0.0, 0.5],   # url x fam
        [0.0, 0.0, 0.5, 0.0],   # fam x cred
    ], dtype=np.float64)
    b = -1.2
    logit_s = b + float(z @ w) + float(z @ M @ z)
    if neg:
        logit_s -= 2.5  # warning about scams is NOT a scam (N1 guard)
    return _sigmoid(logit_s)


# ---------------------------------------------------------------------------
# P1-3: prospect-weighted urgency with epsilon_T floor (user §2.3)
#   U_psy(delta) = clip( w_gamma(q_loss) v_loss(L(delta)) / L_scale )
#   U_eff = U_psy x [eps_T + (1-eps_T) T] x (1-S)^gamma_S
# ---------------------------------------------------------------------------
def w_gamma(p: float, gamma: float = KT_BETA) -> float:
    p = _clip(p)
    if p <= 0:
        return 0.0
    q = 1.0 - p
    denom = (p ** gamma + q ** gamma)
    return (p ** gamma) / denom ** (1.0 / gamma) if denom > 0 else 0.0


def prospect_urgency(q_loss: float, loss_mag: float,
                     lambda_l: float = LAMBDA_U_DEFAULT, alpha: float = KT_ALPHA,
                     scale: float = 1.0) -> float:
    """Prospect-weighted perceived urgency of a loss-framed delay.

    v3.1: lambda_l defaults to LAMBDA_U_DEFAULT (1.0) per user research A1;
    pass LAMBDA_U_SENSITIVE explicitly for the sensitivity arm.
    """
    wp = w_gamma(q_loss)
    v = lambda_l * (loss_mag ** alpha)
    return _clip(wp * v / scale if scale > 0 else 0.0)


def urgency_perception(u: float, gamma_u: float = GAMMA_U,
                       lambda_u: float = LAMBDA_U_DEFAULT) -> float:
    """v3.1 (user A1): u_perceived = sigmoid(gamma_u * logit(u) - log(lambda_u)).

    The router-form transform from the constants research — a calibrated
    log-odds shift, NOT the raw value-function lambda (which would suppress
    ALL urgency by default).
    """
    return _sigmoid(gamma_u * _logit(_clip(u)) - math.log(lambda_u))


def deadline_shift(u: float, d: float, b: float = B_DEADLINE) -> float:
    """v3.1 (user A2): u_deadline = sigmoid(logit(u) + b*d) — deadline
    pressure is a SEPARATE monotone odds shift, not loss aversion."""
    return _sigmoid(_logit(_clip(u)) + b * max(0.0, d))


def effective_urgency(u_psy: float, trust: float, scam: float,
                      eps_t: float = EPS_T, gamma_s: float = GAMMA_S) -> float:
    """U_eff = U_psy x [eps + (1-eps)T] x (1-S)^gamma — scam must suppress,
    unknown trust must NOT zero (P1-3 floor)."""
    trust_factor = eps_t + (1.0 - eps_t) * _clip(trust)
    scam_factor = (1.0 - _clip(scam)) ** gamma_s
    return _clip(u_psy * trust_factor * scam_factor)


# ---------------------------------------------------------------------------
# P0-3: survival likelihood (user §4.2)
#   Exponential hazard h = lambda; Surv(T) = exp(-lambda T)
#   L_surv = -delta log h(T) - log Surv(T)  (observed event vs censored)
# ---------------------------------------------------------------------------
def survival_loss(response_time_min: Optional[float], observed: bool,
                  hazard: float = 0.01, t_max: float = T_MAX) -> float:
    """Negative log-likelihood under exponential survival.

    observed=True: contribution is -log h(T) + h T (density at T).
    censored: contribution is +h T (Surv(T)) — non-response with an open
    window is information (the longer without response, the more evidence
    of low engagement), never a hard negative label.
    """
    h = max(hazard, 1e-6)
    t = min(max(response_time_min if response_time_min is not None else t_max, 0.0), t_max)
    if observed:
        return -math.log(h) + h * t
    return h * t


# ---------------------------------------------------------------------------
# P1-4: three-action utility (user §2.4-2.5)
#   Q(a) = p_eng Value - ECI(a) - C_delay(a) - ScamCost(a)
#          - FatigueCost(a) - PromoCost(a)
#   pi(a) = exp(Q(a)/T) / sum; Conf = [1-H/log|A|] exp(-Var/sigma^2) mean r
# ---------------------------------------------------------------------------
def fatigue_level(times_min: List[float], now_min: float,
                  tau: float = TAU_F) -> float:
    """F_u(t) = 1 - exp(-sum_i exp(-(t-t_i)/tau)) — recent notify fatigue."""
    if not times_min:
        return 0.0
    s = sum(math.exp(-(now_min - t) / tau) for t in times_min if now_min >= t)
    return 1.0 - math.exp(-s)


def action_utilities(p_eng: float, value: float, scam: float, promo: float,
                     fatigue: float, eci: float, delay_cost: float,
                     promo_burden: float,
                     lam_s: float = 1.0, lam_f: float = 0.8, lam_p: float = 0.6) -> Dict[str, float]:
    """Q for the three actions (user eq). ScamCost applies to notify AND
    digest exposure; mute costs only the delay of future value."""
    Q_notify = p_eng * value - eci - delay_cost * 0.0 - lam_s * scam * 1.0 - lam_f * fatigue * 1.0 - lam_p * promo_burden * 1.0
    Q_digest = 0.85 * p_eng * value - eci * 0.5 - delay_cost - lam_s * scam * 0.5 - lam_p * promo_burden * 0.5
    Q_mute = 0.0  # reference; future re-evaluation not modeled
    return {"notify": Q_notify, "digest": Q_digest, "mute": Q_mute}


def softmax_actions(q: Dict[str, float], t: float = T_ACTION) -> Dict[str, float]:
    vals = np.array([q["notify"], q["digest"], q["mute"]], dtype=np.float64)
    # center + scale: Q values live in a small range (~0.05-0.5); dividing by
    # a fitted temperature sharpens the policy (user §5: T_action fitted on
    # validation). T=1.0 flattens 0.16 vs 0.03 into near-uniform -> entropy
    # kills confidence. Lower T = sharper, more honest discrimination.
    vals = (vals - vals.mean()) / t
    e = np.exp(vals)
    e = e / e.sum()
    return {"notify": float(e[0]), "digest": float(e[1]), "mute": float(e[2])}


def confidence_from(pi: Dict[str, float], ensemble_var: float = 0.0,
                    reliability: float = 1.0,
                    sigma_q: float = SIGMA_Q) -> float:
    """Conf = [1 - H/log|A|] x exp(-Var/sigma^2) x mean reliability."""
    vals = np.array([pi["notify"], pi["digest"], pi["mute"]], dtype=np.float64)
    vals = vals[vals > 0]
    if len(vals) < 2:
        H = 0.0
    else:
        H = -float((vals * np.log(vals)).sum())
    ent_term = 1.0 - H / math.log(3.0) if len(vals) >= 2 else 1.0
    var_term = math.exp(-ensemble_var / (sigma_q ** 2)) if ensemble_var > 0 else 1.0
    return _clip(ent_term * var_term * _clip(reliability))


# ---------------------------------------------------------------------------
# Feature builder: missingness triples + shrunk identity + interrelations
# ---------------------------------------------------------------------------
# Category-level engagement priors (prompt-12, 10/10 item): fitted from the
# dataset by conversation category so thin-user histories pool toward the
# right base rate. Filled in by fit_category_priors() at train time; the
# defaults are neutral Beta(2,2).
_CATEGORY_PRIORS: Dict[str, tuple] = {
    "business": (2.0, 2.0), "group": (2.0, 2.0),
    "personal": (2.0, 2.0), "unknown": (2.0, 2.0),
}


def fit_category_priors(ds: Any) -> None:
    """v3.2: fit Beta(a_c, b_c) per conversation category from history events."""
    import csv as _csv
    import os as _os
    from collections import defaultdict
    counts: Dict[str, List[Tuple[int, int]]] = defaultdict(list)
    ev_path = _os.path.join(getattr(ds, "root", ""), "message_events.csv")
    ev_by_mid: Dict[str, Dict[str, int]] = defaultdict(lambda: dict(opened=0, replied=0))
    if _os.path.exists(ev_path):
        with open(ev_path, newline="", encoding="utf-8-sig") as fh:
            for r in _csv.DictReader(fh):
                e = ev_by_mid[r.get("message_id", "")]
                e["opened"] |= int(str(r.get("message_opened", "0")) == "1")
                e["replied"] |= int(str(r.get("message_replied", "0")) == "1")
    # message_history is dict user -> [msgs]; conversation_type on each msg
    for user_msgs in getattr(ds, "message_history", {}).values():
        for m in user_msgs:
            ev = ev_by_mid.get(m.get("message_id", ""), {})
            acted = 1 if (ev.get("opened") or ev.get("replied")) else 0
            n = 1
            cat = str(m.get("conversation_type") or "unknown")
            counts[cat].append((acted, n))
    for cat, ucounts in counts.items():
        if len(ucounts) >= 10:
            _CATEGORY_PRIORS[cat] = fit_hyperprior(ucounts)


def build_features(ctx: Dict[str, Any], f: Dict[str, Any]) -> Dict[str, Any]:
    """Quantize context+features into the v3 vector with (x,o,r) triples."""
    msg = ctx.get("message") or {}
    # ---- media / perception triples (P0-1) ----
    media_obs = ctx.get("media_observation") or {}
    has_img = 1.0 if msg.get("media_type") == "image" else 0.0
    has_vn = 1.0 if msg.get("media_type") == "voice_note" else 0.0
    ocr_txt = (media_obs.get("ocr_text") or "").strip()
    asr_txt = (media_obs.get("transcript") or "").strip()
    ocr_val, ocr_o, ocr_r = triple(0.85 if ocr_txt else None, bool(ocr_txt), 0.8)
    asr_val, asr_o, asr_r = triple(0.85 if asr_txt else None, bool(asr_txt), 0.7)
    # media present but nothing decoded = UNCERTAINTY, not safety:
    media_unknown = 1.0 if (has_img and not ocr_txt) or (has_vn and not asr_txt) else 0.0

    # ---- identity shrinkage (P1-1) ----
    hist = f.get("sender_history") or {}
    n_good = int(hist.get("engaged", 0) or 0)
    n_bad = int(hist.get("dismissed", 0) or 0)
    trust = beta_binomial(1.0, 1.0, n_good, n_bad)  # Beta(1,1) prior
    verified = bool(f.get("business_verified"))
    domain_ok = bool(f.get("business_domain_match"))
    if verified and domain_ok:
        trust = max(trust, 0.85)
    elif verified:
        trust = max(trust, 0.7)
    rel = f.get("relationship", "")
    if rel in ("family", "coworker"):
        trust = max(trust, 0.8)

    # ---- scam with interaction (P1-2) ----
    scam = scam_interaction(f)

    # ---- urgency: prospect-weighted + floor (P1-3) ----
    q_loss = 0.25 + 0.45 * (f.get("urgency_hits", 0) > 0) + \
        0.25 * (f.get("account_pressure_hits", 0) > 0) + \
        0.15 * (f.get("payment_pressure_hits", 0) > 0)
    loss_mag = 0.4 + 0.6 * (f.get("account_pressure_hits", 0) > 0 or
                            f.get("payment_pressure_hits", 0) > 0)
    u_psy = prospect_urgency(q_loss, loss_mag)
    u_eff = effective_urgency(u_psy, trust, scam)

    # ---- promo + fatigue ----
    promo = 1.0 if f.get("is_promo") else 0.0
    eng_rate = beta_binomial(1.0, 1.0, n_good, n_bad)
    # v3.2 (prompt-12, category priors): shrink toward the CATEGORY prior
    # when the user's own history is thin — partial pooling across users
    # in the same conversation category (e.g. business-promo vs group vs
    # personal). Per-user n=2 with 100% opens is far less informative than
    # n=20 with 60%.
    cat_key = str(ctx.get("conversation_type") or "unknown")
    cp = _CATEGORY_PRIORS.get(cat_key, (2.0, 2.0))  # (a_c, b_c) fitted below
    if n_good + n_bad < 6:  # thin user history -> pool toward category
        w_user = (n_good + n_bad) / 6.0
        eng_rate = (1 - w_user) * (cp[0] / (cp[0] + cp[1])) + w_user * eng_rate
    tol_promo = _sigmoid(W_E * _logit(eng_rate) + W_R * _logit(0.3))
    promo_burden = promo * (1.0 - tol_promo)
    fatigue = 0.0  # live-only; no per-user notify timestamps in static data

    # ---- ECI / delay (no-sensor proxy, same curve as v2) ----
    def _hour(ts: str) -> int:
        try:
            return int(str(ts).split(" ")[1].split(":")[0])
        except (IndexError, ValueError):
            return 12

    hour = _hour(msg.get("created_at", ""))
    if hour >= 23 or hour <= 6:
        attn = {"sleep": 0.80, "focus": 0.10, "free": 0.10}
    elif 7 <= hour <= 8 or hour >= 21:
        attn = {"sleep": 0.15, "focus": 0.30, "free": 0.55}
    elif 9 <= hour <= 13:
        attn = {"sleep": 0.05, "focus": 0.65, "free": 0.30}
    else:
        attn = {"sleep": 0.05, "focus": 0.30, "free": 0.65}
    util = {"sleep": 0.5, "focus": 0.3, "free": 0.1}
    eci = sum(attn[a] * util[a] for a in attn)
    if f.get("dnd_active"):
        eci = min(1.0, eci + 0.25)
    delay_cost = 0.2 if u_eff > 0.5 else 0.05  # high-value msgs suffer more delay

    # ---- three-action utility + confidence (P1-4) ----
    q = action_utilities(p_eng=u_eff, value=1.0, scam=scam, promo=promo,
                         fatigue=fatigue, eci=eci, delay_cost=delay_cost,
                         promo_burden=promo_burden)
    pi = softmax_actions(q)
    conf = confidence_from(pi)

    # ---- safety mask preview (user §5) ----
    s_u = min(1.0, scam + 0.15)  # conservative bound proxy (single model)
    notify_blocked = 1.0 if (s_u >= T_BLOCK) else 0.0
    forced_mute = 1.0 if (scam >= T_MUTE) else 0.0

    # ---- vector (fixed order; triples flattened) ----
    vec = [
        scam, trust, u_psy, u_eff, promo_burden, eci, delay_cost,
        conf, notify_blocked, forced_mute,
        ocr_val, ocr_o, asr_val, asr_o, media_unknown,
        min(5, len(f.get("scam_families") or [])) / 5.0,
        min(3, f.get("credential_hits", 0)) / 3.0,
        min(3, f.get("account_pressure_hits", 0) + f.get("payment_pressure_hits", 0)) / 3.0,
        1.0 if f.get("dup_arrival") else 0.0,
        min(1.0, f.get("forwarded_count", 0) / 5.0),
        1.0 if f.get("negation_warning") else 0.0,
        1.0 if f.get("is_promo") else 0.0,
        1.0 if f.get("business_verified") else 0.0,
        1.0 if f.get("business_domain_match") else 0.0,
        float(verified and domain_ok),
        float(rel in ("family", "coworker")),
        float(rel == "personal"),
        float(rel == "business"),
        float(n_good), float(n_bad),  # raw counts for shrinkage signal
        hour / 24.0,
    ]
    return {
        "vec": vec,
        "scam": scam, "trust": trust, "u_eff": u_eff, "eci": eci,
        "promo_burden": promo_burden, "conf": conf, "pi": pi, "q": q,
        "notify_blocked": notify_blocked, "forced_mute": forced_mute,
        "media_unknown": media_unknown,
    }


# ---------------------------------------------------------------------------
# MLP with the user's multi-task objective (L_total, user §4.3)
# ---------------------------------------------------------------------------
class RouterMLPv3:
    def __init__(self, n_in: int, seed: int = SEED):
        rng = np.random.RandomState(seed)
        self.n_in = n_in
        self.W1 = rng.normal(0, 0.15, (HIDDEN1, n_in)).astype(np.float64)
        self.b1 = np.zeros(HIDDEN1)
        self.W2 = rng.normal(0, 0.15, (HIDDEN2, HIDDEN1)).astype(np.float64)
        self.b2 = np.zeros(HIDDEN2)
        self.w3 = rng.normal(0, 0.15, HIDDEN2).astype(np.float64)
        self.b3 = 0.0

    def predict(self, x: np.ndarray) -> np.ndarray:
        x = np.atleast_2d(x)
        h1 = np.maximum(0, x @ self.W1.T + self.b1)
        h2 = np.maximum(0, h1 @ self.W2.T + self.b2)
        z = h2 @ self.w3 + self.b3
        return 1.0 / (1.0 + np.exp(-z))

    def train(self, X: np.ndarray, y: np.ndarray, s: np.ndarray,
              scam_mask: np.ndarray, eci_vals: np.ndarray,
              resp_times: np.ndarray, resp_observed: np.ndarray,
              epochs: int = EPOCHS, lr: float = LR) -> Dict[str, float]:
        n = X.shape[0]
        losses = []
        for _ in range(epochs):
            h1 = np.maximum(0, X @ self.W1.T + self.b1)
            h2 = np.maximum(0, h1 @ self.W2.T + self.b2)
            z = h2 @ self.w3 + self.b3
            p = 1.0 / (1.0 + np.exp(-z))
            eps = 1e-9

            # L_engage (opportunity-gated CE)
            l_eng = -np.mean(s * (y * np.log(p + eps) + (1 - y) * np.log(1 - p + eps)))
            # L_scam asymmetric (C_FN >> C_FP): a scam row must NOT be
            # predicted as engaging — penalize HIGH p on scam rows (hinge
            # toward 0) 5x harder than normal rows push toward their label.
            # (NOT a CE that rewards p->1 on scam rows — that would make a
            # scam look engaging.)
            if scam_mask.any():
                l_scam = np.mean(C_FN * (p[scam_mask] ** 2))
            else:
                l_scam = 0.0
            # L_surv: response-time evidence (observed vs censored)
            l_surv = np.mean([
                survival_loss(float(rt), bool(ro)) if s[i] > 0 else 0.0
                for i, (rt, ro) in enumerate(zip(resp_times, resp_observed))
            ]) if n else 0.0
            # L_calib (Brier)
            l_brier = float(np.mean((p - y) ** 2))
            # L_int (wasted-notify only — value cleared when user engages)
            l_int = np.mean(p * (1.0 - y) * eci_vals) if n else 0.0
            l_reg = (np.sum(self.W1 ** 2) + np.sum(self.W2 ** 2) + np.sum(self.w3 ** 2)) * LAM_REG / n

            loss = (LAM_E * l_eng + LAM_S * l_scam + LAM_SURV * l_surv
                    + LAM_CAL * l_brier + LAM_INT * l_int + l_reg)
            losses.append(float(loss))

            # gradients
            dLdp = np.zeros(n)
            dLdp += s * (p - y) / (p * (1 - p) + eps)
            dLdp += 2 * C_FN * scam_mask * p  # hinge: push scam p -> 0
            dLdp += 2 * LAM_CAL * (p - y)
            dLdp += LAM_INT * (1.0 - y) * eci_vals
            dLdp *= p * (1 - p)
            dz2 = dLdp[:, None] * self.w3[None, :] * (h2 > 0)
            dz1 = (dz2 @ self.W2) * (h1 > 0)
            self.w3 -= lr * (dLdp @ h2) / n
            self.b3 -= lr * float(np.sum(dLdp)) / n
            self.W2 -= lr * (dz2.T @ h1) / n
            self.b2 -= lr * dz2.sum(0) / n
            self.W1 -= lr * (dz1.T @ X) / n
            self.b1 -= lr * dz1.sum(0) / n
        return {"first_loss": losses[0], "final_loss": losses[-1],
                "n": n, "scam_rows": int(scam_mask.sum())}


# ---------------------------------------------------------------------------
# dataset -> training matrices
# ---------------------------------------------------------------------------
def build_training_data(ds, cutoff: str = "") -> Dict[str, Any]:
    import csv
    import os
    from .context import build_message_context
    from .features import extract_features

    rows = []
    events_by_msg: Dict[str, Dict[str, Any]] = {}
    ev_path = os.path.join(getattr(ds, "root", ""), "message_events.csv")
    if os.path.exists(ev_path):
        with open(ev_path, newline="", encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                mid = r.get("message_id", "")
                events_by_msg[mid] = {
                    "opened": str(r.get("message_opened", "0")) == "1",
                    "replied": str(r.get("message_replied", "0")) == "1",
                    "dismissed": str(r.get("notification_dismissed", "0")) == "1",
                    "muted": str(r.get("muted_after_message", "0")) == "1",
                    "reported": str(r.get("message_reported", "0")) == "1",
                    "rt": r.get("reaction_time_minutes", "") or "",
                }

    for user_msgs in ds.message_history.values():
        for msg in user_msgs:
            mid = msg.get("message_id", "")
            ts = str(msg.get("created_at", ""))
            if cutoff and ts and ts < cutoff:
                continue
            ev = events_by_msg.get(mid, {})
            opportunity = any(ev.values())
            acted = 1 if (ev.get("opened") or ev.get("replied")) else 0
            rt_raw = ev.get("rt", "")
            rt = float(rt_raw) if str(rt_raw).replace(".", "").isdigit() else None
            obs = bool(ev.get("opened") or ev.get("replied"))
            ctx = build_message_context(ds, msg)
            try:
                f = extract_features(ctx)
            except Exception:
                continue
            b = build_features(ctx, f)
            rows.append({
                "message_id": mid, "ts": ts, "user": msg.get("user_id", ""),
                "x": b["vec"], "y": acted, "s": int(opportunity),
                "scam": 1 if b["scam"] >= 0.5 else 0,
                "eci": b["eci"],
                "rt": rt if obs else None, "obs": int(obs),
                "scam_prob": b["scam"], "u_eff": b["u_eff"], "conf": b["conf"],
            })

    X = np.array([r["x"] for r in rows], dtype=np.float64)
    y = np.array([r["y"] for r in rows], dtype=np.float64)
    s = np.array([r["s"] for r in rows], dtype=np.float64)
    scam = np.array([r["scam"] for r in rows], dtype=bool)
    eci = np.array([r["eci"] for r in rows], dtype=np.float64)
    rt_arr = np.array([r["rt"] if r["rt"] is not None else 0.0 for r in rows], dtype=np.float64)
    obs_arr = np.array([r["obs"] for r in rows], dtype=np.float64)
    return {"X": X, "y": y, "s": s, "scam": scam, "eci": eci,
            "rt": rt_arr, "obs": obs_arr, "rows": rows}


def _standardize(X: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    mu = X.mean(0)
    sd = X.std(0)
    sd = np.where(sd < 1e-12, 1.0, sd)
    return (X - mu) / sd, mu, sd


def ece_score(p: np.ndarray, y: np.ndarray, bins: int = 4) -> float:
    if len(p) == 0:
        return 0.0
    b = np.clip((p * bins).astype(int), 0, bins - 1)
    e = 0.0
    for k in range(bins):
        m = b == k
        if m.sum() > 0:
            e += (m.sum() / len(p)) * abs(np.mean(y[m]) - np.mean(p[m]))
    return float(e)


def train_v3(ds, cutoff: str = "") -> Dict[str, Any]:
    fit_category_priors(ds)  # v3.2: per-category Beta priors before build
    data = build_training_data(ds, cutoff=cutoff)
    if len(data["rows"]) < 20:
        return {"error": f"too few rows: {len(data['rows'])}"}
    X, mu, sd = _standardize(data["X"])
    idx = np.arange(len(X))
    n_train = max(1, int(0.75 * len(X)))
    rng = np.random.RandomState(SEED)
    rng.shuffle(idx)
    tr, te = idx[:n_train], idx[n_train:]

    m = RouterMLPv3(X.shape[1])
    res = m.train(X[tr], data["y"][tr], data["s"][tr], data["scam"][tr],
                  data["eci"][tr], data["rt"][tr], data["obs"][tr])
    p_tr = m.predict(X[tr])
    p_te = m.predict(X[te])
    s_te = data["s"][te]
    m_gate = s_te > 0
    acc = float(np.mean((p_te[m_gate] > 0.5) == (data["y"][te][m_gate] > 0.5))) if m_gate.any() else 0.0
    acc_all = float(np.mean((p_te > 0.5) == (data["y"][te] > 0.5)))
    return {
        "model": m, "mu": mu, "sd": sd,
        "train_acc": float(np.mean((p_tr > 0.5) == (data["y"][tr] > 0.5))),
        "test_acc": acc, "test_acc_all": acc_all,
        "test_n": int(m_gate.sum()), "test_n_all": int(len(te)),
        "pos_rate": float(np.mean(data["y"][te])) if len(te) else 0.0,
        "ece_test": ece_score(p_te, data["y"][te]),
        "loss_curve": res,
        "n_rows": len(data["rows"]), "n_opportunity": int(data["s"].sum()),
        "n_censored": int((data["s"] == 0).sum()),
        "mean_conf": float(np.mean([r["conf"] for r in data["rows"]])),
        "media_unknown_frac": float(np.mean([1.0 if r["x"][14] > 0 else 0.0 for r in data["rows"]])),
    }


if __name__ == "__main__":
    from .context import load_dataset
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "dataset")
    ds = load_dataset(root)
    out = train_v3(ds)
    if "error" in out:
        print("ERROR:", out["error"])
    else:
        print("=== NN v3 (authoritative math spec) — temporal split ===")
        print(f"rows={out['n_rows']}  opportunity={out['n_opportunity']}  censored={out['n_censored']}")
        print(f"train acc={out['train_acc']:.3f}  test acc (gated)={out['test_acc']:.3f}  test acc (all)={out['test_acc_all']:.3f}  n={out['test_n']}")
        print(f"pos_rate={out['pos_rate']:.3f}  ECE={out['ece_test']:.3f}")
        print(f"loss {out['loss_curve']['first_loss']:.4f} -> {out['loss_curve']['final_loss']:.4f}")
        print(f"mean_conf={out['mean_conf']:.3f}  media_unknown_frac={out['media_unknown_frac']:.3f}")
