# Data & Indexes (`metadata/`)

- [`index.json`](index.json) - Index of all `1,136` poem files (`book`, `poem_number`, `title_or_first_line`, `timestamp`, `word_count`, `sha256`, `path`).
- [`mathematical_analysis.json`](mathematical_analysis.json) - Precomputed scores for every poem and notebook, plus the `16x16` style-distance matrix `D_K`.

Regenerate from the repository root with `./poetry-engine corpus --write`.
