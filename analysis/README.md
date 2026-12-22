# Accessible-Volume Poetic Resonance Engine (`analysis/`)

Live mathematical and prosodic engine uniting **Accessible Volume (`A_tau(p)`)**, **Capped-Tsallis Bandpass KKT Variational Policy (`p*(x)`)**, **Clean-Room Poetic Resonance (`R(w)`, `R_tau(w)`)**, **YIN Fundamental Frequency (`F_0`) Prosody**, and **Kloster Word Uniqueness (`U_K(W)`)** directly over all 1,136 verbatim poems (`Books I-XVI`, `122,849` body words, `10,651` unique vocabulary types, `44,730` trigram contexts).

## Architecture

- [`poetry_math/live_engine.py`](poetry_math/live_engine.py) - `PoeticCorpusEngine`: builds an in-memory Witten-Bell + Kneser-Ney hierarchical poetic language model across all 1,136 poems in ~0.45s, evaluating exact leave-one-out `10,651`-word probability distributions `p_t(w | w_{t-2}, w_{t-1})`, exact integer N400 Competitor Leap `A_{p_t(w_t)}(p_t)` with real competing corpus words, 5-node prosodic information-theoretic proxies (`STG`, `Dorsal`, `N400`, `PFC+DMN`, `NAcc`), 800x520 Radial Poetic Fingerprint SVGs, Zero-JS Printable Chapbook Folios, and exact `D_K(p_A, p_B)` spectral twin search.
- [`poetry_math/server.py`](poetry_math/server.py) - Loopback HTTP JSON API and Mineral Edition Workbench server (`GET /`, `GET /api/status`, `GET /api/poems`, `GET /api/poem/<id>`, `GET /api/compare`, `POST /api/analyze`, `POST /api/bandpass`, `POST /api/chapbook`, `POST /api/yin`).
- [`poetry_math/rust_bridge.py`](poetry_math/rust_bridge.py) - Zero-dependency `ctypes` C ABI bridge to `libpoetic_resonance_engine` with automatic pure-Python fallback.
- [`rust/`](rust/) - Zero-dependency Rust crate (`poetic-resonance-engine`) implementing `accessible_volume.rs`, `resonance.rs`, `prosody_yin.rs` (YIN `F_0` CMNDF pitch detector + inter-onset prosodic entropy `H_meter`), and C ABI exports.
- [`web/engine-workbench.html`](web/engine-workbench.html) - Live 4-view Mineral Edition Workbench (`Nocturnal Obsidian #090B0E` & `Daylight Vellum #F4F1E8`):
  1. **Books I-XVI Live X-Ray & Word-Chip Pacer** (1,136-poem search/filter, 2D-staggered word-chip pacer, Spacebar beat-tap lock, live YIN `F_0` microphone prosody, `R_100` & `A_{0.02}` waveform, Goldilocks `S* = 6.8` phase portrait, 5-node proxies, corpus competitors, and `D_K` spectral twins)
  2. **Bandpass KKT Variational Lab** (live Rust `p*(x)` vs. Softmax tail-leak bars, right-continuous `A_tau(p*)` staircase, `Sample & Append`, and `Diverge -> Crystallize` trajectory continuation)
  3. **Custom Verse & Zero-JS Chapbook Compiler** (live 10,651-word corpus evaluation, 800x520 Radial Poetic Fingerprint SVG, syllable/rhyme cadence table, and downloadable Zero-JS print folio)
  4. **16-Book Observatory & 16x16 `D_K` Spectral Distance Matrix**
- [`web/poetry-math-studio.html`](web/poetry-math-studio.html) - Standalone offline single-file calculator and embedded Books I-XVI summary explorer.
- [`tests/test_poetry_math.py`](tests/test_poetry_math.py) - Automated `pytest` suite covering all equations, SymPy symbolic proofs, Rust C ABI & YIN DSP parity, live 1,136-poem corpus engine, and HTTP API endpoints.

## Launch the Live Engine

Run from the repository root:

```bash
# Compile release Rust C ABI engine (optional; auto-detected at startup)
cargo build --release --manifest-path analysis/rust/Cargo.toml

# Start the live Accessible-Volume Poetic Resonance Engine on http://127.0.0.1:8790/
python3 -m analysis.poetry_math engine --host 127.0.0.1 --port 8790
```

## CLI Commands

```bash
# Run live corpus-trained X-ray + spectral twin search on any poem ID (1..1136)
python3 -m analysis.poetry_math xray --poem-id 53

# Score any file or text with unified U_K(W) + R(w)/R_tau(w)
python3 -m analysis.poetry_math score --file collections/01-2010-2012-poetry-notebook/poems/001.md

# Compare two manuscripts via exact Kloster Spectral Distance D_K(p, q)
python3 -m analysis.poetry_math compare \
  collections/03-amaranthine/README.md \
  collections/07-many-poems-many-days-mostly-nights/README.md

# Recompute all 1,136 poems and regenerate metadata/mathematical_analysis.json + MATHEMATICAL_ANALYSIS.md
python3 -m analysis.poetry_math corpus --write

# Verify exact closed-form identities via SymPy
python3 -m analysis.poetry_math prove --json

# Run Rust + Python test suites
cargo test --manifest-path analysis/rust/Cargo.toml
pytest analysis/tests/test_poetry_math.py -v
```
