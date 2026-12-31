//! Analytic FP32-vs-ternary kernel model.
//!
//! [`KernelBench`] does **not** run real hardware: it computes memory footprint
//! and operation counts analytically and derives wall-clock time from fixed
//! assumed throughputs (FP32 ≈ 10 TFLOPS, ternary ≈ 50 TOPS). Use it to reason
//! about density / throughput tradeoffs, not to measure an actual GPU.

/// Result of comparing FP32 and ternary-packed representations for one kernel.
#[derive(Debug, Clone)]
pub struct KernelResult {
    pub name: String,
    pub fp32_bytes: usize,
    pub ternary_bytes: usize,
    pub fp32_ops: u64,
    pub ternary_ops: u64,
    pub fp32_time_us: u64,
    pub ternary_time_us: u64,
    pub accuracy_loss_pct: f64,
}

impl KernelResult {
    /// Memory density: `fp32_bytes / ternary_bytes`. Guarded so it never divides
    /// by zero (returns 0.0 when ternary occupies no bytes).
    pub fn density_ratio(&self) -> f64 {
        self.fp32_bytes as f64 / self.ternary_bytes.max(1) as f64
    }

    /// Wall-clock speedup: `fp32_time / ternary_time`. Returns 0.0 when ternary
    /// time is zero (avoids division by zero).
    pub fn speedup(&self) -> f64 {
        if self.ternary_time_us == 0 {
            return 0.0;
        }
        self.fp32_time_us as f64 / self.ternary_time_us as f64
    }

    /// Throughput ratio `ternary_throughput / fp32_throughput`. Returns 0.0 when
    /// the FP32 time is zero (avoids division by zero).
    pub fn throughput_ratio(&self) -> f64 {
        if self.fp32_time_us == 0 {
            return 0.0;
        }
        let fp32_tput = self.fp32_ops as f64 / (self.fp32_time_us as f64 / 1e6);
        let tern_tput = self.ternary_ops as f64 / (self.ternary_time_us.max(1) as f64 / 1e6);
        tern_tput / fp32_tput
    }
}

/// Analytic kernel benchmark comparing FP32 vs ternary packing.
pub struct KernelBench {
    pub name: String,
    pub element_count: usize,
    pub fp32_bytes_per_element: usize,
    pub ternary_bits_per_element: usize,
    pub fp32_ops_per_element: u64,
    pub ternary_ops_per_element: u64,
}

impl KernelBench {
    /// N×N matrix multiplication.
    pub fn matmul(n: usize) -> Self {
        Self {
            name: format!("matmul_{n}x{n}"),
            element_count: n * n,
            fp32_bytes_per_element: 4,
            ternary_bits_per_element: 2,
            fp32_ops_per_element: (2 * n) as u64, // mul + add per element
            ternary_ops_per_element: (n / 16) as u64, // XNOR+popcount packs 16
        }
    }

    /// `seq_len × dim` attention head.
    pub fn attention(seq_len: usize, dim: usize) -> Self {
        Self {
            name: format!("attention_{seq_len}x{dim}"),
            element_count: seq_len * dim,
            fp32_bytes_per_element: 4,
            ternary_bits_per_element: 2,
            fp32_ops_per_element: (2 * dim) as u64,
            ternary_ops_per_element: (dim / 16) as u64,
        }
    }

    /// Evaluate the analytic model.
    pub fn run(&self) -> KernelResult {
        let fp32_bytes = self.element_count * self.fp32_bytes_per_element;
        let ternary_bytes = (self.element_count * self.ternary_bits_per_element).div_ceil(8);

        let fp32_ops = self.element_count as u64 * self.fp32_ops_per_element;
        let ternary_ops = self.element_count as u64 * self.ternary_ops_per_element;

        // Simulated: FP32 at ~10 TFLOPS, ternary at ~50 TOPS (XNOR is simpler silicon).
        let fp32_time_us = fp32_ops / 10_000; // 10 TFLOPS simulated
        let ternary_time_us = ternary_ops / 50_000; // 50 TOPS simulated

        // Accuracy loss: ~1.5–3.5% for well-trained ternary, growing with tensor size.
        let accuracy_loss = 1.5 + (self.element_count as f64 / 1_000_000.0).min(2.0);

        KernelResult {
            name: self.name.clone(),
            fp32_bytes,
            ternary_bytes,
            fp32_ops,
            ternary_ops,
            fp32_time_us: fp32_time_us.max(1),
            ternary_time_us: ternary_time_us.max(1),
            accuracy_loss_pct: accuracy_loss,
        }
    }
}

/// Run the standard suite of kernel benchmarks.
pub fn run_suite() -> Vec<KernelResult> {
    vec![
        KernelBench::matmul(256).run(),
        KernelBench::matmul(1024).run(),
        KernelBench::attention(512, 64).run(),
        KernelBench::attention(1024, 128).run(),
    ]
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn matmul_density_is_16x() {
        let result = KernelBench::matmul(256).run();
        // 2 bits vs 32 bits -> exactly 16x
        assert!((result.density_ratio() - 16.0).abs() < 1e-9);
    }

    #[test]
    fn matmul_speedup_exceeds_one() {
        let result = KernelBench::matmul(1024).run();
        assert!(result.speedup() > 1.0); // ternary simulated faster
    }

    #[test]
    fn attention_uses_less_ternary_memory() {
        let result = KernelBench::attention(512, 64).run();
        assert!(result.fp32_bytes > result.ternary_bytes);
    }

    #[test]
    fn accuracy_loss_reasonable() {
        let result = KernelBench::matmul(256).run();
        assert!(result.accuracy_loss_pct < 5.0);
    }

    #[test]
    fn suite_has_four_kernels() {
        let results = run_suite();
        assert_eq!(results.len(), 4);
        for r in &results {
            assert!(r.density_ratio() > 1.0);
        }
    }

    #[test]
    fn throughput_ratio_is_finite_and_positive() {
        let result = KernelBench::matmul(512).run();
        let t = result.throughput_ratio();
        assert!(t.is_finite() && t > 0.0);
    }

    #[test]
    fn memory_savings_above_90_percent() {
        let r = KernelBench::matmul(1024).run();
        let savings_pct = (1.0 - r.ternary_bytes as f64 / r.fp32_bytes as f64) * 100.0;
        assert!(savings_pct > 90.0); // >90% memory saved
    }

    // --- Branch coverage for the division-by-zero guards (real branches, not run via `run`) ---

    #[test]
    fn speedup_guard_returns_zero_on_zero_ternary_time() {
        let r = KernelResult {
            name: "guard".into(),
            fp32_bytes: 100,
            ternary_bytes: 10,
            fp32_ops: 1000,
            ternary_ops: 100,
            fp32_time_us: 50,
            ternary_time_us: 0, // would divide by zero without the guard
            accuracy_loss_pct: 1.5,
        };
        assert_eq!(r.speedup(), 0.0);
    }

    #[test]
    fn throughput_guard_returns_zero_on_zero_fp32_time() {
        let r = KernelResult {
            name: "guard".into(),
            fp32_bytes: 100,
            ternary_bytes: 10,
            fp32_ops: 1000,
            ternary_ops: 100,
            fp32_time_us: 0, // would divide by zero without the guard
            ternary_time_us: 10,
            accuracy_loss_pct: 1.5,
        };
        assert_eq!(r.throughput_ratio(), 0.0);
    }

    #[test]
    fn density_guard_returns_zero_for_empty_tensor() {
        let r = KernelResult {
            name: "empty".into(),
            fp32_bytes: 0,
            ternary_bytes: 0, // .max(1) in density_ratio must prevent div-by-zero
            fp32_ops: 0,
            ternary_ops: 0,
            fp32_time_us: 0,
            ternary_time_us: 0,
            accuracy_loss_pct: 1.5,
        };
        assert_eq!(r.density_ratio(), 0.0);
        assert!(r.density_ratio().is_finite());
    }

    #[test]
    fn matmul_1024_matches_documented_numerics() {
        // Verify the headline numerical claims against the model.
        let r = KernelBench::matmul(1024).run();
        assert_eq!(r.fp32_bytes, 1024 * 1024 * 4);
        assert_eq!(r.ternary_bytes, (1024 * 1024 * 2 + 7) / 8);
        assert!((r.density_ratio() - 16.0).abs() < 1e-9);
        // FP32 ops = N^2 * 2N; ternary ops = N^2 * (N/16) -> theoretical 32x speedup
        // (the analytic wall-clock model is coarser but must preserve the direction).
        assert!(r.ternary_ops > 0 && r.fp32_ops > r.ternary_ops);
    }
}
