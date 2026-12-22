# Corpus Statistical Summary (Books I-XVI, 2010-2016)

Computed locally across all `16` notebooks in [`collections/`](collections/) via `./poetry-engine corpus`.

## 1. Aggregate Statistics

| Metric | Value |
|---|---:|
| Notebooks | 16 |
| Entries | 1,136 |
| Regex-Tokenized Lexical Words | 122,849 |
| Unique Word Types | 10,651 |
| Entries Meeting U-Statistic Length Threshold | 1,094 (96.3%) |
| Mean Composite Diversity `U_K` (All Entries) | 66.14 / 100 |
| Mean Composite Diversity `U_K` (Length-Qualified) | 67.25 / 100 |
| Mean Joint Surprisal-Prosody Score `R_100` | 26.34 / 100 |
| Intermediate Rank Exceedance (`5 <= L_t <= 50`) | 46.74% |
| Bridge Rank Exceedance (`1 <= L_t <= 4`) | 51.86% |
| Top-Rank Selection (`L_t = 0`) | 1.40% |
| Local Score Peaks | 25,317 |
| Two-Threshold Concentration Transitions | 29,765 |

## 2. Per-Notebook Metrics

| Book | Title | Entries | Lexical Words | Unique Types | Mean `U_K` | Mean `R_100` | Score Peaks | `K_band` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Book I | 2010-2012 Poetry Notebook | 106 | 15,197 | 3,108 | 69.91 | 27.78 | 3,752 | 0.3776 |
| Book II | Alley Sick Mut | 59 | 4,369 | 1,387 | 65.14 | 26.27 | 907 | 0.4186 |
| Book III | AMARANTHINE | 77 | 6,474 | 1,893 | 64.09 | 26.20 | 1,331 | 0.3915 |
| Book IV | Copper Wire | 27 | 1,621 | 795 | 63.21 | 25.84 | 332 | 0.4195 |
| Book V | Parking Lot Blues | 41 | 3,358 | 1,440 | 62.04 | 24.09 | 548 | 0.3607 |
| Book VI | In The Womb of a Tramp | 57 | 4,001 | 1,662 | 62.54 | 25.66 | 714 | 0.3379 |
| Book VII | Many Poems, Many Days, Mostly Nights | 60 | 6,390 | 1,918 | 65.69 | 26.72 | 1,390 | 0.3826 |
| Book VIII | Everything Is Singular (Beauty Is Singular) | 121 | 9,147 | 2,837 | 63.44 | 25.71 | 1,697 | 0.3271 |
| Book IX | Savio Bice & The Graphite Composition Notebook | 73 | 9,678 | 2,161 | 70.71 | 27.34 | 2,139 | 0.4028 |
| Book X | Statues and Insomia | 34 | 4,403 | 1,443 | 69.23 | 27.07 | 903 | 0.4102 |
| Book XI | Hamada Ziba | 35 | 3,390 | 1,224 | 66.04 | 27.17 | 664 | 0.4182 |
| Book XII | A voz na noite | 92 | 6,712 | 2,226 | 64.78 | 26.00 | 1,261 | 0.3330 |
| Book XIII | A yellow House | 99 | 5,767 | 1,992 | 63.04 | 25.52 | 1,080 | 0.3437 |
| Book XIV | The Savage and The Child | 105 | 6,585 | 2,260 | 63.23 | 25.48 | 1,150 | 0.3112 |
| Book XV | Sarajevo | 32 | 6,719 | 1,684 | 71.63 | 26.78 | 1,478 | 0.4317 |
| Book XVI | The Briefcase | 118 | 29,038 | 4,175 | 72.50 | 27.36 | 5,971 | 0.3853 |

## 3. Pairwise Spectral Distance (`D_K`)

Exact `L^1` distance between empirical superlevel curves `A_tau(p)` and `A_tau(q)` (`0` indicates identical rank-frequency distributions).

### Minimum Distance Pairs

| Book A | Book B | `D_K` |
|---|---|---:|
| Book III (AMARANTHINE) | Book VII (Many Poems, Many Days, Mostly Nights) | 0.06331 |
| Book XII (A voz na noite) | Book XIV (The Savage and The Child) | 0.08791 |
| Book II (Alley Sick Mut) | Book X (Statues and Insomia) | 0.09675 |
| Book VII (Many Poems, Many Days, Mostly Nights) | Book XIII (A yellow House) | 0.12912 |
| Book III (AMARANTHINE) | Book XIII (A yellow House) | 0.13235 |

### Maximum Distance Pairs

| Book A | Book B | `D_K` |
|---|---|---:|
| Book IV (Copper Wire) | Book VIII (Everything Is Singular (Beauty Is Singular)) | 0.52314 |
| Book IV (Copper Wire) | Book XIV (The Savage and The Child) | 0.47836 |
| Book IV (Copper Wire) | Book XII (A voz na noite) | 0.46476 |
| Book I (2010-2012 Poetry Notebook) | Book IV (Copper Wire) | 0.46290 |
| Book IV (Copper Wire) | Book XVI (The Briefcase) | 0.45894 |

## 4. Highest-Ranked Length-Qualified Entries

### Top 10 by Composite Diversity Index (`U_K`)

| Rank | Book | Entry | Opening Line / Title | Words | `U_K` | `R_100` |
|---:|---|---|---|---:|---:|---:|
| 1 | Book I | [#53](collections/01-2010-2012-poetry-notebook/poems/053.md) | My Father never taught me to be a man. | 160 | 84.55 | 33.16 |
| 2 | Book XV | [#18](collections/15-sarajevo/poems/018.md) | To a poet. / Eulegy. | 195 | 80.82 | 28.66 |
| 3 | Book I | [#49](collections/01-2010-2012-poetry-notebook/poems/049.md) | The Night Sky is a very perculiar beauty, it's the over-[?all?] | 262 | 80.65 | 32.23 |
| 4 | Book I | [#44](collections/01-2010-2012-poetry-notebook/poems/044.md) | Dead Pioneers, | 187 | 80.45 | 32.84 |
| 5 | Book XVI | [#92](collections/16-the-briefcase/poems/092.md) | what will you do | 392 | 80.28 | 30.96 |
| 6 | Book XV | [#9](collections/15-sarajevo/poems/009.md) | solitude | 190 | 80.00 | 30.93 |
| 7 | Book I | [#62](collections/01-2010-2012-poetry-notebook/poems/062.md) | Here there is nothing, Just crude mornings. The nights kissing a... | 395 | 79.88 | 32.34 |
| 8 | Book I | [#73](collections/01-2010-2012-poetry-notebook/poems/073.md) | The storm began very early. The night was quiet. The dark | 407 | 79.70 | 28.39 |
| 9 | Book IX | [#23](collections/09-savio-bice-and-the-graphite-composition-notebook/poems/023.md) | Why do I write, | 256 | 79.48 | 35.05 |
| 10 | Book I | [#58](collections/01-2010-2012-poetry-notebook/poems/058.md) | For an old man, he had very smooth wrinkles on his face, | 294 | 79.32 | 29.42 |

### Top 10 by Joint Surprisal-Prosody Score (`R_100`)

| Rank | Book | Entry | Opening Line / Title | Words | `R_100` | `U_K` |
|---:|---|---|---|---:|---:|---:|
| 1 | Book IX | [#3](collections/09-savio-bice-and-the-graphite-composition-notebook/poems/003.md) | [?]gold, | 49 | 39.16 | 67.72 |
| 2 | Book VIII | [#32](collections/08-everything-is-singular/poems/032.md) | Cicada disorganized, | 20 | 37.73 | 72.57 |
| 3 | Book VIII | [#30](collections/08-everything-is-singular/poems/030.md) | [?]ing, | 30 | 37.02 | 76.75 |
| 4 | Book III | [#15](collections/03-amaranthine/poems/015.md) | French night, | 89 | 36.37 | 67.61 |
| 5 | Book XI | [#34](collections/11-hamada-ziba/poems/034.md) | Solitude, | 39 | 36.07 | 73.24 |
| 6 | Book VIII | [#1](collections/08-everything-is-singular/poems/001.md) | April, | 23 | 35.91 | 76.16 |
| 7 | Book XIII | [#56](collections/13-a-yellow-house/poems/056.md) | Woman Behind | 31 | 35.68 | 76.85 |
| 8 | Book XIII | [#29](collections/13-a-yellow-house/poems/029.md) | Birds | 39 | 35.46 | 75.37 |
| 9 | Book I | [#35](collections/01-2010-2012-poetry-notebook/poems/035.md) | I find a girls scent, | 111 | 35.15 | 72.17 |
| 10 | Book IX | [#23](collections/09-savio-bice-and-the-graphite-composition-notebook/poems/023.md) | Why do I write, | 256 | 35.05 | 79.48 |

## 5. Reproduction

```bash
./poetry-engine corpus --write
```

Per-entry JSON records and the full `16x16` `D_K` matrix are stored in [`metadata/mathematical_analysis.json`](metadata/mathematical_analysis.json).
