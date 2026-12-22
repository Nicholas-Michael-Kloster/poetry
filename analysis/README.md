# Analysis Package (`analysis/`)

Python and Rust implementation, local HTTP interface, static HTML calculator, and test suites invoked by `../poetry-engine`. Module filenames (`resonance.py`, `chapbook`) are preserved for API compatibility. Requires Python `3.10+` with zero external runtime dependencies.

## Modules

* [`poetry_math/accessible_volume.py`](poetry_math/accessible_volume.py): Accessible Volume `A_tau(p)`, bandpass breadth `K_band(p)`, Capped-Tsallis KKT solver `p*(x)`, and spectral distance `D_K(p, q)`.
* [`poetry_math/resonance.py`](poetry_math/resonance.py): Joint surprisal-prosody score `R(w_t)`, two-threshold transition functional `R_tau(w)`, rank exceedance `L_t`, syllable meter entropy `H_meter`, and phonetic ratio `Phi_voice`.
* [`poetry_math/uniqueness.py`](poetry_math/uniqueness.py): Composite lexical diversity index `U_K(W)` (`0-100`), unbiased `M_2` U-statistic length gate `C_meta(W)`, and `2x4` Braille filtration plot renderer.
* [`poetry_math/corpus.py`](poetry_math/corpus.py): Batch evaluator across `collections/` generating `MATHEMATICAL_ANALYSIS.md` and `metadata/mathematical_analysis.json`.
* [`poetry_math/live_engine.py`](poetry_math/live_engine.py): In-memory Witten-Bell and Kneser-Ney trigram model (`10,651` types, `~440 ms` startup), token probability inspector, radial line-cadence SVG generator, and zero-JavaScript printable HTML exporter.
* [`poetry_math/cli.py`](poetry_math/cli.py): Command-line entry point backing `./poetry-engine` (`engine`, `xray`, `bandpass`, `score`, `resonance`, `compare`, `chapbook`, `corpus`, `prove`).
* [`poetry_math/server.py`](poetry_math/server.py): Local HTTP server (`GET /`, `/api/status`, `/api/poems`, `/api/poem/<id>`, `/api/compare`, `POST /api/analyze`, `/api/bandpass`, `/api/chapbook`, `/api/yin`).
* [`poetry_math/rust_bridge.py`](poetry_math/rust_bridge.py): `ctypes` loader for the compiled Rust `cdylib`, falling back to standard-library Python when `cargo` is unavailable.
* [`poetry_math/sympy_proofs.py`](poetry_math/sympy_proofs.py): SymPy symbolic verification of the closed-form KKT, Accessible Volume, and spectral distance identities.
* [`rust/`](rust/): Zero-dependency Rust crate (`accessible_volume.rs`, `resonance.rs`, `prosody_yin.rs` YIN `F_0` pitch and inter-onset entropy estimator).
* [`web/engine-workbench.html`](web/engine-workbench.html): Local four-tab HTTP interface served at `http://127.0.0.1:8790/`.
* [`web/poetry-math-studio.html`](web/poetry-math-studio.html): Standalone static HTML calculator.
* [`tests/test_poetry_math.py`](tests/test_poetry_math.py): Automated Python and Rust-parity test suite (`pytest`).

*Note:* The five sidebar bars (`STG`, `Dorsal`, `N400`, `PFC+DMN`, `NAcc`) in the web interface are computational text and timing proxies derived from lexical surprisal and syllable density, not neurophysiological measurements.

## Commands

Run from the repository root:

```bash
./poetry-engine --open                                  # Launch local HTTP interface
./poetry-engine corpus --write                          # Regenerate corpus JSON and markdown tables
cargo test --manifest-path analysis/rust/Cargo.toml     # Run Rust unit tests
pytest analysis/tests/test_poetry_math.py -v            # Run Python and FFI parity tests
./poetry-engine prove --json                            # Run SymPy symbolic verification
```
