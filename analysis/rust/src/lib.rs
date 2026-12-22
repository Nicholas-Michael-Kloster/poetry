pub mod accessible_volume;
pub mod prosody_yin;
pub mod resonance;

use std::slice;

use crate::accessible_volume::{accessible_volume, n400_leap_at_prob, solve_bandpass_kkt};
use crate::prosody_yin::{compute_prosodic_entropy, detect_pitch_yin};
use crate::resonance::{
    compute_r_tau_step, GAMMA_VOICE_DEFAULT, LAMBDA_METER_DEFAULT, S_STAR_DEFAULT,
};

/// C ABI: YIN pitch estimator returning F0 Hz (or -1.0 if unvoiced) and writing `[clarity, rms]` to `out_meta`.
#[no_mangle]
pub unsafe extern "C" fn zoe_detect_pitch_yin_f32(
    samples_ptr: *const f32,
    len: usize,
    sample_rate: f64,
    out_meta_ptr: *mut f64,
) -> f64 {
    if samples_ptr.is_null() || len == 0 {
        return -1.0;
    }
    let samples = unsafe { slice::from_raw_parts(samples_ptr, len) };
    let (f0, clarity, rms) = detect_pitch_yin(samples, sample_rate, 70.0, 520.0, 0.15);
    if !out_meta_ptr.is_null() {
        let out_m = unsafe { slice::from_raw_parts_mut(out_meta_ptr, 2) };
        out_m[0] = clarity;
        out_m[1] = rms;
    }
    f0.unwrap_or(-1.0)
}

/// C ABI: Inter-onset prosodic entropy `H_meter` (bits); writes `prosodic_lock` to `out_lock_ptr`.
#[no_mangle]
pub unsafe extern "C" fn zoe_compute_prosodic_entropy_f64(
    intervals_ptr: *const f64,
    len: usize,
    lambda_meter: f64,
    out_lock_ptr: *mut f64,
) -> f64 {
    if intervals_ptr.is_null() || len == 0 {
        return 0.22;
    }
    let iv = unsafe { slice::from_raw_parts(intervals_ptr, len) };
    let (h_bits, lock) = compute_prosodic_entropy(iv, lambda_meter);
    if !out_lock_ptr.is_null() {
        unsafe { *out_lock_ptr = lock };
    }
    h_bits
}

/// C ABI: Exact superlevel count A_tau(p) over a contiguous f64 probability slice.
#[no_mangle]
pub unsafe extern "C" fn zoe_accessible_volume_f64(
    probs_ptr: *const f64,
    len: usize,
    tau: f64,
) -> usize {
    if probs_ptr.is_null() || len == 0 {
        return 0;
    }
    let probs = unsafe { slice::from_raw_parts(probs_ptr, len) };
    accessible_volume(probs, tau)
}

/// C ABI: Exact integer N400 Competitor Leap A_{p_t(w_t)}(p_t).
#[no_mangle]
pub unsafe extern "C" fn zoe_n400_leap_f64(
    probs_ptr: *const f64,
    len: usize,
    chosen_prob: f64,
) -> usize {
    if probs_ptr.is_null() || len == 0 {
        return 0;
    }
    let probs = unsafe { slice::from_raw_parts(probs_ptr, len) };
    n400_leap_at_prob(probs, chosen_prob)
}

/// C ABI: Two-threshold Accessible-Volume transition functional R_tau(w_t).
#[no_mangle]
pub unsafe extern "C" fn zoe_compute_r_tau_step_f64(
    prev_ptr: *const f64,
    curr_ptr: *const f64,
    len: usize,
    surprisal_bits: f64,
    h_meter: f64,
    phi_voice: f64,
    tau_low: f64,
    tau_high: f64,
) -> f64 {
    if prev_ptr.is_null() || curr_ptr.is_null() || len == 0 {
        return 0.0;
    }
    let prev = unsafe { slice::from_raw_parts(prev_ptr, len) };
    let curr = unsafe { slice::from_raw_parts(curr_ptr, len) };
    compute_r_tau_step(
        prev,
        curr,
        surprisal_bits,
        h_meter,
        phi_voice,
        tau_low,
        tau_high,
        S_STAR_DEFAULT,
        LAMBDA_METER_DEFAULT,
        GAMMA_VOICE_DEFAULT,
    )
}

/// C ABI: Exact Capped-Tsallis Bandpass KKT solver p*(x).
/// Writes `len` optimal probabilities to `out_p_ptr` and 5 metadata floats to `out_meta_ptr`:
/// `[mu_star, kkt_residual, tail_leak, support_size as f64, capped_count as f64]`.
/// Returns 0 on success, -1 on invalid inputs.
#[no_mangle]
pub unsafe extern "C" fn zoe_solve_bandpass_kkt_f64(
    q_ptr: *const f64,
    len: usize,
    alpha: f64,
    lam: f64,
    tau_max: f64,
    out_p_ptr: *mut f64,
    out_meta_ptr: *mut f64,
) -> i32 {
    if q_ptr.is_null() || out_p_ptr.is_null() || out_meta_ptr.is_null() || len == 0 {
        return -1;
    }
    let q = unsafe { slice::from_raw_parts(q_ptr, len) };
    match solve_bandpass_kkt(q, alpha, lam, tau_max) {
        Ok(sol) => {
            let out_p = unsafe { slice::from_raw_parts_mut(out_p_ptr, len) };
            out_p.copy_from_slice(&sol.p_star);
            let out_meta = unsafe { slice::from_raw_parts_mut(out_meta_ptr, 5) };
            out_meta[0] = sol.mu_star;
            out_meta[1] = sol.kkt_residual;
            out_meta[2] = sol.tail_leak;
            out_meta[3] = sol.support_size as f64;
            out_meta[4] = sol.capped_count as f64;
            0
        }
        Err(_) => -1,
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::accessible_volume::{
        accessible_volume, classify_n400_leap, detect_fast_map_crossover, fsum, n400_leap,
        solve_bandpass_kkt, LeapRegime,
    };
    use crate::resonance::{
        compute_r_tau_sequence, compute_r_tau_step, compute_token_resonance, evaluate_poetic_token,
        is_chill_peak, zoe_compute_token_resonance_f64, TrajectoryPhase, GAMMA_VOICE_DEFAULT,
        LAMBDA_METER_DEFAULT, S_STAR_DEFAULT, TAU_HIGH_DEFAULT, TAU_LOW_DEFAULT,
    };

    #[test]
    fn test_goldilocks_peak_at_s_star() {
        let peak = compute_token_resonance(
            S_STAR_DEFAULT, 0.0, 1.0, 1.0, S_STAR_DEFAULT, LAMBDA_METER_DEFAULT, GAMMA_VOICE_DEFAULT,
        );
        let low = compute_token_resonance(
            2.0, 0.0, 1.0, 1.0, S_STAR_DEFAULT, LAMBDA_METER_DEFAULT, GAMMA_VOICE_DEFAULT,
        );
        let high = compute_token_resonance(
            14.0, 0.0, 1.0, 1.0, S_STAR_DEFAULT, LAMBDA_METER_DEFAULT, GAMMA_VOICE_DEFAULT,
        );
        assert!((peak.r_100 - 100.0).abs() < 1e-12);
        assert!(peak.r_val > low.r_val && peak.r_val > high.r_val);
        assert!(is_chill_peak(S_STAR_DEFAULT, 0.1, 0.8, peak.r_val, S_STAR_DEFAULT, 0.35, 0.25, 1.5));
    }

    #[test]
    fn test_n400_leap_and_fast_map_crossover() {
        let prev = vec![0.10; 10];
        let curr = vec![0.60, 0.20, 0.10, 0.05, 0.05, 0.0, 0.0, 0.0, 0.0, 0.0];
        assert_eq!(accessible_volume(&prev, TAU_LOW_DEFAULT), 10);
        assert!(detect_fast_map_crossover(&prev, &curr, TAU_LOW_DEFAULT, TAU_HIGH_DEFAULT));
        let r_tau = compute_r_tau_step(
            &prev, &curr, 5.5, 0.1, 0.8, TAU_LOW_DEFAULT, TAU_HIGH_DEFAULT,
            S_STAR_DEFAULT, LAMBDA_METER_DEFAULT, GAMMA_VOICE_DEFAULT,
        );
        assert!(r_tau > 0.0);
        assert!((compute_r_tau_sequence(&[r_tau, r_tau]) - 2.0 * r_tau).abs() < 1e-12);
        assert_eq!(n400_leap(&curr, 0.60), 0);
        assert_eq!(classify_n400_leap(0), (LeapRegime::Cliche, true));
        assert_eq!(classify_n400_leap(12), (LeapRegime::SweetSpotPoeticTurn, true));
        assert_eq!(classify_n400_leap(60), (LeapRegime::HighDivergence, false));
    }

    #[test]
    fn test_diverge_to_crystallize_and_kkt_plateau() {
        let q = vec![4.2, 3.5, 2.9, 2.3, 1.8, 1.1, 0.8, 0.4];
        let prev = vec![0.125; 8];
        let div = evaluate_poetic_token(
            &q, &prev, 1, 2, 10, false, false, 2.0, 0.6, 0.35, 8.0, 0.4, 0.1, 0.7, 0.8,
        ).unwrap();
        assert_eq!(div.phase, TrajectoryPhase::Diverge);
        assert!((fsum(&div.policy.p_star) - 1.0).abs() < 1e-12);
        assert_eq!(div.policy.tail_leak, 0.0);

        let cry = evaluate_poetic_token(
            &q, &prev, 0, 8, 10, true, true, 2.0, 0.6, 0.35, 8.0, 0.4, 0.1, 0.9, 0.9,
        ).unwrap();
        assert_eq!(cry.phase, TrajectoryPhase::Crystallize);
        assert!(cry.tau_max_eff >= 0.82);
        assert!((fsum(&cry.policy.p_star) - 1.0).abs() < 1e-12);

        let plat = solve_bandpass_kkt(&[4.2, 3.5, 2.9, 2.3, 1.8, 1.1], 6.0, 0.5, 0.25).unwrap();
        assert!((fsum(&plat.p_star) - 1.0).abs() < 1e-12);
        assert_eq!(plat.capped_count, 4);
        assert!(plat.kkt_residual < 1e-12);
    }

    #[test]
    fn test_c_abi_exports() {
        let probs = [0.45_f64, 0.25, 0.15, 0.10, 0.05];
        let q = [3.2_f64, 2.7, 2.1, 1.4, 0.8, 0.1];
        let mut out_p = [0.0_f64; 6];
        let mut out_meta = [0.0_f64; 5];
        unsafe {
            assert_eq!(zoe_accessible_volume_f64(probs.as_ptr(), probs.len(), 0.12), 3);
            assert_eq!(zoe_n400_leap_f64(probs.as_ptr(), probs.len(), 0.15), 2);
            let r = zoe_compute_token_resonance_f64(6.8, 0.1, 0.8, 0.6);
            assert!(r > 5.0);
            let rc = zoe_solve_bandpass_kkt_f64(
                q.as_ptr(), q.len(), 1.75, 0.35, 0.30, out_p.as_mut_ptr(), out_meta.as_mut_ptr()
            );
            assert_eq!(rc, 0);
            assert!((fsum(&out_p) - 1.0).abs() < 1e-12);
            assert!(out_meta[1] < 1e-12);
            assert_eq!(out_meta[2], 0.0);
        }
    }
}
