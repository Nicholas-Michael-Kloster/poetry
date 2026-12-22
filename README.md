# Collected Poems (Books I-XVI, 2010-2016) & Accessible-Volume Poetic Resonance Engine

**Nicholas Michael Kloster**

This repository pairs the complete Master Archival Digital Edition of sixteen handwritten poetry notebooks and typewritten collections written between December 2010 and November 2016 (`1,136` poems and prose pieces, `120,996` manuscript words) with the **Accessible-Volume Poetic Resonance Engine**, a self-contained mathematical and prosodic runtime built in pure Python 3 and zero-dependency Rust.

## Why This Exists & How the Math Combines with Poetry

* **For AI & Language Model Researchers:** Standard LLM sampling (temperature, top-$k$, top-$p$) struggles with a basic tradeoff: either it repeats safe cliches, or it drifts into incoherent low-probability noise. The **Accessible Volume** operator $A_\tau(p)$ and **Bandpass KKT** policy $p^*(x)$ solve this directly by capping cliches above $\tau_{\max}$ and cutting off tail noise below $\tau_{\min}$ (`0.0%` tail leak), keeping generation in the creative middle band.
* **For Computational Linguists & Digital Humanities Scholars:** Most literary analysis relies on basic word counts. This repository provides a real-world, `1,136`-poem (`120,996`-word) benchmark showing how human poetry balances predictability, surprise, and meter.
* **For Writers & Poets:** It acts as an X-ray for craft, pinpointing where a line falls into a predictable cliche (`0` viable alternatives), where it makes a genuine poetic turn (`5..50` alternatives), and how rhythm interacts with word choice.

At every word $w_t$ in a poem:
1. The engine computes the conditional probability distribution $p_t$ over the `10,651`-word lexicon from the `1,136`-poem corpus.
2. **Accessible Volume ($A_\tau(p_t)$)** counts how many competing words sit above probability threshold $\tau$.
3. **N400 Leap ($A_{p_t(w_t)}(p_t)$)** counts how many words were more probable than the word actually chosen (`0` = cliche, `5..50` = poetic turn).
4. **Poetic Resonance ($R(w)$)** multiplies that surprisal (peaking at Goldilocks $S^* = 6.8$ bits) by meter regularity ($\exp(-\lambda H_{\text{meter}})$), semantic shift ($\Delta H_{\text{sem}}$), and vocal texture ($\Phi_{\text{voice}}$).
5. **Word Uniqueness ($U_K$) & Kloster Distance ($D_K$)** aggregate those distributions across whole poems and all `16` books to map how style evolved from `2010` to `2016`.

In short: the poetry gives the math a real, unedited human benchmark, and the math gives the poetry a formal, reproducible way to measure originality and craft.

### What Each Equation Does

1. **Accessible Volume ($A_\tau(p)$):** Counts how many real, viable word choices exist at a given spot in a line above probability threshold $\tau$, showing whether a word choice was forced or open to genuine alternatives.
2. **N400 Leap ($A_{p_t(w_t)}(p_t)$):** Counts how many words were more probable than the word actually written, separating cliches (`0` competitors) from poetic turns (`5..50` competitors) and pure noise.
3. **Bandpass KKT Variational Policy ($p^*(x)$):** Re-weights word probabilities so cliches above $\tau_{\max}$ are capped and low-probability noise below $\tau_{\min}$ is cut off (`0.0%` tail leak), creating a controlled creative band for generating or testing alternative wordings.
4. **Poetic Resonance ($R(w)$) & YIN $F_0$ Prosody:** Combines word surprise (peaking at Goldilocks $S^* = 6.8$ bits) with rhythm/meter regularity ($\exp(-\lambda H_{\text{meter}})$), semantic shift ($\Delta H_{\text{sem}}$), and vocal texture ($\Phi_{\text{voice}}$) to score whether meaning, surprise, and cadence reinforce each other.
5. **Word Uniqueness ($U_K(W)$) & Kloster Spectral Distance ($D_K(p, q)$):** $U_K(W)$ scores how lexically original a whole poem is (with Theorem 13 flagging poems too short to judge confidently), while $D_K(p, q)$ measures the exact mathematical distance between any two poems or books.

Original authorial spellings, typewriter spacing, contractions, punctuation, `[?]` transcription markers, timestamps, signatures, and staggered 2D visual line indentations are preserved verbatim across all `1,136` SHA-256-sealed manuscript files.

---

## Quickstart: Run the Live Engine Locally

Clone the repository and launch the 4-view Mineral Edition Workbench in one command (requires Python 3.10+; automatically compiles the optional native Rust C ABI engine when `cargo` is present and falls back cleanly to Python standard library when absent, with zero third-party `pip` packages required):

```bash
git clone https://github.com/Nicholas-Michael-Kloster/poetry.git
cd poetry

# Launch the live 4-view workbench on http://127.0.0.1:8790/ (add --open to launch your browser)
./poetry-engine --open
```

You can also run every mathematical operator directly from the command line on any archival poem or on your own text files:

```bash
# Run leave-one-out corpus probability X-ray + Kloster D_K spectral twin search on Poem #53
./poetry-engine xray --poem-id 53

# Solve the Capped-Tsallis Bandpass KKT variational policy p*(x) at any line prefix
./poetry-engine bandpass --text "My Father never taught me to be a"

# Score any markdown or plain-text poem with U_K(W) + R(w)/R_tau(w)
./poetry-engine score --file collections/01-2010-2012-poetry-notebook/poems/001.md

# Compare two collections via exact Kloster Optimal-Transport Spectral Distance D_K(p, q)
./poetry-engine compare \
  collections/03-amaranthine/README.md \
  collections/07-many-poems-many-days-mostly-nights/README.md

# Compile a standalone Zero-JS printable chapbook folio with an 800x520 Poetic Fingerprint SVG
./poetry-engine chapbook --poem-id 53 --out poem53_chapbook.html

# Verify closed-form symbolic identities via SymPy (optional dev dependency)
./poetry-engine prove --json
```

For zero-server offline use, open [`analysis/web/poetry-math-studio.html`](analysis/web/poetry-math-studio.html) directly in any browser.

---

## Live Engine Screenshots

### 1. Books I-XVI Live Word-Chip X-Ray & Probability Simplex Inspector
![Live X-Ray Word Simplex](assets/screenshots/01-live-xray-word-simplex.png)

Every poem in Books I-XVI renders as an interactive 2D-staggered word-chip manuscript paired with its step-by-step `R_100(w_t)` saffron resonance waveform, dashed teal `A_{0.02}(p_t)` accessible-volume trace, and Goldilocks `(S_t, R_t)` inverted-U phase portrait (`S* = 6.8` bits). Clicking any word (such as `"learned"` at step `18/160` of Book I `#53`) reveals its subword stem-affix morphology, empirical leave-one-out probability `p_t(w_t | context)`, exact integer N400 Competitor Leap across the `10,651`-word lexicon, the actual higher-probability words from the 2010-2016 corpus (`am`, `can`, `lay`, `sit`, `will`, `could`), and 5-node prosodic information-theoretic proxies (`STG`, `Dorsal`, `N400`, `PFC+DMN`, `NAcc`).

### 2. Unified Word Uniqueness `U_K(W)` Pillars, Braille Voice Crest & `D_K` Spectral Twins
![Word Uniqueness Pillars and Spectral Twins](assets/screenshots/02-uk-pillars-braille-twins.png)

Below the waveform, the engine evaluates the four `U_K(W)` pillars (`Bandpass Vocabulary Breadth`, `Goldilocks Surprise & N400 Turns`, `Causal Chiasm Arc & Crossovers`, and `Prosodic Cadence & 2D Breath`), applies the Theorem 13 unbiased U-statistic finite-sample confidence gate, renders a tactile `2x4` Unicode Braille Voice Crest from the poem's `A_tau` superlevel filtration, and retrieves the closest structural twin poems across all sixteen books via exact Kloster Spectral Distance `D_K(p_A, p_B)`.

### 3. Native Rust Capped-Tsallis Bandpass KKT Variational Lab (`p*(x)` vs. Softmax)
![Bandpass KKT Variational Lab](assets/screenshots/03-bandpass-kkt-variational-lab.png)

Clicking **Solve Bandpass KKT `p*(x)` at This Word Context** sends the active context directly into the native Rust `cdylib` dual-bisection solver (`KKT residual ~ 6.94e-18`). Side-by-side probability bars and right-continuous `A_tau(p)` staircases contrast `p*(x)` (gold, plateau-capped at `tau_max = 0.20` with `0.00%` tail leak) against standard unbounded Shannon softmax (teal, `22.3%` tail leak spread across low-utility tail words), alongside a closed-loop `Diverge -> Crystallize` continuation table.

### 4. Custom Verse Lab, `800x520` Poetic Fingerprint SVG & Zero-JS Chapbook Compiler (Daylight Vellum Mode)
![Custom Verse and Chapbook Studio in Vellum Mode](assets/screenshots/04-chapbook-fingerprint-vellum.png)

Writers can load any archival poem or draft original verse in either Nocturnal Obsidian (`#090B0E`) or Daylight Vellum (`#F4F1E8`) mode, evaluate it live against the `10,651`-word poetic lexicon, inspect line-by-line syllable and rhyme-cluster cadence vectors, export an `800x520` Radial Poetic Fingerprint SVG glyph, and compile a self-contained zero-JavaScript printable chapbook HTML folio.

### 5. Sixteen-Book Corpus Observatory & `16x16` Cross-Book `D_K` Spectral Distance Matrix
![16-Book Observatory and D_K Heatmap](assets/screenshots/05-books-observatory-dk-heatmap.png)

The Observatory aggregates `122,849` tokenized body words across all sixteen manuscripts into a sortable empirical profile and an interactive `16x16` Kloster Optimal-Transport Spectral Distance heatmap `D_K(Book_i, Book_j)`, exposing chronological and stylistic clustering across the 2010-2016 notebooks.

---

## What the Engine Does

At startup (`~430 ms`), `PoeticCorpusEngine` ([`analysis/poetry_math/live_engine.py`](analysis/poetry_math/live_engine.py)) indexes all `1,136` poems into an interpolated Witten-Bell and Kneser-Ney hierarchical language model (`10,651` unique word types, `8,110` bigram contexts, `44,730` trigram contexts) coupled to a compiled Rust shared library ([`analysis/rust/`](analysis/rust/)). At each word step `t`, the engine executes five mathematical operations:

1. **Threshold-Counting Accessible Volume `A_tau(p_t)` & Exact N400 Competitor Leap:**
   ```text
   A_tau(p) = |{x in V : p(x) > tau}| = sum_{x in V} 1[p(x) > tau]
   Leap(w_t) = A_{p_t(w_t)}(p_t) = |{x in V : p_t(x) > p_t(w_t)}|
   ```
   Using a pre-sorted Kneser-Ney continuation spine with sparse context overrides, the engine computes exact superlevel counts across all `10,651` vocabulary words in `O(log |V| + deg)` time (`< 0.3 ms` per word), separating predictable syntactic anchors (`Leap = 0`), conventional bridges (`1..4`), recoverable poetic turns (`5..50`), and deep lexicon imagery (`> 50`).

2. **Closed-Form Capped-Tsallis Bandpass KKT Variational Policy `p*(x)`:**
   ```text
   p_t*(x) = clip( [ ((alpha - 1) * (Q_t(x) - mu_t*)) / (alpha * lambda_t) ]_+^(1 / (alpha - 1)),  0,  tau_max_t )
   ```
   Solved via IEEE-754 dual bisection and Newton refinement on `mu_t*` so `sum_x p_t*(x) = 1`. Candidates with utility `Q_t(x) <= mu_t*` receive exact zero mass (`0.00%` tail leak), while over-dominant cliches plateau at `tau_max_t` during line-interior `Diverge` steps before `tau_max_t -> 1.0` anneals at clause and line-ending `Crystallize` steps.

3. **Poetic Resonance `R(w)` & Two-Threshold Functional `R_tau(w)` (`S* = 6.8` bits):**
   ```text
   R(w) = exp(-lambda * H_meter) * [S * exp(1 - S / S*)] * DeltaH_sem * (1 + gamma * Phi_voice)
   R_tau(w) = sum_t exp(-lambda * H_meter(t)) * (S_t * exp(-S_t / S*))
              * max(0, A_tau(p_{t-1}) - A_tau(p_t) + 1[A_{tau_high}(p_t) >= 1]) * (1 + gamma * Phi_voice(w_t))
   ```
   Couples lexical surprisal `S_t = -log_2 p_t(w_t)` (peaking at Goldilocks surprisal `S* = 6.8` bits), prosodic meter entropy `H_meter` (driven either by manuscript syllable cadence, Spacebar beat-tap entrainment, or live microphone YIN fundamental frequency `F_0` tracking in `prosody_yin.rs`), semantic entropy shift `DeltaH_sem`, Fast-Map Crossovers (`Delta A_{0.02} > 0` paired with `A_{0.25} >= 1` crystallization), and sonorant/fricative vocal motor texture `Phi_voice`.

4. **Unified Kloster Word Uniqueness `U_K(W)` (`0..100`) & Theorem 13 Confidence Gate:**
   ```text
   K_band(p_hat; tau_min, tau_max) = int_{tau_min}^{tau_max} A_tau(p_hat) d(tau)
   M2_hat^(U)(c; T) = sum_x c(x)(c(x) - 1) / (T * (T - 1)),    E[M2_hat^(U)] = M_2(p)
   U_K(W) = 100 * C_meta(W) * (0.30 * K_band_norm + 0.30 * G_N400_norm + 0.20 * X_arc_norm + 0.20 * Phi_voice_norm)
   ```
   Integrates mesoscopic vocabulary breadth `K_band`, Goldilocks/N400 surprise balance, first-to-second-half Causal Chiasm progression `X_tau(t_0)`, and 2D indentation breath cadence, gated by an unbiased finite-sample U-statistic confidence factor `C_meta(W)` so short fragments are never over-scored.

5. **Exact Kloster Optimal-Transport Spectral Distance `D_K(p, q)`:**
   ```text
   D_K(p, q) = int_0^1 |A_tau(p) - A_tau(q)| d(tau)
   ```
   Evaluates exact sorted-knot superlevel L1 distance between empirical distributions to locate nearest-neighbor twin poems across all `1,136` entries and map macro-level stylistic drift across all `16` books.

*Note on Cortical Proxy Bars:* The 5-node readout (`STG`, `Dorsal`, `N400`, `PFC+DMN`, `NAcc`) reports deterministic mathematical and information-theoretic prosodic proxies derived from `H_meter`, subword syllable density, `S_t`, `DeltaH_sem`, and Chill Peak thresholds; they are advisory computational indicators, never clinical EEG or fMRI measurements.

---

## Why This Engine Is Significant

1. **Discrete Competitor Geometry Instead of Divergent Entropy Averages:**
   Shannon entropy `H(p) = -sum p(x) log p(x)` weights the `tau -> 0+` micro-probability tail with an unbounded `log(1/tau)` pole and collapses structurally different distributions into identical scalar averages. A distribution with two strong rival metaphors and zero noise can share the same Shannon entropy as one predictable cliche plus ten thousand tiny tail fragments. Counting strict superlevel sets `A_tau(p)` and integrating strictly across `[tau_min, tau_max]` (`K_band`) measures the exact integer number of viable competing choices available at every compositional step.

2. **Empirical Calibration on a Six-Year Unedited Human First-Draft Archive:**
   Computational linguistics and LLM creativity studies rarely have access to large, chronologically ordered corpora of raw human first drafts preserved prior to editorial smoothing. Evaluating all `1,136` verbatim poems (`122,849` tokenized body words, `96.3%` passing the Theorem 13 sample-confidence gate) establishes grounded empirical invariants of spontaneous human poetic composition:
   - `46.74%` of word transitions land in the recoverable N400 poetic-turn regime (`5..50` competitors), balancing `51.86%` grammatical/syntactic bridges (`1..4` competitors) against just `1.40%` cliche/echo steps.
   - Corpus-wide mean `U_K(W)` reaches `66.14 / 100` (`67.25 / 100` across confident-sample poems), generating `25,317` Goldilocks Chill Peaks and `29,765` Fast-Map Crossovers where polysemous line openings crystallize onto concrete closing anchors.
   - Exact spectral distance `D_K` recovers real historical proximity without timestamps: contemporaneous 2012-2013 collections *AMARANTHINE* (Book III) and *Many Poems, Many Days, Mostly Nights* (Book VII) measure closest across the entire archive (`D_K = 0.06331`), while compressed 27-poem *Copper Wire* (Book IV) diverges sharpest from 121-poem *Everything Is Singular* (Book VIII, `D_K = 0.52314`).

3. **Constructive Elimination of Both Tail-Leak Word Salad and Cliche Collapse:**
   In generative decoding and creative variation, raising temperature widens exploration only by leaking probability mass into incoherent low-probability tokens, whereas lowering temperature or top-p/top-k truncation collapses onto high-frequency cliches. The Capped-Tsallis Bandpass KKT policy `p*(x)` proves (both symbolically in [`sympy_proofs.py`](analysis/poetry_math/sympy_proofs.py) and numerically to `< 10^-12` KKT residual in Python and Rust) that enforcing an explicit upper cap `tau_max` alongside `alpha > 1` power-law support truncation simultaneously zeroes out tail noise (`0.00%` tail leak) and prevents any single cliche from monopolizing the distribution.

4. **Zero-Cloud, Auditable Literary-Mathematical Instrument:**
   The entire stack runs offline in standard-library Python 3 and zero-dependency Rust (`10/10` `pytest` tests, `7/7` Rust unit tests, `7/7` exact SymPy identities, zero external CDNs), making both the `1,136` primary literary manuscripts and the mathematical operators completely transparent and reproducible on any machine.

---

## Archival Repository Layout

- [`poetry-engine`](poetry-engine) - One-command root executable launching the live workbench (`http://127.0.0.1:8790/`) and CLI tools (`xray`, `bandpass`, `score`, `resonance`, `compare`, `chapbook`, `corpus`, `prove`)
- [`Collected_Poems_Books_I-XVI.md`](Collected_Poems_Books_I-XVI.md) - Unified single-file Master Archival Digital Edition spanning Books I-XVI
- [`MATHEMATICAL_ANALYSIS.md`](MATHEMATICAL_ANALYSIS.md) - Complete book-by-book empirical report, top-scoring poems, and cross-book `D_K` tables across all 1,136 poems
- [`AUDIT_REPORT.md`](AUDIT_REPORT.md) - Automated multi-source reconciliation manifest, SHA-256 checksums, and Superset Union recoveries
- [`metadata/index.json`](metadata/index.json) - Machine-readable catalog of every poem (`book`, `poem_number`, `manuscript_heading`, `title_or_first_line`, `timestamp`, `word_count`, `sha256`, `path`)
- [`metadata/mathematical_analysis.json`](metadata/mathematical_analysis.json) - Complete per-poem and per-book mathematical telemetry JSON and `16x16` `D_K` matrix
- [`analysis/`](analysis/) - Python `poetry_math` package, zero-dependency Rust `poetic-resonance-engine` crate (`Cargo.toml`), SymPy proofs, `pytest` suite, live Mineral Edition workbench ([`analysis/web/engine-workbench.html`](analysis/web/engine-workbench.html)), and offline single-file studio ([`analysis/web/poetry-math-studio.html`](analysis/web/poetry-math-studio.html))
- [`assets/screenshots/`](assets/screenshots/) - Verified screenshots of all live workbench views
- [`collections/`](collections/) - Sixteen numbered collection directories (`01` through `16`), each containing a complete book `README.md` manuscript and individual `poems/NNN.md` files

## Book Index (Books I-XVI)

| Book | Collection | Period | Entries | Words | Mean `U_K` | Mean `R_100` | Directory |
|---|---|---|---:|---:|---:|---:|---|
| Book I | 2010-2012 Poetry Notebook | December 31, 2010 - June 6, 2012 | 106 | 15,124 | 69.91 | 27.78 | [`collections/01-2010-2012-poetry-notebook/`](collections/01-2010-2012-poetry-notebook/) |
| Book II | Alley Sick Mut | December 2 - December 23, 2012 | 59 | 4,299 | 65.14 | 26.27 | [`collections/02-alley-sick-mut/`](collections/02-alley-sick-mut/) |
| Book III | AMARANTHINE | December 23, 2012 - February 23, 2013 | 77 | 6,296 | 64.09 | 26.20 | [`collections/03-amaranthine/`](collections/03-amaranthine/) |
| Book IV | Copper Wire | August 7 - September 16, 2013 | 27 | 1,595 | 63.21 | 25.84 | [`collections/04-copper-wire/`](collections/04-copper-wire/) |
| Book V | Parking Lot Blues | September 9 - October 10, 2013 | 41 | 3,223 | 62.04 | 24.09 | [`collections/05-parking-lot-blues/`](collections/05-parking-lot-blues/) |
| Book VI | In The Womb of a Tramp | December 26, 2013 - May 9, 2014 | 57 | 3,937 | 62.54 | 25.66 | [`collections/06-in-the-womb-of-a-tramp/`](collections/06-in-the-womb-of-a-tramp/) |
| Book VII | Many Poems, Many Days, Mostly Nights | July 2012 | 60 | 6,377 | 65.69 | 26.72 | [`collections/07-many-poems-many-days-mostly-nights/`](collections/07-many-poems-many-days-mostly-nights/) |
| Book VIII | Everything Is Singular (Beauty Is Singular) | July 25 - November 1, 2013 | 121 | 9,016 | 63.44 | 25.71 | [`collections/08-everything-is-singular/`](collections/08-everything-is-singular/) |
| Book IX | Savio Bice & The Graphite Composition Notebook | 2012 - 2013 | 73 | 9,637 | 70.71 | 27.34 | [`collections/09-savio-bice-and-the-graphite-composition-notebook/`](collections/09-savio-bice-and-the-graphite-composition-notebook/) |
| Book X | Statues and Insomia | September 11 - October 2, 2012 | 34 | 4,366 | 69.23 | 27.07 | [`collections/10-statues-and-insomia/`](collections/10-statues-and-insomia/) |
| Book XI | Hamada Ziba | October 26 - November 29, 2012 | 35 | 3,359 | 66.04 | 27.17 | [`collections/11-hamada-ziba/`](collections/11-hamada-ziba/) |
| Book XII | A voz na noite | May 11 - July 21 | 92 | 6,600 | 64.78 | 26.00 | [`collections/12-a-voz-na-noite/`](collections/12-a-voz-na-noite/) |
| Book XIII | A yellow House | December | 99 | 5,656 | 63.04 | 25.52 | [`collections/13-a-yellow-house/`](collections/13-a-yellow-house/) |
| Book XIV | The Savage and The Child | November 13 - November 30, 2016 | 105 | 6,435 | 63.23 | 25.48 | [`collections/14-the-savage-and-the-child/`](collections/14-the-savage-and-the-child/) |
| Book XV | Sarajevo | 2016 | 32 | 6,668 | 71.63 | 26.78 | [`collections/15-sarajevo/`](collections/15-sarajevo/) |
| Book XVI | The Briefcase | March 3 - August 29, 2012 | 118 | 28,408 | 72.50 | 27.36 | [`collections/16-the-briefcase/`](collections/16-the-briefcase/) |
| **Total** | **Books I-XVI Complete Corpus** | **2010 - 2016** | **1,136** | **120,996** | **66.14** | **26.34** | [`Collected_Poems_Books_I-XVI.md`](Collected_Poems_Books_I-XVI.md) |

## Verification Suite

```bash
cargo test --manifest-path analysis/rust/Cargo.toml
pytest analysis/tests/test_poetry_math.py -v
./poetry-engine prove --json
```

## Author

**Nicholas Michael Kloster**

## Copyright & License

- **Literary Corpus (`collections/`, `Collected_Poems_Books_I-XVI.md`):** Copyright (c) 2010-2026 Nicholas Michael Kloster. All Rights Reserved. No part of these literary works may be reproduced, distributed, trained upon, or adapted without explicit written permission from the author.
- **Mathematical & Prosodic Engine (`analysis/`, `poetry-engine`):** Copyright (c) 2026 Nicholas Michael Kloster. Provided for local research, literary analysis, and educational verification.
