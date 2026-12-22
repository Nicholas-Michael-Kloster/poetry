# Pre-Selection Lexical Geometry and Prosody in Poetry

**Thresholded superlevel probability counts, constrained Tsallis allocation, prosodic scoring, and optimal-transport stylometry across sixteen unedited poetry notebooks (`2010-2016`), implemented in Python and Rust.**

[Overview](#overview) · [Method](#method) · [Worked Example](#worked-example) · [Results](#results) · [Quickstart](#quickstart) · [Interface](#interface) · [Corpus](#corpus)

## Overview

At every word position, a conditional language model assigns probabilities across a finite vocabulary $V$. Standard text analysis discards that pre-selection distribution once a single token is observed, leaving static word counts and frequencies without the competing candidates bypassed at each step. Runtime Shannon entropy, $H(p) = -\sum_{x \in V} p(x)\log p(x)$, aggregates over the entire vocabulary with a logarithmic kernel that diverges as $p(x) \to 0$, allowing low-probability tail mass to dominate uncertainty measurements.

This project applies **Accessible Volume**, $A_\tau(p) = \sum_{x \in V} \mathbf{1}[p(x) > \tau]$, together with four related operators to reconstruct and evaluate pre-selection word choice in verse:

* **Computational Linguistics and Stylometry:** Quantifies conditional candidate breadth, rank exceedance, length-calibrated lexical diversity ($U_K$), and rank-frequency spectral distance ($D_K$) across dated first-draft manuscripts prior to editorial smoothing.
* **Language-Model Decoding:** Replaces unbounded softmax temperature and top-$p$ truncation with a Capped-Tsallis Karush-Kuhn-Tucker (KKT) allocation $p^*(x)$ that assigns exact zero mass below the dual threshold $\mu_t^*$ (`0.00%` tail mass) and caps dominant tokens at $\tau_{\max}$.
* **Prosodic and Drafting Analysis:** Evaluates any manuscript or user-supplied draft word by word against the corpus lexicon, combining conditional surprisal with syllable-level meter entropy, local entropy shifts, and phonetic ratios.

## Method

All operators act on discrete probability distributions $p \in \Delta^{|V|-1}$ estimated from the corpus via interpolated Witten-Bell and Kneser-Ney trigram smoothing (`10,651` word types, `8,110` bigram contexts, `44,730` trigram contexts).

| Operator | Formulation | Definition |
|:---|:---|:---|
| **Accessible Volume** ($A_\tau$) | $A_\tau(p) = \sum_{x \in V} \mathbf{1}[p(x) > \tau]$ | Count of candidate tokens strictly exceeding probability threshold $\tau$; bounded above by $\lceil 1/\tau \rceil - 1$. Integrated across $[\tau_{\min}, \tau_{\max}]$ to obtain bandpass breadth $K_{\text{band}}(p)$. |
| **Rank Exceedance** ($L_t$) | $L_t = A_{p_t(w_t)}(p_t) = \lvert\{x \in V : p_t(x) > p_t(w_t)\}\rvert$ | Integer count of vocabulary items strictly more probable than the observed token $w_t$ (`0`: top-rank token; `1-4`: high-frequency bridge; `5-50`: intermediate rank; `>50`: low-probability lexical selection). |
| **Constrained Tsallis Policy** ($p^*$) | $p_t^*(x) = \operatorname{clip}\!\left(\left[\frac{(\alpha-1)(Q_t(x)-\mu_t^*)}{\alpha\lambda_t}\right]_+^{\frac{1}{\alpha-1}}, 0, \tau_{\max}\right)$ | Solution to the Capped-Tsallis KKT objective over utilities $Q_t(x)$ subject to $0 \le p(x) \le \tau_{\max}$ and $\sum_x p(x) = 1$. Sets $p_t^*(x) = 0$ for $Q_t(x) \le \mu_t^*$. |
| **Joint Surprisal-Prosody Score** ($R$) | $R(w_t) = e^{-\lambda H_{\text{meter}}}\!\left[S_t\,e^{1-S_t/S^*}\right]\Delta H_{\text{sem}}(1+\gamma\Phi_{\text{voice}})$ | Multiplicative token score coupling surprisal $S_t = -\log_2 p_t(w_t)$ (unimodal peak at $S^* = 6.8$ bits), syllable meter entropy $H_{\text{meter}}$, entropy shift $\Delta H_{\text{sem}}$, and phonetic feature ratio $\Phi_{\text{voice}}$. |
| **Composite Diversity Index** ($U_K$) | $U_K(W) = 100\,C_{\text{meta}}(W)\bigl(0.30\tilde{K}_{\text{band}} + 0.30\tilde{G}_L + 0.20\tilde{X}_\tau + 0.20\tilde{\Phi}_{\text{voice}}\bigr)$ | Weighted `0-100` document index combining bandpass breadth, surprisal-rank balance, half-split progression, and cadence features, multiplied by finite-sample U-statistic confidence factor $C_{\text{meta}}(W)$. |
| **Spectral Distance** ($D_K$) | $D_K(p,q) = \int_0^1 \lvert A_\tau(p) - A_\tau(q)\rvert\,d\tau$ | Exact $L^1$ optimal-transport distance between sorted rank-frequency superlevel curves (`0` indicates identical distributions). |

A companion two-threshold functional, $R_\tau(w)$, records **two-threshold transitions** at steps where lower-threshold breadth narrows ($\Delta A_{0.02} > 0$) while an upper-threshold candidate emerges ($A_{0.25} \ge 1$). In the interactive interface, optional spoken input uses a zero-dependency Rust implementation of the YIN cumulative mean normalized difference function to estimate fundamental frequency $F_0$ and inter-onset meter entropy $H_{\text{meter}}$.

## Worked Example

From [Book I, Entry 53](collections/01-2010-2012-poetry-notebook/poems/053.md):

> *My Father never taught me to be a man.*  
> *&nbsp;&nbsp;Maybe he forgot. Maybe he forgot .*  
> *So I **learned** my own way.*

At token `18` of `160` (**`learned`**, preceded by `So I`), evaluating the leave-one-out trigram model across all `10,651` word types yields:

1. **Conditional distribution ($p_t$):** Top candidates are `am` (`4.68%`), `can` (`4.45%`), `lay` (`2.56%`), `sit` (`2.29%`), `will` (`2.02%`), and `could` (`1.75%`).
2. **Accessible Volume and Rank Exceedance:** Five candidates clear $\tau = 0.02$ ($A_{0.02} = 5$) and none clear $\tau = 0.25$ ($A_{0.25} = 0$). The observed token **`learned`** carries $p_t = 0.073\%$ ($10.42$ bits of surprisal) and rank exceedance $L_{18} = 151$.
3. **Constrained allocation ($p_t^*$):** At $\alpha = 1.75$, $\lambda = 0.36$, and $\tau_{\max} = 0.20$ (Fig. 3), dual bisection converges to $\mu_t^* = -0.8328$ (KKT residual $6.94 \times 10^{-18}$), retaining `8` support tokens, capping the top `4` candidates at `20.0%`, and eliminating all tail mass (`0.00%` vs. `22.3%` under softmax).
4. **Joint score ($R_{100}$):** Combining $S_{18} = 10.42$ bits with meter regularity `0.808` and phonetic texture `0.407` yields token score $R_{100} = 51.03$ (document mean: `32.17` trigram; `33.16` standalone unigram).
5. **Document index and nearest neighbor:** Across all `160` tokens, Entry `53` records `44` local score peaks, $U_K = 84.55 / 100$ ($C_{\text{meta}} = 0.93$), and smallest pairwise distance to Book XV [Entry 23](collections/15-sarajevo/poems/023.md) (*"Sundaybest"*, $D_K = 0.20967$).

## Results

Aggregate metrics across `16` notebooks (`1,136` texts, `122,849` regex-tokenized lexical words, `10,651` unique word types) appear in [`MATHEMATICAL_ANALYSIS.md`](MATHEMATICAL_ANALYSIS.md):

1. **Rank-exceedance distribution (`122,849` lexical tokens):** `46.74%` of token transitions occupy the intermediate rank band ($5 \le L_t \le 50$), `51.86%` occupy the high-frequency bridge band ($1 \le L_t \le 4$), and `1.40%` select the top-rank token ($L_t = 0$).
2. **Sample-calibrated diversity ($U_K$):** Mean $U_K$ is `66.14 / 100` across all `1,136` entries and `67.25 / 100` across the `1,094` entries (`96.3%`) meeting the unbiased $M_2$ U-statistic sample-length threshold. Highest entry: Book I [Entry 53](collections/01-2010-2012-poetry-notebook/poems/053.md) ($U_K = 84.55 / 100$).
3. **Chronology-blind spectral clustering ($D_K$):** Without date labels, $D_K$ places contemporaneous `2012-2013` notebooks *AMARANTHINE* (Book III) and *Many Poems, Many Days, Mostly Nights* (Book VII) closest ($D_K = 0.06331$), and separates *Copper Wire* (Book IV, `27` entries) farthest from *Everything Is Singular* (Book VIII, `121` entries, $D_K = 0.52314$).

## Quickstart

Requires **Python 3.10+** with zero third-party runtime dependencies. `./poetry-engine` compiles the optional native Rust library (`analysis/rust/`) when `cargo` is present and falls back to standard-library Python otherwise.

```bash
git clone https://github.com/Nicholas-Michael-Kloster/poetry.git && cd poetry

# Launch the local 4-tab web interface at http://127.0.0.1:8790/
./poetry-engine --open

# Inspect token-level conditional probabilities on Book I, Entry 53
./poetry-engine xray --poem-id 53

# Compare Capped-Tsallis KKT allocation p*(x) against softmax on a prefix
./poetry-engine bandpass --text "My Father never taught me to be a"

# Score a file, compute D_K between two notebooks, or export printable HTML
./poetry-engine score --file collections/01-2010-2012-poetry-notebook/poems/053.md
./poetry-engine compare collections/03-amaranthine/README.md collections/07-many-poems-many-days-mostly-nights/README.md
./poetry-engine chapbook --poem-id 53 --out entry53.html
```

Output from `./poetry-engine xray --poem-id 53`:

```text
=== Book I #53 My Father never taught me to be a man. [rust-cdylib (release) | 238.4 ms] ===
U_K(W)=84.55/100 | Empirical R_100=32.17/100 | Mean Surprisal=6.99b (S*=6.8) | Chill Peaks=44 | Crossovers=31
  Spectral Twin: Book XV #23 "Sundaybest" (D_K=0.20967, U_K=76.58)
```

* **Static browser calculator (no server):** [`analysis/web/poetry-math-studio.html`](analysis/web/poetry-math-studio.html)
* **Primary texts:** [`collections/`](collections/) or [`Collected_Poems_Books_I-XVI.md`](Collected_Poems_Books_I-XVI.md)

## Interface

`./poetry-engine --open` serves a four-tab local HTTP interface at `http://127.0.0.1:8790/`. Historical UI tab labels are shown as captured in the screenshots; all underlying metrics correspond to the definitions in [Method](#method).

![Token probability inspector for Book I, Entry 53](assets/screenshots/01-live-xray-word-simplex.png)

> **Fig. 1 | Token-level conditional distribution inspector (Tab 1, upper panel).** Selecting token `18` (`learned`) in Book I, Entry `53` displays its leave-one-out trigram probability (`0.073%`), higher-probability competitors, rank exceedance ($L_{18} = 151$), and token score ($R_{100} = 51.03$) alongside poem-wide $R_{100}$ and $A_{0.02}$ traces.

![Composite diversity decomposition and nearest neighbors by D_K](assets/screenshots/02-uk-pillars-braille-twins.png)

> **Fig. 2 | Composite diversity decomposition and nearest neighbors (Tab 1, lower panel).** Weighted components of $U_K(W)$ ($K_{\text{band}}$, surprisal-rank alignment, half-split shift, and cadence) displayed next to a `2x4` Braille filtration glyph and nearest corpus entries ranked by $D_K$.

![Constrained Tsallis KKT allocation vs softmax tail mass](assets/screenshots/03-bandpass-kkt-variational-lab.png)

> **Fig. 3 | Constrained KKT allocation versus softmax (Tab 2).** On context `[so, i]` ($\alpha = 1.75$, $\lambda = 0.36$, $\tau_{\max} = 0.20$), $p^*(x)$ (gold) assigns zero mass to tail tokens (`0.00%` vs. `22.3%` under softmax, teal) and clips the top `4` candidates at `20.0%` ($\mu_t^* = -0.8328$, KKT residual $6.94 \times 10^{-18}$).

![Custom text scoring, radial line-cadence plot, and printable HTML export](assets/screenshots/04-chapbook-fingerprint-vellum.png)

> **Fig. 4 | Custom text evaluation and printable HTML export (Tab 3).** Evaluates user-supplied text against the `10,651`-word corpus lexicon, generates a radial SVG summary of per-line syllable and rhyme counts, and exports a standalone zero-JavaScript HTML file.

![Sixteen-notebook summary table and pairwise D_K distance matrix](assets/screenshots/05-books-observatory-dk-heatmap.png)

> **Fig. 5 | Cross-collection metrics and pairwise spectral distance matrix (Tab 4).** Summary statistics for all `16` notebooks (`122,849` scored lexical tokens) paired with the `16x16` symmetric $D_K$ heatmap.

## Repository Structure

```text
poetry/
├── poetry-engine                    # CLI and local web interface launcher
├── pyproject.toml                   # Package metadata (zero runtime dependencies)
├── MATHEMATICAL_ANALYSIS.md         # Full notebook tables, rankings, and D_K pairs
├── Collected_Poems_Books_I-XVI.md   # Unified single-file text edition
├── collections/                     # Sixteen numbered notebook directories (poems/*.md)
├── analysis/                        # Python and Rust implementation, web UI, and tests
├── metadata/                        # SHA-256 file manifest and precomputed JSON output
└── assets/screenshots/              # Interface figures (Fig. 1-5)
```

## Corpus

Sixteen handwritten notebooks and Smith Corona typewritten manuscripts transcribed verbatim (`2010-2016`), preserving original spellings, spacing, timestamps, `[?]` illegible-word markers, and line indentations. `Manuscript Words` counts whitespace-delimited tokens in [`metadata/index.json`](metadata/index.json) (`120,996` total), corresponding to `122,849` regex-tokenized lexical words in [`MATHEMATICAL_ANALYSIS.md`](MATHEMATICAL_ANALYSIS.md).

| Book | Title | Date Range | Entries | Manuscript Words | $U_K$ | $R_{100}$ | Directory |
|---|---|---|---:|---:|---:|---:|---|
| Book I | 2010-2012 Poetry Notebook | Dec 31, 2010 - Jun 6, 2012 | 106 | 15,124 | 69.91 | 27.78 | [`collections/01-2010-2012-poetry-notebook/`](collections/01-2010-2012-poetry-notebook/) |
| Book II | Alley Sick Mut | Dec 2 - Dec 23, 2012 | 59 | 4,299 | 65.14 | 26.27 | [`collections/02-alley-sick-mut/`](collections/02-alley-sick-mut/) |
| Book III | AMARANTHINE | Dec 23, 2012 - Feb 23, 2013 | 77 | 6,296 | 64.09 | 26.20 | [`collections/03-amaranthine/`](collections/03-amaranthine/) |
| Book IV | Copper Wire | Aug 7 - Sep 16, 2013 | 27 | 1,595 | 63.21 | 25.84 | [`collections/04-copper-wire/`](collections/04-copper-wire/) |
| Book V | Parking Lot Blues | Sep 9 - Oct 10, 2013 | 41 | 3,223 | 62.04 | 24.09 | [`collections/05-parking-lot-blues/`](collections/05-parking-lot-blues/) |
| Book VI | In The Womb of a Tramp | Dec 26, 2013 - May 9, 2014 | 57 | 3,937 | 62.54 | 25.66 | [`collections/06-in-the-womb-of-a-tramp/`](collections/06-in-the-womb-of-a-tramp/) |
| Book VII | Many Poems, Many Days, Mostly Nights | Jul 2012 | 60 | 6,377 | 65.69 | 26.72 | [`collections/07-many-poems-many-days-mostly-nights/`](collections/07-many-poems-many-days-mostly-nights/) |
| Book VIII | Everything Is Singular (Beauty Is Singular) | Jul 25 - Nov 1, 2013 | 121 | 9,016 | 63.44 | 25.71 | [`collections/08-everything-is-singular/`](collections/08-everything-is-singular/) |
| Book IX | Savio Bice & The Graphite Composition Notebook | 2012 - 2013 | 73 | 9,637 | 70.71 | 27.34 | [`collections/09-savio-bice-and-the-graphite-composition-notebook/`](collections/09-savio-bice-and-the-graphite-composition-notebook/) |
| Book X | Statues and Insomia | Sep 11 - Oct 2, 2012 | 34 | 4,366 | 69.23 | 27.07 | [`collections/10-statues-and-insomia/`](collections/10-statues-and-insomia/) |
| Book XI | Hamada Ziba | Oct 26 - Nov 29, 2012 | 35 | 3,359 | 66.04 | 27.17 | [`collections/11-hamada-ziba/`](collections/11-hamada-ziba/) |
| Book XII | A voz na noite | May 11 - Jul 21 | 92 | 6,600 | 64.78 | 26.00 | [`collections/12-a-voz-na-noite/`](collections/12-a-voz-na-noite/) |
| Book XIII | A yellow House | December | 99 | 5,656 | 63.04 | 25.52 | [`collections/13-a-yellow-house/`](collections/13-a-yellow-house/) |
| Book XIV | The Savage and The Child | Nov 13 - Nov 30, 2016 | 105 | 6,435 | 63.23 | 25.48 | [`collections/14-the-savage-and-the-child/`](collections/14-the-savage-and-the-child/) |
| Book XV | Sarajevo | 2016 | 32 | 6,668 | 71.63 | 26.78 | [`collections/15-sarajevo/`](collections/15-sarajevo/) |
| Book XVI | The Briefcase | Mar 3 - Aug 29, 2012 | 118 | 28,408 | 72.50 | 27.36 | [`collections/16-the-briefcase/`](collections/16-the-briefcase/) |
| **Total** | **Books I-XVI** | **2010 - 2016** | **1,136** | **120,996** | **66.14** | **26.34** | [`Collected_Poems_Books_I-XVI.md`](Collected_Poems_Books_I-XVI.md) |

## Verification and License

```bash
cargo test --manifest-path analysis/rust/Cargo.toml
pytest analysis/tests/test_poetry_math.py -v
./poetry-engine prove --json
```

**Nicholas Michael Kloster**

* **Manuscripts (`collections/`, `Collected_Poems_Books_I-XVI.md`):** Copyright (c) 2010-2026 Nicholas Michael Kloster. All Rights Reserved. Reproduction, distribution, model training, or adaptation requires written permission from the author.
* **Software (`analysis/`, `poetry-engine`):** Copyright (c) 2026 Nicholas Michael Kloster. Provided for research, reproducibility, and educational use.
