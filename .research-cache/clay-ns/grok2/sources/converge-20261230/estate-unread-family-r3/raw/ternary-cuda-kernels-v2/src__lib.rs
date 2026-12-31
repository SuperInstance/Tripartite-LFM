//! # ternary-cuda-kernels-v2
//!
//! GPU-accelerated music cognition patterns compiled to PTX — v2.
//!
//! Six CUDA kernels loaded at runtime:
//! **v1 kernels:**
//! - `jam_session_kernel`: Run 10,000 jam sessions in parallel on GPU
//! - `ternary_matmul_kernel`: Ternary matrix multiply via XNOR+popcount
//! - `harmony_reduce_kernel`: Reduce harmony scores across all sessions
//!
//! **v2 kernels:**
//! - `groove_scheduler_kernel`: Agent-groove swing scheduling on GPU
//! - `voice_leading_kernel`: Optimal voice leading assignment on GPU
//! - `harmony_remap_kernel`: Remap harmony scores to ternary decisions
//!
//! PTX compiled from kernels/*.cu via nvcc -arch=sm_75.
//! Host code loads PTX dynamically — no CUDA runtime dependency.
//! CPU reference implementations provided for all 6 kernels.

// ═══════════════════════════════════════════════════════════════════
// § Ternary Primitives
// ═══════════════════════════════════════════════════════════════════

/// 2-bit ternary packing: -1→0b00, 0→0b01, +1→0b10
pub fn pack_trit(v: i8) -> u8 {
    match v {
        -1 => 0b00,
        0 => 0b01,
        1 => 0b10,
        _ => 0b01,
    }
}

/// Unpack a 2-bit trit back to i8.
pub fn unpack_trit(bits: u8) -> i8 {
    match bits & 0x3 {
        0 => -1,
        1 => 0,
        2 => 1,
        _ => 0,
    }
}

/// Pack 16 ternary values into one u32.
pub fn pack_16_trits(values: &[i8]) -> u32 {
    let mut packed = 0u32;
    for (i, &v) in values.iter().take(16).enumerate() {
        packed |= (pack_trit(v) as u32) << (i * 2);
    }
    packed
}

/// Unpack a u32 into 16 ternary values.
pub fn unpack_16_trits(packed: u32) -> [i8; 16] {
    let mut out = [0i8; 16];
    for i in 0..16 {
        out[i] = unpack_trit(((packed >> (i * 2)) & 0x3) as u8);
    }
    out
}

// ═══════════════════════════════════════════════════════════════════
// § Z₃ Arithmetic
// ═══════════════════════════════════════════════════════════════════

/// Z₃ addition — explicit match on all 9 pairs.
pub fn tadd(a: i8, b: i8) -> i8 {
    match (a, b) {
        (-1, -1) => 1,
        (-1, 0) => -1,
        (-1, 1) => 0,
        (0, -1) => -1,
        (0, 0) => 0,
        (0, 1) => 1,
        (1, -1) => 0,
        (1, 0) => 1,
        (1, 1) => -1,
        _ => 0,
    }
}

/// Z₃ multiplication.
pub fn tmul(a: i8, b: i8) -> i8 {
    a * b
}

// ═══════════════════════════════════════════════════════════════════
// § v1: Jam Session (CPU Reference)
// ═══════════════════════════════════════════════════════════════════

/// Harmony score from consonance and dissonance counts.
pub fn harmony_score(consonance: i64, dissonance: i64) -> i64 {
    consonance - dissonance
}

/// Compute harmony for a set of ternary voice outputs.
pub fn compute_harmony(voices: &[i8]) -> (i64, i64) {
    let mut consonance = 0i64;
    let mut dissonance = 0i64;
    for i in 0..voices.len() {
        for j in (i + 1)..voices.len() {
            let (a, b) = (voices[i], voices[j]);
            if a != 0 && b != 0 && a != b {
                dissonance += 1;
            } else if a != 0 && b != 0 && a == b {
                consonance += 1;
            }
        }
    }
    (consonance, dissonance)
}

/// Apply an improv rule to generate the next note.
pub fn apply_rule(prev: i8, tendency: i8, rule: u8) -> i8 {
    match rule {
        0 => tendency,
        1 => tadd(prev, tendency),
        2 => tadd(prev, -tendency),
        3 => {
            if prev > 0 {
                prev - 1
            } else if prev < 0 {
                prev + 1
            } else {
                0
            }
        }
        _ => tendency,
    }
}

/// Mix multiple voice outputs into one ternary value.
pub fn mix_voices(voices: &[i8]) -> i8 {
    let sum: i32 = voices.iter().map(|&v| v as i32).sum();
    if sum > 0 { 1 } else if sum < 0 { -1 } else { 0 }
}

/// Run a jam session on CPU (v1 reference).
pub fn jam_session_cpu(n_voices: usize, n_ticks: usize, tendencies: &[i8], rules: &[u8]) -> (Vec<i8>, i64, i64) {
    let mut voices = vec![0i8; n_voices];
    let mut output = Vec::with_capacity(n_ticks);
    let mut consonance = 0i64;
    let mut dissonance = 0i64;

    for _ in 0..n_ticks {
        for v in 0..n_voices {
            voices[v] = apply_rule(voices[v], tendencies[v], rules[v]);
        }
        let (c, d) = compute_harmony(&voices);
        consonance += c;
        dissonance += d;
        output.push(mix_voices(&voices));
    }
    (output, consonance, dissonance)
}

// ═══════════════════════════════════════════════════════════════════
// § v2: Groove Scheduler (CPU Reference)
// ═══════════════════════════════════════════════════════════════════

/// Swing offset for a given tick and swing depth.
pub fn swing_offset(tick: usize, swing_depth: i8) -> i8 {
    if tick % 2 == 1 { swing_depth } else { 0 }
}

/// Check if a history buffer has a stale pattern (all same value in window).
pub fn is_stale_pattern(history: &[i8], window: usize) -> bool {
    if history.len() < window { return false; }
    let val = history[history.len() - 1];
    history[history.len() - window..].iter().all(|&h| h == val)
}

/// Run groove scheduling on CPU for N agents across T ticks.
/// Returns (decisions, stale_counts_per_agent).
pub fn groove_scheduler_cpu(
    n_agents: usize,
    n_ticks: usize,
    swing_depths: &[i8],
    initial_pockets: &[i8],
) -> (Vec<Vec<i8>>, Vec<i64>) {
    let mut pockets = initial_pockets.to_vec();
    let mut histories: Vec<Vec<i8>> = vec![vec![0i8; 16]; n_agents];
    let mut decisions: Vec<Vec<i8>> = vec![vec![0i8; n_ticks]; n_agents];
    let mut stale_counts = vec![0i64; n_agents];

    for tick in 0..n_ticks {
        for agent in 0..n_agents {
            let offset = swing_offset(tick, swing_depths[agent]);
            let pocket = pockets[agent];
            let decision = tadd(pocket, offset);

            // Update history
            for h in 0..15 {
                histories[agent][h] = histories[agent][h + 1];
            }
            histories[agent][15] = decision;

            // Stale detection
            if is_stale_pattern(&histories[agent], 8) {
                stale_counts[agent] += 1;
                let flipped = -decision;
                decisions[agent][tick] = flipped;
                pockets[agent] = flipped;
                histories[agent][15] = flipped;
            } else {
                decisions[agent][tick] = decision;
                pockets[agent] = decision;
            }
        }
    }
    (decisions, stale_counts)
}

// ═══════════════════════════════════════════════════════════════════
// § v2: Voice Leading (CPU Reference)
// ═══════════════════════════════════════════════════════════════════

/// Ternary vector distance: count differing positions.
pub fn ternary_distance(a: &[i8], b: &[i8]) -> i32 {
    a.iter().zip(b.iter()).map(|(&x, &y)| if x != y { 1 } else { 0 }).sum()
}

/// Greedy nearest-neighbor voice leading on CPU.
/// Returns (assignment, total_distance) where assignment[i] = which target voice i maps to.
pub fn voice_leading_cpu(current: &[Vec<i8>], target: &[Vec<i8>]) -> (Vec<usize>, i32) {
    let n = current.len();
    assert_eq!(n, target.len());
    let mut cost = vec![vec![0i32; n]; n];
    for i in 0..n {
        for j in 0..n {
            cost[i][j] = ternary_distance(&current[i], &target[j]);
        }
    }

    let mut assignment = vec![0usize; n];
    let mut used = vec![false; n];
    let mut total_dist = 0i32;

    for i in 0..n {
        let mut best_cost = i32::MAX;
        let mut best_j = 0;
        for j in 0..n {
            if !used[j] && cost[i][j] < best_cost {
                best_cost = cost[i][j];
                best_j = j;
            }
        }
        assignment[i] = best_j;
        used[best_j] = true;
        total_dist += best_cost;
    }
    (assignment, total_dist)
}

// ═══════════════════════════════════════════════════════════════════
// § v2: Harmony Remap (CPU Reference)
// ═══════════════════════════════════════════════════════════════════

/// Classify a harmony score as productive (+1), stale (-1), or landed (0).
pub fn classify_harmony(score: i64) -> i8 {
    if score > 0 { 1 } else if score < 0 { -1 } else { 0 }
}

/// Remap harmony scores to ternary decisions on CPU.
/// Returns (classifications, aggregate_counts [productive, stale, landed], global_score).
pub fn harmony_remap_cpu(scores: &[i64]) -> (Vec<i8>, [i64; 3], i64) {
    let mut classifications = Vec::with_capacity(scores.len());
    let mut agg = [0i64; 3]; // productive, stale, landed
    let mut global = 0i64;

    for &score in scores {
        let cls = classify_harmony(score);
        classifications.push(cls);
        match cls {
            1 => agg[0] += 1,
            -1 => agg[1] += 1,
            _ => agg[2] += 1,
        }
        global += score;
    }
    (classifications, agg, global)
}

// ═══════════════════════════════════════════════════════════════════
// § PTX Loading
// ═══════════════════════════════════════════════════════════════════

/// PTX kernel metadata.
pub struct PtxKernel {
    pub name: &'static str,
    pub ptx: &'static [u8],
}

/// Load all compiled PTX kernels (v1 + v2).
pub fn load_ptx() -> Vec<PtxKernel> {
    vec![
        // v1 kernels
        PtxKernel { name: "jam_session_kernel", ptx: include_bytes!("../kernels/ternary_jam.ptx") },
        PtxKernel { name: "ternary_matmul_kernel", ptx: include_bytes!("../kernels/ternary_jam.ptx") },
        PtxKernel { name: "harmony_reduce_kernel", ptx: include_bytes!("../kernels/ternary_jam.ptx") },
        // v2 kernels
        PtxKernel { name: "groove_scheduler_kernel", ptx: include_bytes!("../kernels/groove_scheduler.ptx") },
        PtxKernel { name: "voice_leading_kernel", ptx: include_bytes!("../kernels/voice_leading.ptx") },
        PtxKernel { name: "harmony_remap_kernel", ptx: include_bytes!("../kernels/harmony_remap.ptx") },
    ]
}

// ═══════════════════════════════════════════════════════════════════
// § Benchmark Harness
// ═══════════════════════════════════════════════════════════════════

/// Timing result for a benchmark run.
#[derive(Debug, Clone)]
pub struct BenchResult {
    pub n_sessions: usize,
    pub cpu_duration_us: u128,
    pub gpu_duration_us: Option<u128>,
    pub speedup: Option<f64>,
}

/// Run jam session benchmark comparing CPU vs GPU for N sessions.
/// GPU timing is placeholder (requires CUDA runtime); returns None for GPU.
pub fn bench_jam_session(sessions: &[usize]) -> Vec<BenchResult> {
    let mut results = Vec::new();
    for &n in sessions {
        let n_voices = 4usize;
        let n_ticks = 100usize;
        let tendencies = [1i8, -1, 1, -1];
        let rules = [0u8, 2, 1, 3];

        let start = std::time::Instant::now();
        for _ in 0..n {
            let _ = jam_session_cpu(n_voices, n_ticks, &tendencies, &rules);
        }
        let cpu_dur = start.elapsed().as_micros();

        results.push(BenchResult {
            n_sessions: n,
            cpu_duration_us: cpu_dur,
            gpu_duration_us: None, // GPU timing requires CUDA runtime
            speedup: None,
        });
    }
    results
}

// ═══════════════════════════════════════════════════════════════════
// § Tests
// ═══════════════════════════════════════════════════════════════════

#[cfg(test)]
mod tests {
    use super::*;

    // ── Trit packing ───────────────────────────────────────────────

    #[test]
    fn pack_unpack_roundtrip() {
        for v in [-1i8, 0, 1] {
            assert_eq!(unpack_trit(pack_trit(v)), v);
        }
    }

    #[test]
    fn pack_16_roundtrip() {
        let vals: Vec<i8> = (0..16).map(|i| [1, -1, 0][i % 3]).collect();
        let packed = pack_16_trits(&vals);
        let unpacked = unpack_16_trits(packed);
        assert_eq!(&unpacked[..], &vals[..]);
    }

    #[test]
    fn pack_invalid_trit_defaults_zero() {
        assert_eq!(pack_trit(5), 0b01); // invalid → zero
        assert_eq!(pack_trit(-2), 0b01);
    }

    // ── Z₃ arithmetic ──────────────────────────────────────────────

    #[test]
    fn tadd_z3() {
        assert_eq!(tadd(1, 1), -1);
        assert_eq!(tadd(-1, -1), 1);
        assert_eq!(tadd(1, -1), 0);
        assert_eq!(tadd(0, 1), 1);
    }

    #[test]
    fn tmul_z3() {
        assert_eq!(tmul(1, 1), 1);
        assert_eq!(tmul(-1, -1), 1);
        assert_eq!(tmul(1, -1), -1);
        assert_eq!(tmul(0, 1), 0);
    }

    // ── v1: Jam session ────────────────────────────────────────────

    #[test]
    fn harmony_all_agree() {
        let (c, d) = compute_harmony(&[1, 1, 1]);
        assert_eq!(c, 3);
        assert_eq!(d, 0);
    }

    #[test]
    fn harmony_all_disagree() {
        let (c, d) = compute_harmony(&[1, -1]);
        assert_eq!(c, 0);
        assert_eq!(d, 1);
    }

    #[test]
    fn jam_session_4_voices() {
        let tendencies = [1, -1, 1, -1];
        let rules = [0u8, 2, 1, 3];
        let (output, cons, diss) = jam_session_cpu(4, 100, &tendencies, &rules);
        assert_eq!(output.len(), 100);
        assert!(cons > 0 || diss > 0);
        for &v in &output {
            assert!(v >= -1 && v <= 1);
        }
    }

    // ── v2: Groove scheduler ───────────────────────────────────────

    #[test]
    fn groove_scheduler_basic() {
        let n_agents = 4;
        let n_ticks = 32;
        let swing_depths = [1i8, -1, 0, 1];
        let initial_pockets = [0i8, 0, 0, 0];
        let (decisions, stale_counts) = groove_scheduler_cpu(n_agents, n_ticks, &swing_depths, &initial_pockets);
        assert_eq!(decisions.len(), n_agents);
        assert_eq!(decisions[0].len(), n_ticks);
        // All decisions should be ternary
        for agent_decisions in &decisions {
            for &d in agent_decisions {
                assert!(d >= -1 && d <= 1);
            }
        }
        // Stale counts should be non-negative
        for &sc in &stale_counts {
            assert!(sc >= 0);
        }
    }

    #[test]
    fn swing_offset_values() {
        assert_eq!(swing_offset(0, 1), 0);
        assert_eq!(swing_offset(1, 1), 1);
        assert_eq!(swing_offset(2, -1), 0);
        assert_eq!(swing_offset(3, -1), -1);
    }

    #[test]
    fn stale_pattern_detection() {
        let all_same = vec![1i8; 8];
        assert!(is_stale_pattern(&all_same, 8));
        let mixed = vec![1i8, -1, 1, -1, 1, -1, 1, -1];
        assert!(!is_stale_pattern(&mixed, 8));
    }

    // ── v2: Voice leading ──────────────────────────────────────────

    #[test]
    fn voice_leading_identity() {
        let voices: Vec<Vec<i8>> = (0..4).map(|i| vec![1i8, -1, 0, 1]).collect();
        let (assignment, dist) = voice_leading_cpu(&voices, &voices);
        // Identity mapping should have zero distance
        assert_eq!(dist, 0);
        for (i, &a) in assignment.iter().enumerate() {
            // Some permutation of 0..4 — just check valid
            assert!(a < 4);
        }
    }

    #[test]
    fn voice_leading_reversed() {
        let current = vec![vec![1i8, 1, 1], vec![-1i8, -1, -1]];
        let target = vec![vec![-1i8, -1, -1], vec![1i8, 1, 1]];
        let (assignment, dist) = voice_leading_cpu(&current, &target);
        // Should swap: distance 0 via optimal assignment
        assert_eq!(dist, 0);
    }

    // ── v2: Harmony remap ──────────────────────────────────────────

    #[test]
    fn harmony_remap_classifications() {
        let scores = [10i64, -5, 0, 100, -100];
        let (cls, agg, global) = harmony_remap_cpu(&scores);
        assert_eq!(cls, vec![1i8, -1, 0, 1, -1]);
        assert_eq!(agg, [2, 2, 1]); // 2 productive, 2 stale, 1 landed
        assert_eq!(global, 5); // 10 - 5 + 0 + 100 - 100
    }

    #[test]
    fn harmony_remap_all_productive() {
        let scores = [1i64, 5, 100];
        let (cls, agg, _) = harmony_remap_cpu(&scores);
        assert!(cls.iter().all(|&c| c == 1));
        assert_eq!(agg[0], 3);
    }

    // ── PTX loading ────────────────────────────────────────────────

    #[test]
    fn ptx_loads_all_6_kernels() {
        let kernels = load_ptx();
        assert_eq!(kernels.len(), 6);
        for k in &kernels {
            assert!(!k.ptx.is_empty(), "PTX for {} is empty", k.name);
        }
    }

    #[test]
    fn ptx_contains_v1_kernel_names() {
        let ptx = std::str::from_utf8(include_bytes!("../kernels/ternary_jam.ptx")).unwrap();
        assert!(ptx.contains("jam_session_kernel"));
    }

    #[test]
    fn ptx_contains_v2_kernel_names() {
        let groove = std::str::from_utf8(include_bytes!("../kernels/groove_scheduler.ptx")).unwrap();
        assert!(groove.contains("groove_scheduler_kernel"));
        let vl = std::str::from_utf8(include_bytes!("../kernels/voice_leading.ptx")).unwrap();
        assert!(vl.contains("voice_leading_kernel"));
        let hr = std::str::from_utf8(include_bytes!("../kernels/harmony_remap.ptx")).unwrap();
        assert!(hr.contains("harmony_remap_kernel"));
    }

    // ── Benchmark harness ──────────────────────────────────────────

    #[test]
    fn bench_harness_runs() {
        let results = bench_jam_session(&[1, 10]);
        assert_eq!(results.len(), 2);
        assert!(results[0].cpu_duration_us > 0);
        assert_eq!(results[0].n_sessions, 1);
    }
}
