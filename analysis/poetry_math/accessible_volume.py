"""Self-contained Kloster Accessible Volume, Bandpass, and Capped-Tsallis KKT math engine.

Canonical equations:
- Plain ASCII:
  A_tau(p) = |{x in X : p(x) > tau}| = sum_{x in X} 1[p(x) > tau]
  K_phi(p) = int_0^1 phi'(tau) A_tau(p) d(tau)
  K_band(p; tau_min, tau_max) = int_{tau_min}^{tau_max} A_tau(p) d(tau)
  D_K(p, q) = int_0^1 |A_tau(p) - A_tau(q)| d(tau)
"""

from __future__ import annotations

from bisect import bisect_right
from dataclasses import asdict, dataclass
import math
from typing import Any, Callable, Sequence

CONSTITUTIONAL_INVARIANTS: dict[str, Any] = {
    "advisory_only": True,
    "clinical_action_authorized": False,
    "cure_claim": False,
    "wet_lab_validation_required": True,
    "sentience_claimed": False,
    "zoe_clone_claimed": False,
    "l5_agi_qualified": False,
    "tokens_used": 0,
    "external_actions": 0,
}

CANONICAL_EQUATIONS: dict[str, str] = {
    "latex": (
        r"A_\tau(p) = |\{x \in X : p(x) > \tau\}| = \sum_{x \in X} 1[p(x) > \tau], "
        r"\qquad K_\phi(p) = \int_0^1 \phi'(\tau) \, A_\tau(p) \, d\tau"
    ),
    "ascii": (
        "A_tau(p) = |{x in X : p(x) > tau}| = sum_{x in X} 1[p(x) > tau],    "
        "K_phi(p) = int_0^1 phi'(tau) A_tau(p) d(tau)"
    ),
}


@dataclass(frozen=True)
class PolicyResult:
    """Exact Capped-Tsallis Variational Optimal Policy p*(x)."""

    probs: list[float]
    mu: float
    nu: float
    expected_q: float
    objective_value: float
    kkt_max_residual: float
    sum_error: float
    support_size: int
    cliche_capped_count: int
    tail_leak: float

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _validate_finite_vector(values: Sequence[float], name: str = "values") -> list[float]:
    if isinstance(values, (str, bytes)):
        raise ValueError(f"{name} must be a sequence of numbers, not str/bytes")
    vec: list[float] = []
    for idx, v in enumerate(values):
        if isinstance(v, bool):
            raise ValueError(f"{name}[{idx}] must be numeric, got bool")
        fv = float(v)
        if not math.isfinite(fv):
            raise ValueError(f"{name}[{idx}] must be finite, got {v!r}")
        vec.append(fv)
    if not vec:
        raise ValueError(f"{name} must be non-empty")
    return vec


def normalize_probs(values: Sequence[float]) -> list[float]:
    """Normalize non-negative finite weights onto the probability simplex."""
    vec = _validate_finite_vector(values, "values")
    for idx, v in enumerate(vec):
        if v < 0.0:
            raise ValueError(f"values[{idx}] must be non-negative, got {v!r}")
    total = math.fsum(vec)
    if not math.isfinite(total) or total <= 0.0:
        raise ValueError("Total weight must be strictly positive")
    return [v / total for v in vec]


def _validate_simplex(probs: Sequence[float], *, normalize: bool = False) -> list[float]:
    if normalize:
        return normalize_probs(probs)
    vec = _validate_finite_vector(probs, "probs")
    for idx, v in enumerate(vec):
        if v < 0.0:
            raise ValueError(f"probs[{idx}] must be non-negative, got {v!r}")
    total = math.fsum(vec)
    if abs(total - 1.0) > 1e-9:
        raise ValueError(f"probs must sum to 1.0 within 1e-9, got {total!r}")
    return vec


def accessible_volume(
    probs: Sequence[float],
    tau: float,
    *,
    normalize: bool = False,
) -> int:
    """Exact cadlag superlevel count A_tau(p) = |{x in X : p(x) > tau}|."""
    if isinstance(tau, bool) or not math.isfinite(tau) or tau < 0.0:
        raise ValueError(f"tau must be finite and >= 0.0, got {tau!r}")
    p = _validate_simplex(probs, normalize=normalize)
    return sum(1 for v in p if v > tau)


def _count_from_sorted_z(
    z_sorted: list[float],
    min_z: float,
    ln_z: float,
    pos_exp: int,
    tau: float,
) -> int:
    n = len(z_sorted)
    if tau == 0.0:
        return pos_exp
    if tau >= 1.0:
        return 0
    if min_z == 0.0:
        return 0 if tau >= 1.0 / n else n
    ln_tau = math.log(tau)
    thresh = ln_z + ln_tau
    count = n - bisect_right(z_sorted, thresh)
    markov_cap = math.ceil(1.0 / tau) - 1
    if count > markov_cap:
        count = markov_cap
    return count


def a_tau_from_logits(
    logits: Sequence[float],
    taus: float | Sequence[float],
) -> int | list[int]:
    """Evaluate A_tau(softmax(logits)) in logit space with one exp() pass."""
    vec = _validate_finite_vector(logits, "logits")
    m = max(vec)
    z = [val - m for val in vec]
    min_z = min(z)
    ex = [math.exp(zx) for zx in z]
    pos_exp = sum(1 for ev in ex if ev > 0.0)
    ln_z = math.log(math.fsum(ex))

    if isinstance(taus, (int, float)) and not isinstance(taus, bool):
        tau = float(taus)
        if not math.isfinite(tau) or tau < 0.0:
            raise ValueError(f"tau must be finite and >= 0.0, got {tau!r}")
        if tau == 0.0:
            return pos_exp
        if tau >= 1.0:
            return 0
        if min_z == 0.0:
            return 0 if tau >= 1.0 / len(z) else len(z)
        thresh = ln_z + math.log(tau)
        count = sum(1 for zx in z if zx > thresh)
        markov_cap = math.ceil(1.0 / tau) - 1
        return min(count, markov_cap)

    if isinstance(taus, (str, bytes)):
        raise ValueError("taus must be a float or sequence of floats")
    tau_list: list[float] = []
    for idx, t in enumerate(taus):
        if isinstance(t, bool):
            raise ValueError(f"taus[{idx}] must be numeric, got bool")
        tf = float(t)
        if not math.isfinite(tf) or tf < 0.0:
            raise ValueError(f"taus[{idx}] must be finite and >= 0.0, got {t!r}")
        tau_list.append(tf)
    z_sorted = sorted(z)
    return [_count_from_sorted_z(z_sorted, min_z, ln_z, pos_exp, tau) for tau in tau_list]


def layer_cake_functional(
    probs: Sequence[float],
    phi: Callable[[float], float],
    *,
    normalize: bool = False,
) -> float:
    """Exact layer-cake telescoping evaluation of K_phi(p) = sum_x phi(p(x))."""
    phi0 = float(phi(0.0))
    if not math.isfinite(phi0) or abs(phi0) > 1e-15:
        raise ValueError(f"phi(0) must be 0 within 1e-15, got {phi0!r}")
    p = _validate_simplex(probs, normalize=normalize)
    t_sorted = sorted(p)
    n = len(t_sorted)
    total = 0.0
    prev_t = 0.0
    prev_phi = phi0
    for i, curr_t in enumerate(t_sorted):
        if curr_t > prev_t:
            curr_phi = float(phi(curr_t))
            total += (n - i) * (curr_phi - prev_phi)
            prev_t = curr_t
            prev_phi = curr_phi
    return total


def exact_step_k_band(probs: Sequence[float], tau_min: float, tau_max: float) -> float:
    """Exact step-telescoped Kloster Bandpass integral int_{tau_min}^{tau_max} A_tau(p) d(tau)."""
    if not (0.0 <= tau_min < tau_max <= 1.0):
        raise ValueError(f"Require 0 <= tau_min < tau_max <= 1, got ({tau_min}, {tau_max})")
    return math.fsum(max(0.0, min(float(px), tau_max) - tau_min) for px in probs if px > tau_min)


def exact_kloster_wasserstein_distance(p: Sequence[float], q: Sequence[float]) -> float:
    """Exact D_K(p, q) = int_0^1 |A_tau(p) - A_tau(q)| d(tau) via sorted knot sweep."""
    ps = sorted((float(v) for v in p if v > 0.0))
    qs = sorted((float(v) for v in q if v > 0.0))
    knots = sorted(set([0.0, 1.0] + ps + qs))
    np_len = len(ps)
    nq_len = len(qs)
    ip = 0
    iq = 0
    total = 0.0
    for k in range(len(knots) - 1):
        t0, t1 = knots[k], knots[k + 1]
        if t1 <= t0:
            continue
        while ip < np_len and ps[ip] <= t0:
            ip += 1
        while iq < nq_len and qs[iq] <= t0:
            iq += 1
        ap = np_len - ip
        aq = nq_len - iq
        total += abs(ap - aq) * (t1 - t0)
    return total


def bandpass_tsallis_entropy(
    probs: Sequence[float],
    alpha: float = 1.75,
    tau_max: float = 0.25,
    *,
    normalize: bool = False,
) -> float:
    """Exact layer-cake integral int_0^{tau_max} ((1 - alpha*tau^(alpha-1)) / (alpha - 1)) A_tau(p) d(tau)."""
    if not math.isfinite(alpha) or alpha <= 1.0:
        raise ValueError(f"alpha must be finite and > 1.0, got {alpha!r}")
    if not math.isfinite(tau_max) or not (0.0 < tau_max <= 1.0):
        raise ValueError(f"tau_max must be finite in (0, 1], got {tau_max!r}")
    am1 = alpha - 1.0

    def phi_capped(u: float) -> float:
        c_u = min(u, tau_max)
        if c_u <= 0.0:
            return 0.0
        return (c_u - (c_u ** alpha)) / am1

    return layer_cake_functional(probs, phi_capped, normalize=normalize)


def _water_fill(Q: list[float], tau_max: float) -> tuple[list[float], float]:
    n = len(Q)
    probs = [0.0] * n
    remaining = 1.0
    groups: list[tuple[float, list[int]]] = []
    idx_sorted = sorted(range(n), key=lambda i: Q[i], reverse=True)
    for idx in idx_sorted:
        val = Q[idx]
        if not groups or val < groups[-1][0]:
            groups.append((val, [idx]))
        else:
            groups[-1][1].append(idx)

    water_level = Q[idx_sorted[-1]]
    for val, idxs in groups:
        if remaining <= 0.0:
            break
        cap = len(idxs) * tau_max
        if remaining >= cap - 1e-15:
            alloc = min(tau_max, remaining / len(idxs))
            for idx in idxs:
                probs[idx] = alloc
            remaining -= alloc * len(idxs)
            water_level = val
        else:
            alloc = remaining / len(idxs)
            for idx in idxs:
                probs[idx] = alloc
            remaining = 0.0
            water_level = val
            break
    if remaining > 0.0:
        for _, idxs in groups:
            for idx in idxs:
                headroom = tau_max - probs[idx]
                if headroom > 0.0:
                    add = min(headroom, remaining)
                    probs[idx] += add
                    remaining -= add
                    if remaining <= 0.0:
                        break
            if remaining <= 0.0:
                break
    return probs, water_level


def _compute_kkt_residual_shifted(
    qs: list[float],
    probs: list[float],
    nu: float,
    alpha: float,
    lam: float,
    tau_max: float,
) -> float:
    am1 = alpha - 1.0
    if lam == 0.0:
        max_res = 0.0
        for q_s, p_val in zip(qs, probs):
            gx = q_s - nu
            if p_val <= 0.0:
                res = max(0.0, gx)
            elif p_val >= tau_max - 1e-15 and tau_max < 1.0 + 1e-15:
                res = max(0.0, -gx)
            else:
                res = abs(gx)
            if res > max_res:
                max_res = res
        return max_res

    c = am1 / (alpha * lam)
    max_res = 0.0
    for q_s, p_val in zip(qs, probs):
        if p_val <= 0.0:
            arg = c * (q_s - nu)
            if arg > -1.0 and (math.log1p(arg) / am1) < -745.0:
                res = 0.0
            else:
                gx = q_s - nu + (alpha * lam) / am1
                res = max(0.0, gx)
        elif p_val >= tau_max - 1e-15 and tau_max < 1.0 + 1e-15:
            scale_t = (alpha * lam) * (math.expm1(am1 * math.log(tau_max)) / am1)
            gx = q_s - scale_t - nu
            res = max(0.0, -gx)
        else:
            scale_p = (alpha * lam) * (math.expm1(am1 * math.log(p_val)) / am1)
            gx = q_s - scale_p - nu
            res = abs(gx)
        if res > max_res:
            max_res = res
    return max_res


def _resolve_plateau_probs(
    qs: list[float],
    probs: list[float],
    alpha: float,
    lam: float,
    tau_max: float,
) -> tuple[list[float], float]:
    n = len(qs)
    am1 = alpha - 1.0
    expm1_tmax = math.expm1(am1 * math.log(tau_max))
    out = list(probs)
    err = math.fsum(out) - 1.0
    interior_tier_q: float | None = None
    interior_p = 0.0

    if err < 0.0:
        for _ in range(n):
            err = math.fsum(out) - 1.0
            if abs(err) <= 1e-13:
                break
            free = [idx for idx in range(n) if out[idx] < tau_max]
            if not free:
                break
            best_q = max(qs[idx] for idx in free)
            tier = [idx for idx in free if qs[idx] == best_q]
            sum_other = math.fsum(out[idx] for idx in range(n) if idx not in tier)
            p_tier = max(0.0, min(tau_max, (1.0 - sum_other) / len(tier)))
            for idx in tier:
                out[idx] = p_tier
            if 0.0 < p_tier < tau_max:
                interior_tier_q = best_q
                interior_p = p_tier
                break
    elif err > 0.0:
        for _ in range(n):
            err = math.fsum(out) - 1.0
            if abs(err) <= 1e-13:
                break
            active = [idx for idx in range(n) if out[idx] > 0.0]
            if not active:
                break
            low_q = min(qs[idx] for idx in active)
            tier = [idx for idx in active if qs[idx] == low_q]
            sum_other = math.fsum(out[idx] for idx in range(n) if idx not in tier)
            p_tier = max(0.0, min(tau_max, (1.0 - sum_other) / len(tier)))
            for idx in tier:
                out[idx] = p_tier
            if 0.0 < p_tier < tau_max:
                interior_tier_q = low_q
                interior_p = p_tier
                break

    if interior_tier_q is not None:
        nu = interior_tier_q - (alpha * lam) * (math.expm1(am1 * math.log(interior_p)) / am1)
    else:
        capped_qs = [qs[i] for i in range(n) if out[i] >= tau_max - 1e-15]
        zero_qs = [qs[i] for i in range(n) if out[i] <= 0.0]
        if capped_qs and zero_qs:
            nu_hi_feas = min(capped_qs) - (alpha * lam) * (expm1_tmax / am1)
            nu_lo_feas = max(zero_qs) + (alpha * lam) / am1
            nu = 0.5 * (nu_lo_feas + nu_hi_feas)
        elif capped_qs:
            nu = min(capped_qs) - (alpha * lam) * (expm1_tmax / am1)
        else:
            nu = max(qs) + (alpha * lam) / am1
    return out, nu


def solve_capped_tsallis(
    Q: Sequence[float],
    alpha: float = 1.75,
    lam: float = 0.35,
    tau_max: float = 0.25,
) -> PolicyResult:
    """Exact Capped-Tsallis Variational Optimal Policy p*(x) via shift-invariant dual bisection."""
    q_vec = _validate_finite_vector(Q, "Q")
    n = len(q_vec)
    if isinstance(alpha, bool) or not math.isfinite(alpha) or alpha <= 1.0:
        raise ValueError(f"alpha must be finite and > 1.0, got {alpha!r}")
    if isinstance(lam, bool) or not math.isfinite(lam) or lam < 0.0:
        raise ValueError(f"lam must be finite and >= 0.0, got {lam!r}")
    if (
        isinstance(tau_max, bool)
        or not math.isfinite(tau_max)
        or tau_max > 1.0
        or tau_max * n < 1.0 - 1e-12
    ):
        raise ValueError(
            f"tau_max must satisfy 1/|X| <= tau_max <= 1.0 (|X|={n}), got {tau_max!r}"
        )

    q_max = max(q_vec)
    qs = [q - q_max for q in q_vec]

    if tau_max * n <= 1.0 + 1e-12:
        probs = [1.0 / n] * n
        nu = min(qs)
        mu = q_max + nu - (alpha * lam / (alpha - 1.0) if lam > 0.0 else 0.0)
        exp_q = math.fsum(p * q for p, q in zip(probs, q_vec))
        ent = bandpass_tsallis_entropy(probs, alpha=alpha, tau_max=tau_max)
        kkt = _compute_kkt_residual_shifted(qs, probs, nu, alpha, lam, tau_max)
        return PolicyResult(
            probs=probs,
            mu=mu,
            nu=nu,
            expected_q=exp_q,
            objective_value=exp_q + lam * ent,
            kkt_max_residual=kkt,
            sum_error=abs(math.fsum(probs) - 1.0),
            support_size=sum(1 for p in probs if p > 0.0),
            cliche_capped_count=sum(1 for p in probs if p >= tau_max - 1e-12),
            tail_leak=0.0,
        )

    if lam == 0.0:
        probs, mu = _water_fill(q_vec, tau_max)
        nu = mu - q_max
        exp_q = math.fsum(p * q for p, q in zip(probs, q_vec))
        ent = bandpass_tsallis_entropy(probs, alpha=alpha, tau_max=tau_max)
        kkt = _compute_kkt_residual_shifted(qs, probs, nu, alpha, 0.0, tau_max)
        return PolicyResult(
            probs=probs,
            mu=mu,
            nu=nu,
            expected_q=exp_q,
            objective_value=exp_q + lam * ent,
            kkt_max_residual=kkt,
            sum_error=abs(math.fsum(probs) - 1.0),
            support_size=sum(1 for p in probs if p > 0.0),
            cliche_capped_count=sum(1 for p in probs if p >= tau_max - 1e-12),
            tail_leak=0.0,
        )

    am1 = alpha - 1.0
    c = am1 / (alpha * lam)
    expm1_tmax = math.expm1(am1 * math.log(tau_max))
    nu_lo = min(qs) - expm1_tmax / c - 1.0
    nu_hi = max(qs) + 1.0 / c + 1.0

    def eval_shifted(q_anchor: float, s_offset: float) -> list[float]:
        out = [0.0] * n
        for idx, q_val in enumerate(qs):
            arg = c * ((q_val - q_anchor) - s_offset)
            if arg <= -1.0:
                out[idx] = 0.0
            elif arg >= expm1_tmax:
                out[idx] = tau_max
            else:
                out[idx] = min(tau_max, math.exp(math.log1p(arg) / am1))
        return out

    nu = 0.5 * (nu_lo + nu_hi)
    probs = eval_shifted(0.0, nu)
    for _ in range(128):
        mid = 0.5 * (nu_lo + nu_hi)
        cand = eval_shifted(0.0, mid)
        s_mid = math.fsum(cand)
        if s_mid == 1.0 and all(px == 0.0 or px == tau_max for px in cand):
            nu = mid
            probs = cand
            break
        if s_mid > 1.0:
            nu_lo = mid
        else:
            nu_hi = mid
    else:
        nu = 0.5 * (nu_lo + nu_hi)
        probs = eval_shifted(0.0, nu)

    err = math.fsum(probs) - 1.0
    if abs(err) > 1e-13:
        interior = [idx for idx, p_val in enumerate(probs) if 0.0 < p_val < tau_max]
        if interior:
            q_anchor = qs[interior[0]]
            s_offset = nu - q_anchor
            interior_qs = [qs[idx] for idx in interior]
            if max(interior_qs) == min(interior_qs):
                sum_fixed = math.fsum(
                    p_val for idx, p_val in enumerate(probs) if idx not in interior
                )
                p_int = max(0.0, min(tau_max, (1.0 - sum_fixed) / len(interior)))
                for idx in interior:
                    probs[idx] = p_int
                if 0.0 < p_int < tau_max:
                    nu = q_anchor - (alpha * lam) * (math.expm1(am1 * math.log(p_int)) / am1)
            else:
                for _ in range(20):
                    err = math.fsum(probs) - 1.0
                    if abs(err) <= 1e-15:
                        break
                    deriv = 0.0
                    for p_val in probs:
                        if 0.0 < p_val < tau_max:
                            deriv -= (1.0 / (alpha * lam)) * (p_val ** (2.0 - alpha))
                    if deriv == 0.0 or not math.isfinite(deriv):
                        break
                    step = -err / deriv
                    cand_probs = eval_shifted(q_anchor, s_offset + step)
                    cand_err = math.fsum(cand_probs) - 1.0
                    damp = 1.0
                    while abs(cand_err) > abs(err) and damp > 1e-6:
                        damp *= 0.5
                        cand_probs = eval_shifted(q_anchor, s_offset + damp * step)
                        cand_err = math.fsum(cand_probs) - 1.0
                    s_offset += damp * step
                    probs = cand_probs
                nu = q_anchor + s_offset

                err = math.fsum(probs) - 1.0
                if abs(err) > 1e-13:
                    interior_after = [idx for idx, p_val in enumerate(probs) if 0.0 < p_val < tau_max]
                    if interior_after:
                        log_w = [(2.0 - alpha) * math.log(probs[idx]) for idx in interior_after]
                        max_lw = max(log_w)
                        weights = [math.exp(lw - max_lw) for lw in log_w]
                        sum_w = math.fsum(weights)
                        if sum_w > 0.0:
                            deltas = [-err * (w / sum_w) for w in weights]
                            if all(0.0 < probs[idx] + dp < tau_max for idx, dp in zip(interior_after, deltas)):
                                for idx, dp in zip(interior_after, deltas):
                                    probs[idx] += dp

    err = math.fsum(probs) - 1.0
    if abs(err) > 1e-12:
        probs, nu = _resolve_plateau_probs(qs, probs, alpha, lam, tau_max)

    mu = q_max + nu - alpha * lam / am1
    exp_q = math.fsum(p_val * q_val for p_val, q_val in zip(probs, q_vec))
    ent = bandpass_tsallis_entropy(probs, alpha=alpha, tau_max=tau_max)
    kkt = _compute_kkt_residual_shifted(qs, probs, nu, alpha, lam, tau_max)
    t_leak = math.fsum(p_val for q_val, p_val in zip(q_vec, probs) if q_val <= mu)
    return PolicyResult(
        probs=probs,
        mu=mu,
        nu=nu,
        expected_q=exp_q,
        objective_value=exp_q + lam * ent,
        kkt_max_residual=kkt,
        sum_error=abs(math.fsum(probs) - 1.0),
        support_size=sum(1 for p_val in probs if p_val > 0.0),
        cliche_capped_count=sum(1 for p_val in probs if p_val >= tau_max - 1e-12),
        tail_leak=t_leak,
    )
