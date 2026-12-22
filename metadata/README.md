# Corpus Manifest and Precomputed Metrics (`metadata/`)

Machine-readable indexes and statistical outputs derived from [`../collections/`](../collections/).

* [`index.json`](index.json): SHA-256 manifest for all `1,136` entries (`book`, `poem_number`, `title_or_first_line`, `timestamp`, `word_count`, `sha256`, `path`). `word_count` counts whitespace-delimited manuscript words (`120,996` total).
* [`mathematical_analysis.json`](mathematical_analysis.json): Precomputed Accessible Volume (`A_tau`), bandpass breadth (`K_band`), joint surprisal-prosody scores (`R_100`, `R_tau`), composite diversity index (`U_K`), unbiased U-statistic length gates, and the `16x16` pairwise spectral distance matrix (`D_K`) across `122,849` regex-tokenized lexical words (`10,651` unique types).

Regenerate `mathematical_analysis.json` and [`../MATHEMATICAL_ANALYSIS.md`](../MATHEMATICAL_ANALYSIS.md) from the repository root:

```bash
./poetry-engine corpus --write
```
