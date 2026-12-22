# Mathematical Analysis: Poetic Resonance & Kloster Word Uniqueness (Books I-XVI)

This report applies the unified **Poetic Resonance (`R(w)`, `R_tau(w)`)** and **Kloster Word Uniqueness (`U_K(W)`)** framework directly across all 1,136 poems in *Collected Poems (Books I-XVI, 2010-2016)* by Nicholas Michael Kloster.

Every number below is computed deterministically at zero cloud tokens from the verbatim archival files in `collections/` (stripping only the leading markdown heading `## N` of each file) via `python3 -m analysis.poetry_math corpus`.

## 1. Governing Equations

1. **Kloster Accessible Volume & Bandpass Breadth (Theorem 11):**
   ```text
   A_tau(p) = |{x in X : p(x) > tau}| = sum_{x in X} 1[p(x) > tau]
   K_band(p; tau_min, tau_max) = int_{tau_min}^{tau_max} A_tau(p) d(tau)
   D_K(p, q) = int_0^1 |A_tau(p) - A_tau(q)| d(tau)
   ```
2. **Poetic Resonance `R(w)` & Accessible-Volume Functional `R_tau(w)` (`S* = 6.8` bits):**
   ```text
   R(w) = exp(-lambda * H_meter) * [S * exp(1 - S / S*)] * DeltaH_sem * (1 + gamma * Phi_voice)
   R_tau(w) = sum_t exp(-lambda * H_meter(t)) * (S_t * exp(-S_t / S*))
              * max(0, A_tau(p_{t-1}) - A_tau(p_t) + 1[A_{tau_high}(p_t) >= 1]) * (1 + gamma * Phi_voice(w_t))
   Leap(w_t) = A_{p_t(w_t)}(p_t)   (N400 Competitor Leap)
   ```
3. **Unified Word Uniqueness `U_K(W)` (`0..100`) with Theorem 13 U-Statistic Gate `C_meta(W)`:**
   ```text
   M2_hat^(U)(c; T) = sum_x c(x)(c(x) - 1) / (T * (T - 1)),    E[M2_hat^(U)] = M_2(p)
   U_K(W) = 100 * C_meta(W) * (0.30 * K_band_norm + 0.30 * G_N400_norm + 0.20 * X_arc_norm + 0.20 * Phi_voice_norm)
   ```

## 2. Corpus-Wide Empirical Summary (Books I-XVI)

| Metric | Measured Value |
|---|---:|
| Books Analyzed | 16 |
| Poems Analyzed | 1,136 |
| Analyzed Poem Body Words | 122,849 |
| Distinct Corpus Word Types | 10,651 |
| Confident-Sample Poems (Theorem 13 Gate) | 1,094 (96.3%) |
| Mean `U_K(W)` (All 1,136 Poems) | 66.14 / 100 |
| Mean `U_K(W)` (Confident-Sample Poems) | 67.25 / 100 |
| Mean Poetic Resonance `R_100(w)` | 26.34 / 100 |
| Cumulative Accessible-Volume Functional `R_tau` | 342,074.16 |
| Total Goldilocks Chill Peaks Detected | 25,317 |
| Total Fast-Map Crossovers Detected | 29,765 |
| N400 Sweet-Spot Poetic Turns (5..50 competitors) | 46.74% |
| N400 Conventional Bridges (1..4 competitors) | 51.86% |
| N400 Cliche / Echo Steps | 1.40% |
| Summary SHA-256 Digest | `a88691eb931989e4ec952480...` |

## 3. Book-by-Book Mathematical Profile

| Book | Collection | Poems | Words | Unique Types | Mean `U_K` | Mean `R_100` | Chill Peaks | Crossovers | `K_band` |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Book I | 2010-2012 Poetry Notebook | 106 | 15,197 | 3,108 | 69.91 | 27.78 | 3,752 | 2,709 | 0.3776 |
| Book II | Alley Sick Mut | 59 | 4,369 | 1,387 | 65.14 | 26.27 | 907 | 1,133 | 0.4186 |
| Book III | AMARANTHINE | 77 | 6,474 | 1,893 | 64.09 | 26.20 | 1,331 | 1,626 | 0.3915 |
| Book IV | Copper Wire | 27 | 1,621 | 795 | 63.21 | 25.84 | 332 | 470 | 0.4195 |
| Book V | Parking Lot Blues | 41 | 3,358 | 1,440 | 62.04 | 24.09 | 548 | 1,086 | 0.3607 |
| Book VI | In The Womb of a Tramp | 57 | 4,001 | 1,662 | 62.54 | 25.66 | 714 | 1,199 | 0.3379 |
| Book VII | Many Poems, Many Days, Mostly Nights | 60 | 6,390 | 1,918 | 65.69 | 26.72 | 1,390 | 1,389 | 0.3826 |
| Book VIII | Everything Is Singular (Beauty Is Singular) | 121 | 9,147 | 2,837 | 63.44 | 25.71 | 1,697 | 2,665 | 0.3271 |
| Book IX | Savio Bice & The Graphite Composition Notebook | 73 | 9,678 | 2,161 | 70.71 | 27.34 | 2,139 | 2,058 | 0.4028 |
| Book X | Statues and Insomia | 34 | 4,403 | 1,443 | 69.23 | 27.07 | 903 | 982 | 0.4102 |
| Book XI | Hamada Ziba | 35 | 3,390 | 1,224 | 66.04 | 27.17 | 664 | 781 | 0.4182 |
| Book XII | A voz na noite | 92 | 6,712 | 2,226 | 64.78 | 26.00 | 1,261 | 1,998 | 0.3330 |
| Book XIII | A yellow House | 99 | 5,767 | 1,992 | 63.04 | 25.52 | 1,080 | 1,825 | 0.3437 |
| Book XIV | The Savage and The Child | 105 | 6,585 | 2,260 | 63.23 | 25.48 | 1,150 | 2,368 | 0.3112 |
| Book XV | Sarajevo | 32 | 6,719 | 1,684 | 71.63 | 26.78 | 1,478 | 1,136 | 0.4317 |
| Book XVI | The Briefcase | 118 | 29,038 | 4,175 | 72.50 | 27.36 | 5,971 | 6,340 | 0.3853 |

## 4. Cross-Book Kloster Spectral Distance `D_K(Book_i, Book_j)`

Exact Optimal-Transport spectral distance `D_K(p, q) = int_0^1 |A_tau(p) - A_tau(q)| d(tau)` between each book's empirical word distribution reveals structural proximity across the 2010-2016 manuscripts.

### Closest Book Pairs (Smallest `D_K`)

| Book A | Book B | Exact `D_K` |
|---|---|---:|
| Book III (AMARANTHINE) | Book VII (Many Poems, Many Days, Mostly Nights) | 0.06331 |
| Book XII (A voz na noite) | Book XIV (The Savage and The Child) | 0.08791 |
| Book II (Alley Sick Mut) | Book X (Statues and Insomia) | 0.09675 |
| Book VII (Many Poems, Many Days, Mostly Nights) | Book XIII (A yellow House) | 0.12912 |
| Book III (AMARANTHINE) | Book XIII (A yellow House) | 0.13235 |

### Most Divergent Book Pairs (Largest `D_K`)

| Book A | Book B | Exact `D_K` |
|---|---|---:|
| Book IV (Copper Wire) | Book VIII (Everything Is Singular (Beauty Is Singular)) | 0.52314 |
| Book IV (Copper Wire) | Book XIV (The Savage and The Child) | 0.47836 |
| Book IV (Copper Wire) | Book XII (A voz na noite) | 0.46476 |
| Book I (2010-2012 Poetry Notebook) | Book IV (Copper Wire) | 0.46290 |
| Book IV (Copper Wire) | Book XVI (The Briefcase) | 0.45894 |

## 5. Highest-Scoring Confident-Sample Poems

### Top 10 by Unified Word Uniqueness `U_K(W)`

| Rank | Book | Poem | Opening / Title | Words | `U_K(W)` | `R_100` | Chill Peaks |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | Book I | [#53](collections/01-2010-2012-poetry-notebook/poems/053.md) | My Father never taught me to be a man. | 160 | 84.55 | 33.16 | 35 |
| 2 | Book XV | [#18](collections/15-sarajevo/poems/018.md) | To a poet. / Eulegy. | 195 | 80.82 | 28.66 | 52 |
| 3 | Book I | [#49](collections/01-2010-2012-poetry-notebook/poems/049.md) | The Night Sky is a very perculiar beauty, it's the over-[?all?] | 262 | 80.65 | 32.23 | 59 |
| 4 | Book I | [#44](collections/01-2010-2012-poetry-notebook/poems/044.md) | Dead Pioneers, | 187 | 80.45 | 32.84 | 55 |
| 5 | Book XVI | [#92](collections/16-the-briefcase/poems/092.md) | what will you do | 392 | 80.28 | 30.96 | 94 |
| 6 | Book XV | [#9](collections/15-sarajevo/poems/009.md) | solitude | 190 | 80.00 | 30.93 | 51 |
| 7 | Book I | [#62](collections/01-2010-2012-poetry-notebook/poems/062.md) | Here there is nothing, Just crude mornings. The nights kissing a... | 395 | 79.88 | 32.34 | 111 |
| 8 | Book I | [#73](collections/01-2010-2012-poetry-notebook/poems/073.md) | The storm began very early. The night was quiet. The dark | 407 | 79.70 | 28.39 | 108 |
| 9 | Book IX | [#23](collections/09-savio-bice-and-the-graphite-composition-notebook/poems/023.md) | Why do I write, | 256 | 79.48 | 35.05 | 71 |
| 10 | Book I | [#58](collections/01-2010-2012-poetry-notebook/poems/058.md) | For an old man, he had very smooth wrinkles on his face, | 294 | 79.32 | 29.42 | 75 |

### Top 10 by Poetic Resonance `R_100(w)`

| Rank | Book | Poem | Opening / Title | Words | `R_100` | `U_K(W)` | Chill Peaks |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | Book IX | [#3](collections/09-savio-bice-and-the-graphite-composition-notebook/poems/003.md) | [?]gold, | 49 | 39.16 | 67.72 | 14 |
| 2 | Book VIII | [#32](collections/08-everything-is-singular/poems/032.md) | Cicada disorganized, | 20 | 37.73 | 72.57 | 6 |
| 3 | Book VIII | [#30](collections/08-everything-is-singular/poems/030.md) | [?]ing, | 30 | 37.02 | 76.75 | 9 |
| 4 | Book III | [#15](collections/03-amaranthine/poems/015.md) | French night, | 89 | 36.37 | 67.61 | 22 |
| 5 | Book XI | [#34](collections/11-hamada-ziba/poems/034.md) | Solitude, | 39 | 36.07 | 73.24 | 7 |
| 6 | Book VIII | [#1](collections/08-everything-is-singular/poems/001.md) | April, | 23 | 35.91 | 76.16 | 10 |
| 7 | Book XIII | [#56](collections/13-a-yellow-house/poems/056.md) | Woman Behind | 31 | 35.68 | 76.85 | 10 |
| 8 | Book XIII | [#29](collections/13-a-yellow-house/poems/029.md) | Birds | 39 | 35.46 | 75.37 | 13 |
| 9 | Book I | [#35](collections/01-2010-2012-poetry-notebook/poems/035.md) | I find a girls scent, | 111 | 35.15 | 72.17 | 33 |
| 10 | Book IX | [#23](collections/09-savio-bice-and-the-graphite-composition-notebook/poems/023.md) | Why do I write, | 256 | 35.05 | 79.48 | 71 |

## 6. Reproducibility & Verification

```bash
# Recompute all 1,136 poems and regenerate JSON + Markdown telemetry
python3 -m analysis.poetry_math corpus --write

# Verify closed-form symbolic identities via SymPy
python3 -m analysis.poetry_math prove --json

# Run Python unit tests and Rust parity suite
pytest analysis/tests/test_poetry_math.py -v
cargo test --manifest-path analysis/rust/Cargo.toml
```

Complete per-poem records and the full 16x16 `D_K` distance matrix live in [`metadata/mathematical_analysis.json`](metadata/mathematical_analysis.json), and the standalone interactive calculator and corpus explorer lives in [`analysis/web/poetry-math-studio.html`](analysis/web/poetry-math-studio.html).
