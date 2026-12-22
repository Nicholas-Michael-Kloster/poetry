# Poetic Resonance Engine (`analysis/`)

Python and Rust source code for the **Accessible-Volume Poetic Resonance Engine**, which indexes all `1,136` poems (`122,849` tokenized body words, `10,651` unique word types, `44,730` trigram contexts) and serves the local 4-view web studio and CLI.

## Module Layout

- [`poetry_math/accessible_volume.py`](poetry_math/accessible_volume.py) - Accessible Volume `A_tau(p)`, bandpass integral `K_band(p)`, Capped-Tsallis Bandpass KKT solver `p*(x)`, and Kloster Spectral Distance `D_K(p, q)`.
- [`poetry_math/resonance.py`](poetry_math/resonance.py) - Token and line Poetic Resonance `R(w)` and `R_tau(w)`, Goldilocks surprisal (`S* = 6.8` bits), N400 competitor leap, and syllable/phonetic vocal texture `Phi_voice`.
- [`poetry_math/uniqueness.py`](poetry_math/uniqueness.py) - Whole-poem Word Uniqueness `U_K(W)` (`0..100`) and unbiased finite-sample U-statistic confidence gating.
- [`poetry_math/live_engine.py`](poetry_math/live_engine.py) - `PoeticCorpusEngine`: builds an interpolated Witten-Bell and Kneser-Ney language model over Books I-XVI in `~430 ms`, runs leave-one-out word X-rays, generates `800x520` radial Poetic Fingerprint SVGs, and compiles zero-JavaScript HTML chapbooks.
- [`poetry_math/server.py`](poetry_math/server.py) - Local HTTP JSON server (`GET /`, `GET /api/status`, `GET /api/poems`, `GET /api/poem/<id>`, `GET /api/compare`, `POST /api/analyze`, `POST /api/bandpass`, `POST /api/chapbook`, `POST /api/yin`).
- [`poetry_math/rust_bridge.py`](poetry_math/rust_bridge.py) - `ctypes` bridge to `libpoetic_resonance_engine` with automatic pure-Python fallback.
- [`poetry_math/sympy_proofs.py`](poetry_math/sympy_proofs.py) - Exact SymPy symbolic verification of `7` closed-form identities (`A_tau` layer-cake quadrature, Goldilocks `S*` maximum, KKT zero tail leak, unbiased `M_2` U-statistic).
- [`rust/`](rust/) - Zero-dependency Rust crate (`poetic-resonance-engine`) implementing `accessible_volume.rs`, `resonance.rs`, and `prosody_yin.rs` (YIN fundamental frequency `F_0` pitch detection and prosodic meter entropy `H_meter`).
- [`web/engine-workbench.html`](web/engine-workbench.html) - Local 4-view web studio served by `./poetry-engine`.
- [`web/poetry-math-studio.html`](web/poetry-math-studio.html) - Standalone single-file offline calculator and corpus summary explorer.
- [`tests/test_poetry_math.py`](tests/test_poetry_math.py) - `pytest` suite covering math operators, SymPy proofs, Rust C ABI parity, YIN pitch detection, and HTTP endpoints.

*Advisory Note:* The 5 prosodic readout bars (`STG`, `Dorsal`, `N400`, `PFC+DMN`, `NAcc`) in the web studio report mathematical text and rhythm indicators computed from `H_meter`, syllable density, `S_t`, and `DeltaH_sem`; they are computational text indicators, not clinical or medical measurements.

## Developer Commands

Run from the repository root:

```bash
# Build the optional native Rust shared library
cargo build --release --manifest-path analysis/rust/Cargo.toml

# Start the local web studio at http://127.0.0.1:8790/
./poetry-engine --open

# Recompute all 1,136 poems and update metadata/mathematical_analysis.json + MATHEMATICAL_ANALYSIS.md
./poetry-engine corpus --write

# Run Rust tests, Python tests, and SymPy proofs
cargo test --manifest-path analysis/rust/Cargo.toml
pytest analysis/tests/test_poetry_math.py -v
./poetry-engine prove --json
```
