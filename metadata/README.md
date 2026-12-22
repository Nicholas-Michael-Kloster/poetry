# Corpus Metadata (`metadata/`)

Machine-readable indexes for *Collected Poems (Books I-XVI, 2010-2016)* and the Poetic Resonance Engine.

## Files

- [`index.json`](index.json) - Catalog of all `1,136` poem files across [`../collections/`](../collections/). Each record lists `book`, `poem_number`, `manuscript_heading`, `title_or_first_line`, `timestamp`, `word_count`, `sha256`, and relative `path`.
- [`mathematical_analysis.json`](mathematical_analysis.json) - Precomputed mathematical metrics for all `1,136` poems and `16` books (`U_K(W)`, `R_100`, `R_tau`, `K_band`, N400 competitor counts, sample-confidence status, and the `16x16` cross-book Kloster distance matrix `D_K`).

## Regenerate Metrics

Run from the repository root:

```bash
./poetry-engine corpus --write
```
