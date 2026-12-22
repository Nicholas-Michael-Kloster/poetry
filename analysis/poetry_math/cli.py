"""Command-line interface for the Unified Poetic Resonance & Word Uniqueness suite."""

from __future__ import annotations

import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sys
from typing import Sequence

from .corpus import analyze_corpus, render_markdown_report
from .live_engine import PoeticCorpusEngine
from .resonance import score_text_resonance
from .server import create_engine_server
from .sympy_proofs import run_symbolic_proofs
from .uniqueness import compare_word_collections, evaluate_word_uniqueness


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _read_text(args: argparse.Namespace) -> str:
    if getattr(args, "text", None):
        return str(args.text)
    if getattr(args, "file", None):
        return Path(args.file).read_text(encoding="utf-8")
    if not sys.stdin.isatty():
        return sys.stdin.read()
    raise SystemExit("Provide --text, --file, or piped stdin.")


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="poetry-math",
        description="Unified Poetic Resonance R(w)/R_tau(w) and Kloster Word Uniqueness U_K(W) CLI.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_score = sub.add_parser("score", help="Score text with unified U_K(W) + R(w)/R_tau(w).")
    p_score.add_argument("--text", type=str, default=None)
    p_score.add_argument("--file", type=str, default=None)
    p_score.add_argument("--json", action="store_true", dest="as_json")

    p_res = sub.add_parser("resonance", help="Score text with clean-room Poetic Resonance R(w)/R_tau(w).")
    p_res.add_argument("--text", type=str, default=None)
    p_res.add_argument("--file", type=str, default=None)
    p_res.add_argument("--json", action="store_true", dest="as_json")

    p_cmp = sub.add_parser("compare", help="Compare two files via Kloster Spectral Distance D_K(p, q).")
    p_cmp.add_argument("file_a", type=str)
    p_cmp.add_argument("file_b", type=str)
    p_cmp.add_argument("--json", action="store_true", dest="as_json")

    p_corpus = sub.add_parser("corpus", help="Analyze all 1,136 poems across Books I-XVI.")
    p_corpus.add_argument("--write", action="store_true", help="Write metadata/mathematical_analysis.json and MATHEMATICAL_ANALYSIS.md.")
    p_corpus.add_argument("--json", action="store_true", dest="as_json")

    p_prove = sub.add_parser("prove", help="Run exact SymPy symbolic proofs.")
    p_prove.add_argument("--json", action="store_true", dest="as_json")

    p_xray = sub.add_parser("xray", help="Run live 1,136-poem corpus-trained X-ray + Bandpass KKT on a poem ID or text.")
    p_xray.add_argument("--poem-id", type=int, default=None, help="Global poem index 1..1136")
    p_xray.add_argument("--text", type=str, default=None)
    p_xray.add_argument("--file", type=str, default=None)
    p_xray.add_argument("--json", action="store_true", dest="as_json")

    p_eng = sub.add_parser("engine", help="Launch live Accessible-Volume Poetic Resonance Engine server + Books I-XVI Studio.")
    p_eng.add_argument("--host", default="127.0.0.1")
    p_eng.add_argument("--port", type=int, default=8790)

    p_serve = sub.add_parser("serve", help="Alias for `engine`: launch live Poetic Resonance Engine server.")
    p_serve.add_argument("--host", default="127.0.0.1")
    p_serve.add_argument("--port", type=int, default=8790)

    args = parser.parse_args(argv)

    if args.cmd == "score":
        rep = evaluate_word_uniqueness(_read_text(args))
        if args.as_json:
            print(json.dumps(rep, indent=2, ensure_ascii=False))
        else:
            p = rep["pillars_100"]
            pred = rep.get("prediction_layer", {})
            print(f"Word Uniqueness U_K(W): {rep['u_kloster_100']:.2f} / 100  [{rep['plain_verdict']}]")
            if not rep.get("empty"):
                print(
                    f"Poetic Resonance R_100: {pred['resonance_r_mean_100']:.2f} / 100  "
                    f"(R_tau={pred['resonance_r_tau_total']:.2f}, Chill Peaks={pred['chill_peak_count']})"
                )
                print(
                    f"Words: {rep['word_count']} ({rep['unique_word_types']} unique across {rep['line_count']} lines) | "
                    f"Confidence: {int(round(100 * rep['metacognition']['confidence']))}% [{rep['metacognition']['decision']}]"
                )
                print(
                    f"Pillars: Bandpass={p['freshness_bandpass']:.1f} | N400/S*={p['spark_leaps_n400']:.1f} | "
                    f"Chiasm={p['trajectory_chiasm_arc']:.1f} | Cadence={p['rhythm_voice_music']:.1f}"
                )
        return 0

    if args.cmd == "resonance":
        rep = score_text_resonance(_read_text(args))
        if args.as_json:
            print(json.dumps(rep, indent=2, ensure_ascii=False))
        else:
            print(
                f"Poetic Resonance R_100: {rep['r_mean_100']:.2f} / 100 | "
                f"R_mean={rep['r_mean']:.4f} | R_tau_total={rep['r_tau_total']:.3f} | "
                f"Chill Peaks={len(rep['chill_peaks'])} | Crossovers={len(rep['fast_map_crossovers'])}"
            )
        return 0

    if args.cmd == "compare":
        pa = Path(args.file_a)
        pb = Path(args.file_b)
        rep = compare_word_collections(
            pa.read_text(encoding="utf-8"),
            pb.read_text(encoding="utf-8"),
            label_a=pa.name,
            label_b=pb.name,
        )
        if args.as_json:
            print(json.dumps(rep, indent=2, ensure_ascii=False))
        else:
            print(
                f"{rep['label_a']} (U_K={rep['u_kloster_a']}, R_100={rep['resonance_100_a']}) vs "
                f"{rep['label_b']} (U_K={rep['u_kloster_b']}, R_100={rep['resonance_100_b']})"
            )
            print(
                f"Exact Kloster Spectral Distance D_K: {rep['d_kloster_spectral_distance']:.6f} | "
                f"Distinct Content Vocabulary: {rep['distinct_vocabulary_pct']:.2f}%"
            )
        return 0

    if args.cmd == "corpus":
        root = _repo_root()
        data = analyze_corpus(root)
        if args.write:
            json_path = root / "metadata" / "mathematical_analysis.json"
            md_path = root / "MATHEMATICAL_ANALYSIS.md"
            json_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            md_path.write_text(render_markdown_report(data), encoding="utf-8")
        if args.as_json:
            print(json.dumps(data["corpus_summary"], indent=2, ensure_ascii=False))
        else:
            s = data["corpus_summary"]
            print(
                f"Analyzed {s['poems_count']} poems ({s['analyzed_body_words']:,} words, {s['corpus_unique_word_types']:,} unique types) "
                f"across {s['books_count']} books."
            )
            print(
                f"Mean U_K(W)={s['mean_u_kloster_100_all']:.2f} (confident={s['mean_u_kloster_100_confident']:.2f}) | "
                f"Mean R_100={s['mean_resonance_r_100_all']:.2f} | Chill Peaks={s['total_chill_peaks']:,} | "
                f"Crossovers={s['total_fast_map_crossovers']:,}"
            )
        return 0

    if args.cmd == "prove":
        rep = run_symbolic_proofs()
        if args.as_json:
            print(json.dumps(rep, indent=2, ensure_ascii=False))
        else:
            print(f"SymPy {rep['sympy_version']} | all_symbolic_proofs_exact={rep['all_symbolic_proofs_exact']}")
            for k, v in rep.items():
                if k.endswith("residual") or k.endswith("s_star"):
                    print(f"  {k}: {v}")
        return 0 if rep["all_symbolic_proofs_exact"] else 1

    if args.cmd == "xray":
        eng = PoeticCorpusEngine(_repo_root())
        if args.poem_id is not None:
            rep = eng.xray_poem(args.poem_id)
        else:
            rep = eng.xray_text(_read_text(args))
        if args.as_json:
            print(json.dumps(rep, indent=2, ensure_ascii=False))
        else:
            emp = rep["empirical_telemetry"]
            uk = rep["uniqueness"]
            pm = rep.get("poem", {})
            hdr = f"{pm.get('book_roman', 'Custom')} #{pm.get('poem_number', '-')} {pm.get('title_or_first_line', '')}".strip()
            print(f"=== {hdr} [{rep['backend']} | {rep['elapsed_ms']} ms] ===")
            print(
                f"U_K(W)={uk['u_kloster_100']:.2f}/100 | Empirical R_100={emp['empirical_r_100']:.2f}/100 | "
                f"Mean Surprisal={emp['mean_empirical_surprisal_bits']:.2f}b (S*=6.8) | "
                f"Chill Peaks={emp['chill_peak_count']} | Crossovers={emp['fast_map_crossover_count']}"
            )
            for tw in rep["neighbors"]["closest"][:3]:
                print(
                    f"  Spectral Twin: {tw['book_roman']} #{tw['poem_number']} "
                    f"\"{tw['title_or_first_line'][:40]}\" (D_K={tw['d_k']:.5f}, U_K={tw['u_kloster_100']:.2f})"
                )
        return 0

    if args.cmd in ("engine", "serve"):
        httpd, eng = create_engine_server(host=args.host, port=args.port, repo_root=_repo_root())
        st = eng.status()
        print(
            f"Accessible-Volume Poetic Resonance Engine online at http://{args.host}:{args.port}/\n"
            f"  Backend: {st['backend']} | Poems: {st['poems_count']} | Vocab: {st['vocab_size']:,} | "
            f"Trigrams: {st['trigram_contexts']:,} | Boot: {st['boot_ms']} ms",
            flush=True,
        )
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            httpd.server_close()
        return 0

    return 2
