//! # ternary-benchmark
//!
//! Benchmark harness and analytic models built around two meanings of "ternary":
//!
//! 1. **FP32 vs ternary-packed kernels** ([`kernel`] module): an *analytic* model
//!    (no real hardware) comparing 32-bit floats against 2-bit ternary values,
//!    measuring memory density, throughput and accuracy tradeoffs.
//! 2. **Ternary iterated game** ([`game`] module): a three-choice
//!    (Cooperate/Defect/Withhold) iterated game, plus the evolutionary,
//!    exhaustive, ecological and scaling benchmarks built on top of it.
//!
//! The timing primitives live in [`benchmark`] and produce [`BenchmarkResult`].
//!
//! [`BenchmarkResult`]: benchmark::BenchmarkResult

pub mod benchmark;
pub mod ecology;
pub mod evolution;
pub mod exhaustive;
pub mod game;
pub mod kernel;
pub mod report;
pub mod scaling;

// --- Convenience re-exports at the crate root --------------------------------
//
// `tests.rs` uses `use crate::*;` and expects these names at the root, so they
// are re-exported here. The FP32 kernel result type is intentionally exported
// as `KernelResult` (not `BenchmarkResult`) to avoid clashing with the timing
// `BenchmarkResult` below.

pub use benchmark::{BenchmarkResult, BenchmarkSuite};
pub use ecology::EcologyBenchmark;
pub use evolution::EvolutionBenchmark;
pub use exhaustive::ExhaustiveBenchmark;
pub use game::{play_iterated, ternary_payoff, TernaryChoice, TernaryStrategy};
pub use kernel::{run_suite, KernelBench, KernelResult};
pub use report::BenchmarkReport;
pub use scaling::ScalingBenchmark;

#[cfg(test)]
mod tests;
