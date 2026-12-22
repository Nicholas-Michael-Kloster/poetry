"""Full Books I-XVI Corpus Mathematical Telemetry & Report Builder.

Evaluates every poem in `metadata/index.json` (Books I-XVI, 1,136 poems) with:
  - Unified Kloster Word Uniqueness U_K(W) (0..100)
  - Clean-Room Poetic Resonance R(w), R_100, and R_tau(w)
  - Chill Peaks, N400 Competitor Leap distribution, Fast-Map Crossovers
  - Causal Chiasm progression X_tau(t_0) and 2D indentation breath tiers
  - Exact 16x16 cross-book Kloster Spectral Distance D_K(Book_i, Book_j)
"""

from __future__ import annotations

from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
from typing import Any

from .accessible_volume import (
    CONSTITUTIONAL_INVARIANTS,
    accessible_volume,
    exact_kloster_wasserstein_distance,
    exact_step_k_band,
)
from .uniqueness import evaluate_word_uniqueness, tokenize_with_spans

BOOK_META: dict[int, tuple[str, str]] = {
    1: ("Book I", "2010-2012 Poetry Notebook"),
    2: ("Book II", "Alley Sick Mut"),
    3: ("Book III", "AMARANTHINE"),
    4: ("Book IV", "Copper Wire"),
    5: ("Book V", "Parking Lot Blues"),
    6: ("Book VI", "In The Womb of a Tramp"),
    7: ("Book VII", "Many Poems, Many Days, Mostly Nights"),
    8: ("Book VIII", "Everything Is Singular (Beauty Is Singular)"),
    9: ("Book IX", "Savio Bice & The Graphite Composition Notebook"),
    10: ("Book X", "Statues and Insomia"),
    11: ("Book XI", "Hamada Ziba"),
    12: ("Book XII", "A voz na noite"),
    13: ("Book XIII", "A yellow House"),
    14: ("Book XIV", "The Savage and The Child"),
    15: ("Book XV", "Sarajevo"),
    16: ("Book XVI", "The Briefcase"),
}


def _parse_book_number(item: dict[str, Any]) -> int:
    raw_book = item.get("book")
    if isinstance(raw_book, int):
        return raw_book
    if isinstance(raw_book, str) and raw_book.isdigit():
        return int(raw_book)
    rel_path = str(item.get("path", ""))
    parts = Path(rel_path).parts
    for part in parts:
        if len(part) >= 2 and part[:2].isdigit():
            return int(part[:2])
    raise ValueError(f"Unable to parse book number from entry: {item!r}")


def strip_manuscript_heading(raw_markdown: str) -> str:
    """Remove only the leading markdown heading line (`## N`) from a poem file."""
    lines = raw_markdown.splitlines()
    if lines and lines[0].lstrip().startswith("#"):
        lines = lines[1:]
        while lines and not lines[0].strip():
            lines = lines[1:]
    return "\n".join(lines)


def analyze_corpus(repo_root: Path) -> dict[str, Any]:
    """Run full mathematical analysis over all 1,136 poems in `metadata/index.json`."""
    index_path = repo_root / "metadata" / "index.json"
    idx_data = json.loads(index_path.read_text(encoding="utf-8"))
    entries = idx_data["poems"] if isinstance(idx_data, dict) and "poems" in idx_data else idx_data

    poems_out: list[dict[str, Any]] = []
    by_book_entries: dict[int, list[dict[str, Any]]] = defaultdict(list)
    book_token_counters: dict[int, Counter[str]] = defaultdict(Counter)
    corpus_token_counter: Counter[str] = Counter()

    total_chill_peaks = 0
    total_crossovers = 0
    n400_weighted_sums: Counter[str] = Counter()
    total_analyzed_tokens = 0
    confident_count = 0

    for item in entries:
        rel_path = item["path"]
        poem_path = repo_root / rel_path
        raw_md = poem_path.read_text(encoding="utf-8")
        body = strip_manuscript_heading(raw_md)
        rep = evaluate_word_uniqueness(body)

        book_num = _parse_book_number(item)
        toks = [t["norm"] for t in tokenize_with_spans(body)]
        book_token_counters[book_num].update(toks)
        corpus_token_counter.update(toks)

        if rep.get("empty"):
            rec = {
                "book": book_num,
                "poem_number": item["poem_number"],
                "title_or_first_line": item.get("title_or_first_line", ""),
                "path": rel_path,
                "word_count": 0,
                "unique_word_types": 0,
                "u_kloster_100": 0.0,
                "raw_quality_100": 0.0,
                "resonance_r_mean_100": 0.0,
                "resonance_r_tau_total": 0.0,
                "chill_peak_count": 0,
                "fast_map_crossover_count": 0,
                "indent_tiers": 0,
                "metacog_decision": "ABSTAIN_AND_WIDEN",
                "confidence": 0.0,
                "pillars_100": rep["pillars_100"],
                "n400_distribution_pct": {"cliche": 0.0, "conventional_bridge": 0.0, "sweet_spot_turn": 0.0, "wild_jump": 0.0},
                "sha256_receipt": "",
            }
        else:
            pred = rep["prediction_layer"]
            chiasm = rep["causal_chiasm_layer"]
            meta = rep["metacognition"]
            wc = int(rep["word_count"])
            total_analyzed_tokens += wc
            total_chill_peaks += int(pred["chill_peak_count"])
            total_crossovers += int(chiasm["fast_map_crossover_count"])
            if meta["decision"] == "ANSWER_CONFIDENT_SAMPLE":
                confident_count += 1
            for k, pct in pred["n400_distribution_pct"].items():
                n400_weighted_sums[k] += (pct / 100.0) * wc

            rec = {
                "book": book_num,
                "poem_number": item["poem_number"],
                "title_or_first_line": item.get("title_or_first_line", ""),
                "path": rel_path,
                "word_count": wc,
                "unique_word_types": int(rep["unique_word_types"]),
                "u_kloster_100": rep["u_kloster_100"],
                "raw_quality_100": rep["raw_quality_100"],
                "resonance_r_mean_100": pred["resonance_r_mean_100"],
                "resonance_r_tau_total": pred["resonance_r_tau_total"],
                "chill_peak_count": int(pred["chill_peak_count"]),
                "fast_map_crossover_count": int(chiasm["fast_map_crossover_count"]),
                "indent_tiers": int(rep["indent_tiers"]),
                "metacog_decision": meta["decision"],
                "confidence": meta["confidence"],
                "pillars_100": rep["pillars_100"],
                "n400_distribution_pct": pred["n400_distribution_pct"],
                "sha256_receipt": rep["sha256_receipt"],
            }

        poems_out.append(rec)
        by_book_entries[book_num].append(rec)

    # Book-level summaries and probability distributions
    books_out: list[dict[str, Any]] = []
    book_probs: dict[int, list[float]] = {}
    for b in sorted(BOOK_META.keys()):
        roman, title = BOOK_META[b]
        b_poems = by_book_entries[b]
        b_counts = book_token_counters[b]
        b_total_words = sum(b_counts.values())
        b_unique = len(b_counts)
        p_book = [c / float(max(1, b_total_words)) for c in b_counts.values()]
        book_probs[b] = p_book

        n_b = max(1, len(b_poems))
        mean_uk = math.fsum(p["u_kloster_100"] for p in b_poems) / n_b
        mean_raw_q = math.fsum(p["raw_quality_100"] for p in b_poems) / n_b
        mean_r100 = math.fsum(p["resonance_r_mean_100"] for p in b_poems) / n_b
        sum_r_tau = math.fsum(p["resonance_r_tau_total"] for p in b_poems)
        b_chills = sum(p["chill_peak_count"] for p in b_poems)
        b_crossovers = sum(p["fast_map_crossover_count"] for p in b_poems)
        b_conf = sum(1 for p in b_poems if p["metacog_decision"] == "ANSWER_CONFIDENT_SAMPLE")
        max_indent = max((p["indent_tiers"] for p in b_poems), default=0)
        k_band_book = exact_step_k_band(p_book, 0.001, 0.05)
        a_001 = accessible_volume(p_book, 0.001)

        top_uk_poem = max(b_poems, key=lambda p: (p["u_kloster_100"], p["word_count"]))
        top_r_poem = max(b_poems, key=lambda p: (p["resonance_r_mean_100"], p["chill_peak_count"]))

        books_out.append({
            "book": b,
            "roman": roman,
            "title": title,
            "poem_count": len(b_poems),
            "analyzed_words": b_total_words,
            "unique_word_types": b_unique,
            "lexical_diversity_pct": round(100.0 * b_unique / float(max(1, b_total_words)), 2),
            "book_a_tau_0_001": a_001,
            "book_k_band_0_001_0_05": round(k_band_book, 5),
            "mean_u_kloster_100": round(mean_uk, 2),
            "mean_raw_quality_100": round(mean_raw_q, 2),
            "mean_resonance_r_100": round(mean_r100, 2),
            "total_r_tau": round(sum_r_tau, 2),
            "chill_peaks_total": b_chills,
            "fast_map_crossovers_total": b_crossovers,
            "confident_sample_poems": b_conf,
            "max_2d_indent_tiers": max_indent,
            "top_u_kloster_poem": {
                "poem_number": top_uk_poem["poem_number"],
                "title_or_first_line": top_uk_poem["title_or_first_line"],
                "u_kloster_100": top_uk_poem["u_kloster_100"],
                "path": top_uk_poem["path"],
            },
            "top_resonance_poem": {
                "poem_number": top_r_poem["poem_number"],
                "title_or_first_line": top_r_poem["title_or_first_line"],
                "resonance_r_mean_100": top_r_poem["resonance_r_mean_100"],
                "path": top_r_poem["path"],
            },
        })

    # Exact 16x16 Cross-Book Kloster Spectral Distance Matrix D_K(Book_i, Book_j)
    book_ids = sorted(BOOK_META.keys())
    dk_matrix: list[list[float]] = []
    pair_distances: list[dict[str, Any]] = []
    for i_idx, bi in enumerate(book_ids):
        row: list[float] = []
        for j_idx, bj in enumerate(book_ids):
            if bi == bj:
                d_val = 0.0
            else:
                d_val = round(exact_kloster_wasserstein_distance(book_probs[bi], book_probs[bj]), 5)
            row.append(d_val)
            if j_idx > i_idx:
                pair_distances.append({
                    "book_a": bi,
                    "roman_a": BOOK_META[bi][0],
                    "title_a": BOOK_META[bi][1],
                    "book_b": bj,
                    "roman_b": BOOK_META[bj][0],
                    "title_b": BOOK_META[bj][1],
                    "d_k": d_val,
                })
        dk_matrix.append(row)

    pair_distances_sorted = sorted(pair_distances, key=lambda x: x["d_k"])
    closest_pairs = pair_distances_sorted[:5]
    farthest_pairs = list(reversed(pair_distances_sorted[-5:]))

    # Corpus-wide aggregates
    n_poems = max(1, len(poems_out))
    confident_poems = [p for p in poems_out if p["metacog_decision"] == "ANSWER_CONFIDENT_SAMPLE"]
    mean_uk_all = math.fsum(p["u_kloster_100"] for p in poems_out) / n_poems
    mean_uk_conf = math.fsum(p["u_kloster_100"] for p in confident_poems) / max(1, len(confident_poems))
    mean_r100_all = math.fsum(p["resonance_r_mean_100"] for p in poems_out) / n_poems
    total_r_tau_all = math.fsum(p["resonance_r_tau_total"] for p in poems_out)

    corpus_n400_pct = {
        k: round(100.0 * n400_weighted_sums[k] / float(max(1, total_analyzed_tokens)), 2)
        for k in ("cliche", "conventional_bridge", "sweet_spot_turn", "wild_jump")
    }

    top_15_uniqueness = sorted(
        confident_poems,
        key=lambda p: (p["u_kloster_100"], p["resonance_r_mean_100"], p["word_count"]),
        reverse=True,
    )[:15]
    top_15_resonance = sorted(
        confident_poems,
        key=lambda p: (p["resonance_r_mean_100"], p["chill_peak_count"], p["u_kloster_100"]),
        reverse=True,
    )[:15]

    payload = {
        "contract": "poetry-corpus-mathematical-analysis/v1",
        "corpus_summary": {
            "books_count": len(books_out),
            "poems_count": len(poems_out),
            "analyzed_body_words": total_analyzed_tokens,
            "corpus_unique_word_types": len(corpus_token_counter),
            "confident_sample_poems": confident_count,
            "confident_sample_pct": round(100.0 * confident_count / float(n_poems), 2),
            "mean_u_kloster_100_all": round(mean_uk_all, 2),
            "mean_u_kloster_100_confident": round(mean_uk_conf, 2),
            "mean_resonance_r_100_all": round(mean_r100_all, 2),
            "total_r_tau_corpus": round(total_r_tau_all, 2),
            "total_chill_peaks": total_chill_peaks,
            "total_fast_map_crossovers": total_crossovers,
            "corpus_n400_distribution_pct": corpus_n400_pct,
        },
        "books": books_out,
        "cross_book_dk_matrix": {
            "book_labels": [BOOK_META[b][0] for b in book_ids],
            "book_titles": [BOOK_META[b][1] for b in book_ids],
            "matrix": dk_matrix,
            "closest_pairs": closest_pairs,
            "farthest_pairs": farthest_pairs,
        },
        "top_15_uniqueness_confident": [
            {
                "book": p["book"],
                "roman": BOOK_META[p["book"]][0],
                "poem_number": p["poem_number"],
                "title_or_first_line": p["title_or_first_line"],
                "word_count": p["word_count"],
                "u_kloster_100": p["u_kloster_100"],
                "resonance_r_mean_100": p["resonance_r_mean_100"],
                "chill_peak_count": p["chill_peak_count"],
                "path": p["path"],
            }
            for p in top_15_uniqueness
        ],
        "top_15_resonance_confident": [
            {
                "book": p["book"],
                "roman": BOOK_META[p["book"]][0],
                "poem_number": p["poem_number"],
                "title_or_first_line": p["title_or_first_line"],
                "word_count": p["word_count"],
                "resonance_r_mean_100": p["resonance_r_mean_100"],
                "u_kloster_100": p["u_kloster_100"],
                "chill_peak_count": p["chill_peak_count"],
                "path": p["path"],
            }
            for p in top_15_resonance
        ],
        "poems": poems_out,
        "constitutional": dict(CONSTITUTIONAL_INVARIANTS),
    }

    digest = hashlib.sha256(
        json.dumps(payload["corpus_summary"], sort_keys=True).encode("utf-8")
    ).hexdigest()
    payload["summary_sha256"] = digest
    return payload


def _md_escape(text: str) -> str:
    clean = " ".join(str(text).replace("|", "\\|").replace("\u2014", "-").split())
    return clean[:64] + ("..." if len(clean) > 64 else "")


def render_markdown_report(data: dict[str, Any]) -> str:
    """Render grounded MATHEMATICAL_ANALYSIS.md report from computed corpus JSON."""
    s = data["corpus_summary"]
    books = data["books"]
    dk = data["cross_book_dk_matrix"]

    lines: list[str] = [
        "# Mathematical Analysis: Poetic Resonance & Kloster Word Uniqueness (Books I-XVI)",
        "",
        "This report applies the unified **Poetic Resonance (`R(w)`, `R_tau(w)`)** and **Kloster Word Uniqueness (`U_K(W)`)** framework directly across all 1,136 poems in *Collected Poems (Books I-XVI, 2010-2016)* by Nicholas Michael Kloster.",
        "",
        "Every number below is computed deterministically at zero cloud tokens from the verbatim archival files in `collections/` (stripping only the leading markdown heading `## N` of each file) via `python3 -m analysis.poetry_math corpus`.",
        "",
        "## 1. Governing Equations",
        "",
        "1. **Kloster Accessible Volume & Bandpass Breadth (Theorem 11):**",
        "   ```text",
        "   A_tau(p) = |{x in X : p(x) > tau}| = sum_{x in X} 1[p(x) > tau]",
        "   K_band(p; tau_min, tau_max) = int_{tau_min}^{tau_max} A_tau(p) d(tau)",
        "   D_K(p, q) = int_0^1 |A_tau(p) - A_tau(q)| d(tau)",
        "   ```",
        "2. **Poetic Resonance `R(w)` & Accessible-Volume Functional `R_tau(w)` (`S* = 6.8` bits):**",
        "   ```text",
        "   R(w) = exp(-lambda * H_meter) * [S * exp(1 - S / S*)] * DeltaH_sem * (1 + gamma * Phi_voice)",
        "   R_tau(w) = sum_t exp(-lambda * H_meter(t)) * (S_t * exp(-S_t / S*))",
        "              * max(0, A_tau(p_{t-1}) - A_tau(p_t) + 1[A_{tau_high}(p_t) >= 1]) * (1 + gamma * Phi_voice(w_t))",
        "   Leap(w_t) = A_{p_t(w_t)}(p_t)   (N400 Competitor Leap)",
        "   ```",
        "3. **Unified Word Uniqueness `U_K(W)` (`0..100`) with Theorem 13 U-Statistic Gate `C_meta(W)`:**",
        "   ```text",
        "   M2_hat^(U)(c; T) = sum_x c(x)(c(x) - 1) / (T * (T - 1)),    E[M2_hat^(U)] = M_2(p)",
        "   U_K(W) = 100 * C_meta(W) * (0.30 * K_band_norm + 0.30 * G_N400_norm + 0.20 * X_arc_norm + 0.20 * Phi_voice_norm)",
        "   ```",
        "",
        "## 2. Corpus-Wide Empirical Summary (Books I-XVI)",
        "",
        "| Metric | Measured Value |",
        "|---|---:|",
        f"| Books Analyzed | {s['books_count']} |",
        f"| Poems Analyzed | {s['poems_count']:,} |",
        f"| Analyzed Poem Body Words | {s['analyzed_body_words']:,} |",
        f"| Distinct Corpus Word Types | {s['corpus_unique_word_types']:,} |",
        f"| Confident-Sample Poems (Theorem 13 Gate) | {s['confident_sample_poems']:,} ({s['confident_sample_pct']}%) |",
        f"| Mean `U_K(W)` (All 1,136 Poems) | {s['mean_u_kloster_100_all']:.2f} / 100 |",
        f"| Mean `U_K(W)` (Confident-Sample Poems) | {s['mean_u_kloster_100_confident']:.2f} / 100 |",
        f"| Mean Poetic Resonance `R_100(w)` | {s['mean_resonance_r_100_all']:.2f} / 100 |",
        f"| Cumulative Accessible-Volume Functional `R_tau` | {s['total_r_tau_corpus']:,.2f} |",
        f"| Total Goldilocks Chill Peaks Detected | {s['total_chill_peaks']:,} |",
        f"| Total Fast-Map Crossovers Detected | {s['total_fast_map_crossovers']:,} |",
        f"| N400 Sweet-Spot Poetic Turns (5..50 competitors) | {s['corpus_n400_distribution_pct']['sweet_spot_turn']:.2f}% |",
        f"| N400 Conventional Bridges (1..4 competitors) | {s['corpus_n400_distribution_pct']['conventional_bridge']:.2f}% |",
        f"| N400 Cliche / Echo Steps | {s['corpus_n400_distribution_pct']['cliche']:.2f}% |",
        f"| Summary SHA-256 Digest | `{data['summary_sha256'][:24]}...` |",
        "",
        "## 3. Book-by-Book Mathematical Profile",
        "",
        "| Book | Collection | Poems | Words | Unique Types | Mean `U_K` | Mean `R_100` | Chill Peaks | Crossovers | `K_band` |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for b in books:
        lines.append(
            f"| {b['roman']} | {b['title']} | {b['poem_count']} | {b['analyzed_words']:,} | "
            f"{b['unique_word_types']:,} | {b['mean_u_kloster_100']:.2f} | {b['mean_resonance_r_100']:.2f} | "
            f"{b['chill_peaks_total']:,} | {b['fast_map_crossovers_total']:,} | {b['book_k_band_0_001_0_05']:.4f} |"
        )

    lines.extend([
        "",
        "## 4. Cross-Book Kloster Spectral Distance `D_K(Book_i, Book_j)`",
        "",
        "Exact Optimal-Transport spectral distance `D_K(p, q) = int_0^1 |A_tau(p) - A_tau(q)| d(tau)` between each book's empirical word distribution reveals structural proximity across the 2010-2016 manuscripts.",
        "",
        "### Closest Book Pairs (Smallest `D_K`)",
        "",
        "| Book A | Book B | Exact `D_K` |",
        "|---|---|---:|",
    ])
    for pair in dk["closest_pairs"]:
        lines.append(f"| {pair['roman_a']} ({pair['title_a']}) | {pair['roman_b']} ({pair['title_b']}) | {pair['d_k']:.5f} |")

    lines.extend([
        "",
        "### Most Divergent Book Pairs (Largest `D_K`)",
        "",
        "| Book A | Book B | Exact `D_K` |",
        "|---|---|---:|",
    ])
    for pair in dk["farthest_pairs"]:
        lines.append(f"| {pair['roman_a']} ({pair['title_a']}) | {pair['roman_b']} ({pair['title_b']}) | {pair['d_k']:.5f} |")

    lines.extend([
        "",
        "## 5. Highest-Scoring Confident-Sample Poems",
        "",
        "### Top 10 by Unified Word Uniqueness `U_K(W)`",
        "",
        "| Rank | Book | Poem | Opening / Title | Words | `U_K(W)` | `R_100` | Chill Peaks |",
        "|---:|---|---|---|---:|---:|---:|---:|",
    ])
    for rank, p in enumerate(data["top_15_uniqueness_confident"][:10], start=1):
        label = _md_escape(p["title_or_first_line"] or f"Poem {p['poem_number']}")
        lines.append(
            f"| {rank} | {p['roman']} | [#{p['poem_number']}]({p['path']}) | {label} | "
            f"{p['word_count']} | {p['u_kloster_100']:.2f} | {p['resonance_r_mean_100']:.2f} | {p['chill_peak_count']} |"
        )

    lines.extend([
        "",
        "### Top 10 by Poetic Resonance `R_100(w)`",
        "",
        "| Rank | Book | Poem | Opening / Title | Words | `R_100` | `U_K(W)` | Chill Peaks |",
        "|---:|---|---|---|---:|---:|---:|---:|",
    ])
    for rank, p in enumerate(data["top_15_resonance_confident"][:10], start=1):
        label = _md_escape(p["title_or_first_line"] or f"Poem {p['poem_number']}")
        lines.append(
            f"| {rank} | {p['roman']} | [#{p['poem_number']}]({p['path']}) | {label} | "
            f"{p['word_count']} | {p['resonance_r_mean_100']:.2f} | {p['u_kloster_100']:.2f} | {p['chill_peak_count']} |"
        )

    lines.extend([
        "",
        "## 6. Reproducibility & Verification",
        "",
        "```bash",
        "# Recompute all 1,136 poems and regenerate JSON + Markdown telemetry",
        "python3 -m analysis.poetry_math corpus --write",
        "",
        "# Verify closed-form symbolic identities via SymPy",
        "python3 -m analysis.poetry_math prove --json",
        "",
        "# Run Python unit tests and Rust parity suite",
        "pytest analysis/tests/test_poetry_math.py -v",
        "cargo test --manifest-path analysis/rust/Cargo.toml",
        "```",
        "",
        "Complete per-poem records and the full 16x16 `D_K` distance matrix live in [`metadata/mathematical_analysis.json`](metadata/mathematical_analysis.json), and the standalone interactive calculator and corpus explorer lives in [`analysis/web/poetry-math-studio.html`](analysis/web/poetry-math-studio.html).",
        "",
    ])
    return "\n".join(lines)
