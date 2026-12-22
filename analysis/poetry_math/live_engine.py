"""Live Corpus-Trained Poetic Resonance & Kloster Accessible-Volume Engine.

Builds an exact in-memory Witten-Bell + Kneser-Ney hierarchical poetic language model
directly over all 1,136 verbatim poems (Books I-XVI, 10,651 unique word types) so that
every mathematical functional operates on real empirical probability distributions
learned from the 2010-2016 manuscripts:

  1. Exact 10,651-word conditional distribution p_t(w | w_{t-2}, w_{t-1}) at every step t
  2. Exact Accessible Volume A_tau(p_t), N400 Competitor Leap A_{p_t(w_t)}(p_t), and
     actual top competing corpus words {x in V : p_t(x) > p_t(w_t)}
  3. Exact empirical Surprisal S_t = -log_2 p_t(w_t), Goldilocks Poetic Resonance R(w_t),
     Chill Peaks, Two-Threshold R_tau(w_t), and Fast-Map Crossovers
  4. Native Rust C ABI Capped-Tsallis Bandpass KKT variational policy p*(x) over the
     live poetic candidate field + multi-step Diverge -> Crystallize trajectory synthesis
  5. Exact Kloster Spectral Distance D_K(p_A, p_B) nearest-neighbor twin search across
     all 1,136 poems and 16 books
"""

from __future__ import annotations

from bisect import bisect_right
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import time
from typing import Any, Sequence

from .accessible_volume import (
    CONSTITUTIONAL_INVARIANTS,
    accessible_volume,
    exact_kloster_wasserstein_distance,
    exact_step_k_band,
)
from .corpus import BOOK_META, _parse_book_number, strip_manuscript_heading
from .resonance import (
    GAMMA_VOICE_DEFAULT,
    LAMBDA_METER_DEFAULT,
    S_STAR_DEFAULT,
    _estimate_syllables,
    _phonetic_texture,
    _rhyme_tail,
    is_chill_peak,
    resonance_100,
)
from .rust_bridge import RustResonanceBridge
from .uniqueness import evaluate_word_uniqueness, tokenize_with_spans

BOS = "<bos>"
LINE_BREAK = "<line>"


def decompose_subwords(word: str) -> str:
    """Deterministic subword morphological decomposition for prosodic dorsal-stream inspection."""
    clean = "".join(ch for ch in word.lower() if ch.isalpha() or ch == "'")
    if len(clean) <= 4:
        return f"{clean or word} (monomorphemic root)"
    for suf in ("ings", "tion", "ness", "less", "ment", "ered", "ing", "light", "bound", "bell", "ward", "ful", "est", "ed", "ly", "er"):
        if len(clean) > len(suf) + 2 and clean.endswith(suf):
            return f"{clean[:-len(suf)]} + {suf} (stem + affix)"
    mid = (len(clean) + 1) // 2
    return f"{clean[:mid]} . {clean[mid:]} ({_estimate_syllables(clean)} syl)"


def _html_esc(text: str) -> str:
    return (
        str(text or "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


class PoeticCorpusEngine:
    """Live mathematical + poetic runtime trained directly on Books I-XVI (1,136 poems)."""

    def __init__(self, repo_root: Path | None = None) -> None:
        t0 = time.perf_counter()
        self.repo_root = repo_root or Path(__file__).resolve().parents[2]
        self.rust = RustResonanceBridge(self.repo_root)

        index_path = self.repo_root / "metadata" / "index.json"
        raw_index = json.loads(index_path.read_text(encoding="utf-8"))
        entries = raw_index["poems"] if isinstance(raw_index, dict) and "poems" in raw_index else raw_index

        analysis_path = self.repo_root / "metadata" / "mathematical_analysis.json"
        self.precomputed: dict[str, Any] | None = (
            json.loads(analysis_path.read_text(encoding="utf-8"))
            if analysis_path.exists()
            else None
        )
        pre_by_path: dict[str, dict[str, Any]] = {}
        if self.precomputed:
            for p_rec in self.precomputed.get("poems", []):
                pre_by_path[p_rec["path"]] = p_rec

        self.poems: list[dict[str, Any]] = []
        self.poem_by_id: dict[int, dict[str, Any]] = {}

        # Hierarchical n-gram counts over all 1,136 poems
        self.unigram_counts: Counter[str] = Counter()
        self.bigram_counts: dict[str, Counter[str]] = defaultdict(Counter)
        self.trigram_counts: dict[tuple[str, str], Counter[str]] = defaultdict(Counter)
        self.left_contexts: dict[str, set[str]] = defaultdict(set)

        for idx, item in enumerate(entries, start=1):
            gid = int(item.get("global_index", idx))
            book_num = _parse_book_number(item)
            roman, book_title = BOOK_META[book_num]
            rel_path = str(item["path"])
            raw_md = (self.repo_root / rel_path).read_text(encoding="utf-8")
            body = strip_manuscript_heading(raw_md)
            spans = tokenize_with_spans(body)
            norms = [t["norm"] for t in spans]
            c_poem = Counter(norms)
            t_poem = max(1, len(norms))
            p_poem_sorted = sorted(c / float(t_poem) for c in c_poem.values())

            pre = pre_by_path.get(rel_path, {})
            poem_rec = {
                "global_index": gid,
                "book_number": book_num,
                "book_roman": roman,
                "book_title": book_title,
                "poem_number": item["poem_number"],
                "title_or_first_line": item.get("title_or_first_line", ""),
                "timestamp": item.get("timestamp", ""),
                "path": rel_path,
                "sha256": item.get("sha256", ""),
                "body": body,
                "word_count": len(norms),
                "unique_word_types": len(c_poem),
                "u_kloster_100": float(pre.get("u_kloster_100", 0.0)),
                "resonance_r_mean_100": float(pre.get("resonance_r_mean_100", 0.0)),
                "resonance_r_tau_total": float(pre.get("resonance_r_tau_total", 0.0)),
                "chill_peak_count": int(pre.get("chill_peak_count", 0)),
                "fast_map_crossover_count": int(pre.get("fast_map_crossover_count", 0)),
                "indent_tiers": int(pre.get("indent_tiers", 1)),
                "metacog_decision": str(pre.get("metacog_decision", "ANSWER_CONFIDENT_SAMPLE")),
                "_sorted_probs": p_poem_sorted,
                "_word_counts": c_poem,
            }
            self.poems.append(poem_rec)
            self.poem_by_id[gid] = poem_rec

            # Update n-gram tables with line-boundary sensitivity
            w_prev2 = BOS
            w_prev1 = BOS
            for sp in spans:
                w = sp["norm"]
                self.unigram_counts[w] += 1
                self.bigram_counts[w_prev1][w] += 1
                self.trigram_counts[(w_prev2, w_prev1)][w] += 1
                self.left_contexts[w].add(w_prev1)
                if sp["is_line_end"]:
                    self.bigram_counts[w][LINE_BREAK] += 1
                    w_prev2, w_prev1 = w, LINE_BREAK
                else:
                    w_prev2, w_prev1 = w_prev1, w

        # Build exact Kneser-Ney continuation prior p_KN1(w) over all vocabulary words
        self.vocab: list[str] = sorted(self.unigram_counts.keys())
        self.vocab_size: int = len(self.vocab)
        self.total_tokens: int = sum(self.unigram_counts.values())

        total_types_pairs = float(max(1, sum(len(s) for s in self.left_contexts.values())))
        # Blend 85% Kneser-Ney continuation fertility + 15% empirical unigram frequency
        self.p_base: dict[str, float] = {}
        for w in self.vocab:
            p_kn = len(self.left_contexts[w]) / total_types_pairs
            p_ml = self.unigram_counts[w] / float(max(1, self.total_tokens))
            self.p_base[w] = 0.85 * p_kn + 0.15 * p_ml
        norm_b = math.fsum(self.p_base.values())
        for w in self.vocab:
            self.p_base[w] /= norm_b

        # Pre-sort base probabilities ascending for O(log |V| + deg) exact A_tau & N400 queries!
        base_pairs = sorted((p, w) for w, p in self.p_base.items())
        self._base_probs_asc: list[float] = [p for p, _ in base_pairs]
        self._base_words_asc: list[str] = [w for _, w in base_pairs]
        # Top 48 global continuation anchors for fast top-competitor display
        self._top_base_desc: list[tuple[str, float]] = [
            (w, p) for p, w in reversed(base_pairs[-48:])
        ]

        # Precompute bigram & trigram Witten-Bell totals (excluding LINE_BREAK token from lexical simplex)
        self._bi_lexical: dict[str, dict[str, int]] = {}
        self._bi_totals: dict[str, tuple[int, int]] = {}
        for ctx1, counter in self.bigram_counts.items():
            lex = {w: c for w, c in counter.items() if w != LINE_BREAK}
            if lex:
                self._bi_lexical[ctx1] = lex
                self._bi_totals[ctx1] = (sum(lex.values()), len(lex))

        self._tri_lexical: dict[tuple[str, str], dict[str, int]] = {}
        self._tri_totals: dict[tuple[str, str], tuple[int, int]] = {}
        for ctx2, counter in self.trigram_counts.items():
            lex = {w: c for w, c in counter.items() if w != LINE_BREAK}
            if lex:
                self._tri_lexical[ctx2] = lex
                self._tri_totals[ctx2] = (sum(lex.values()), len(lex))

        self.boot_ms: float = round((time.perf_counter() - t0) * 1000.0, 2)

    def status(self) -> dict[str, Any]:
        return {
            "engine": "PoeticCorpusEngine/v1",
            "backend": self.rust.backend_name,
            "rust_cdylib_active": self.rust.active,
            "boot_ms": self.boot_ms,
            "books_count": len(BOOK_META),
            "poems_count": len(self.poems),
            "total_corpus_tokens": self.total_tokens,
            "vocab_size": self.vocab_size,
            "bigram_contexts": len(self._bi_lexical),
            "trigram_contexts": len(self._tri_lexical),
            "constitutional": dict(CONSTITUTIONAL_INVARIANTS),
        }

    def _context_params(
        self,
        w_prev2: str,
        w_prev1: str,
        exclude_self_transition: bool = False,
        target_word: str | None = None,
    ) -> tuple[float, dict[str, float]]:
        """Return `(base_scale, overrides)` such that `p(w) = base_scale * p_base[w]` for all `w not in overrides`,
        and `p(w) = overrides[w]` for active context continuations, summing exactly to 1.0 over `|V| = 10,651`.

        When `exclude_self_transition=True` (leave-one-out smoothing on corpus poems), subtracts 1 count
        from the observed `(w_prev2, w_prev1 -> target_word)` transition so short rare contexts do not
        overfit to `p = 1.0`, measuring genuine predictive surprise across the remaining 1,135 poems!
        """
        tri_map = self._tri_lexical.get((w_prev2, w_prev1))
        bi_map = self._bi_lexical.get(w_prev1)

        # Trigram Witten-Bell weight lam3
        lam3 = 0.0
        tri_n = 0
        if tri_map:
            tot3, types3 = self._tri_totals[(w_prev2, w_prev1)]
            if exclude_self_transition and target_word and tri_map.get(target_word, 0) > 0:
                tot3 -= 1
                if tri_map[target_word] == 1:
                    types3 -= 1
            if tot3 > 0 and types3 > 0:
                tri_n = tot3
                lam3 = tot3 / float(tot3 + 1.8 * types3)

        # Bigram Witten-Bell weight lam2
        lam2 = 0.0
        bi_n = 0
        if bi_map:
            tot2, types2 = self._bi_totals[w_prev1]
            if exclude_self_transition and target_word and bi_map.get(target_word, 0) > 0:
                tot2 -= 1
                if bi_map[target_word] == 1:
                    types2 -= 1
            if tot2 > 0 and types2 > 0:
                bi_n = tot2
                lam2 = tot2 / float(tot2 + 2.2 * types2)

        w3 = lam3
        w2 = (1.0 - lam3) * lam2
        w1 = (1.0 - lam3) * (1.0 - lam2)

        active_words: set[str] = set()
        if w3 > 0.0 and tri_map:
            active_words.update(tri_map.keys())
        if w2 > 0.0 and bi_map:
            active_words.update(bi_map.keys())

        overrides: dict[str, float] = {}
        for w in active_words:
            c3 = tri_map.get(w, 0) if (w3 > 0.0 and tri_map) else 0
            c2 = bi_map.get(w, 0) if (w2 > 0.0 and bi_map) else 0
            if exclude_self_transition and w == target_word:
                if c3 > 0:
                    c3 -= 1
                if c2 > 0:
                    c2 -= 1
            p_val = w1 * self.p_base[w]
            if w3 > 0.0 and tri_n > 0 and c3 > 0:
                p_val += w3 * (c3 / float(tri_n))
            if w2 > 0.0 and bi_n > 0 and c2 > 0:
                p_val += w2 * (c2 / float(bi_n))
            overrides[w] = p_val

        return w1, overrides

    def _exact_a_tau_sparse(self, base_scale: float, overrides: dict[str, float], tau: float) -> int:
        """Exact `A_tau(p)` over all `10,651` vocabulary words in `O(log |V| + |overrides|)` time."""
        if tau >= 1.0:
            return 0
        if tau <= 0.0:
            return self.vocab_size
        if base_scale <= 0.0:
            base_cnt = 0
        else:
            thresh = tau / base_scale
            base_cnt = self.vocab_size - bisect_right(self._base_probs_asc, thresh)

        # Adjust for words whose probability was overridden by bigram/trigram mass
        for w, p_over in overrides.items():
            was_above = (base_scale * self.p_base[w]) > tau
            now_above = p_over > tau
            if now_above and not was_above:
                base_cnt += 1
            elif was_above and not now_above:
                base_cnt -= 1
        return max(0, base_cnt)

    def _top_candidates(
        self,
        base_scale: float,
        overrides: dict[str, float],
        limit: int = 24,
    ) -> list[tuple[str, float]]:
        """Exact top-K highest-probability words across all `10,651` vocabulary types."""
        merged: dict[str, float] = dict(overrides)
        for w, p_b in self._top_base_desc:
            if w not in merged:
                merged[w] = base_scale * p_b
        ranked = sorted(merged.items(), key=lambda kv: (-kv[1], kv[0]))
        return ranked[:limit]

    def _approx_entropy_bits(self, base_scale: float, overrides: dict[str, float]) -> float:
        """Fast entropy estimate in bits of the 10,651-word conditional distribution."""
        # Sum exact overridden mass + scaled residual unigram entropy
        over_base_mass = math.fsum(self.p_base[w] for w in overrides)
        rem_base_mass = max(0.0, 1.0 - over_base_mass)
        h_over = -math.fsum(p * math.log2(p) for p in overrides.values() if p > 1e-15)
        # Base corpus unigram entropy ~ 9.45 bits; scale residual tail cleanly
        h_tail = 0.0
        if base_scale > 1e-12 and rem_base_mass > 1e-12:
            h_tail = base_scale * rem_base_mass * (9.45 - math.log2(base_scale))
        return max(0.05, h_over + max(0.0, h_tail))

    def xray_text(
        self,
        text: str,
        *,
        leave_one_out: bool = False,
        include_neighbors: bool = True,
        exclude_poem_id: int | None = None,
        s_star: float = S_STAR_DEFAULT,
        meter_lock_override: float | None = None,
        title: str = "Manuscript Study",
        collection: str = "Collected Poems (Books I-XVI)",
    ) -> dict[str, Any]:
        """Run full word-by-word, line-by-line corpus-driven mathematical X-ray on any poem or text."""
        t_start = time.perf_counter()
        raw_lines = text.splitlines()
        spans = tokenize_with_spans(text)
        uk_report = evaluate_word_uniqueness(text)

        if not spans:
            return {
                "empty": True,
                "elapsed_ms": round((time.perf_counter() - t_start) * 1000.0, 2),
                "backend": self.rust.backend_name,
                "uniqueness": uk_report,
                "lines": [],
                "words": [],
                "neighbors": {"closest": [], "farthest": []},
            }

        # Precompute line-end rhymes and mean syllables
        line_ends: dict[int, str] = {}
        for sp in spans:
            if sp["is_line_end"]:
                line_ends[sp["line_idx"]] = _rhyme_tail(sp["raw"])
        rhyme_counts = Counter(v for v in line_ends.values() if v)
        sylls = [_estimate_syllables(sp["raw"]) for sp in spans]
        mean_syll = sum(sylls) / float(len(sylls))

        w_prev2 = BOS
        w_prev1 = BOS
        prev_a_low = self._exact_a_tau_sparse(1.0, {}, 0.02)
        prev_a_high = self._exact_a_tau_sparse(1.0, {}, 0.25)
        prev_h_bits = 9.45

        word_xray: list[dict[str, Any]] = []
        chill_peaks: list[dict[str, Any]] = []
        crossovers: list[int] = []

        for idx, sp in enumerate(spans):
            w_norm = sp["norm"]
            in_vocab = w_norm in self.p_base
            base_scale, overrides = self._context_params(
                w_prev2,
                w_prev1,
                exclude_self_transition=(leave_one_out and in_vocab),
                target_word=w_norm if in_vocab else None,
            )
            if in_vocab:
                p_chosen = overrides.get(w_norm, base_scale * self.p_base[w_norm])
            else:
                # Out-of-vocabulary neologism / manuscript spelling gets smooth Laplace floor
                p_chosen = 0.5 / float(self.total_tokens + self.vocab_size)

            surprisal = -math.log2(max(p_chosen, 1e-12))
            a_low_curr = self._exact_a_tau_sparse(base_scale, overrides, 0.02)
            a_high_curr = self._exact_a_tau_sparse(base_scale, overrides, 0.25)
            n400_leap_val = self._exact_a_tau_sparse(base_scale, overrides, p_chosen)
            curr_h_bits = self._approx_entropy_bits(base_scale, overrides)

            # Normalized semantic entropy shift DeltaH_sem in [0.15, 1.0]
            delta_h_sem = min(1.0, max(0.15, 0.28 + abs(prev_h_bits - curr_h_bits) / 5.5 + (0.22 if not in_vocab or self.unigram_counts[w_norm] <= 12 else 0.0)))

            if meter_lock_override is not None and math.isfinite(meter_lock_override):
                lock_clamped = min(0.98, max(0.22, float(meter_lock_override)))
                h_meter = max(0.02, -math.log(lock_clamped))
            else:
                h_meter = (
                    0.22
                    if len(spans) == 1
                    else min(0.95, max(0.06, 0.11 + 0.14 * abs(sylls[idx] - mean_syll) - (0.05 if sp["is_line_end"] else 0.0)))
                )
            meter_lock = math.exp(-LAMBDA_METER_DEFAULT * h_meter)
            prev_raw = spans[idx - 1]["raw"] if idx > 0 else None
            tail = _rhyme_tail(sp["raw"])
            rhyme_match = bool(sp["is_line_end"] and tail and rhyme_counts.get(tail, 0) >= 2)
            phi_voice = _phonetic_texture(sp["raw"], prev_raw, rhyme_match)

            # Evaluate Poetic Resonance R(w_t) (using Rust C ABI at canonical S*=6.8, Python formula for custom S*)
            if abs(s_star - S_STAR_DEFAULT) < 1e-9:
                r_val = self.rust.token_resonance(surprisal, h_meter, delta_h_sem, phi_voice)
            else:
                r_val = (
                    meter_lock
                    * (surprisal * math.exp(1.0 - surprisal / max(0.5, s_star)))
                    * delta_h_sem
                    * (1.0 + GAMMA_VOICE_DEFAULT * phi_voice)
                )
            r_100 = resonance_100(r_val, s_star=max(0.5, s_star), gamma=GAMMA_VOICE_DEFAULT)
            chill = is_chill_peak(
                r_val,
                h_meter,
                delta_h_sem,
                surprisal,
                s_star=max(0.5, s_star),
                resonance_threshold=3.6,
                max_h_meter=0.50,
                min_delta_h=0.35,
            )

            # 5-Node Advisory Cortical / Subcortical Prosodic Information-Theoretic Proxies
            is_rare_or_oov = (not in_vocab) or (self.unigram_counts.get(w_norm, 0) <= 3)
            stg_pct = min(100, round(meter_lock * 75.0 + phi_voice * 25.0))
            dorsal_pct = min(100, round((76.0 if is_rare_or_oov else (34.0 + sylls[idx] * 11.0)) + phi_voice * 20.0))
            n400_pct = min(100, round((min(12.5, surprisal) / 11.5) * 100.0))
            pfc_pct = min(100, round(delta_h_sem * 100.0))
            nacc_pct = min(100, round(min(99.0, 78.0 + r_100 * 0.22) if chill else (20.0 + r_100 * 0.72)))
            phase = "CRYSTALLIZE" if sp["is_line_end"] else "DIVERGE"

            delta_a_low = prev_a_low - a_low_curr
            crystallized = (prev_a_high == 0 and a_high_curr >= 1)
            crossover = bool(idx > 0 and delta_a_low > 0 and (crystallized or (sp["is_line_end"] and a_low_curr <= max(2, prev_a_low // 2))))
            g_cross = max(0, delta_a_low + (1 if a_high_curr >= 1 else 0))
            r_tau_val = (
                math.exp(-LAMBDA_METER_DEFAULT * h_meter)
                * (surprisal * math.exp(-surprisal / S_STAR_DEFAULT))
                * float(g_cross)
                * (1.0 + GAMMA_VOICE_DEFAULT * phi_voice)
            )

            if n400_leap_val == 0:
                leap_regime = "argmax_anchor"
            elif n400_leap_val <= 4:
                leap_regime = "conventional_bridge"
            elif n400_leap_val <= 50:
                leap_regime = "sweet_spot_poetic_turn"
            elif n400_leap_val <= 350:
                leap_regime = "mesoscopic_imagery"
            else:
                leap_regime = "deep_lexicon_leap"

            top_cands = self._top_candidates(base_scale, overrides, limit=10)
            higher_competitors = [
                {"word": cw, "prob": round(cp, 5)}
                for cw, cp in top_cands
                if cp > p_chosen and cw != w_norm
            ][:6]

            entry = {
                "index": idx,
                "word": sp["raw"],
                "norm": w_norm,
                "morph": decompose_subwords(sp["raw"]),
                "syllables": sylls[idx],
                "phase": phase,
                "rhyme_echo": rhyme_match,
                "line_idx": sp["line_idx"],
                "is_line_end": sp["is_line_end"],
                "in_corpus_vocab": in_vocab,
                "corpus_occurrences": int(self.unigram_counts.get(w_norm, 0)),
                "context": [w_prev2, w_prev1],
                "prob": round(p_chosen, 6),
                "surprisal_bits": round(surprisal, 3),
                "h_meter": round(h_meter, 3),
                "meter_lock": round(meter_lock, 3),
                "delta_h_sem": round(delta_h_sem, 3),
                "phi_voice": round(phi_voice, 3),
                "r_w": round(r_val, 4),
                "r_100": round(r_100, 2),
                "r_tau": round(r_tau_val, 3),
                "a_tau_0_02": a_low_curr,
                "a_tau_0_25": a_high_curr,
                "delta_a_low": delta_a_low,
                "n400_leap": n400_leap_val,
                "leap_regime": leap_regime,
                "chill_peak": chill,
                "fast_map_crossover": crossover,
                "cortical_proxies": {
                    "stg": stg_pct,
                    "dorsal": dorsal_pct,
                    "n400": n400_pct,
                    "pfc_dmn": pfc_pct,
                    "nacc": nacc_pct,
                },
                "top_competitors": higher_competitors,
                "top_context_predictions": [
                    {"word": cw, "prob": round(cp, 5)} for cw, cp in top_cands[:8]
                ],
            }
            word_xray.append(entry)
            if chill:
                chill_peaks.append({
                    "index": idx,
                    "word": sp["raw"],
                    "line": sp["line_idx"] + 1,
                    "surprisal_bits": entry["surprisal_bits"],
                    "r_100": entry["r_100"],
                    "n400_leap": n400_leap_val,
                })
            if crossover:
                crossovers.append(idx)

            prev_a_low = a_low_curr
            prev_a_high = a_high_curr
            prev_h_bits = curr_h_bits
            if sp["is_line_end"]:
                w_prev2, w_prev1 = w_norm, LINE_BREAK
            else:
                w_prev2, w_prev1 = w_prev1, w_norm

        # Group words into verbatim manuscript lines with line-level resonance
        words_by_line: dict[int, list[dict[str, Any]]] = defaultdict(list)
        for w_item in word_xray:
            words_by_line[w_item["line_idx"]].append(w_item)

        lines_out: list[dict[str, Any]] = []
        tail_clusters: dict[str, str] = {}
        next_cluster_ord = 65
        for li, raw_ln in enumerate(raw_lines):
            stripped = raw_ln.rstrip()
            lead_len = len(raw_ln) - len(raw_ln.lstrip(" \t\u2003\u2002\u00a0"))
            em_count = raw_ln[:lead_len].count("\u2003")
            space_equiv = em_count * 4 + (lead_len - em_count)
            lw = words_by_line.get(li, [])
            mean_lr = round(math.fsum(x["r_100"] for x in lw) / len(lw), 2) if lw else 0.0
            line_syls = sum(x["syllables"] for x in lw)
            rhyme_tag = ""
            if lw:
                rk = _rhyme_tail(lw[-1]["word"]) or "none"
                if rk not in tail_clusters:
                    tail_clusters[rk] = chr(min(90, next_cluster_ord))
                    next_cluster_ord += 1
                rhyme_tag = tail_clusters[rk]
            lines_out.append({
                "line_number": li + 1,
                "raw": stripped,
                "indent_cols": space_equiv,
                "syllables": line_syls,
                "rhyme_tag": rhyme_tag,
                "word_indices": [x["index"] for x in lw],
                "mean_r_100": mean_lr,
                "has_chill_peak": any(x["chill_peak"] for x in lw),
                "has_crossover": any(x["fast_map_crossover"] for x in lw),
            })

        r_mean_emp = math.fsum(w["r_w"] for w in word_xray) / len(word_xray)
        r_100_emp = resonance_100(r_mean_emp, s_star=S_STAR_DEFAULT, gamma=GAMMA_VOICE_DEFAULT)
        r_tau_emp = math.fsum(w["r_tau"] for w in word_xray)
        mean_surprisal = math.fsum(w["surprisal_bits"] for w in word_xray) / len(word_xray)

        regime_counts = Counter(w["leap_regime"] for w in word_xray)
        regime_pct = {
            k: round(100.0 * regime_counts.get(k, 0) / float(len(word_xray)), 2)
            for k in (
                "argmax_anchor",
                "conventional_bridge",
                "sweet_spot_poetic_turn",
                "mesoscopic_imagery",
                "deep_lexicon_leap",
            )
        }

        neighbors = (
            self.find_spectral_neighbors(text, top_k=8, exclude_poem_id=exclude_poem_id)
            if include_neighbors
            else {"closest": [], "farthest": []}
        )

        fingerprint_svg = self.render_fingerprint_svg(
            title=title,
            collection=collection,
            words=word_xray,
            lines=lines_out,
            r_100_mean=r_100_emp,
            u_k=uk_report["u_kloster_100"],
            s_star=s_star,
        )

        return {
            "empty": False,
            "backend": self.rust.backend_name,
            "elapsed_ms": round((time.perf_counter() - t_start) * 1000.0, 2),
            "empirical_telemetry": {
                "word_count": len(word_xray),
                "vocab_coverage_pct": round(
                    100.0 * sum(1 for w in word_xray if w["in_corpus_vocab"]) / float(len(word_xray)), 2
                ),
                "mean_empirical_surprisal_bits": round(mean_surprisal, 3),
                "goldilocks_target_bits": s_star,
                "empirical_r_mean": round(r_mean_emp, 4),
                "empirical_r_100": round(r_100_emp, 2),
                "empirical_r_tau_total": round(r_tau_emp, 2),
                "chill_peak_count": len(chill_peaks),
                "chill_peaks": chill_peaks[:24],
                "fast_map_crossover_count": len(crossovers),
                "fast_map_crossover_indices": crossovers,
                "empirical_n400_regime_pct": regime_pct,
            },
            "uniqueness": uk_report,
            "lines": lines_out,
            "words": word_xray,
            "neighbors": neighbors,
            "fingerprint_svg": fingerprint_svg,
            "constitutional": dict(CONSTITUTIONAL_INVARIANTS),
        }

    def render_fingerprint_svg(
        self,
        *,
        title: str,
        collection: str,
        words: Sequence[dict[str, Any]],
        lines: Sequence[dict[str, Any]],
        r_100_mean: float,
        u_k: float,
        s_star: float = S_STAR_DEFAULT,
    ) -> str:
        """Render 800x520 Radial Poetic Fingerprint SVG combining R_100 petals + syllable cadence vector."""
        cx, cy, base_r, max_r = 248.0, 268.0, 62.0, 176.0
        toks = list(words[:180]) if words else [{"r_100": 40.0, "chill_peak": False}]
        n = len(toks)
        petals: list[str] = []
        ring_pts: list[str] = []
        for i, tk in enumerate(toks):
            ang = -math.pi / 2.0 + (i / float(max(1, n))) * math.pi * 2.0
            rad = base_r + (min(100.0, max(0.0, float(tk["r_100"]))) / 100.0) * (max_r - base_r)
            x1 = cx + math.cos(ang) * base_r
            y1 = cy + math.sin(ang) * base_r
            x2 = cx + math.cos(ang) * rad
            y2 = cy + math.sin(ang) * rad
            ring_pts.append(f"{x2:.1f},{y2:.1f}")
            chill = bool(tk.get("chill_peak"))
            col = "#D63B72" if chill else "#D99B26"
            dot_col = "#D63B72" if chill else "#5DB8D8"
            sw = "2.2" if n <= 70 else "1.4"
            petals.append(
                f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'
            )
            petals.append(
                f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="{"4.0" if chill else "2.2"}" fill="{dot_col}"/>'
            )

        non_empty_lines = [ln for ln in lines if ln.get("syllables", 0) > 0][:11]
        bars: list[str] = []
        for j, ln in enumerate(non_empty_lines):
            by = 122 + j * 28
            syl = int(ln["syllables"])
            bw = min(225, syl * 13)
            rtag = _html_esc(ln.get("rhyme_tag", "A"))
            bars.append(f'<text x="480" y="{by + 12}" fill="#9A9585" font-size="11.5" font-family="monospace">L{ln["line_number"]} [{rtag}]</text>')
            bars.append(f'<rect x="544" y="{by}" width="{bw}" height="14" rx="3.5" fill="#2E6E86" stroke="#5DB8D8" stroke-width="1"/>')
            bars.append(f'<text x="{552 + bw}" y="{by + 11.5}" fill="#ECE8DC" font-size="11.5" font-family="monospace">{syl} syl</text>')

        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 520" width="800" height="520" role="img" aria-label="Poetic Fingerprint SVG for {_html_esc(title)}">'
            '<rect width="800" height="520" rx="14" fill="#0C1015" stroke="#3E4E5E" stroke-width="2"/>'
            f'<text x="32" y="40" fill="#D99B26" font-size="12" font-family="monospace" letter-spacing="1.4">ACCESSIBLE-VOLUME POETIC RESONANCE GLYPH . S* = {s_star:.1f} BITS</text>'
            f'<text x="32" y="70" fill="#ECE8DC" font-size="21" font-family="Georgia, serif" font-weight="bold">{_html_esc(title[:52])}</text>'
            f'<circle cx="{cx}" cy="{cy}" r="{max_r}" fill="none" stroke="#212B36" stroke-width="1" stroke-dasharray="4,4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{(base_r + max_r) / 2.0}" fill="none" stroke="#212B36" stroke-width="1"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{base_r}" fill="#12171D" stroke="#5DB8D8" stroke-width="1.5"/>'
            f'<polygon points="{" ".join(ring_pts)}" fill="rgba(46,110,134,0.18)" stroke="#5DB8D8" stroke-width="1.2"/>'
            + "".join(petals)
            + f'<text x="{cx}" y="{cy - 5}" text-anchor="middle" fill="#D99B26" font-size="16" font-family="monospace" font-weight="bold">U_K={u_k:.1f}</text>'
            + f'<text x="{cx}" y="{cy + 14}" text-anchor="middle" fill="#5DB8D8" font-size="12" font-family="monospace">R_100={r_100_mean:.1f}</text>'
            + f'<text x="{cx}" y="{cy + 30}" text-anchor="middle" fill="#C8C2B0" font-size="10.5" font-family="monospace">{len(words)} words</text>'
            + '<text x="480" y="102" fill="#D99B26" font-size="12" font-family="monospace">SYLLABLE &amp; RHYME CADENCE VECTOR</text>'
            + "".join(bars)
            + f'<text x="32" y="492" fill="#9A9585" font-size="12" font-family="monospace">{_html_esc(collection[:54])} . {len(lines)} lines . {len(words)} words</text>'
            + "</svg>"
        )

    def compile_zero_js_chapbook(
        self,
        *,
        title: str,
        collection: str,
        epigraph: str,
        body: str,
    ) -> dict[str, Any]:
        """Compile standalone Zero-JS printable Daily Chapbook HTML folio with Poetic Fingerprint SVG."""
        xray = self.xray_text(body, include_neighbors=False, title=title, collection=collection)
        svg = xray.get("fingerprint_svg", "")
        emp = xray.get("empirical_telemetry", {})
        uk = xray.get("uniqueness", {})
        lines_html = []
        for ln in body.splitlines():
            if ln.strip():
                lead = len(ln) - len(ln.lstrip(" \t\u2003\u2002\u00a0"))
                em_c = ln[:lead].count("\u2003")
                pad_rem = round((em_c * 1.4 + (lead - em_c) * 0.45), 2)
                style = f' style="padding-left:{pad_rem}rem;"' if pad_rem > 0 else ""
                lines_html.append(f'<p class="verse-line"{style}>{_html_esc(ln.strip())}</p>')
            else:
                lines_html.append('<div class="stanza-gap"></div>')

        html = (
            "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
            "  <meta charset=\"utf-8\">\n"
            "  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n"
            f"  <title>{_html_esc(title)} | {_html_esc(collection)}</title>\n"
            "  <style>\n"
            "    body { margin: 0; padding: 2.4rem 1.25rem; background: #F4F1E8; color: #14171A; font-family: 'Iowan Old Style', 'Palatino Linotype', Georgia, serif; line-height: 1.72; }\n"
            "    .folio { max-width: 700px; margin: 0 auto; background: #FAF8F2; border: 1px solid #C9C1AE; border-radius: 12px; padding: 2.4rem 2.2rem; box-shadow: 0 10px 28px rgba(14,16,18,0.07); }\n"
            "    .kicker { font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.09em; color: #9E6806; }\n"
            "    h1 { margin: 0.35rem 0 0.5rem; font-size: 1.85rem; line-height: 1.22; color: #0E1012; }\n"
            "    .epigraph { font-style: italic; color: #4B525A; border-left: 2px solid #9E6806; padding-left: 0.8rem; margin: 0.75rem 0 1.5rem; font-size: 0.96rem; }\n"
            "    .verse-line { margin: 0.16rem 0; font-size: 1.08rem; }\n"
            "    .stanza-gap { height: 0.9rem; }\n"
            "    .glyph-wrap { margin: 1.8rem 0 1.2rem; }\n"
            "    .glyph-wrap svg { width: 100%; height: auto; border-radius: 10px; display: block; }\n"
            "    .colophon { margin-top: 1.5rem; padding-top: 0.9rem; border-top: 1px solid #D6CFC0; font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 0.74rem; color: #555E67; }\n"
            "    @media print { body { background: #FFFFFF; padding: 0; } .folio { box-shadow: none; border: none; } }\n"
            "  </style>\n</head>\n<body>\n  <article class=\"folio\">\n"
            f"    <div class=\"kicker\">{_html_esc(collection)} . Zero-JS Archival Chapbook Folio</div>\n"
            f"    <h1>{_html_esc(title)}</h1>\n"
            + (f"    <div class=\"epigraph\">{_html_esc(epigraph)}</div>\n" if epigraph.strip() else "")
            + "    <section class=\"poem-body\">\n      " + "\n      ".join(lines_html) + "\n    </section>\n"
            + f"    <div class=\"glyph-wrap\">{svg}</div>\n"
            + "    <footer class=\"colophon\">"
            + f"Nicholas Michael Kloster . U_K(W) = {uk.get('u_kloster_100', 0.0):.2f}/100 . "
            + f"Empirical R_100 = {emp.get('empirical_r_100', 0.0):.2f}/100 . "
            + f"Chill Peaks = {emp.get('chill_peak_count', 0)} . "
            + f"Words = {emp.get('word_count', 0)} . Zero JavaScript runtime."
            + "</footer>\n  </article>\n</body>\n</html>\n"
        )
        return {"title": title, "collection": collection, "html": html, "fingerprint_svg": svg}

    def xray_poem(
        self,
        global_index: int,
        *,
        s_star: float = S_STAR_DEFAULT,
        meter_lock_override: float | None = None,
    ) -> dict[str, Any]:
        if global_index not in self.poem_by_id:
            raise KeyError(f"Poem global_index {global_index} out of range 1..{len(self.poems)}")
        rec = self.poem_by_id[global_index]
        p_title = rec["title_or_first_line"] or f"{rec['book_roman']} #{rec['poem_number']}"
        xray = self.xray_text(
            rec["body"],
            leave_one_out=True,
            include_neighbors=True,
            exclude_poem_id=global_index,
            s_star=s_star,
            meter_lock_override=meter_lock_override,
            title=f"#{rec['poem_number']} {p_title}",
            collection=f"{rec['book_roman']}: {rec['book_title']}",
        )
        xray["poem"] = {
            "global_index": rec["global_index"],
            "book_number": rec["book_number"],
            "book_roman": rec["book_roman"],
            "book_title": rec["book_title"],
            "poem_number": rec["poem_number"],
            "title_or_first_line": rec["title_or_first_line"],
            "timestamp": rec["timestamp"],
            "path": rec["path"],
            "sha256": rec["sha256"],
        }
        return xray

    def find_spectral_neighbors(
        self,
        text: str,
        *,
        top_k: int = 8,
        exclude_poem_id: int | None = None,
    ) -> dict[str, Any]:
        """Exact Kloster Optimal-Transport Spectral Distance D_K(p_query, p_poem) over all 1,136 poems."""
        spans = tokenize_with_spans(text)
        if not spans:
            return {"closest": [], "farthest": []}
        q_counts = Counter(t["norm"] for t in spans)
        t_q = float(len(spans))
        p_q = sorted(c / t_q for c in q_counts.values())
        q_content = {w for w in q_counts if len(w) >= 4}

        scored: list[tuple[float, dict[str, Any], list[str]]] = []
        for rec in self.poems:
            if exclude_poem_id is not None and rec["global_index"] == exclude_poem_id:
                continue
            if rec["word_count"] < 12:
                continue
            d_k = exact_kloster_wasserstein_distance(p_q, rec["_sorted_probs"])
            shared = sorted(
                q_content & {w for w in rec["_word_counts"] if len(w) >= 4},
                key=lambda w: -self.unigram_counts.get(w, 0),
            )
            # Prefer rarer shared imagery words first
            shared_rare = list(reversed(shared))[:5]
            scored.append((d_k, rec, shared_rare))

        scored.sort(key=lambda item: (item[0], item[1]["global_index"]))
        closest = [
            {
                "global_index": r["global_index"],
                "book_roman": r["book_roman"],
                "book_title": r["book_title"],
                "poem_number": r["poem_number"],
                "title_or_first_line": r["title_or_first_line"],
                "word_count": r["word_count"],
                "u_kloster_100": r["u_kloster_100"],
                "resonance_r_mean_100": r["resonance_r_mean_100"],
                "d_k": round(d_val, 5),
                "shared_motifs": motifs,
            }
            for d_val, r, motifs in scored[:top_k]
        ]
        farthest = [
            {
                "global_index": r["global_index"],
                "book_roman": r["book_roman"],
                "book_title": r["book_title"],
                "poem_number": r["poem_number"],
                "title_or_first_line": r["title_or_first_line"],
                "word_count": r["word_count"],
                "u_kloster_100": r["u_kloster_100"],
                "resonance_r_mean_100": r["resonance_r_mean_100"],
                "d_k": round(d_val, 5),
            }
            for d_val, r, _ in reversed(scored[-5:])
        ]
        return {"closest": closest, "farthest": farthest}

    def solve_live_bandpass(
        self,
        context_text: str,
        *,
        alpha: float = 1.75,
        lam: float = 0.35,
        tau_max: float = 0.18,
        candidate_pool: int = 32,
        synthesize_steps: int = 6,
    ) -> dict[str, Any]:
        """Solve Capped-Tsallis Bandpass KKT variational policy p*(x) via native Rust C ABI
        over the corpus transition field, and trace a Diverge -> Crystallize continuation.
        """
        spans = tokenize_with_spans(context_text)
        if not spans:
            w_prev2, w_prev1 = BOS, BOS
        elif len(spans) == 1:
            w_prev2 = BOS
            w_prev1 = LINE_BREAK if spans[-1]["is_line_end"] and context_text.endswith("\n") else spans[-1]["norm"]
        else:
            if context_text.endswith("\n"):
                w_prev2, w_prev1 = spans[-1]["norm"], LINE_BREAK
            else:
                w_prev2, w_prev1 = spans[-2]["norm"], spans[-1]["norm"]

        base_scale, overrides = self._context_params(w_prev2, w_prev1)
        pool_n = max(8, min(64, int(candidate_pool)))
        top_cands = self._top_candidates(base_scale, overrides, limit=pool_n)

        # Normalize raw empirical top-pool probabilities and form quality utility Q(w)
        raw_sum = math.fsum(p for _, p in top_cands) or 1.0
        raw_probs = [p / raw_sum for _, p in top_cands]
        prev_word = spans[-1]["raw"] if spans else None

        q_scores: list[float] = []
        for (w, p_emp) in top_cands:
            s_bits = -math.log2(max(p_emp, 1e-12))
            # Goldilocks poetic utility combines log-likelihood coherence with S* = 6.8 resonance + phonetic texture
            g_bonus = (s_bits / S_STAR_DEFAULT) * math.exp(1.0 - s_bits / S_STAR_DEFAULT)
            pv = _phonetic_texture(w, prev_word, False)
            q_val = 0.55 * math.log(max(p_emp, 1e-12)) + 1.35 * g_bonus + 0.45 * pv
            q_scores.append(q_val)

        kkt = self.rust.solve_bandpass(q_scores, alpha=alpha, lam=lam, tau_max=tau_max)
        p_star = kkt["probs"]

        # Unbounded Shannon Softmax baseline over the exact same Q(w) utilities to contrast tail leak
        q_max = max(q_scores)
        soft_ex = [math.exp((qv - q_max) / max(0.05, float(lam))) for qv in q_scores]
        soft_sum = math.fsum(soft_ex) or 1.0
        p_softmax = [ev / soft_sum for ev in soft_ex]
        mu_star = float(kkt["mu_star"])
        softmax_tail_leak = math.fsum(ps for qv, ps in zip(q_scores, p_softmax) if qv <= mu_star)

        candidates_out = []
        for i, (w, p_emp) in enumerate(top_cands):
            s_bits = -math.log2(max(p_emp, 1e-12))
            ps = p_star[i]
            capped = abs(ps - kkt["tau_max"]) <= 1e-9
            pruned = ps <= 1e-12
            candidates_out.append({
                "rank": i + 1,
                "word": w,
                "empirical_prob": round(p_emp, 5),
                "empirical_pool_share": round(raw_probs[i], 4),
                "surprisal_bits": round(s_bits, 2),
                "q_utility": round(q_scores[i], 4),
                "p_star": round(ps, 5),
                "p_softmax": round(p_softmax[i], 5),
                "status": "cliche_capped" if capped else ("tail_pruned" if pruned else "bandpass_active"),
            })

        # Deterministic closed-loop Diverge -> Crystallize trajectory continuation grounded in the 16 books
        traj_tokens: list[dict[str, Any]] = []
        c2, c1 = w_prev2, w_prev1
        used_recent = {sp["norm"] for sp in spans[-6:]}
        steps_n = max(0, min(14, int(synthesize_steps)))
        for step_idx in range(steps_n):
            is_cryst = step_idx >= max(1, steps_n - 2)
            step_tau = 0.85 if is_cryst else min(tau_max, 0.22)
            step_lam = max(0.10, 0.45 * lam) if is_cryst else lam
            bs, ov = self._context_params(c2, c1)
            cands = self._top_candidates(bs, ov, limit=24)
            if not cands:
                break
            qs = []
            for cw, cp in cands:
                sb = -math.log2(max(cp, 1e-12))
                gb = (sb / S_STAR_DEFAULT) * math.exp(1.0 - sb / S_STAR_DEFAULT)
                rep_pen = -1.25 if cw in used_recent and len(cw) > 3 else 0.0
                qs.append(0.60 * math.log(max(cp, 1e-12)) + (0.65 if is_cryst else 1.45) * gb + rep_pen)
            sol_s = self.rust.solve_bandpass(qs, alpha=alpha, lam=step_lam, tau_max=step_tau)
            # Pick deterministic highest bandpass-active non-cliche word during Diverge, argmax p* during Crystallize
            best_i = 0
            if is_cryst:
                best_i = max(range(len(cands)), key=lambda idx: (sol_s["probs"][idx], qs[idx]))
            else:
                # Choose highest utility among interior/active support avoiding single-token cliche monopoly
                interior = [
                    idx for idx in range(len(cands))
                    if sol_s["probs"][idx] > 0.0 and cands[idx][0] not in used_recent
                ]
                pool_idx = interior if interior else list(range(len(cands)))
                # Deterministic hash-seeded selection across top bandpass support for reproducible variety
                seed_h = hashlib.sha256(f"{c2}:{c1}:{step_idx}:{alpha:.2f}:{tau_max:.2f}".encode("utf-8")).digest()[0]
                top_active = pool_idx[: min(5, len(pool_idx))]
                best_i = top_active[seed_h % len(top_active)]

            chosen_w, chosen_cp = cands[best_i]
            used_recent.add(chosen_w)
            traj_tokens.append({
                "step": step_idx + 1,
                "phase": "Crystallize" if is_cryst else "Diverge",
                "word": chosen_w,
                "p_star": round(sol_s["probs"][best_i], 4),
                "empirical_prob": round(chosen_cp, 5),
                "surprisal_bits": round(-math.log2(max(chosen_cp, 1e-12)), 2),
                "support_size": sol_s["support_size"],
            })
            c2, c1 = c1, chosen_w

        return {
            "context": [w_prev2, w_prev1],
            "kkt_solution": {
                "backend": kkt["backend"],
                "alpha": kkt["alpha"],
                "lam": kkt["lam"],
                "tau_max": round(kkt["tau_max"], 4),
                "mu_star": round(kkt["mu_star"], 6),
                "kkt_residual": kkt["kkt_residual"],
                "tail_leak": kkt["tail_leak"],
                "softmax_tail_leak": round(softmax_tail_leak, 6),
                "support_size": kkt["support_size"],
                "capped_count": kkt["capped_count"],
            },
            "candidates": candidates_out,
            "trajectory_preview": {
                "words": [t["word"] for t in traj_tokens],
                "line": " ".join(t["word"] for t in traj_tokens),
                "steps": traj_tokens,
            },
            "constitutional": dict(CONSTITUTIONAL_INVARIANTS),
        }

    def compare_poems(self, id_a: int, id_b: int) -> dict[str, Any]:
        pa = self.poem_by_id[id_a]
        pb = self.poem_by_id[id_b]
        d_k = exact_kloster_wasserstein_distance(pa["_sorted_probs"], pb["_sorted_probs"])
        ca = {w for w in pa["_word_counts"] if len(w) >= 4}
        cb = {w for w in pb["_word_counts"] if len(w) >= 4}
        shared = sorted(ca & cb, key=lambda w: self.unigram_counts.get(w, 0))[:12]
        tau_grid = [0.005, 0.01, 0.02, 0.04, 0.08, 0.12, 0.16, 0.25]
        return {
            "poem_a": {k: pa[k] for k in ("global_index", "book_roman", "book_title", "poem_number", "title_or_first_line", "word_count", "u_kloster_100", "resonance_r_mean_100")},
            "poem_b": {k: pb[k] for k in ("global_index", "book_roman", "book_title", "poem_number", "title_or_first_line", "word_count", "u_kloster_100", "resonance_r_mean_100")},
            "d_kloster_spectral_distance": round(d_k, 6),
            "shared_imagery": shared,
            "distinct_vocab_pct": round(100.0 * (1.0 - len(ca & cb) / float(max(1, len(ca | cb)))), 2),
            "filtration_curve": [
                {
                    "tau": t,
                    "a_tau_a": accessible_volume(pa["_sorted_probs"], t),
                    "a_tau_b": accessible_volume(pb["_sorted_probs"], t),
                }
                for t in tau_grid
            ],
            "constitutional": dict(CONSTITUTIONAL_INVARIANTS),
        }

    def catalog(
        self,
        *,
        book: int | None = None,
        query: str = "",
        sort_by: str = "uk",
    ) -> dict[str, Any]:
        q_low = query.strip().lower()
        filtered = []
        for p in self.poems:
            if book is not None and p["book_number"] != book:
                continue
            if q_low:
                hay = f"{p['book_roman']} {p['book_title']} #{p['poem_number']} {p['title_or_first_line']} {p['timestamp']}".lower()
                if q_low not in hay and q_low not in p["body"].lower():
                    continue
            filtered.append({
                "global_index": p["global_index"],
                "book_number": p["book_number"],
                "book_roman": p["book_roman"],
                "book_title": p["book_title"],
                "poem_number": p["poem_number"],
                "title_or_first_line": p["title_or_first_line"],
                "timestamp": p["timestamp"],
                "word_count": p["word_count"],
                "u_kloster_100": p["u_kloster_100"],
                "resonance_r_mean_100": p["resonance_r_mean_100"],
                "chill_peak_count": p["chill_peak_count"],
                "fast_map_crossover_count": p["fast_map_crossover_count"],
                "indent_tiers": p["indent_tiers"],
            })

        if sort_by == "uk":
            filtered.sort(key=lambda x: (-x["u_kloster_100"], -x["word_count"], x["global_index"]))
        elif sort_by == "r100":
            filtered.sort(key=lambda x: (-x["resonance_r_mean_100"], -x["chill_peak_count"], x["global_index"]))
        elif sort_by == "chills":
            filtered.sort(key=lambda x: (-x["chill_peak_count"], -x["u_kloster_100"], x["global_index"]))
        elif sort_by == "words":
            filtered.sort(key=lambda x: (-x["word_count"], x["global_index"]))
        else:
            filtered.sort(key=lambda x: x["global_index"])

        return {
            "total_matches": len(filtered),
            "poems": filtered,
            "corpus_summary": self.precomputed["corpus_summary"] if self.precomputed else {},
            "books": self.precomputed["books"] if self.precomputed else [],
            "cross_book_dk_matrix": self.precomputed["cross_book_dk_matrix"] if self.precomputed else {},
        }
