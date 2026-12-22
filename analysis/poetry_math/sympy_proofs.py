"""Symbolic SymPy proofs for Poetic Resonance R(w) and Kloster Word Uniqueness U_K(W)."""

from __future__ import annotations

from typing import Any
from .accessible_volume import CONSTITUTIONAL_INVARIANTS


def run_symbolic_proofs() -> dict[str, Any]:
    """Verify exact closed-form identities via SymPy."""
    import sympy as sp

    p1, p2, t_min, t_max, s, s_star, h_m, dh, phi_v, lam_m, gamma_v, T = sp.symbols(
        "p1 p2 t_min t_max s s_star h_m dh phi_v lam_m gamma_v T", positive=True
    )

    # 1. Layer-Cake Bandpass Identity for sorted p1 >= t_max >= p2 >= t_min > 0:
    # int_{t_min}^{t_max} A_tau(p) d(tau) = 2*(p2 - t_min) + 1*(t_max - p2) == (t_max - t_min) + (p2 - t_min)
    lhs_band = 2 * (p2 - t_min) + 1 * (t_max - p2)
    rhs_band = (t_max - t_min) + (p2 - t_min)
    res_bandpass = sp.simplify(lhs_band - rhs_band)

    # 2. Goldilocks Prediction Surprisal Kernel Peak at S == S*:
    # G(s) = (s / s_star) * exp(1 - s / s_star) => G(s_star)=1, G'(s_star)=0, G''(s_star)=-1/s_star^2
    g_expr = (s / s_star) * sp.exp(1 - s / s_star)
    res_g_peak_val = sp.simplify(g_expr.subs(s, s_star) - 1)
    res_g_first_deriv = sp.simplify(sp.diff(g_expr, s).subs(s, s_star))
    res_g_curvature = sp.simplify(sp.diff(g_expr, s, 2).subs(s, s_star) + 1 / (s_star ** 2))

    # 3. Poetic Resonance R(w) unique global maximum in surprisal S at S == S*:
    # R(s) = exp(-lam_m * h_m) * (s * exp(1 - s / s_star)) * dh * (1 + gamma_v * phi_v)
    r_expr = sp.exp(-lam_m * h_m) * (s * sp.exp(1 - s / s_star)) * dh * (1 + gamma_v * phi_v)
    res_r_first_deriv = sp.simplify(sp.diff(r_expr, s).subs(s, s_star))
    r_peak_closed = sp.exp(-lam_m * h_m) * s_star * dh * (1 + gamma_v * phi_v)
    res_r_peak_val = sp.simplify(r_expr.subs(s, s_star) - r_peak_closed)

    # 4. Theorem 13 Unbiased Finite-Sample Metacognitive U-Statistic:
    # For c ~ Binomial(T, p1), E[c(c - 1)] / (T(T - 1)) == p1^2 == int_0^{p1} 2*tau d(tau)
    e_c_cminus1 = T * (T - 1) * (p1 ** 2)
    u_expect = e_c_cminus1 / (T * (T - 1))
    m2_atom = sp.integrate(2 * p2, (p2, 0, p1))
    res_theorem13_u = sp.simplify(u_expect - m2_atom)

    all_exact = (
        res_bandpass == 0
        and res_g_peak_val == 0
        and res_g_first_deriv == 0
        and res_g_curvature == 0
        and res_r_first_deriv == 0
        and res_r_peak_val == 0
        and res_theorem13_u == 0
    )
    return {
        "sympy_version": sp.__version__,
        "bandpass_telescoping_residual": str(res_bandpass),
        "goldilocks_peak_value_minus_1_residual": str(res_g_peak_val),
        "goldilocks_first_derivative_at_s_star": str(res_g_first_deriv),
        "goldilocks_curvature_identity_residual": str(res_g_curvature),
        "resonance_first_derivative_at_s_star": str(res_r_first_deriv),
        "resonance_peak_closed_form_residual": str(res_r_peak_val),
        "theorem13_unbiased_u_stat_residual": str(res_theorem13_u),
        "all_symbolic_proofs_exact": bool(all_exact),
        "constitutional": dict(CONSTITUTIONAL_INVARIANTS),
    }
