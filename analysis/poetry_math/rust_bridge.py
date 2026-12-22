"""Native Rust C ABI bridge for `libpoetic_resonance_engine` with exact Python stdlib fallback."""

from __future__ import annotations

import ctypes
from pathlib import Path
import sys
from typing import Any, Sequence

from .accessible_volume import accessible_volume, solve_capped_tsallis
from .resonance import compute_token_resonance


class RustResonanceBridge:
    """Zero-dependency ctypes bridge to `analysis/rust` cdylib if compiled."""

    def __init__(self, repo_root: Path | None = None) -> None:
        root = repo_root or Path(__file__).resolve().parents[2]
        ext = ".dylib" if sys.platform == "darwin" else (".dll" if sys.platform == "win32" else ".so")
        lib_name = ("poetic_resonance_engine" if sys.platform == "win32" else "libpoetic_resonance_engine") + ext
        candidates = [
            root / "analysis" / "rust" / "target" / "release" / lib_name,
            root / "analysis" / "rust" / "target" / "debug" / lib_name,
        ]
        self.lib_path: Path | None = None
        self._lib: ctypes.CDLL | None = None
        for cand in candidates:
            if cand.exists():
                try:
                    lib = ctypes.CDLL(str(cand))
                    lib.zoe_compute_token_resonance_f64.argtypes = [ctypes.c_double] * 4
                    lib.zoe_compute_token_resonance_f64.restype = ctypes.c_double

                    lib.zoe_accessible_volume_f64.argtypes = [
                        ctypes.POINTER(ctypes.c_double),
                        ctypes.c_size_t,
                        ctypes.c_double,
                    ]
                    lib.zoe_accessible_volume_f64.restype = ctypes.c_size_t

                    lib.zoe_n400_leap_f64.argtypes = [
                        ctypes.POINTER(ctypes.c_double),
                        ctypes.c_size_t,
                        ctypes.c_double,
                    ]
                    lib.zoe_n400_leap_f64.restype = ctypes.c_size_t

                    lib.zoe_solve_bandpass_kkt_f64.argtypes = [
                        ctypes.POINTER(ctypes.c_double),
                        ctypes.c_size_t,
                        ctypes.c_double,
                        ctypes.c_double,
                        ctypes.c_double,
                        ctypes.POINTER(ctypes.c_double),
                        ctypes.POINTER(ctypes.c_double),
                    ]
                    lib.zoe_solve_bandpass_kkt_f64.restype = ctypes.c_int

                    if hasattr(lib, "zoe_detect_pitch_yin_f32"):
                        lib.zoe_detect_pitch_yin_f32.argtypes = [
                            ctypes.POINTER(ctypes.c_float),
                            ctypes.c_size_t,
                            ctypes.c_double,
                            ctypes.POINTER(ctypes.c_double),
                        ]
                        lib.zoe_detect_pitch_yin_f32.restype = ctypes.c_double
                    self._lib = lib
                    self.lib_path = cand
                    break
                except OSError:
                    continue

    @property
    def active(self) -> bool:
        return self._lib is not None

    @property
    def backend_name(self) -> str:
        if self._lib is not None and self.lib_path is not None:
            profile = self.lib_path.parent.name
            return f"rust-cdylib ({profile})"
        return "python-stdlib"

    def token_resonance(
        self,
        surprisal_bits: float,
        h_meter: float,
        delta_h_sem: float,
        phi_voice: float,
    ) -> float:
        if self._lib is not None:
            return float(
                self._lib.zoe_compute_token_resonance_f64(
                    surprisal_bits, h_meter, delta_h_sem, phi_voice
                )
            )
        return compute_token_resonance(surprisal_bits, h_meter, delta_h_sem, phi_voice)

    def solve_bandpass(
        self,
        q_scores: Sequence[float],
        alpha: float = 1.75,
        lam: float = 0.35,
        tau_max: float = 0.25,
    ) -> dict[str, Any]:
        n = len(q_scores)
        eff_tau_max = max(tau_max, 1.0 / max(1, n) + 1e-6)
        eff_tau_max = min(1.0, eff_tau_max)
        if self._lib is not None and n > 0:
            arr_t = ctypes.c_double * n
            meta_t = ctypes.c_double * 5
            q_arr = arr_t(*[float(v) for v in q_scores])
            out_p = arr_t()
            out_meta = meta_t()
            rc = int(
                self._lib.zoe_solve_bandpass_kkt_f64(
                    q_arr, n, float(alpha), float(lam), float(eff_tau_max), out_p, out_meta
                )
            )
            if rc == 0:
                return {
                    "backend": self.backend_name,
                    "probs": [float(out_p[i]) for i in range(n)],
                    "mu_star": float(out_meta[0]),
                    "kkt_residual": float(out_meta[1]),
                    "tail_leak": float(out_meta[2]),
                    "support_size": int(round(out_meta[3])),
                    "capped_count": int(round(out_meta[4])),
                    "alpha": alpha,
                    "lam": lam,
                    "tau_max": eff_tau_max,
                }

        sol = solve_capped_tsallis(q_scores, alpha=alpha, lam=lam, tau_max=eff_tau_max)
        return {
            "backend": "python-stdlib",
            "probs": sol.probs,
            "mu_star": sol.mu,
            "kkt_residual": sol.kkt_max_residual,
            "tail_leak": sol.tail_leak,
            "support_size": sol.support_size,
            "capped_count": sol.cliche_capped_count,
            "alpha": alpha,
            "lam": lam,
            "tau_max": eff_tau_max,
        }

    def a_tau(self, probs: Sequence[float], tau: float) -> int:
        if self._lib is not None and len(probs) > 0:
            n = len(probs)
            arr = (ctypes.c_double * n)(*[float(v) for v in probs])
            return int(self._lib.zoe_accessible_volume_f64(arr, n, float(tau)))
        return accessible_volume(probs, tau, normalize=False)

    def detect_pitch_yin(self, samples: Sequence[float], sample_rate: float = 44100.0) -> dict[str, Any]:
        if self._lib is not None and hasattr(self._lib, "zoe_detect_pitch_yin_f32") and len(samples) >= 64:
            n = len(samples)
            s_arr = (ctypes.c_float * n)(*[float(v) for v in samples])
            meta = (ctypes.c_double * 2)()
            f0 = float(self._lib.zoe_detect_pitch_yin_f32(s_arr, n, float(sample_rate), meta))
            return {
                "f0_hz": round(f0, 2) if f0 > 0.0 else None,
                "clarity": round(float(meta[0]), 4),
                "rms_energy": round(float(meta[1]), 5),
                "backend": self.backend_name,
            }
        return {"f0_hz": None, "clarity": 0.0, "rms_energy": 0.0, "backend": "python-stdlib"}
