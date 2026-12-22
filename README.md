# Collected Poems (Books I-XVI, 2010-2016) & Poetic Resonance Engine

**Nicholas Michael Kloster**

This repository pairs `1,136` verbatim poems written between 2010 and 2016 (`16` notebooks, `120,996` words) with a Python and Rust engine that measures how poetry works mathematically.

---

## Why This Exists & How the Math Combines with Poetry

* **For AI & Language Model Researchers:** Standard LLM sampling (temperature, top-$k$, top-$p$) struggles with a basic tradeoff: either it repeats safe cliches, or it drifts into incoherent low-probability noise. The **Accessible Volume** operator $A_\tau(p)$ and **Bandpass KKT** policy $p^*(x)$ solve this directly by capping cliches above $\tau_{\max}$ and cutting off tail noise below $\tau_{\min}$ (`0.0%` tail leak), keeping generation in the creative middle band.
* **For Computational Linguists & Digital Humanities Scholars:** Most literary analysis relies on basic word counts. This repository provides a real-world, `1,136`-poem (`120,996`-word) benchmark showing how human first-draft poetry balances predictability, surprise, and meter.
* **For Writers & Poets:** It acts as an X-ray for craft, pinpointing where a line falls into a predictable cliche (`0` viable alternatives), where it makes a genuine poetic turn (`5..50` alternatives), and how rhythm interacts with word choice.

At every word $w_t$ in a poem:
1. The engine computes the conditional probability distribution $p_t$ over the `10,651`-word lexicon from the `1,136`-poem corpus.
2. **Accessible Volume ($A_\tau(p_t)$)** counts how many competing words sit above probability threshold $\tau$.
3. **N400 Leap ($A_{p_t(w_t)}(p_t)$)** counts how many words were more probable than the word actually chosen (`0` = cliche, `5..50` = poetic turn).
4. **Poetic Resonance ($R(w)$)** multiplies that surprisal (peaking at Goldilocks $S^* = 6.8$ bits) by meter regularity ($\exp(-\lambda H_{\text{meter}})$), semantic shift ($\Delta H_{\text{sem}}$), and vocal texture ($\Phi_{\text{voice}}$).
5. **Word Uniqueness ($U_K$) & Kloster Distance ($D_K$)** aggregate those distributions across whole poems and all `16` books to map how style evolved from `2010` to `2016`.

In short: the poetry gives the math a real, unedited human benchmark, and the math gives the poetry a formal, reproducible way to measure originality and craft.

### What Each Equation Does

| Operator | Core Formula | What It Answers |
|---|---|---|
| **Accessible Volume** $A_\tau(p)$ | $A_\tau(p) = \sum_{x \in V} \mathbf{1}[p(x) > \tau]$ | How many real, viable word choices exist at this spot in a line above threshold $\tau$? |
| **N400 Leap** $A_{p_t(w_t)}(p_t)$ | $\operatorname{Leap}(w_t) = \lvert\{x \in V : p_t(x) > p_t(w_t)\}\rvert$ | How many common words were more probable than the word actually written (`0` = cliche, `5..50` = poetic turn)? |
| **Bandpass KKT Policy** $p_t^*(x)$ | $p_t^*(x) = \operatorname{clip}\!\left(\left[\frac{(\alpha-1)(Q_t(x)-\mu_t^*)}{\alpha\lambda_t}\right]_+^{\frac{1}{\alpha-1}}, 0, \tau_{\max,t}\right)$ | How do we re-weight word probabilities so cliches above $\tau_{\max}$ are capped and weak tail noise drops to `0.0%`? |
| **Poetic Resonance** $R(w)$ | $R(w) = e^{-\lambda H_{\text{meter}}}\!\left[S\,e^{1-S/S^*}\right]\Delta H_{\text{sem}}(1+\gamma\Phi_{\text{voice}})$ | Does this line hit the sweet spot where word surprise ($S^* = 6.8$ bits), rhythm, meaning shift, and vocal sound align? |
| **Word Uniqueness & Distance** $U_K(W), D_K(p,q)$ | $D_K(p,q) = \int_0^1 \lvert A_\tau(p) - A_\tau(q)\rvert\,d\tau$ | How lexically original is a whole poem (`0..100`, adjusted for poem length), and how close in style are any two poems or books? |

---

## Quickstart

### 1. Read the Poems
* **Browse by notebook:** Open [`collections/`](collections/) to read any of the `16` chronological collections individually.
* **Read straight through:** Open [`Collected_Poems_Books_I-XVI.md`](Collected_Poems_Books_I-XVI.md) for the complete single-file edition (`1,136` poems).

### 2. Run the Live Studio & CLI
Requires Python `3.10+` with zero third-party `pip` packages. If Rust (`cargo`) is installed, `./poetry-engine` compiles the native Rust library automatically; otherwise it runs in pure Python.

```bash
git clone https://github.com/Nicholas-Michael-Kloster/poetry.git
cd poetry

# Launch the local web studio at http://127.0.0.1:8790/
./poetry-engine --open
```

Run any calculation directly from the terminal:

```bash
# Word-by-word X-ray and closest matching poems for Poem #53
./poetry-engine xray --poem-id 53

# Solve the Bandpass KKT word distribution p*(x) after a line prefix
./poetry-engine bandpass --text "My Father never taught me to be a"

# Score any poem or text file for Word Uniqueness U_K and Resonance R(w)
./poetry-engine score --file collections/01-2010-2012-poetry-notebook/poems/001.md

# Measure stylistic distance D_K between two books
./poetry-engine compare \
  collections/03-amaranthine/README.md \
  collections/07-many-poems-many-days-mostly-nights/README.md

# Export a printable, zero-JavaScript HTML chapbook with a Poetic Fingerprint SVG
./poetry-engine chapbook --poem-id 53 --out poem53_chapbook.html
```

To use the calculator offline without starting a local server, open [`analysis/web/poetry-math-studio.html`](analysis/web/poetry-math-studio.html) directly in a browser.

---

## Inside the Web Studio

### 1. Word-by-Word Poem X-Ray
![Word-by-Word Poem X-Ray](assets/screenshots/01-live-xray-word-simplex.png)

Select any of the `1,136` poems and click any word (such as `"learned"` in Book I `#53`) to inspect its probability in context, how many common words it bypassed (`N400 Leap`), and which corpus words were expected instead (`am`, `can`, `lay`, `sit`, `will`, `could`). The gold and teal traces plot line-by-line resonance (`R_100`) and open word choices (`A_{0.02}`) across the poem.

### 2. Originality Breakdown & Closest Twin Poems
![Originality Breakdown and Closest Twin Poems](assets/screenshots/02-uk-pillars-braille-twins.png)

Breaks a poem's `U_K(W)` score into vocabulary breadth, surprise balance, structural arc, and line cadence, with a sample-size check so short fragments are not over-scored. The right panel finds the closest matching poems across all `16` notebooks using Kloster Distance `D_K`.

### 3. Bandpass KKT Word-Choice Lab (`p*(x)` vs. Standard Softmax)
![Bandpass KKT Word-Choice Lab](assets/screenshots/03-bandpass-kkt-variational-lab.png)

Compares the Bandpass KKT distribution `p*(x)` (gold) against standard LLM softmax (teal) at any line prefix. Standard softmax leaks `22.3%` of its probability mass into weak tail words, whereas `p*(x)` cuts tail leak to `0.00%` and caps dominant cliches at `tau_max = 0.20`.

### 4. Custom Poem Editor, Fingerprint SVG & Printable Chapbook
![Custom Poem Editor and Chapbook Compiler](assets/screenshots/04-chapbook-fingerprint-vellum.png)

Draft or paste your own verse in dark or light mode to score it live against the `10,651`-word lexicon and inspect syllable and rhyme cadence per line. Export an `800x520` radial SVG fingerprint or download a standalone, zero-JavaScript HTML chapbook ready to print.

### 5. 16-Book Corpus Summary & Stylistic Distance Map
![16-Book Summary and Distance Heatmap](assets/screenshots/05-books-observatory-dk-heatmap.png)

Compares all `16` notebooks side by side and maps the `16x16` stylistic distance matrix `D_K(Book_i, Book_j)` across the `2010-2016` archive.

---

## What 1,136 First-Draft Poems Show

Running the engine across six years of unedited first-draft notebooks ([`MATHEMATICAL_ANALYSIS.md`](MATHEMATICAL_ANALYSIS.md)) surfaces four concrete patterns:

1. **Poetic Turns Balance Grammatical Bridges:** Across `122,849` tokenized poem words, `46.74%` of word choices land in the poetic-turn zone (`5..50` more-probable competitors), `51.86%` serve as syntactic bridges (`1..4` competitors), and only `1.40%` repeat top-1 cliches.
2. **Consistent Originality Across Length:** `96.3%` of the archive (`1,094 / 1,136` poems) clears the finite-sample confidence threshold, averaging `U_K(W) = 66.14 / 100` (`67.25 / 100` on confident-length poems) and `R_100 = 26.34 / 100`.
3. **Style Distance Matches Real Writing Periods:** Without using dates, Kloster Distance `D_K` identifies contemporaneous `2012-2013` notebooks *AMARANTHINE* (Book III) and *Many Poems, Many Days, Mostly Nights* (Book VII) as the closest pair (`D_K = 0.06331`), and compact `27`-poem *Copper Wire* (Book IV) vs. `121`-poem *Everything Is Singular* (Book VIII) as the farthest (`D_K = 0.52314`).
4. **Top-Scoring Poem in the Archive:** Book I [`#53`](collections/01-2010-2012-poetry-notebook/poems/053.md) (*"My Father never taught me to be a man."*, `160` words) ranks highest among confident-length poems at `U_K(W) = 84.55 / 100`.

---

## Repository Structure

```text
poetry/
├── collections/                     # Books I-XVI (16 notebooks, 1,136 verbatim poem files)
├── Collected_Poems_Books_I-XVI.md   # Complete single-file edition of all 16 books
├── poetry-engine                    # One-command launcher for the web studio and CLI
├── analysis/                        # Python + Rust math & prosody engine, web studio, and tests
├── MATHEMATICAL_ANALYSIS.md         # Full book-by-book metrics, top poems, and D_K distance tables
├── metadata/                        # Machine-readable poem index (SHA-256) and corpus metrics JSON
└── assets/screenshots/              # Web studio screenshots
```

---

## Books I-XVI (2010-2016)

Original spellings, typewriter spacing, contractions, punctuation, `[?]` transcription markers, dates, and staggered 2D line indentations are preserved verbatim from the physical notebooks.

| Book | Collection | Written | Poems | Words | Mean `U_K` | Mean `R_100` | Directory |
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
| **Total** | **Books I-XVI Complete Corpus** | **2010 - 2016** | **1,136** | **120,996** | **66.14** | **26.34** | [`Collected_Poems_Books_I-XVI.md`](Collected_Poems_Books_I-XVI.md) |

---

## Running Tests

```bash
cargo test --manifest-path analysis/rust/Cargo.toml
pytest analysis/tests/test_poetry_math.py -v
./poetry-engine prove --json
```

## Author & License

**Nicholas Michael Kloster**

- **Literary Corpus (`collections/`, `Collected_Poems_Books_I-XVI.md`):** Copyright (c) 2010-2026 Nicholas Michael Kloster. All Rights Reserved. No part of these literary works may be reproduced, distributed, trained upon, or adapted without explicit written permission from the author.
- **Mathematical & Prosodic Engine (`analysis/`, `poetry-engine`):** Copyright (c) 2026 Nicholas Michael Kloster. Provided for local research, literary analysis, and educational verification.
