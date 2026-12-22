# Math & Web Engine (`analysis/`)

Python and Rust code powering `./poetry-engine`. Zero external runtime dependencies are required.

## Files

- [`poetry_math/accessible_volume.py`](poetry_math/accessible_volume.py) - Viable option count `A_tau(p)`, middle-band solver `p*(x)`, and style distance `D_K(p, q)`.
- [`poetry_math/resonance.py`](poetry_math/resonance.py) - Line resonance `R(w)` and `R_tau(w)`, word surprise rank, and syllable/sound scoring.
- [`poetry_math/uniqueness.py`](poetry_math/uniqueness.py) - Whole-poem originality `U_K(W)` (`0-100`) and poem-length confidence check.
- [`poetry_math/live_engine.py`](poetry_math/live_engine.py) - Builds the in-memory word model across all `1,136` poems (`~430 ms`), runs word-by-word X-rays, renders SVG fingerprints, and exports printable HTML chapbooks.
- [`poetry_math/server.py`](poetry_math/server.py) - Local HTTP server for the web studio (`GET /`, `/api/status`, `/api/poems`, `/api/poem/<id>`, `/api/compare`, `POST /api/analyze`, `/api/bandpass`, `/api/chapbook`, `/api/yin`).
- [`poetry_math/rust_bridge.py`](poetry_math/rust_bridge.py) - Loads the compiled Rust library via `ctypes`, falling back to Python when Rust is not installed.
- [`poetry_math/sympy_proofs.py`](poetry_math/sympy_proofs.py) - SymPy checks verifying the closed-form equations.
- [`rust/`](rust/) - Rust crate (`accessible_volume.rs`, `resonance.rs`, `prosody_yin.rs` for microphone pitch and beat timing).
- [`web/engine-workbench.html`](web/engine-workbench.html) - Local 4-tab web studio served at `http://127.0.0.1:8790/`.
- [`web/poetry-math-studio.html`](web/poetry-math-studio.html) - Single-file offline calculator you can open directly in a browser.
- [`tests/test_poetry_math.py`](tests/test_poetry_math.py) - Automated test suite (`pytest`).

*Note:* The five bars (`STG`, `Dorsal`, `N400`, `PFC+DMN`, `NAcc`) in the studio sidebar are text and rhythm indicators computed from word surprise and syllable timing, not medical or clinical readings.

## Commands

Run from the repository root:

```bash
./poetry-engine --open                                  # Start local web studio
./poetry-engine corpus --write                          # Recompute all 1,136 poem scores
cargo test --manifest-path analysis/rust/Cargo.toml     # Run Rust tests
pytest analysis/tests/test_poetry_math.py -v            # Run Python tests
./poetry-engine prove --json                            # Run SymPy equation checks
```
