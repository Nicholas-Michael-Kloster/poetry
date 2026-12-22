# Poetic Resonance Engine (`analysis/`)

Python and Rust mathematical engine, HTTP workbench server, offline HTML calculator, and verification suites invoked by `../poetry-engine`. Requires Python `3.10+` with zero external runtime packages.

## Modules

* [`poetry_math/accessible_volume.py`](poetry_math/accessible_volume.py): Accessible Volume `A_tau(p)`, bandpass breadth `K_band(p)`, Capped-Tsallis Bandpass KKT solver `p*(x)`, and Kloster Spectral Distance `D_K(p, q)`.
* [`poetry_math/resonance.py`](poetry_math/resonance.py): Token-level Poetic Resonance `R(w)` and two-threshold crossover functional `R_tau(w)`, Competitor Leap `A_{p_t(w_t)}(p_t)`, syllable meter entropy `H_meter`, and phonetic voice texture `Phi_voice`.
* [`poetry_math/uniqueness.py`](poetry_math/uniqueness.py): Sample-length-calibrated Word Uniqueness `U_K(W)` (`0-100`), unbiased U-statistic confidence gate `C_meta(W)`, and Braille `A_tau` voice crest renderer.
* [`poetry_math/corpus.py`](poetry_math/corpus.py): Batch corpus evaluator across `collections/` writing `MATHEMATICAL_ANALYSIS.md` and `metadata/mathematical_analysis.json`.
* [`poetry_math/live_engine.py`](poetry_math/live_engine.py): In-memory Witten-Bell and Kneser-Ney trigram engine across `10,651` word types (`~440 ms` startup), word-by-word X-ray inspector, radial SVG fingerprint generator, and zero-JavaScript HTML chapbook compiler.
* [`poetry_math/cli.py`](poetry_math/cli.py): Command-line entry point backing `./poetry-engine` (`engine`, `xray`, `bandpass`, `score`, `resonance`, `compare`, `chapbook`, `corpus`, `prove`).
* [`poetry_math/server.py`](poetry_math/server.py): Local HTTP server for the 4-tab workbench (`GET /`, `/api/status`, `/api/poems`, `/api/poem/<id>`, `/api/compare`, `POST /api/analyze`, `/api/bandpass`, `/api/chapbook`, `/api/yin`).
* [`poetry_math/rust_bridge.py`](poetry_math/rust_bridge.py): Loads the compiled Rust `cdylib` via `ctypes` and falls back to standard-library Python when `cargo` is unavailable.
* [`poetry_math/sympy_proofs.py`](poetry_math/sympy_proofs.py): SymPy symbolic checks verifying the closed-form KKT, Accessible Volume, and spectral distance equations.
* [`rust/`](rust/): Zero-dependency Rust crate (`accessible_volume.rs`, `resonance.rs`, `prosody_yin.rs` YIN `F_0` pitch and beat timing estimator).
* [`web/engine-workbench.html`](web/engine-workbench.html): Local 4-tab web workbench served at `http://127.0.0.1:8790/`.
* [`web/poetry-math-studio.html`](web/poetry-math-studio.html): Single-file offline HTML calculator opened directly in a browser.
* [`tests/test_poetry_math.py`](tests/test_poetry_math.py): Python and Rust-parity test suite (`pytest`).

*Advisory note:* The five prosodic sidebar bars (`STG`, `Dorsal`, `N400`, `PFC+DMN`, `NAcc`) in the workbench are computational text and rhythm proxies derived from lexical surprisal and syllable timing, not clinical or medical measurements.

## Commands

Run from the repository root:

```bash
./poetry-engine --open                                  # Launch local 4-tab web workbench
./poetry-engine corpus --write                          # Recompute corpus JSON and markdown tables
cargo test --manifest-path analysis/rust/Cargo.toml     # Run Rust unit tests
pytest analysis/tests/test_poetry_math.py -v            # Run Python and FFI parity tests
./poetry-engine prove --json                            # Run SymPy symbolic proofs
```
