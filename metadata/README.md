# Corpus Index and Precomputed Scores (`metadata/`)

Machine-readable manuscript indexes and precomputed score tables generated from [`../collections/`](../collections/).

* [`index.json`](index.json): SHA-256 manifest for all `1,136` poem files (`book`, `poem_number`, `title_or_first_line`, `timestamp`, `word_count`, `sha256`, `path`), where `word_count` records whitespace-delimited manuscript words (`120,996` total).
* [`mathematical_analysis.json`](mathematical_analysis.json): Precomputed Accessible Volume (`A_tau`), bandpass breadth (`K_band`), Poetic Resonance (`R_100`, `R_tau`), Word Uniqueness (`U_K`), U-statistic sample-length confidence gates, and the `16x16` pairwise Kloster Spectral Distance matrix (`D_K`) across `122,849` regex-tokenized lexical words (`10,651` unique word types).

Regenerate `mathematical_analysis.json` and [`../MATHEMATICAL_ANALYSIS.md`](../MATHEMATICAL_ANALYSIS.md) from the repository root:

```bash
./poetry-engine corpus --write
```
