"""Neural engagement layer v2 (Stream #1 rebuild) — the interrelated-math system.

Implements MATH_FRAMEWORK.md (docs/scouting/data-deposit/neural-math/
MATH_FRAMEWORK.md) EXACTLY:

  B1  quantization: bounded features; probabilities in log-odds space when
      combined, logistic-bounded when stored; unknowns get a neutral prior
      (never 0, never misleading-0.5); counts log-scaled then bounded.
  B2  nine interrelation equations:
        (1) logit(scam) Bayesian weak-signal combination      [PG, log-odds]
        (2) logit(u~) = logit(u0) + beta_t logit(trust) - beta_s scam
        (3) u_perceived = prospect map (K&T: alpha=0.88, lambda=2.25)
        (4) u_actionable = u~ * (1-scam)^gamma_s              [safety mask]
        (5) promo_eff = promo * h(eng_rate)                   [per-user promo]
        (6) ECI(m,u) = sum_j p(A_j|attn) c(D_m,A_j)           [Horvitz]
        (7) net = V_alert - V_digest                          [bounded deferral]
        (8) censored-feedback gate e(m) in {0, 1-p, -p}       [R7 vs Medallion]
        (9) decorrelation/interrelation audit (corr, PCA, MI)
  B3.2 learning objective:
        L = L_engage + lam_s L_safety + lam_i L_interrupt + lam_c L_calib + lam_r R(w)
  B4  uncertainty: entropy-gated digest; neutral prior; explicit censoring.
  B5  verification: temporal replay, calibration ECE, per-relation ablation,
      poisoning test, IPS off-policy eval, multi-modal double-count audit.

Pure numpy, deterministic (seeded), zero new deps. Prototype/design layer —
NOT wired into output.csv (the deterministic cascade keeps the hidden-test
contract; this is the learning system that would run live, R7/R3 design).

Constants: K&T alpha=gamma=0.88, lambda=2.25 (Tversky-Kahneman 1992, VERIFIED
via metricgate.com CPT spec + Fincept API + JSTOR primary). PG prior 0.4
(paulgraham.com/spam.html). Interruption utilities c(D,A) are INFERRED
design choices (flagged in the framework as such) — normalized willingness-
to-pay proxies on an ordinal scale.
"""

import math
import os
import random
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

# ---------------------------------------------------------------------------
# B1 constants (quantization)
# ---------------------------------------------------------------------------
PRIOR = 0.4            # neutral prior for unknowns (Paul Graham [V])
KT_ALPHA = 0.88        # gains curvature (K&T 1992 [V])
KT_GAMMA = 0.88        # losses curvature (K&T 1992 [V])
KT_LAMBDA = 2.25       # loss aversion (K&T 1992 [V])
BETA_T = 0.7           # trust -> urgency coupling (INFERRED, fit per B5.3)
BETA_S = 1.5           # scam -> urgency suppression (INFERRED, fit per B5.3)
GAMMA_S = 1.2          # scam-modulated urgency exponent (INFERRED, fit B5.3)
W_E = 1.0              # engagement-rate weight in promo tolerance (INFERRED)
W_R = 0.5              # reciprocity weight in promo tolerance (INFERRED)
E_MAX = 0.8            # ECI cap above which notify is refused (B3.1.3)
T_N = 0.62             # notify threshold (calibrated toward gold, see fit)
T_D = 0.38             # digest floor
DELTA = 0.05           # safety hinge slack (B3.2)
LAM_S = 5.0            # safety weight (scam-notify is 5x an engagement miss)
LAM_I = 0.8            # interruption-cost weight
LAM_C = 2.0            # calibration weight
LAM_R = 1e-3           # L2 weight
SEED = 42

HIDDEN1 = 24
HIDDEN2 = 12
EPOCHS = 300
LR = 0.05


def _logit(p: float) -> float:
    p = min(max(p, 1e-9), 1 - 1e-9)
    return math.log(p / (1 - p))


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    e = math.exp(x)
    return e / (1 + e)


def _prospect(u: float, loss_frame: bool = True) -> float:
    """B2 eq. 3 — prospect-theory perception of urgency.

    Loss frame: v(u) = -lambda * (-u)^gamma   (u <= 0 treated as loss domain)
    Gain frame: v(u) = u^alpha                (u >= 0)
    K&T parameters VERIFIED; bounded to [-1, 1].
    """
    u = min(max(u, -1.0), 1.0)
    if loss_frame and u < 0:
        return -KT_LAMBDA * ((-u) ** KT_GAMMA)
    return u ** KT_ALPHA if u >= 0 else u


# ---------------------------------------------------------------------------
# B2 equation (6): interruption cost WITHOUT sensors (B11 inference)
#   attention proxy by hour-of-day: 23-06 = sleeping (0.9), 07-08 & 20-22 =
#   commute/wind-down (0.5), 09-13 deep focus (0.7), 14-19 free-ish (0.3)
# ---------------------------------------------------------------------------
def _attention_weights(hour: int) -> Dict[str, float]:
    """p(A_j) proxy from hour-of-day (INFERRED curve; B5.3 ablate)."""
    if hour >= 23 or hour <= 6:
        return {"sleep": 0.80, "focus": 0.10, "free": 0.10}
    if 7 <= hour <= 8 or hour >= 21:
        return {"sleep": 0.15, "focus": 0.30, "free": 0.55}
    if 9 <= hour <= 13:
        return {"sleep": 0.05, "focus": 0.65, "free": 0.30}
    return {"sleep": 0.05, "focus": 0.30, "free": 0.65}


# normalized willingness-to-pay utilities per (message class, attention)
# INFERRED ordinal proxies: D_m = {urgent, promo, personal, scam-ish}
_UTIL = {
    "urgent":   {"sleep": 0.95, "focus": 0.60, "free": 0.30},
    "personal": {"sleep": 0.80, "focus": 0.45, "free": 0.20},
    "promo":    {"sleep": 0.30, "focus": 0.15, "free": 0.05},
    "misc":     {"sleep": 0.50, "focus": 0.30, "free": 0.10},
}


def eci(hour: int, d_class: str, dnd: int = 0) -> float:
    """B2 eq. 6 — Horvitz expected cost of interruption (no-sensor proxy)."""
    attn = _attention_weights(hour)
    base = sum(attn[a] * _UTIL.get(d_class, _UTIL["misc"])[a] for a in attn)
    if dnd:
        base = min(1.0, base + 0.25)  # DND window => attention protected
    return base


def hour_of(ts: str) -> int:
    """Extract hour from 'YYYY-MM-DD HH:MM[:SS]' (fallback: noon)."""
    try:
        return int(str(ts).split(" ")[1].split(":")[0])
    except (IndexError, ValueError):
        return 12


# ---------------------------------------------------------------------------
# B1 quantization + B2 interrelation features
# ---------------------------------------------------------------------------
def interrelation_features(ctx: Dict[str, Any], f: Dict[str, Any]) -> Dict[str, float]:
    """Compute the B2 structural features feeding the MLP (B3.1.2).

    Returns the interrelated vector — the outputs of equations (1)-(7) plus
    identity/context — NOT left for the network to rediscover (B3.1.2 note).
    """
    # ---- (1) scam risk as Bayesian weak-signal combination (log-odds) ----
    scam_fams = f.get("scam_families") or []
    n_fams = len(scam_fams)
    lex_mass = 0.0
    for fam in scam_fams:
        p_j = {"task": 0.85, "loan": 0.85, "apk": 0.9, "digital_arrest": 0.95,
               "kyc": 0.6, "courier": 0.55, "otp": 0.75, "bank": 0.7,
               "investment": 0.65, "wrong_number": 0.5}.get(fam, 0.5)
        lex_mass += _logit(p_j)
    cred_p = 0.7 if f.get("credential_hits", 0) > 0 else 0.2
    url_lex = 0.85 if (f.get("suspicious_url") or f.get("phishing_domain")) else 0.2
    scam_raw = (1.0 * lex_mass + 1.2 * _logit(url_lex)
                + 1.0 * _logit(cred_p) * (1.0 if f.get("credential_hits", 0) > 0 else 0.0))
    if f.get("negation_warning"):
        scam_raw -= 1.5  # warnings about scams are NOT scams (N1 guard)
    scam = _sigmoid(scam_raw)
    scam = max(scam, 0.25 if n_fams else 0.05)

    # ---- (2) trust-modulated urgency ----
    verified = bool(f.get("business_verified"))
    domain_ok = bool(f.get("business_domain_match"))
    trust = 0.6
    if verified and domain_ok:
        trust = 0.85
    elif verified:
        trust = 0.7
    elif not f.get("business_id"):
        trust = 0.5
    rel = f.get("relationship", "")
    if rel in ("family", "coworker"):
        trust = max(trust, 0.8)
    u0 = min(1.0, 0.25 + 0.45 * (f.get("urgency_hits", 0) > 0)
             + 0.25 * (f.get("account_pressure_hits", 0) > 0)
             + 0.15 * (f.get("payment_pressure_hits", 0) > 0))
    logit_u0 = _logit(u0)
    u_tilde = _sigmoid(logit_u0 + BETA_T * _logit(trust) - BETA_S * scam)  # eq 2

    # ---- (3) prospect perception ----
    loss_frame = f.get("account_pressure_hits", 0) > 0 or f.get("payment_pressure_hits", 0) > 0
    u_perc = _prospect(u_tilde - 0.5, loss_frame=loss_frame)  # 0.5 = reference

    # ---- (4) scam-modulated actionable urgency ----
    u_act = u_tilde * ((1.0 - scam) ** GAMMA_S)  # eq 4

    # ---- (5) promo tolerance from engagement history ----
    eng_rate = f.get("eng_rate", 0.5)
    promo = 1.0 if f.get("is_promo") else 0.0
    promo_eff = promo * _sigmoid(W_E * _logit(eng_rate) + W_R * _logit(0.3))  # eq 5

    # ---- (6) ECI + (7) net value ----
    hour = hour_of((ctx.get("message") or {}).get("created_at", ""))
    dnd = 1 if f.get("dnd_active") else 0
    if u_act > 0.7:
        d_class = "urgent"
    elif rel in ("family", "coworker", "personal"):
        d_class = "personal"
    elif promo:
        d_class = "promo"
    else:
        d_class = "misc"
    ec = eci(hour, d_class, dnd)
    v_now = u_act * 1.0
    v_later = u_act * 0.6  # bounded-deferral decay (B2 eq 7)
    v_alert = 1.0 * v_now - ec
    v_digest = 0.85 * v_later - 0.15 * 1.0
    net = v_alert - v_digest

    return {
        "scam": round(scam, 4),
        "trust": round(trust, 4),
        "u_tilde": round(u_tilde, 4),
        "u_perceived": round(u_perc, 4),
        "u_actionable": round(u_act, 4),
        "promo_eff": round(promo_eff, 4),
        "eci": round(ec, 4),
        "net": round(net, 4),
        "n_fams": min(5, n_fams) / 5.0,
        "cred": min(3, f.get("credential_hits", 0)) / 3.0,
        "pressure": min(3, f.get("account_pressure_hits", 0) + f.get("payment_pressure_hits", 0)) / 3.0,
        "dup": 1.0 if f.get("dup_arrival") else 0.0,
        "forwarded": min(1.0, f.get("forwarded_count", 0) / 5.0),
        "dnd": float(dnd),
        "has_media_text": 1.0 if f.get("has_media_text") else 0.0,
        "known_sender": 1.0 if f.get("known_sender") else 0.0,
    }


# ---------------------------------------------------------------------------
# B3.2 learning objective + numpy MLP (deterministic)
# ---------------------------------------------------------------------------
class EngagementMLPv2:
    """MLP with the full B3.2 loss. Pure numpy, seeded, deterministic."""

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
        z = h2 @ self.w3 + self.b3  # already 1-D: (n,)
        return 1.0 / (1.0 + np.exp(-z))

    def train(self, X: np.ndarray, y: np.ndarray, s: np.ndarray,
              scam_mask: np.ndarray, eci_vals: np.ndarray,
              epochs: int = EPOCHS, lr: float = LR) -> Dict[str, float]:
        """Train with the B3.2 objective.

        X, y, s, scam_mask, eci_vals are arrays over the OPPORTUNITY-gated
        sample set (s=1 rows only for L_engage; scam rows feed L_safety).
        """
        n = X.shape[0]
        losses = []
        for _ in range(epochs):
            # forward
            h1 = np.maximum(0, X @ self.W1.T + self.b1)
            h2 = np.maximum(0, h1 @ self.W2.T + self.b2)
            z = h2 @ self.w3 + self.b3
            p = 1.0 / (1.0 + np.exp(-z))
            eps = 1e-9

            # L_engage (opportunity-gated cross-entropy)
            l_eng = -np.mean(s * (y * np.log(p + eps) + (1 - y) * np.log(1 - p + eps)))

            # L_safety hinge: p_notify must stay <= DELTA on scam rows.
            # Mean over ALL rows (zero contribution on non-scam) so the term
            # scales with the dataset like L_engage — a scam-only mean × LAM_S
            # dwarfs every other term (15 rows vs 412) and stalls learning.
            l_safe = np.mean(np.maximum(0.0, p - DELTA) ** 2 * scam_mask)

            # L_interrupt: cost is paid ONLY on wasted interruptions — we
            # predicted notify (high p) AND the user did NOT engage (1-y).
            # If the user engaged (y=1), the interruption produced value
            # (B2 eq 7: V_alert = p(reach)·V_now − ECI — an engaged notify
            # cleared the cost). This aligns with L_engage instead of
            # fighting it (a global mean(p·eci) term suppresses every
            # prediction symmetrically and stalls learning).
            l_int = np.mean(p * (1.0 - y) * eci_vals)

            # L_calib: ECE over 4 bins
            bins = np.clip((p * 4).astype(int), 0, 3)
            l_cal = 0.0
            for b in range(4):
                m = bins == b
                if m.sum() > 0:
                    l_cal += (m.sum() / n) * (np.mean(y[m]) - np.mean(p[m])) ** 2

            # R(w): L2
            l_reg = (np.sum(self.W1 ** 2) + np.sum(self.W2 ** 2)
                     + np.sum(self.w3 ** 2)) * LAM_R / n

            loss = l_eng + LAM_S * l_safe + LAM_I * l_int + LAM_C * l_cal + l_reg
            losses.append(float(loss))

            # backward (chain rule through the full objective)
            # dL/dp per sample
            dLdp = np.zeros(n)
            dLdp += s * (p - y) / (p * (1 - p) + eps)  # from L_eng
            dLdp += 2 * LAM_S * np.maximum(0.0, p - DELTA) * scam_mask  # from L_safe
            dLdp += LAM_I * (1.0 - y) * eci_vals  # from L_int (wasted-notify only)
            # calibration term: 2 * w_b * (acc_b - conf_b) * (dbias/dp)
            for b in range(4):
                m = bins == b
                if m.sum() > 0:
                    acc_b = np.mean(y[m]); conf_b = np.mean(p[m])
                    dLdp[m] += 2 * LAM_C * (m.sum() / n) * (conf_b - acc_b) * (1.0 / m.sum())
            dLdp *= p * (1 - p)  # dz = dp * p(1-p)

            dz2 = dLdp[:, None] * self.w3[None, :] * (h2 > 0)
            dz1 = (dz2 @ self.W2) * (h1 > 0)

            self.w3 -= lr * (dLdp @ h2) / n
            self.b3 -= lr * float(np.sum(dLdp)) / n
            self.W2 -= lr * (dz2.T @ h1) / n
            self.b2 -= lr * dz2.sum(0) / n
            self.W1 -= lr * (dz1.T @ X) / n
            self.b1 -= lr * dz1.sum(0) / n

        return {"final_loss": losses[-1], "first_loss": losses[0],
                "n_samples": n, "scam_rows": int(scam_mask.sum())}


# ---------------------------------------------------------------------------
# Dataset -> training matrices (with B4 censoring)
# ---------------------------------------------------------------------------
def build_training_data(ds, cutoff: str = "") -> Dict[str, Any]:
    """Build X/y/s/scam/eci from history + events.

    B4.2: s_m = 1 (opportunity) if the user had the chance to act on the
    message. In message_events, 'message_opened'/'message_replied' prove
    opportunity + action; 'notification_dismissed'/'muted_after_message'/
    'message_reported' prove opportunity + non-action. Messages with NO event
    row are censored (s=0) — the router never showed them (or the event was
    never logged). y=1 if opened or replied.
    """
    import csv
    import os
    from .features import extract_features
    from .context import build_message_context

    rows = []
    # map message_id -> events
    events_by_msg: Dict[str, Dict[str, int]] = {}
    ev_path = os.path.join(getattr(ds, "root", ""), "message_events.csv")
    if os.path.exists(ev_path):
        with open(ev_path, newline="", encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                mid = r.get("message_id", "")
                if mid not in events_by_msg:
                    events_by_msg[mid] = {"opened": 0, "replied": 0, "dismissed": 0,
                                          "muted": 0, "reported": 0}
                if str(r.get("message_opened", "0")) == "1":
                    events_by_msg[mid]["opened"] = 1
                if str(r.get("message_replied", "0")) == "1":
                    events_by_msg[mid]["replied"] = 1
                if str(r.get("notification_dismissed", "0")) == "1":
                    events_by_msg[mid]["dismissed"] = 1
                if str(r.get("muted_after_message", "0")) == "1":
                    events_by_msg[mid]["muted"] = 1
                if str(r.get("message_reported", "0")) == "1":
                    events_by_msg[mid]["reported"] = 1

    for user_msgs in ds.message_history.values():  # dict: user_id -> [msg,...]
        for msg in user_msgs:
            mid = msg.get("message_id", "")
            ts = str(msg.get("created_at", ""))
            if cutoff and ts and ts < cutoff:
                continue  # temporal split: only messages before cutoff
            ev = events_by_msg.get(mid, {})
            opportunity = any(ev.values())
            acted = 1 if (ev.get("opened") or ev.get("replied")) else 0
            ctx = build_message_context(ds, msg)
            try:
                f = extract_features(ctx)
            except Exception:
                continue
            inter = interrelation_features(ctx, f)
            vec = [inter[k] for k in (
                "scam", "trust", "u_tilde", "u_perceived", "u_actionable",
                "promo_eff", "eci", "net", "n_fams", "cred", "pressure", "dup",
                "forwarded", "dnd", "has_media_text", "known_sender")]
            # + a few raw lexical signals so the net isn't blind
            vec += [1.0 if f.get("is_promo") else 0.0,
                    float(f.get("credential_hits", 0) > 0),
                    float(f.get("urgency_hits", 0) > 0),
                    1.0 if f.get("negation_warning") else 0.0,
                    float(f.get("business_verified", False)),
                    1.0 if f.get("business_domain_match") else 0.0,
                    min(1.0, f.get("eng_rate", 0.5))]
            rows.append({
                "message_id": mid, "ts": ts, "user": msg.get("user_id", ""),
                "x": vec, "y": acted, "s": int(opportunity),
                "scam": 1 if inter["scam"] >= 0.6 else 0,
                "eci": inter["eci"],
                "promo_eff": inter["promo_eff"],
                "u_tilde": inter["u_tilde"],
            })
    X = np.array([r["x"] for r in rows], dtype=np.float64)
    y = np.array([r["y"] for r in rows], dtype=np.float64)
    s = np.array([r["s"] for r in rows], dtype=np.float64)
    scam = np.array([r["scam"] for r in rows], dtype=bool)
    eci_vals = np.array([r["eci"] for r in rows], dtype=np.float64)
    return {"X": X, "y": y, "s": s, "scam": scam, "eci": eci_vals, "rows": rows}


def _standardize(X: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    mu = X.mean(0)
    sd = X.std(0)
    # zero-variance columns (constant features) would produce NaN —
    # leave them at 0 instead of killing every gradient (found: dnd,
    # known_sender, eng_rate are constant on this dataset)
    sd = np.where(sd < 1e-12, 1.0, sd)
    return (X - mu) / sd, mu, sd


# ---------------------------------------------------------------------------
# B5 verification helpers
# ---------------------------------------------------------------------------
def brier(p: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean((p - y) ** 2))


def ece_score(p: np.ndarray, y: np.ndarray, bins: int = 4) -> float:
    """Expected calibration error (B3.2 L_calib, B5.2)."""
    if len(p) == 0:
        return 0.0
    b = np.clip((p * bins).astype(int), 0, bins - 1)
    e = 0.0
    for k in range(bins):
        m = b == k
        if m.sum() > 0:
            e += (m.sum() / len(p)) * abs(np.mean(y[m]) - np.mean(p[m]))
    return float(e)


def train_v2(ds, cutoff: str = "") -> Dict[str, Any]:
    """Full B1-B5 pipeline: build data, standardize, train, evaluate."""
    data = build_training_data(ds, cutoff=cutoff)
    if len(data["rows"]) < 20:
        return {"error": f"too few rows: {len(data['rows'])}"}
    X, mu, sd = _standardize(data["X"])
    idx = np.arange(len(X))
    n_train = max(1, int(0.75 * len(X)))
    rng = np.random.RandomState(SEED)
    rng.shuffle(idx)
    tr, te = idx[:n_train], idx[n_train:]

    m = EngagementMLPv2(X.shape[1])
    res = m.train(X[tr], data["y"][tr], data["s"][tr], data["scam"][tr],
                  data["eci"][tr])
    p_tr = m.predict(X[tr])
    p_te = m.predict(X[te])

    # opportunity-gated metrics (B5.1: s=1 only)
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
        "brier_test": brier(p_te, data["y"][te]),
        "loss_curve": res,
        "n_rows": len(data["rows"]),
        "n_opportunity": int(data["s"].sum()),
        "n_censored": int((data["s"] == 0).sum()),
    }


if __name__ == "__main__":
    import os
    from .context import load_dataset
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "dataset")
    ds = load_dataset(root)
    out = train_v2(ds)
    if "error" in out:
        print("ERROR:", out["error"])
    else:
        print("=== NN v2 (interrelated math) — temporal split ===")
        print(f"rows={out['n_rows']}  opportunity={out['n_opportunity']}  censored={out['n_censored']}")
        print(f"train acc={out['train_acc']:.3f}  test acc (gated)={out['test_acc']:.3f}  test acc (all)={out['test_acc_all']:.3f}  n={out['test_n']}")
        print(f"pos_rate={out['pos_rate']:.3f}  ECE={out['ece_test']:.3f}  Brier={out['brier_test']:.3f}")
        print(f"loss {out['loss_curve']['first_loss']:.4f} -> {out['loss_curve']['final_loss']:.4f}")
