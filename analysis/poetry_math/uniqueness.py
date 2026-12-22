"""Unified Kloster Word Uniqueness U_K(W) & Poetic Resonance Engine.

Combines five mathematical layers into one deterministic, pure-stdlib evaluator:
  1. Kloster Accessible Volume A_tau(p), Bandpass K_band(p), and Spectral Distance D_K(p, q) (Theorem 11)
  2. Poetic Resonance R(w) / R_tau(w), Goldilocks Surprisal (S* = 6.8), N400 Leap, and Capped-Tsallis p*
  3. Causal Chiasm Progression X_tau(t_0) and Fast-Map Crossover crystallization
  4. Prosodic Voice Cadence Phi_voice_eff(t) and 2D indentation breath structure
  5. Theorem 13 Unbiased Finite-Sample U-Statistic Confidence Gate C_meta(W)
"""

from __future__ import annotations

from collections import Counter
import hashlib
import json
import math
import re
from typing import Any, Sequence

from .accessible_volume import (
    CONSTITUTIONAL_INVARIANTS,
    accessible_volume,
    exact_kloster_wasserstein_distance,
    exact_step_k_band,
    solve_capped_tsallis,
)
from .resonance import score_text_resonance

FIRST_DRAFT_HUMAN_BENCHMARK: dict[str, Any] = {
    "description": "Aggregate zero-edit single-pass human first-draft poetic cognition reference",
    "n400_cliche_pct": 5.15,
    "n400_conventional_bridge_pct": 31.42,
    "n400_sweet_spot_turn_pct": 25.82,
    "n400_high_divergence_pct": 37.61,
    "goldilocks_s_star_bits": 6.8,
    "mean_empirical_surprisal_bits": 7.99,
    "closing_volume_contraction_ratio": 0.971,
}

_COMMON_STOP = frozenset({
    "a", "an", "and", "are", "as", "at", "be", "been", "but", "by", "can", "could",
    "did", "do", "does", "for", "from", "had", "has", "have", "he", "her", "here",
    "him", "his", "how", "i", "if", "in", "into", "is", "it", "its", "me", "my",
    "no", "not", "of", "on", "one", "or", "our", "out", "she", "so", "some", "than",
    "that", "the", "their", "them", "then", "there", "these", "they", "this", "to",
    "up", "us", "was", "we", "were", "what", "when", "where", "which", "who", "will",
    "with", "would", "you", "your",
})

_AUTOPILOT_FILLERS = {
    "very": "Try naming the exact temperature, weight, or texture instead of 'very'.",
    "really": "What small physical detail proves it without needing 'really'?",
    "things": "Name one concrete object sitting on the table or floor.",
    "stuff": "Swap 'stuff' for the specific items you could touch or carry.",
    "nice": "How did it actually sound, smell, or catch the light?",
    "good": "What sensation made it feel alive in that moment?",
    "bad": "Where in the body or room did the tension sit?",
    "amazing": "Show one surprising image that made you stop and look.",
    "awesome": "Describe what your eyes or hands noticed first.",
    "literally": "Let the action stand on its own without the qualifier.",
    "just": "Check if removing 'just' makes the line hit cleaner.",
}

_BRAILLE_DOTS: tuple[tuple[int, int], ...] = (
    (0x01, 0x08),
    (0x02, 0x10),
    (0x04, 0x20),
    (0x40, 0x80),
)


def tokenize_with_spans(text: str) -> list[dict[str, Any]]:
    tokens: list[dict[str, Any]] = []
    lines = text.splitlines() or [text]
    for line_idx, line in enumerate(lines):
        matches = list(re.finditer(r"[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?", line))
        for pos, m in enumerate(matches):
            raw = m.group(0)
            tokens.append({
                "raw": raw,
                "norm": raw.lower(),
                "line_idx": line_idx,
                "is_line_end": pos == len(matches) - 1,
                "line_indent": len(line) - len(line.lstrip(" \t\u2003\u2002\u00a0")),
            })
    return tokens


def operational_metacognition_theorem13(counts: Sequence[int], tau_min: float) -> dict[str, Any]:
    """Evaluate Theorem 13 Unbiased Kloster U-Statistic M2^(U), Z_K, T_min, and confidence gate."""
    c_list = [int(c) for c in counts if c > 0]
    n_types = len(c_list)
    t_total = sum(c_list)
    if t_total < 2 or n_types < 1:
        return {
            "total_tokens": t_total,
            "unique_types": n_types,
            "a_tau_min": n_types if t_total == 1 and 1.0 > tau_min else 0,
            "m2_unbiased_u": 1.0 if t_total == 1 else 0.0,
            "null_sd": 0.0,
            "z_kloster": 0.0,
            "t_min_required": 16,
            "confidence": 0.0,
            "decision": "ABSTAIN_AND_WIDEN",
            "plain_guidance": "Add at least 15-20 words for a calibrated sample size.",
        }

    probs = [c / t_total for c in c_list]
    a_floor = accessible_volume(probs, tau_min)

    num = sum(c * (c - 1) for c in c_list)
    denom = float(t_total * (t_total - 1))
    m2_u = num / denom

    n_eff = max(n_types, 32)
    var_null = (2.0 * (n_eff - 1)) / ((n_eff ** 2) * denom)
    sd_null = math.sqrt(max(var_null, 1e-18))
    excess = abs(n_eff * m2_u - 1.0) / n_eff
    z_k = excess / sd_null

    delta_k = max(0.08, abs(n_eff * m2_u - 1.0))
    t_min_theory = math.ceil(0.5 * (1.0 + math.sqrt(1.0 + 8.0 * (n_eff - 1) * (1.96 ** 2) / (delta_k ** 2))))
    t_min = max(14, min(40, t_min_theory))

    if a_floor == 0:
        decision = "ABSTAIN_AND_WIDEN"
        conf = 0.0
        guidance = "Every word is scattered below the craft floor; ground the piece with one recurring anchor image."
    elif t_total < t_min:
        decision = "ASK_GATHER_MORE_WORDS"
        conf = round(t_total / float(t_total + t_min), 4)
        more = max(4, t_min - t_total)
        guidance = f"Sample has {t_total} words; add about {more} more words for a full-confidence score."
    else:
        decision = "ANSWER_CONFIDENT_SAMPLE"
        conf = round(min(1.0, (t_total / float(t_total + 0.45 * t_min))), 4)
        guidance = "Sample size meets the minimum threshold for a stable score."

    return {
        "total_tokens": t_total,
        "unique_types": n_types,
        "a_tau_min": a_floor,
        "m2_unbiased_u": round(m2_u, 6),
        "null_sd": round(sd_null, 6),
        "z_kloster": round(z_k, 3),
        "t_min_required": t_min,
        "confidence": conf,
        "decision": decision,
        "plain_guidance": guidance,
    }


def render_voice_braille_crest(filtration_curve: Sequence[float], cols: int = 24, rows_cells: int = 3) -> list[str]:
    """Render a 2x4 Unicode Braille Voice Crest from the A_tau filtration curve."""
    w_px = cols * 2
    h_px = rows_cells * 4
    vals = list(filtration_curve) or [0.5]
    out_rows: list[str] = []
    max_v = max(max(vals), 1e-6)
    for cy in range(0, h_px, 4):
        chars: list[str] = []
        for cx in range(0, w_px, 2):
            mask = 0
            for dy in range(4):
                for dx in range(2):
                    px_x = cx + dx
                    px_y = cy + dy
                    idx = min(len(vals) - 1, int((px_x / max(1, w_px - 1)) * (len(vals) - 1)))
                    norm_h = vals[idx] / max_v
                    dist_center = abs(((h_px - 1) / 2.0) - px_y) / ((h_px - 1) / 2.0)
                    if dist_center <= norm_h:
                        mask |= _BRAILLE_DOTS[dy][dx]
            chars.append(chr(0x2800 + mask))
        out_rows.append("".join(chars))
    return out_rows


def evaluate_word_uniqueness(
    text: str,
    *,
    s_star: float = 6.8,
    alpha: float = 1.75,
    lam: float = 0.35,
) -> dict[str, Any]:
    """Evaluate the Unified Kloster Word Uniqueness U_K(W) + Poetic Resonance R(w)/R_tau(w) suite."""
    tokens = tokenize_with_spans(text)
    t_total = len(tokens)
    if t_total == 0:
        return {
            "contract": "poetry-math/v1",
            "empty": True,
            "u_kloster_100": 0.0,
            "raw_quality_100": 0.0,
            "plain_verdict": "Blank Canvas",
            "word_count": 0,
            "unique_word_types": 0,
            "line_count": 0,
            "metacognition": operational_metacognition_theorem13([], 0.02),
            "pillars_100": {
                "freshness_bandpass": 0.0,
                "spark_leaps_n400": 0.0,
                "trajectory_chiasm_arc": 0.0,
                "rhythm_voice_music": 0.0,
            },
            "constitutional": dict(CONSTITUTIONAL_INVARIANTS),
        }

    counts = Counter(tok["norm"] for tok in tokens)
    n_types = len(counts)
    p_hat = sorted((c / float(t_total) for c in counts.values()), reverse=True)

    tau_min = max(0.004, min(0.025, 0.85 / max(8.0, float(t_total))))
    tau_max = 0.16
    meta = operational_metacognition_theorem13(list(counts.values()), tau_min=tau_min)

    # Layer 1: Kloster Accessible Volume & Bandpass Breadth
    k_band_val = exact_step_k_band(p_hat, tau_min, tau_max)
    n_bench = max(4, min(t_total, 32))
    p_ideal = [1.0 / n_bench] * n_bench
    k_band_ref = max(1e-6, exact_step_k_band(p_ideal, tau_min, tau_max))
    content_counts = [c for w, c in counts.items() if w not in _COMMON_STOP and len(w) > 2]
    rep_penalty = 0.0
    if content_counts and t_total >= 10:
        top_content_share = max(content_counts) / float(t_total)
        if top_content_share > 0.12:
            rep_penalty = min(0.45, (top_content_share - 0.12) * 2.2)
    k_band_norm = max(0.0, min(1.0, (k_band_val / k_band_ref) * (1.0 - rep_penalty)))

    tau_grid = [0.005, 0.01, 0.02, 0.03, 0.05, 0.08, 0.12, 0.16, 0.25]
    a_tau_sweep = [
        {"tau": tg, "accessible_volume": accessible_volume(p_hat, tg)}
        for tg in tau_grid
    ]

    z_denom = sum(1.0 / ((k + 1) ** 1.05) for k in range(max(n_types, 16)))
    q_zipf = [(1.0 / ((k + 1) ** 1.05)) / z_denom for k in range(max(n_types, 16))]
    d_kloster_zipf = round(exact_kloster_wasserstein_distance(p_hat, q_zipf), 5)

    # Layer 2: Poetic Resonance R(w)/R_tau(w) + Prediction Layer
    sw_res = score_text_resonance(text, tau=0.02, tau_high=0.25, s_star=s_star)
    seen_so_far: Counter[str] = Counter()
    goldilocks_steps: list[float] = []
    n400_counts: Counter[str] = Counter()
    spark_words: list[dict[str, Any]] = []
    echo_words: list[dict[str, Any]] = []

    for tok, w_rep in zip(tokens, sw_res["words"]):
        w_norm = tok["norm"]
        prior_occ = seen_so_far[w_norm]
        seen_so_far[w_norm] += 1

        base_s = float(w_rep["surprisal"])
        recency_decay = 1.0 / (1.0 + 0.55 * prior_occ) if w_norm not in _COMMON_STOP else 1.0
        eff_s = base_s * recency_decay
        g_kernel = (eff_s / s_star) * math.exp(1.0 - eff_s / s_star) if eff_s > 0 else 0.0

        leap = int(w_rep["n400_leap"])
        if prior_occ >= 2 and w_norm not in _COMMON_STOP:
            leap = max(0, leap // (prior_occ + 1))

        if leap == 0 or w_norm in _AUTOPILOT_FILLERS:
            regime = (
                "cliche"
                if w_norm in _AUTOPILOT_FILLERS or (w_norm not in _COMMON_STOP and prior_occ >= 2)
                else "conventional_bridge"
            )
        elif leap < 5:
            regime = "conventional_bridge"
        elif leap <= 50:
            regime = "sweet_spot_turn"
        else:
            regime = "wild_jump"
        n400_counts[regime] += 1

        turn_weight = 1.0 if regime == "sweet_spot_turn" else (0.55 if regime == "conventional_bridge" else 0.20)
        goldilocks_steps.append(g_kernel * turn_weight)

        if (w_rep["chill_peak"] or (regime == "sweet_spot_turn" and g_kernel >= 0.86)) and prior_occ == 0 and len(w_norm) >= 4:
            spark_words.append({
                "word": tok["raw"],
                "line": tok["line_idx"] + 1,
                "surprisal_bits": round(eff_s, 2),
                "n400_leap": leap,
                "resonance": round(float(w_rep["r_w"]), 2),
            })
        elif w_norm in _AUTOPILOT_FILLERS or (w_norm not in _COMMON_STOP and prior_occ >= 3 and len(w_norm) >= 3):
            tip = _AUTOPILOT_FILLERS.get(
                w_norm,
                f"'{tok['raw']}' echoes {prior_occ + 1} times; keep it if it is an intentional refrain, or swap one occurrence for a fresh sensory detail.",
            )
            if not any(e["word"].lower() == w_norm for e in echo_words):
                echo_words.append({
                    "word": tok["raw"],
                    "count": counts[w_norm],
                    "gentle_nudge": tip,
                })

    g_n400_raw = sum(goldilocks_steps) / max(1, len(goldilocks_steps))
    g_n400_norm = max(0.0, min(1.0, g_n400_raw / 0.64))

    top_k = min(32, max(4, n_types))
    q_emp = [math.log(max(p_hat[i] if i < len(p_hat) else 1e-4, 1e-4)) for i in range(top_k)]
    q_emp = [q - max(q_emp) for q in q_emp]
    pol_star = solve_capped_tsallis(q_emp, alpha=alpha, lam=lam, tau_max=max(0.25, 1.0 / top_k))

    # Layer 3: Trajectory & Causal Chiasm X_tau(t_0)
    if t_total >= 9:
        mid = t_total // 2
        past_counts = Counter(t["norm"] for t in tokens[:mid])
        fut_counts = Counter(t["norm"] for t in tokens[mid:])
        p_past = [c / float(mid) for c in past_counts.values()]
        p_fut = [c / float(t_total - mid) for c in fut_counts.values()]
        tau_chiasm = max(0.02, min(0.12, 1.5 / max(6.0, float(mid))))
        a_past = accessible_volume(p_past, tau_chiasm)
        a_fut = accessible_volume(p_fut, tau_chiasm)
        future_boxed_in = (a_past > 2 and a_fut <= 1)
        novel_second_half = len(set(fut_counts) - set(past_counts)) / float(max(1, len(fut_counts)))
        crossover_bonus = min(0.25, 0.08 * len(sw_res["fast_map_crossovers"]))
        x_arc_norm = max(0.0, min(1.0, 0.45 + 0.45 * novel_second_half + crossover_bonus - (0.30 if future_boxed_in else 0.0)))
    else:
        a_past = n_types
        a_fut = n_types
        future_boxed_in = False
        novel_second_half = 0.5
        x_arc_norm = 0.55

    # Layer 4: Prosodic Voice, Rhythm & 2D Breath Structure
    voice_steps = [
        math.exp(-0.65 * float(w["h_meter"])) * float(w["phi_voice"])
        for w in sw_res["words"]
    ]
    raw_lines = [ln for ln in text.splitlines() if ln.strip()]
    indent_tiers = len({(len(ln) - len(ln.lstrip(" \t\u2003\u2002\u00a0"))) for ln in raw_lines})
    line_cadence_bonus = 0.10 if len(raw_lines) >= 3 else 0.0
    indent_bonus = 0.08 if indent_tiers >= 2 else 0.0
    phi_voice_norm = max(0.0, min(1.0, (sum(voice_steps) / max(1, len(voice_steps))) / 0.36 + line_cadence_bonus + indent_bonus))

    # Layer 5: Unified U_K(W)
    raw_quality = (
        0.30 * k_band_norm
        + 0.30 * g_n400_norm
        + 0.20 * x_arc_norm
        + 0.20 * phi_voice_norm
    )
    raw_quality_100 = round(100.0 * raw_quality, 2)
    u_kloster_100 = round(100.0 * meta["confidence"] * raw_quality, 2)

    if meta["decision"] != "ANSWER_CONFIDENT_SAMPLE":
        verdict = "Short Sample (Add More Words)" if u_kloster_100 > 0 else "Below Minimum Sample"
    elif u_kloster_100 >= 78:
        verdict = "High Uniqueness"
    elif u_kloster_100 >= 60:
        verdict = "Above-Average Uniqueness"
    elif u_kloster_100 >= 42:
        verdict = "Moderate Uniqueness"
    else:
        verdict = "High Repetition / Low Lexical Variety"

    crest_vals = [float(item["accessible_volume"]) for item in a_tau_sweep]
    braille_crest = render_voice_braille_crest(crest_vals, cols=24, rows_cells=3)

    n400_pct = {
        k: round(100.0 * n400_counts.get(k, 0) / float(t_total), 2)
        for k in ("cliche", "conventional_bridge", "sweet_spot_turn", "wild_jump")
    }

    receipt_payload = json.dumps(
        {
            "u": u_kloster_100,
            "r100": round(float(sw_res["r_mean_100"]), 2),
            "t": t_total,
            "v": n_types,
            "m2": meta["m2_unbiased_u"],
        },
        sort_keys=True,
    ).encode("utf-8")
    sha256_receipt = hashlib.sha256(receipt_payload).hexdigest()

    return {
        "contract": "poetry-math/v1",
        "empty": False,
        "u_kloster_100": u_kloster_100,
        "raw_quality_100": raw_quality_100,
        "plain_verdict": verdict,
        "word_count": t_total,
        "unique_word_types": n_types,
        "line_count": len(raw_lines),
        "indent_tiers": indent_tiers,
        "pillars_100": {
            "freshness_bandpass": round(100.0 * k_band_norm, 2),
            "spark_leaps_n400": round(100.0 * g_n400_norm, 2),
            "trajectory_chiasm_arc": round(100.0 * x_arc_norm, 2),
            "rhythm_voice_music": round(100.0 * phi_voice_norm, 2),
        },
        "metacognition": meta,
        "accessible_volume_layer": {
            "tau_min": round(tau_min, 5),
            "tau_max": tau_max,
            "k_band_value": round(k_band_val, 5),
            "d_kloster_wasserstein_vs_zipf": d_kloster_zipf,
            "a_tau_sweep": a_tau_sweep,
        },
        "prediction_layer": {
            "goldilocks_s_star_bits": s_star,
            "resonance_r_mean": round(float(sw_res["r_mean"]), 4),
            "resonance_r_mean_100": round(float(sw_res["r_mean_100"]), 2),
            "resonance_r_tau_total": round(float(sw_res["r_tau_total"]), 3),
            "chill_peak_count": len(sw_res["chill_peaks"]),
            "chill_peaks_top": sw_res["chill_peaks"][:8],
            "n400_distribution_pct": n400_pct,
            "first_draft_human_benchmark": FIRST_DRAFT_HUMAN_BENCHMARK,
            "capped_tsallis_policy": {
                "alpha": alpha,
                "lam": lam,
                "support_size": pol_star.support_size,
                "cliche_capped_count": pol_star.cliche_capped_count,
                "kkt_max_residual": pol_star.kkt_max_residual,
                "tail_leak": pol_star.tail_leak,
            },
        },
        "causal_chiasm_layer": {
            "past_cone_a_tau": a_past,
            "future_cone_a_tau": a_fut,
            "delta_a_tau": a_fut - a_past,
            "future_boxed_in": future_boxed_in,
            "novel_second_half_ratio": round(novel_second_half, 3),
            "fast_map_crossover_count": len(sw_res["fast_map_crossovers"]),
        },
        "spark_words": spark_words[:12],
        "echo_words": echo_words[:8],
        "braille_voice_crest": braille_crest,
        "sha256_receipt": sha256_receipt,
        "constitutional": dict(CONSTITUTIONAL_INVARIANTS),
    }


def compare_word_collections(
    text_a: str,
    text_b: str,
    label_a: str = "Collection A",
    label_b: str = "Collection B",
) -> dict[str, Any]:
    """Compare two collections of words via exact Kloster Spectral Distance D_K(p_A, p_B)."""
    rep_a = evaluate_word_uniqueness(text_a)
    rep_b = evaluate_word_uniqueness(text_b)
    toks_a = [t["norm"] for t in tokenize_with_spans(text_a)]
    toks_b = [t["norm"] for t in tokenize_with_spans(text_b)]
    ca = Counter(toks_a)
    cb = Counter(toks_b)
    pa = [c / float(max(1, len(toks_a))) for c in ca.values()]
    pb = [c / float(max(1, len(toks_b))) for c in cb.values()]
    d_k = exact_kloster_wasserstein_distance(pa, pb)
    set_a = {w for w in ca if w not in _COMMON_STOP}
    set_b = {w for w in cb if w not in _COMMON_STOP}
    jaccard = len(set_a & set_b) / float(max(1, len(set_a | set_b)))
    return {
        "label_a": label_a,
        "label_b": label_b,
        "u_kloster_a": rep_a["u_kloster_100"],
        "u_kloster_b": rep_b["u_kloster_100"],
        "resonance_100_a": rep_a["prediction_layer"]["resonance_r_mean_100"],
        "resonance_100_b": rep_b["prediction_layer"]["resonance_r_mean_100"],
        "d_kloster_spectral_distance": round(d_k, 6),
        "content_vocabulary_overlap_pct": round(100.0 * jaccard, 2),
        "distinct_vocabulary_pct": round(100.0 * (1.0 - jaccard), 2),
        "constitutional": dict(CONSTITUTIONAL_INVARIANTS),
    }
