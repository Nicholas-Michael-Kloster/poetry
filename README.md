# Poetic Resonance

**Mathematical framework and Python/Rust engine for measuring word surprise, rhythm, resonance, and originality across poetry and text.**

[Why This Exists](#why-this-exists) · [How the Equations Work](#how-the-equations-work) · [Quickstart](#quickstart) · [Studio](#studio) · [Empirical Findings](#empirical-findings) · [Notebooks](#collected-notebooks-books-i-xvi)

## Why This Exists

Every word position in a sentence or poem induces a probability distribution over candidate next words. Selecting only the highest-probability words produces flat, repetitive phrasing; sampling deep into the low-probability tail produces words that break grammar, meter, or meaning.

Standard metrics miss that middle band from opposite directions. Language-model metrics such as Shannon entropy ($-\sum_x p(x)\log p(x)$) sum across every token in the vocabulary, allowing thousands of near-zero tail tokens to inflate uncertainty scores while temperature and top-$p$ decoding trade repetition against tail drift. Literary stylometry counts static word frequencies and syllables after the fact without modeling the competing words the writer bypassed at each step.

Poetry places next-word probability under four simultaneous constraints: context probability, syllable rhythm, acoustic texture, and line structure. Pairing bounded probability operators with unedited first-draft poetry notebooks tests both sides directly. The manuscripts supply six years of sequential word choices before editorial smoothing, and the equations reconstruct the candidate distribution at every word position to measure lexical turns, cadence lock, originality, and stylistic distance reproducibly.

* **Writers and Poets:** Inspect a draft word by word to see which higher-probability words each line bypassed, check syllable cadence and repeated content words, find structurally similar poems, and export zero-JavaScript printable HTML chapbooks.
* **LLM and Decoding Researchers:** Replace heuristic temperature and top-$p$ sampling with the Capped-Tsallis Bandpass KKT policy $p^*(x)$, which zeroes low-utility tail probability (`0.00%` tail leak) and caps dominant tokens at $\tau_{\max}$, while using Accessible Volume $A_\tau(p)$ to count viable branches without tail-entropy distortion.
* **Computational Linguists:** Quantify lexical breadth, competitor rank, prosodic regularity, sample-calibrated originality ($U_K$), and rank-frequency distance ($D_K$) across dated first-draft manuscripts (`2010-2016`) rather than synthetic benchmarks or copy-edited anthologies.

### Step-by-Step on One Passage

From [Book I, Poem #53](collections/01-2010-2012-poetry-notebook/poems/053.md):

> *My Father never taught me to be a man.*  
> *&nbsp;&nbsp;Maybe he forgot. Maybe he forgot .*  
> *So I **learned** my own way.*

At **`So I ...`** (word `18` of `160`), the engine evaluates all `10,651` word types in the corpus vocabulary:

* **Context distribution ($p_t$):** The trigram model ranks common completions first: `am` (`4.68%`), `can` (`4.45%`), `lay` (`2.56%`), `sit` (`2.29%`), `will` (`2.02%`), and `could` (`1.75%`).
* **Accessible Volume ($A_\tau$) and Competitor Leap:** Five candidate words exceed $\tau = 0.02$ (`A_0.02 = 5`). Choosing **`learned`** ($p_t = 0.073\%$, $10.42$ bits of surprisal) skips past **`151` higher-probability words** ($A_{p_t(w_t)}(p_t) = 151$).
* **Bandpass KKT Policy ($p_t^*$):** Solving $p_t^*(x)$ on `So I` zeroes candidates at or below KKT water level $\mu_t^* = -0.8328$ (`0.00%` tail leak versus `22.3%` under softmax) and caps the top four verbs at $\tau_{\max} = 20.0\%$.
* **Poetic Resonance ($R(w_t)$):** **`learned`** pairs $10.42$ bits of surprisal with `0.81` syllable meter lock and `0.41` phonetic voice texture, scoring **`51.03 / 100`** in token resonance (`32.17 / 100` trigram poem mean; `33.16 / 100` standalone unigram mean).
* **Word Uniqueness ($U_K$) and Kloster Spectral Distance ($D_K$):** Across all `160` words, Poem `#53` records `44` resonance peaks, scores **`84.55 / 100`** on $U_K$ (`93%` sample-length confidence), and matches closest in rank-frequency profile to Book XV [`#23`](collections/15-sarajevo/poems/023.md) (*"Sundaybest"*, $D_K = 0.20967$).

## How the Equations Work

1. **Accessible Volume ($A_\tau(p)$):** Counts how many candidate words exceed probability threshold $\tau$ at a given position, and integrates $A_\tau(p)$ across $[\tau_{\min}, \tau_{\max}]$ to measure bandpass breadth $K_{\text{band}}(p)$. Because $A_\tau(p)$ cannot exceed $\lceil 1/\tau \rceil - 1$, thousands of near-zero tail tokens cannot inflate the count.
2. **Competitor Leap ($A_{p_t(w_t)}(p_t)$):** Evaluates $A_\tau(p_t)$ at the chosen word's own probability $\tau = p_t(w_t)$ to count how many vocabulary words were strictly more probable (`0` = top choice, `1-4` = grammatical bridges, `5-50` = context-recoverable poetic turns, `50+` = wide lexical leaps).
3. **Bandpass KKT Policy ($p^*(x)$):** Solves a Capped-Tsallis Karush-Kuhn-Tucker objective over token utilities $Q_t(x)$ subject to $0 \le p(x) \le \tau_{\max}$ and $\sum_x p(x) = 1$. Candidates at or below water level $\mu_t^*$ receive `0` probability (`0.00%` tail leak), while top candidates clip at $\tau_{\max}$ so one completion cannot monopolize generation.
4. **Poetic Resonance ($R(w_t)$ and $R_\tau(w)$):** Multiplies word surprisal around $S^* = 6.8$ bits (`1-in-111` odds) by syllable meter regularity $e^{-\lambda H_{\text{meter}}}$, local semantic shift $\Delta H_{\text{sem}}$, and phonetic voice texture $\Phi_{\text{voice}}$ (including live microphone pitch cadence from the Rust YIN $F_0$ estimator), while $R_\tau(w)$ tracks steps where open options $A_{0.02}$ narrow onto a concrete high-threshold anchor $A_{0.25} \ge 1$.
5. **Word Uniqueness ($U_K(W)$) and Kloster Spectral Distance ($D_K(p, q)$):** $U_K(W)$ combines vocabulary breadth, surprise turns, structural progression, and cadence on a `0-100` scale gated by an unbiased U-statistic sample-length factor $C_{\text{meta}}(W)$ so short fragments are not over-scored. $D_K(p, q)$ integrates $\lvert A_\tau(p) - A_\tau(q)\rvert$ across $\tau \in [0, 1]$ to measure style distance between any two poems or notebooks without shared topic labels or timestamps.

| Operator | Formula | What It Measures or Controls |
|:---|:---|:---|
| **Accessible Volume** ($A_\tau$) | $A_\tau(p) = \sum_{x \in X} \mathbf{1}[p(x) > \tau]$ | Integer count of candidate words above cutoff $\tau$ (integrated over $[\tau_{\min}, \tau_{\max}]$ for $K_{\text{band}}$) |
| **Competitor Leap** ($\operatorname{Leap}$) | $\operatorname{Leap}(w_t) = A_{p_t(w_t)}(p_t) = \lvert\{x \in X : p_t(x) > p_t(w_t)\}\rvert$ | Count of words more probable than $w_t$ (`0` top choice, `1-4` bridge, `5-50` turn, `50+` wide leap) |
| **Bandpass KKT Policy** ($p^*$) | $p_t^*(x) = \operatorname{clip}\!\left(\left[\frac{(\alpha-1)(Q_t(x)-\mu_t^*)}{\alpha\lambda_t}\right]_+^{\frac{1}{\alpha-1}}, 0, \tau_{\max}\right)$ | Reshapes next-word distribution to cap top tokens at $\tau_{\max}$ and zero tail tokens with $Q_t(x) \le \mu_t^*$ |
| **Poetic Resonance** ($R(w)$) | $R(w_t) = e^{-\lambda H_{\text{meter}}}\!\left[S_t\,e^{1-S_t/S^*}\right]\Delta H_{\text{sem}}(1+\gamma\Phi_{\text{voice}})$ | Token-level alignment of surprisal ($S^* = 6.8$ bits), syllable meter, semantic shift, and sound |
| **Word Uniqueness** ($U_K$) | $U_K(W) = 100\,C_{\text{meta}}(W)\bigl(0.30\tilde{K}_{\text{band}} + 0.30\tilde{G}_{\text{N400}} + 0.20\tilde{X}_\tau + 0.20\tilde{\Phi}_{\text{voice}}\bigr)$ | Sample-length-calibrated `0-100` whole-poem score across breadth, turns, structure, and cadence |
| **Kloster Spectral Distance** ($D_K$) | $D_K(p,q) = \int_0^1 \lvert A_\tau(p) - A_\tau(q)\rvert\,d\tau$ | Rank-frequency distance between two poems or notebooks (`0` = identical distribution) |

## Quickstart

Requires **Python 3.10+** with zero third-party `pip` packages. Compiles the native Rust `cdylib` (`analysis/rust/`) automatically when `cargo` is installed and falls back to standard-library Python otherwise.

```bash
git clone https://github.com/Nicholas-Michael-Kloster/poetry.git && cd poetry

# Launch the local 4-tab web workbench at http://127.0.0.1:8790/
./poetry-engine --open

# Inspect word-by-word probabilities and resonance on Book I, Poem #53
./poetry-engine xray --poem-id 53

# Solve Capped-Tsallis Bandpass KKT p*(x) against softmax on a line prefix
./poetry-engine bandpass --text "My Father never taught me to be a"

# Score a poem file, compare two notebooks by D_K, or export a printable HTML chapbook
./poetry-engine score --file collections/01-2010-2012-poetry-notebook/poems/053.md
./poetry-engine compare collections/03-amaranthine/README.md collections/07-many-poems-many-days-mostly-nights/README.md
./poetry-engine chapbook --poem-id 53 --out poem53_chapbook.html
```

Output from `./poetry-engine xray --poem-id 53`:

```text
=== Book I #53 My Father never taught me to be a man. [rust-cdylib (release) | 235.38 ms] ===
U_K(W)=84.55/100 | Empirical R_100=32.17/100 | Mean Surprisal=6.99b (S*=6.8) | Chill Peaks=44 | Crossovers=31
  Spectral Twin: Book XV #23 "Sundaybest" (D_K=0.20967, U_K=76.58)
```

* **Serverless browser calculator:** Open [`analysis/web/poetry-math-studio.html`](analysis/web/poetry-math-studio.html) directly in any browser.
* **Read the manuscripts on GitHub:** Browse individual notebooks in [`collections/`](collections/) or open the single-file edition in [`Collected_Poems_Books_I-XVI.md`](Collected_Poems_Books_I-XVI.md).

## Studio

`./poetry-engine --open` serves a 4-tab local workbench at `http://127.0.0.1:8790/`:

### Word-by-Word Corpus X-Ray
![Word-by-Word Corpus X-Ray](assets/screenshots/01-live-xray-word-simplex.png)

Tab 1 inspects any word in context (here, **`learned`** at step `18` of `160` in Book I, Poem `#53`), showing corpus probability (`0.073%`), higher-probability competitors, Competitor Leap (`151`), token resonance $R_{100}$ (`51.03`), and the poem-wide $R_{100}$ (gold) and $A_{0.02}$ (teal) waveforms.

### Word Uniqueness Pillars and Spectral Twins
![Word Uniqueness Pillars and Spectral Twins](assets/screenshots/02-uk-pillars-braille-twins.png)

The lower panel of Tab 1 decomposes a poem's `0-100` Word Uniqueness score $U_K(W)$ into bandpass vocabulary breadth, surprise turns, structural progression, and cadence alongside the Braille $A_\tau$ voice crest and closest corpus poems by Kloster Spectral Distance $D_K$.

### Bandpass KKT Lab
![Bandpass KKT Lab](assets/screenshots/03-bandpass-kkt-variational-lab.png)

Tab 2 compares softmax (teal, `22.3%` tail leak across low-probability words) against the Capped-Tsallis Bandpass KKT policy $p^*(x)$ (gold, `0.00%` tail leak, top candidates capped at $\tau_{\max} = 0.20$, KKT residual `6.94e-18`) and steps through Diverge-to-Crystallize continuations.

### Custom Verse and Chapbook Compiler
![Custom Verse and Chapbook Compiler](assets/screenshots/04-chapbook-fingerprint-vellum.png)

Tab 3 scores pasted or newly drafted verse in dark or vellum mode against the `10,651`-word corpus vocabulary, renders per-line syllable and rhyme vectors as a radial SVG fingerprint, and exports a standalone zero-JavaScript printable HTML chapbook.

### 16-Book Observatory and Spectral Distance Matrix
![16-Book Observatory and Spectral Distance Matrix](assets/screenshots/05-books-observatory-dk-heatmap.png)

Tab 4 compares all sixteen notebooks across `122,849` scored lexical tokens ($U_K$, $R_{100}$, resonance peaks, crossovers, and $K_{\text{band}}$) and plots the `16x16` pairwise Kloster Spectral Distance matrix $D_K$.

## Empirical Findings

Per-notebook tables, `16x16` $D_K$ matrices, and top-10 poem rankings are in [`MATHEMATICAL_ANALYSIS.md`](MATHEMATICAL_ANALYSIS.md) (recomputed via `./poetry-engine corpus --write` across `16` notebooks, `1,136` poems, and `122,849` regex-tokenized lexical words spanning `10,651` unique word types).

1. **Competitor-leap distribution (`122,849` scored lexical tokens):** `46.74%` of word transitions land in the `5-50` poetic-turn band, `51.86%` form grammatical bridges (`1-4` higher-probability alternatives), and `1.40%` select top-rank or repeated default words.
2. **Sample-gated Word Uniqueness (`U_K`):** Averages `66.14 / 100` across all `1,136` poems and `67.25 / 100` across the `1,094` poems (`96.30%`) clearing the U-statistic minimum length threshold, led by Book I [`#53`](collections/01-2010-2012-poetry-notebook/poems/053.md) (*"My Father never taught me to be a man."*, `84.55 / 100`).
3. **Date-blind stylistic clustering (`D_K`):** Without timestamps or topic labels, Kloster Spectral Distance groups `2012-2013` notebooks *AMARANTHINE* (Book III) and *Many Poems, Many Days, Mostly Nights* (Book VII) closest ($D_K = 0.06331$), while separating *Copper Wire* (Book IV) farthest from *Everything Is Singular* (Book VIII) ($D_K = 0.52314$).

## Repository Layout

```text
poetry/
├── poetry-engine                    # CLI and local 4-tab web workbench launcher
├── pyproject.toml                   # Python package metadata (zero runtime dependencies)
├── MATHEMATICAL_ANALYSIS.md         # Corpus-wide scores, top-10 rankings, and D_K tables
├── Collected_Poems_Books_I-XVI.md   # Single-file reading edition
├── collections/                     # Books I-XVI notebook READMEs and numbered poems/*.md
├── analysis/                        # Python + Rust math core, web workbench, and test suites
├── metadata/                        # SHA-256 poem manifest and precomputed JSON telemetry
└── assets/screenshots/              # Workbench screenshots
```

## Collected Notebooks (Books I-XVI)

Original spellings, Smith Corona typewriter spacing, dates, `[?]` unclear-word markers, and staggered line indentations match the physical pages. `Manuscript Words` counts whitespace-delimited words in [`metadata/index.json`](metadata/index.json) (`120,996` total, corresponding to `122,849` regex-tokenized lexical tokens scored in [`MATHEMATICAL_ANALYSIS.md`](MATHEMATICAL_ANALYSIS.md)).

| Book | Title | Written | Poems | Manuscript Words | `U_K` | `R_100` | Folder |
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
| **Total** | **All Sixteen Notebooks** | **2010 - 2016** | **1,136** | **120,996** | **66.14** | **26.34** | [`Collected_Poems_Books_I-XVI.md`](Collected_Poems_Books_I-XVI.md) |

## Verification and License

```bash
cargo test --manifest-path analysis/rust/Cargo.toml
pytest analysis/tests/test_poetry_math.py -v
./poetry-engine prove --json
```

**Nicholas Michael Kloster**

* **Poems (`collections/`, `Collected_Poems_Books_I-XVI.md`):** Copyright (c) 2010-2026 Nicholas Michael Kloster. All Rights Reserved. No part of these works may be reproduced, distributed, trained upon, or adapted without written permission from the author.
* **Engine (`analysis/`, `poetry-engine`):** Copyright (c) 2026 Nicholas Michael Kloster. Available for research, literary analysis, and educational use.
