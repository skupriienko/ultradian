#![forbid(unsafe_code)]

//! Pure-std deterministic Rust parity core for chronobiology & ultradian scheduling.

/// Return normalized cognitive energy (0.0..=1.0) for a chronotype at hour 0..=23.
pub fn chronotype_energy_score(chronotype: &str, hour: u8) -> f64 {
    let h = (hour % 24) as f64;
    let peak = match chronotype.trim().to_ascii_lowercase().as_str() {
        "lark" => 9.5,
        "owl" => 17.5,
        _ => 11.5, // third_bird default
    };
    let diff = (h - peak).abs();
    let wrapped_diff = diff.min(24.0 - diff);
    let raw = 1.0 - (wrapped_diff / 12.0);
    raw.clamp(0.1, 1.0)
}

/// Pack task ATP costs into 90/20 ultradian blocks within an ATP budget.
/// Returns (packed_count, total_atp_used).
pub fn pack_ultradian_atp(atp_costs: &[u32], atp_budget: u32) -> (usize, u32) {
    let mut used = 0u32;
    let mut count = 0usize;
    for &cost in atp_costs {
        if used.saturating_add(cost) <= atp_budget {
            used += cost;
            count += 1;
        }
    }
    (count, used)
}

/// Calibrate Hormesis stress-recovery zone.
pub fn calibrate_hormesis(stress: f64, recovery: f64) -> &'static str {
    if stress < 30.0 {
        "underload"
    } else if stress <= 75.0 && recovery >= stress * 0.8 {
        "hormetic"
    } else if stress > 85.0 || recovery < stress * 0.5 {
        "overstrain"
    } else {
        "adaptation_borderline"
    }
}

/// Compute Aequilibrium burnout risk score in 0.0..=100.0.
pub fn aequilibrium_burnout_risk(load: f64, sleep_hours: f64, debt: f64) -> f64 {
    let sleep_deficit = (8.0 - sleep_hours).max(0.0) * 10.0;
    let raw = (load * 0.45) + (debt * 0.35) + sleep_deficit;
    raw.clamp(0.0, 100.0)
}

/// Score circadian commit defect risk in 0.0..=1.0.
pub fn biorhythmic_commit_risk(chronotype: &str, hour: u8, loc_delta: u32) -> f64 {
    let energy = chronotype_energy_score(chronotype, hour);
    let fatigue = 1.0 - energy;
    let size_factor = ((loc_delta as f64) / 500.0).min(1.0);
    (0.65 * fatigue + 0.35 * size_factor).clamp(0.0, 1.0)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_chronotype_peaks() {
        assert!(chronotype_energy_score("lark", 9) > chronotype_energy_score("lark", 22));
        assert!(chronotype_energy_score("owl", 17) > chronotype_energy_score("owl", 6));
    }

    #[test]
    fn test_pack_ultradian_atp() {
        let (cnt, used) = pack_ultradian_atp(&[30, 40, 50, 20], 100);
        assert_eq!(cnt, 3);
        assert_eq!(used, 90);
    }

    #[test]
    fn test_hormesis_and_aequilibrium() {
        assert_eq!(calibrate_hormesis(60.0, 65.0), "hormetic");
        assert_eq!(calibrate_hormesis(20.0, 80.0), "underload");
        assert_eq!(calibrate_hormesis(90.0, 30.0), "overstrain");
        assert!(aequilibrium_burnout_risk(90.0, 5.0, 60.0) > 60.0);
    }

    #[test]
    fn test_biorhythmic_commit_risk() {
        let low = biorhythmic_commit_risk("lark", 9, 40);
        let high = biorhythmic_commit_risk("lark", 2, 450);
        assert!(high > low);
    }
}
