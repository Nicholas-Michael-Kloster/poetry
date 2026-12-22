# Poetry Math Engine (`analysis/`)

Self-contained mathematical analysis suite unifying **Clean-Room Poetic Resonance (`R(w)`, `R_tau(w)`)** and **Kloster Word Uniqueness (`U_K(W)`)** across *Collected Poems (Books I-XVI, 2010-2016)*.

## Components

- [`poetry_math/`](poetry_math/) - Pure Python 3 standard-library engine (`accessible_volume.py`, `resonance.py`, `uniqueness.py`, `corpus.py`, `cli.py`, `build_studio.py`) plus exact symbolic verification (`sympy_proofs.py`).
- [`rust/`](rust/) - Zero-dependency Rust crate (`poetic-resonance-engine`) implementing `A_tau(p)`, N400 Competitor Leap, Fast-Map Crossover, Capped-Tsallis Bandpass KKT `p*(x)`, `R(w)` / `R_tau(w)`, and C ABI exports (`libpoetic_resonance_engine.so`).
- [`web/poetry-math-studio.html`](web/poetry-math-studio.html) - Single-file zero-CDN interactive calculator and Books I-XVI corpus observatory (sortable 16-book profile + 16x16 cross-book `D_K` spectral distance heatmap).
- [`tests/test_poetry_math.py`](tests/test_poetry_math.py) - Automated `pytest` verification suite covering all equations, SymPy proofs, Rust C ABI parity (`< 1e-12`), CLI, and corpus telemetry artifacts.

## CLI Usage

Run from the repository root:

```bash
# Score any poem or passage with unified U_K(W) + R(w)/R_tau(w)
python3 -m analysis.poetry_math score --file collections/01-2010-2012-poetry-notebook/poems/001.md

# Score clean-room Poetic Resonance R(w) / R_tau(w)
python3 -m analysis.poetry_math resonance --text "Rain on the diner window at three in the morning"

# Compare two manuscripts via exact Kloster Spectral Distance D_K(p, q)
python3 -m analysis.poetry_math compare \
  collections/03-amaranthine/README.md \
  collections/07-many-poems-many-days-mostly-nights/README.md

# Recompute all 1,136 poems across Books I-XVI and regenerate JSON + Markdown reports
python3 -m analysis.poetry_math corpus --write

# Regenerate the zero-CDN interactive studio HTML from metadata/mathematical_analysis.json
python3 -m analysis.poetry_math.build_studio

# Verify exact closed-form identities via SymPy
python3 -m analysis.poetry_math prove --json

# Serve the interactive studio locally on loopback
python3 -m analysis.poetry_math serve --host 127.0.0.1 --port 8789
```

## Verification

```bash
cargo build --manifest-path analysis/rust/Cargo.toml
cargo test --manifest-path analysis/rust/Cargo.toml
pytest analysis/tests/test_poetry_math.py -v
```
