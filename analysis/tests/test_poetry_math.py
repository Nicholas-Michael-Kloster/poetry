"""Comprehensive test suite for Unified Poetic Resonance R(w)/R_tau(w) & Word Uniqueness U_K(W)."""

from __future__ import annotations

import ctypes
import json
import math
from pathlib import Path
import subprocess
import sys

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from analysis.poetry_math import (
    S_STAR_DEFAULT,
    WordStepState,
    a_tau_from_logits,
    accessible_volume,
    classify_semantic_regime,
    compare_word_collections,
    compute_r_tau_step,
    compute_token_resonance,
    detect_fast_map_crossover,
    evaluate_word_uniqueness,
    exact_kloster_wasserstein_distance,
    exact_step_k_band,
    is_chill_peak,
    n400_leap,
    operational_metacognition_theorem13,
    resonance_100,
    score_text_resonance,
    solve_capped_tsallis,
)
from analysis.poetry_math.sympy_proofs import run_symbolic_proofs


def test_accessible_volume_and_logit_parity():
    logits = [2.4, 1.8, 1.1, 0.5, -0.2, -1.5]
    m = max(logits)
    ex = [math.exp(x - m) for x in logits]
    probs = [e / sum(ex) for e in ex]
    for tau in (0.0, 0.02, 0.05, 0.15, 0.25, 0.5, 1.0):
        assert accessible_volume(probs, tau) == a_tau_from_logits(logits, tau)
    assert a_tau_from_logits(logits, [0.02, 0.25]) == [
        accessible_volume(probs, 0.02),
        accessible_volume(probs, 0.25),
    ]


def test_exact_bandpass_and_kloster_distance():
    p = [0.5, 0.3, 0.2]
    # int_{0.1}^{0.4} A_tau(p) d(tau) = (0.4-0.1) + (0.3-0.1) + (0.2-0.1) = 0.6
    assert abs(exact_step_k_band(p, 0.1, 0.4) - 0.6) < 1e-12
    assert exact_kloster_wasserstein_distance(p, p) == 0.0
    q = [0.8, 0.15, 0.05]
    d_pq = exact_kloster_wasserstein_distance(p, q)
    d_qp = exact_kloster_wasserstein_distance(q, p)
    assert d_pq > 0.0
    assert abs(d_pq - d_qp) < 1e-12


def test_capped_tsallis_kkt_and_zero_tail_leak():
    q = [4.2, 3.5, 2.9, 2.3, 1.8, 1.1, 0.8, 0.4]
    res = solve_capped_tsallis(q, alpha=1.75, lam=0.35, tau_max=0.25)
    assert res.sum_error < 1e-12
    assert res.kkt_max_residual < 1e-10
    assert res.tail_leak == 0.0
    assert all(0.0 <= p <= 0.25 + 1e-12 for p in res.probs)


def test_poetic_resonance_goldilocks_peak_and_crossovers():
    peak = compute_token_resonance(S_STAR_DEFAULT, 0.0, 1.0, 1.0)
    low = compute_token_resonance(2.0, 0.0, 1.0, 1.0)
    high = compute_token_resonance(14.0, 0.0, 1.0, 1.0)
    assert peak > low and peak > high
    assert abs(resonance_100(peak) - 100.0) < 1e-12
    assert is_chill_peak(peak, 0.1, 0.8, S_STAR_DEFAULT)

    prev = [0.10] * 10
    curr = [0.60, 0.20, 0.10, 0.05, 0.05, 0.0, 0.0, 0.0, 0.0, 0.0]
    cx = detect_fast_map_crossover(prev, curr, tau_low=0.02, tau_high=0.25)
    assert cx["crossover"] is True
    assert n400_leap(curr, chosen_index=0)["regime"] == "cliche"
    assert classify_semantic_regime(prev, tau=0.02)["regime"] == "polysemy"

    step = compute_r_tau_step(
        WordStepState(word="lantern", probs_prev=prev, probs_curr=curr, chosen_index=1, h_meter=0.1, phi_voice=0.8)
    )
    assert step["fast_map_crossover"] is True
    assert step["r_tau"] > 0.0


def test_word_uniqueness_discriminates_vivid_vs_repetitive():
    vivid = (
        "Rain on the diner window at three in the morning,\n"
        "  copper kettles humming beside an unfolded roadmap,\n"
        "    cold sparrows perched along rusted telegraph wire,\n"
        "lanterns trembling across the wet concrete yard."
    )
    repetitive = "good thing very good thing nice stuff very good thing nice stuff very good thing nice stuff"
    rep_v = evaluate_word_uniqueness(vivid)
    rep_r = evaluate_word_uniqueness(repetitive)
    assert rep_v["u_kloster_100"] > rep_r["u_kloster_100"]
    assert rep_v["prediction_layer"]["resonance_r_mean_100"] > rep_r["prediction_layer"]["resonance_r_mean_100"]
    assert rep_v["indent_tiers"] >= 3
    cmp_rep = compare_word_collections(vivid, repetitive, "vivid", "repetitive")
    assert cmp_rep["d_kloster_spectral_distance"] > 0.0


def test_theorem13_unbiased_gate():
    meta_short = operational_metacognition_theorem13([1, 1, 1], tau_min=0.02)
    assert meta_short["decision"] == "ASK_GATHER_MORE_WORDS"
    meta_ok = operational_metacognition_theorem13([3, 2, 2, 2] + [1] * 36, tau_min=0.02)
    assert meta_ok["decision"] == "ANSWER_CONFIDENT_SAMPLE"
    assert 0.55 <= meta_ok["confidence"] <= 1.0


def test_sympy_symbolic_proofs():
    proofs = run_symbolic_proofs()
    assert proofs["all_symbolic_proofs_exact"] is True


def test_rust_cdylib_parity_if_built():
    cands = [
        REPO_ROOT / "analysis" / "rust" / "target" / "release" / "libpoetic_resonance_engine.so",
        REPO_ROOT / "analysis" / "rust" / "target" / "debug" / "libpoetic_resonance_engine.so",
    ]
    so_path = next((p for p in cands if p.exists()), None)
    if so_path is None:
        pytest.skip("Rust cdylib not built yet")
    lib = ctypes.CDLL(str(so_path))
    lib.zoe_compute_token_resonance_f64.argtypes = [ctypes.c_double] * 4
    lib.zoe_compute_token_resonance_f64.restype = ctypes.c_double
    for s, hm, dh, pv in [(6.8, 0.1, 0.85, 0.72), (3.4, 0.35, 0.6, 0.4), (9.2, 0.2, 0.9, 1.0)]:
        rust_val = lib.zoe_compute_token_resonance_f64(s, hm, dh, pv)
        py_val = compute_token_resonance(s, hm, dh, pv)
        assert abs(rust_val - py_val) < 1e-12


def test_live_poetic_corpus_engine_and_http_api():
    import threading
    import urllib.request
    from analysis.poetry_math.live_engine import PoeticCorpusEngine
    from analysis.poetry_math.server import create_engine_server

    eng = PoeticCorpusEngine(REPO_ROOT)
    st = eng.status()
    assert st["poems_count"] == 1136
    assert st["vocab_size"] >= 10600

    xray = eng.xray_poem(53)
    assert xray["empty"] is False
    assert xray["empirical_telemetry"]["word_count"] == 160
    assert len(xray["words"]) == 160
    assert "cortical_proxies" in xray["words"][0]
    assert "<svg" in xray["fingerprint_svg"]
    assert len(xray["neighbors"]["closest"]) == 8

    bp = eng.solve_live_bandpass("My Father never taught me to be a", alpha=1.75, lam=0.35, tau_max=0.18)
    assert bp["kkt_solution"]["tail_leak"] == 0.0
    assert bp["kkt_solution"]["kkt_residual"] < 1e-10
    assert len(bp["trajectory_preview"]["words"]) == 6

    chap = eng.compile_zero_js_chapbook(
        title="Test Folio",
        collection="Book I",
        epigraph="Archival test",
        body="Quiet,\n  Autumn leaves,\n    rustle.",
    )
    assert "<script" not in chap["html"].lower()
    assert "<svg" in chap["html"]
    assert "\u2014" not in chap["html"]

    if eng.rust.active:
        samples = [0.5 * math.sin(2.0 * math.pi * 220.0 * i / 44100.0) for i in range(2048)]
        yin = eng.rust.detect_pitch_yin(samples, sample_rate=44100.0)
        assert yin["f0_hz"] is not None and abs(yin["f0_hz"] - 220.0) < 0.5
        assert yin["clarity"] > 0.95

    httpd, _ = create_engine_server(host="127.0.0.1", port=0, repo_root=REPO_ROOT)
    port = httpd.server_address[1]
    th = threading.Thread(target=httpd.serve_forever, daemon=True)
    th.start()
    try:
        wb_html = urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5).read().decode("utf-8")
        assert "Accessible-Volume Poetic Resonance Engine" in wb_html
        api_st = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/status", timeout=5).read())
        assert api_st["poems_count"] == 1136
        api_p = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/poem/1", timeout=5).read())
        assert api_p["poem"]["global_index"] == 1
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/bandpass",
            data=json.dumps({"context_text": "How many floors can you"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        api_bp = json.loads(urllib.request.urlopen(req, timeout=5).read())
        assert api_bp["kkt_solution"]["tail_leak"] == 0.0
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_corpus_analysis_artifacts_and_cli():
    json_path = REPO_ROOT / "metadata" / "mathematical_analysis.json"
    md_path = REPO_ROOT / "MATHEMATICAL_ANALYSIS.md"
    assert json_path.exists() and md_path.exists()
    data = json.loads(json_path.read_text(encoding="utf-8"))
    s = data["corpus_summary"]
    assert s["books_count"] == 16
    assert s["poems_count"] == 1136
    assert len(data["poems"]) == 1136
    assert len(data["cross_book_dk_matrix"]["matrix"]) == 16
    assert "\u2014" not in md_path.read_text(encoding="utf-8")

    proc = subprocess.run(
        [sys.executable, "-m", "analysis.poetry_math", "score", "--text", "Copper wire sings beneath the winter rain and amber dusk.", "--json"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    out = json.loads(proc.stdout)
    assert out["contract"] == "poetry-math/v1"
    assert out["word_count"] == 10
