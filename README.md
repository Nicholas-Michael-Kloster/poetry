# Can Math Tell a Real Line of Poetry from a Cliche?

Most people treat poetry as pure gut feeling that cannot be measured. AI language models make the opposite mistake: turn randomness down and they repeat safe cliches; turn randomness up and they leak probability into thousands of weak, off-target words.

Good writing lives in the narrow band between those two traps: a word that surprises you, still makes immediate sense in the sentence, and lands on the rhythm of the line.

Here, five equations measure and control that middle band across **1,136 unedited first-draft poems** (`16` handwritten and Smith Corona typewritten notebooks, `120,996` words, `2010-2016`), paired with a local web studio where you can X-ray any poem in the archive or paste in your own writing.

### See How It Works on One Line

Open [Book I, Poem #53](collections/01-2010-2012-poetry-notebook/poems/053.md):

> *My Father never taught me to be a man.*  
> *&nbsp;&nbsp;Maybe he forgot. Maybe he forgot .*  
> *So I **learned** my own way.*

When the engine reaches **`So I ...`**, it checks every word across all `16` notebooks (`10,651` unique words) against that exact context:

* **What standard autocomplete expects next:** *`am`* (`4.7%`), *`can`* (`4.5%`), *`lay`* (`2.6%`), *`sit`* (`2.3%`), *`will`* (`2.0%`), *`could`* (`1.7%`).
* **What the poem actually does:** **`learned`** skips past **`151` more predictable words** while locking into the rhythm of the line (`80.8%` meter lock), driving the line's resonance score up to **`51.0 / 100`**.

You can click any word in any of the `1,136` poems to run that same X-ray, filter out cliches and random noise on next-word choices, or test your own drafts.

---

## Why You Might Care

* **If you write poetry or prose:** Paste a draft into the local studio to spot flat cliches, see where a line makes a real turn, check syllable rhythm, and export a clean printable HTML chapbook.
* **If you build with LLMs:** Replace standard temperature / top-$p$ sampling with the middle-band filter `p*`, which cuts weak tail noise to **`0.00%`** while capping obvious cliches so one predictable word cannot dominate.
* **If you study language or style:** Explore six years of raw human first drafts (`2010-2016`) instead of synthetic AI text or heavily edited anthology samples.

---

## Inside the Studio

### 1. Word-by-Word X-Ray
![Word-by-Word X-Ray](assets/screenshots/01-live-xray-word-simplex.png)

Click any word (here, **`learned`** in Poem `#53`) to see how predictable it was, which common words the writer skipped past, and how resonance (gold) and open word options (teal) move across the poem.

### 2. Poem Score & Closest Matches
![Originality Breakdown and Closest Matches](assets/screenshots/02-uk-pillars-braille-twins.png)

Breaks a poem's `0-100` originality score into vocabulary range, surprise, structure, and rhythm, and pulls up the closest matching poems from across all `16` notebooks.

### 3. Cliche & Noise Filter (`p*` vs. Standard AI Softmax)
![Cliche and Noise Filter](assets/screenshots/03-bandpass-kkt-variational-lab.png)

Standard AI softmax (teal) wastes `22.3%` of its probability on thousands of weak tail words. The middle-band filter `p*` (gold) cuts tail waste to `0.00%` and caps dominant choices at `20%`.

### 4. Draft & Print Your Own Work
![Draft and Print Studio](assets/screenshots/04-chapbook-fingerprint-vellum.png)

Write or paste your own poem in dark or light mode to score it live, inspect syllable and rhyme patterns line by line, and download a printable HTML chapbook.

### 5. Six Years of Notebooks Compared
![16 Notebooks Compared](assets/screenshots/05-books-observatory-dk-heatmap.png)

Compares all `16` notebooks side by side and maps how close or far apart each book is in style from `2010` to `2016`.

---

## How the Five Equations Work

At every word $w_t$ in a poem:

1. **Viable Options ($A_\tau$):** Counts how many words make sense at this spot in the line above a probability cutoff $\tau$, instead of blurring everything into a single entropy average.
2. **Surprise Rank ($\operatorname{Leap}$):** Counts how many words were *more* predictable than the word chosen (`0` = most obvious word, `1-4` = normal connecting words, `5-50` = creative turns, `50+` = deep imagery leaps).
3. **Middle-Band Filter ($p^*$):** Reshapes word probabilities so dominant cliches hit a ceiling ($\tau_{\max}$) and weak low-probability tail words drop to exact zero (`0%` noise leak).
4. **Line Resonance ($R$):** Multiplies word surprise (peaking near `6.8 bits`, roughly 1-in-110 odds) by rhythm steadiness, shift in meaning, and word sound.
5. **Originality & Style Distance ($U_K$, $D_K$):** $U_K$ scores a full poem from `0 to 100` (adjusted for length so tiny fragments are not over-rated), while $D_K$ measures the exact style gap between any two poems or notebooks.

| Measure | Formula | What It Tells You |
|---|---|---|
| **Viable Options** ($A_\tau$) | $A_\tau(p) = \sum_x \mathbf{1}[p(x) > \tau]$ | How many real word choices exist above cutoff $\tau$ |
| **Surprise Rank** ($\operatorname{Leap}$) | $\operatorname{Leap}(w_t) = \lvert\{x : p_t(x) > p_t(w_t)\}\rvert$ | How many words were more predictable than $w_t$ |
| **Middle-Band Filter** ($p^*$) | $p_t^*(x) = \operatorname{clip}\!\left(\left[\frac{(\alpha-1)(Q_t(x)-\mu_t^*)}{\alpha\lambda_t}\right]_+^{\frac{1}{\alpha-1}}, 0, \tau_{\max}\right)$ | Caps cliches at $\tau_{\max}$ and cuts weak tail words to `0` |
| **Line Resonance** ($R$) | $R(w) = e^{-\lambda H_{\text{meter}}}\!\left[S\,e^{1-S/S^*}\right]\Delta H_{\text{sem}}(1+\gamma\Phi_{\text{voice}})$ | How surprise ($S^* = 6.8$ bits), rhythm, meaning, and sound align |
| **Style Distance** ($D_K$) | $D_K(p,q) = \int_0^1 \lvert A_\tau(p) - A_\tau(q)\rvert\,d\tau$ | Style gap between two poems or books (`0` = identical) |

---

## What 1,136 First-Draft Poems Show

Full notebook tables and top-10 poem rankings are in [`MATHEMATICAL_ANALYSIS.md`](MATHEMATICAL_ANALYSIS.md).

1. **Almost half of all words jump past the obvious choices:** Across `122,849` scored words, `46.7%` land in the `5-50` creative-turn band, `51.9%` are normal connecting words (`1-4` alternatives), and only `1.4%` pick the single most predictable word.
2. **Average poem originality is `66.1 / 100`** (`67.3 / 100` on full-length poems). Highest-scoring poem: Book I [`#53`](collections/01-2010-2012-poetry-notebook/poems/053.md) (*"My Father never taught me to be a man."*, `84.6 / 100`).
3. **The math groups notebooks from the same period without seeing dates:** Two `2012-2013` notebooks, *AMARANTHINE* (Book III) and *Many Poems, Many Days, Mostly Nights* (Book VII), score closest in style (`D_K = 0.063`), while short `27`-poem *Copper Wire* (Book IV) and `121`-poem *Everything Is Singular* (Book VIII) sit farthest apart (`D_K = 0.523`).

---

## Run It Yourself (or Just Read the Poems)

### Read the Notebooks Here on GitHub
* **Browse all 16 notebooks individually:** [`collections/`](collections/)
* **Read all 1,136 poems in one file:** [`Collected_Poems_Books_I-XVI.md`](Collected_Poems_Books_I-XVI.md)

### Launch the Local Studio
Requires Python `3.10+` with zero external `pip` packages (automatically compiles the optional Rust core when `cargo` is installed):

```bash
git clone https://github.com/Nicholas-Michael-Kloster/poetry.git
cd poetry

# Start the local studio at http://127.0.0.1:8790/ and open your browser
./poetry-engine --open
```

Command-line shortcuts:

```bash
./poetry-engine xray --poem-id 53
./poetry-engine bandpass --text "My Father never taught me to be a"
./poetry-engine score --file collections/01-2010-2012-poetry-notebook/poems/001.md
./poetry-engine compare collections/03-amaranthine/README.md collections/07-many-poems-many-days-mostly-nights/README.md
./poetry-engine chapbook --poem-id 53 --out poem53_chapbook.html
```

For quick offline scoring without starting a server, open [`analysis/web/poetry-math-studio.html`](analysis/web/poetry-math-studio.html) directly in a browser.

---

## The Sixteen Notebooks (2010-2016)

Original spellings, typewriter spacing, dates, `[?]` unclear-word markers, and page indentations match the physical pages.

| Book | Title | Written | Poems | Words | `U_K` | `R_100` | Folder |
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

### Folder Map

```text
poetry/
├── collections/                     # 16 notebooks (Books I-XVI), 1,136 poem files
├── Collected_Poems_Books_I-XVI.md   # All 1,136 poems in one file
├── poetry-engine                    # Launcher for the web studio and CLI
├── analysis/                        # Python + Rust math engine, web UI, and tests
├── MATHEMATICAL_ANALYSIS.md         # Book-by-book scores, rankings, and style distances
├── metadata/                        # JSON poem index (SHA-256) and precomputed scores
└── assets/screenshots/              # Web studio screenshots
```

---

## Tests & License

```bash
cargo test --manifest-path analysis/rust/Cargo.toml
pytest analysis/tests/test_poetry_math.py -v
./poetry-engine prove --json
```

**Nicholas Michael Kloster**

- **Poems (`collections/`, `Collected_Poems_Books_I-XVI.md`):** Copyright (c) 2010-2026 Nicholas Michael Kloster. All Rights Reserved. No part of these literary works may be reproduced, distributed, trained upon, or adapted without written permission from the author.
- **Engine (`analysis/`, `poetry-engine`):** Copyright (c) 2026 Nicholas Michael Kloster. Available for local research, literary analysis, and educational use.
