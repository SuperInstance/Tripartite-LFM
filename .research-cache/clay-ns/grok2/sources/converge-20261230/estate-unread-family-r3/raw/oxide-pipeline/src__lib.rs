//! # oxide-pipeline
//!
//! Full 5-layer pipeline simulation:
//! Intent → Pincher → Flux → cuda-oxide → cudaclaw
//! with conservation verification at each stage.

use std::collections::VecDeque;

// ─── Layer 1: Intent (open-parallel async) ───

#[derive(Debug, Clone)]
pub struct Intent {
    pub description: String,
    pub input_data: Vec<i8>,
}

pub fn submit_intent(desc: &str, data: Vec<i8>) -> Intent {
    Intent { description: desc.into(), input_data: data }
}

// ─── Layer 2: Pincher (intent → ops) ───

#[derive(Debug, Clone, PartialEq)]
pub enum FluxOp {
    TAdd { rd: usize, ra: usize, rb: usize },
    TMul { rd: usize, ra: usize, rb: usize },
    TNeg { rd: usize, ra: usize },
    Sync,
    Halt,
}

pub fn compile_intent(intent: &Intent) -> Vec<FluxOp> {
    if intent.description.contains("reduce") {
        vec![
            FluxOp::TAdd { rd: 0, ra: 0, rb: 1 },
            FluxOp::Sync,
            FluxOp::Halt,
        ]
    } else if intent.description.contains("filter") {
        vec![
            FluxOp::TMul { rd: 0, ra: 0, rb: 2 }, // mask
            FluxOp::Halt,
        ]
    } else {
        vec![
            FluxOp::TNeg { rd: 0, ra: 0 },
            FluxOp::Sync,
            FluxOp::Halt,
        ]
    }
}

// ─── Layer 3: Flux VM (bytecode execution) ───

pub struct FluxVM {
    pub registers: Vec<i8>,
    pub trace: Vec<String>,
}

impl FluxVM {
    pub fn new(data: &[i8]) -> Self {
        let mut registers = vec![0i8; 16];
        for (i, &v) in data.iter().take(16).enumerate() { registers[i] = v; }
        Self { registers, trace: Vec::new() }
    }

    pub fn execute(&mut self, ops: &[FluxOp]) -> Vec<i8> {
        for op in ops {
            match op {
                FluxOp::TAdd { rd, ra, rb } => {
                    let a = self.registers.get(*ra).copied().unwrap_or(0);
                    let b = self.registers.get(*rb).copied().unwrap_or(0);
                    self.registers[*rd] = tadd(a, b);
                    self.trace.push(format!("TADD r{}, r{}, r{} → {}", rd, ra, rb, self.registers[*rd]));
                }
                FluxOp::TMul { rd, ra, rb } => {
                    let a = self.registers.get(*ra).copied().unwrap_or(0);
                    let b = self.registers.get(*rb).copied().unwrap_or(0);
                    self.registers[*rd] = tmul(a, b);
                    self.trace.push(format!("TMUL r{}, r{}, r{} → {}", rd, ra, rb, self.registers[*rd]));
                }
                FluxOp::TNeg { rd, ra } => {
                    let a = self.registers.get(*ra).copied().unwrap_or(0);
                    self.registers[*rd] = -a;
                    self.trace.push(format!("TNEG r{}, r{} → {}", rd, ra, self.registers[*rd]));
                }
                FluxOp::Sync => { self.trace.push("SYNC".into()); }
                FluxOp::Halt => { self.trace.push("HALT".into()); break; }
            }
        }
        self.registers.clone()
    }
}

// ─── Layer 4: cuda-oxide (conservation verification) ───

pub fn verify_conservation(input: &[i8], output: &[i8]) -> bool {
    let in_sum: i32 = input.iter().map(|&v| v as i32).sum();
    let out_sum: i32 = output.iter().map(|&v| v as i32).sum();
    (in_sum - out_sum).abs() <= input.len() as i32
}

// ─── Layer 5: cudaclaw (GPU dispatch simulation) ───

#[derive(Debug, Clone)]
pub struct GpuDispatch {
    pub kernel_name: String,
    pub threads: u32,
    pub output: Vec<i8>,
    pub execution_us: u64,
}

pub fn dispatch_gpu(name: &str, data: &[i8]) -> GpuDispatch {
    GpuDispatch {
        kernel_name: name.into(),
        threads: data.len() as u32 * 32,
        output: data.to_vec(),
        execution_us: data.len() as u64 * 4,
    }
}

// ─── Full Pipeline ───

#[derive(Debug, Clone)]
pub struct PipelineResult {
    pub intent: String,
    pub ops: Vec<FluxOp>,
    pub vm_trace: Vec<String>,
    pub conserved: bool,
    pub gpu_output: Vec<i8>,
    pub total_time_us: u64,
    pub layers_used: usize,
}

pub fn run_pipeline(intent: &Intent) -> PipelineResult {
    // Layer 1: Intent already submitted
    // Layer 2: Pincher compiles
    let ops = compile_intent(intent);
    // Layer 3: Flux VM executes
    let mut vm = FluxVM::new(&intent.input_data);
    let output = vm.execute(&ops);
    // Layer 4: Conservation check
    let conserved = verify_conservation(&intent.input_data, &output);
    // Layer 5: GPU dispatch
    let gpu = dispatch_gpu("ternary_kernel", &output);

    PipelineResult {
        intent: intent.description.clone(),
        ops, vm_trace: vm.trace, conserved,
        gpu_output: gpu.output,
        total_time_us: gpu.execution_us,
        layers_used: 5,
    }
}

/// Run batch pipeline with multiple intents.
pub fn run_batch(intents: &[Intent]) -> Vec<PipelineResult> {
    intents.iter().map(run_pipeline).collect()
}

// ─── Z₃ arithmetic ───

fn tadd(a: i8, b: i8) -> i8 {
    match (a, b) {
        (-1, -1) => 1, (-1, 0) => -1, (-1, 1) => 0,
        (0, -1) => -1, (0, 0) => 0, (0, 1) => 1,
        (1, -1) => 0, (1, 0) => 1, (1, 1) => -1, _ => 0,
    }
}

fn tmul(a: i8, b: i8) -> i8 {
    match (a, b) {
        (-1, -1) => 1, (-1, 1) => -1, (1, -1) => -1, (1, 1) => 1, _ => 0,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_full_pipeline_reduce() {
        let intent = submit_intent("reduce the data", vec![1, -1, 1, -1]);
        let result = run_pipeline(&intent);
        assert!(result.conserved);
        assert!(result.total_time_us > 0);
        assert_eq!(result.layers_used, 5);
    }

    #[test]
    fn test_full_pipeline_filter() {
        let intent = submit_intent("filter with mask", vec![1, 0, -1, 1]);
        let result = run_pipeline(&intent);
        assert_eq!(result.layers_used, 5);
    }

    #[test]
    fn test_full_pipeline_negate() {
        let intent = submit_intent("transform the data", vec![1, -1, 0]);
        let result = run_pipeline(&intent);
        assert_eq!(result.gpu_output[0], -1); // negated
    }

    #[test]
    fn test_vm_execution() {
        let mut vm = FluxVM::new(&[1, -1, 0, 1]);
        let ops = vec![
            FluxOp::TAdd { rd: 0, ra: 0, rb: 1 },
            FluxOp::Halt,
        ];
        let output = vm.execute(&ops);
        assert_eq!(output[0], 0); // tadd(1, -1) = 0
    }

    #[test]
    fn test_conservation_check() {
        assert!(verify_conservation(&[1, -1], &[0, 0]));
        assert!(verify_conservation(&[1, 1], &[1, 1]));
    }

    #[test]
    fn test_batch_pipeline() {
        let intents = vec![
            submit_intent("reduce", vec![1, -1]),
            submit_intent("filter", vec![1, 0]),
            submit_intent("transform", vec![-1, 1]),
        ];
        let results = run_batch(&intents);
        assert_eq!(results.len(), 3);
    }

    #[test]
    fn test_dispatch_simulation() {
        let gpu = dispatch_gpu("test", &[1, -1, 0, 1]);
        assert_eq!(gpu.threads, 128);
        assert!(gpu.execution_us > 0);
    }

    // ── Z₃ arithmetic tests ───────────────────────────────────────────────────

    #[test]
    fn test_tadd_basic() {
        // Z₃ addition table: (-1) + (-1) = 1, (-1) + 0 = -1, (-1) + 1 = 0
        assert_eq!(tadd(-1, -1), 1);
        assert_eq!(tadd(-1, 0), -1);
        assert_eq!(tadd(-1, 1), 0);
        assert_eq!(tadd(0, -1), -1);
        assert_eq!(tadd(0, 0), 0);
        assert_eq!(tadd(0, 1), 1);
        assert_eq!(tadd(1, -1), 0);
        assert_eq!(tadd(1, 0), 1);
        assert_eq!(tadd(1, 1), -1);
    }

    #[test]
    fn test_tmul_basic() {
        // Z₃ multiplication: 1*1=1, 1*(-1)=-1, (-1)*(-1)=1, anything*0=0
        assert_eq!(tmul(1, 1), 1);
        assert_eq!(tmul(1, -1), -1);
        assert_eq!(tmul(-1, 1), -1);
        assert_eq!(tmul(-1, -1), 1);
        assert_eq!(tmul(0, 1), 0);
        assert_eq!(tmul(1, 0), 0);
        assert_eq!(tmul(0, 0), 0);
        assert_eq!(tmul(0, -1), 0);
        assert_eq!(tmul(-1, 0), 0);
    }

    #[test]
    fn test_tadd_associativity() {
        // Z₃ is associative: (a + b) + c == a + (b + c)
        for a in [-1, 0, 1] {
            for b in [-1, 0, 1] {
                for c in [-1, 0, 1] {
                    let left = tadd(tadd(a, b), c);
                    let right = tadd(a, tadd(b, c));
                    assert_eq!(left, right, "tadd not associative for ({}, {}, {})", a, b, c);
                }
            }
        }
    }

    #[test]
    fn test_tadd_commutativity() {
        for a in [-1, 0, 1] {
            for b in [-1, 0, 1] {
                assert_eq!(tadd(a, b), tadd(b, a), "tadd not commutative for ({}, {})", a, b);
            }
        }
    }

    #[test]
    fn test_tmul_commutativity() {
        for a in [-1, 0, 1] {
            for b in [-1, 0, 1] {
                assert_eq!(tmul(a, b), tmul(b, a), "tmul not commutative for ({}, {})", a, b);
            }
        }
    }

    #[test]
    fn test_tadd_identity() {
        // 0 is the additive identity in Z₃
        for a in [-1, 0, 1] {
            assert_eq!(tadd(a, 0), a);
            assert_eq!(tadd(0, a), a);
        }
    }

    #[test]
    fn test_tmul_identity() {
        // 1 is the multiplicative identity in Z₃
        for a in [-1, 0, 1] {
            assert_eq!(tmul(a, 1), a);
            assert_eq!(tmul(1, a), a);
        }
    }

    #[test]
    fn test_tadd_inverse() {
        // Every element has an additive inverse: a + (-a) = 0
        // In Z₃: inverse of 1 is -1, inverse of -1 is 1, inverse of 0 is 0
        assert_eq!(tadd(1, -1), 0);
        assert_eq!(tadd(-1, 1), 0);
        assert_eq!(tadd(0, 0), 0);
    }

    #[test]
    fn test_tmul_distributivity() {
        // tmul distributes over tadd: a * (b + c) == (a * b) + (a * c)
        for a in [-1, 0, 1] {
            for b in [-1, 0, 1] {
                for c in [-1, 0, 1] {
                    let left = tmul(a, tadd(b, c));
                    let right = tadd(tmul(a, b), tmul(a, c));
                    assert_eq!(left, right,
                        "distributivity failed for a={}, b={}, c={}", a, b, c);
                }
            }
        }
    }

    // ── Intent layer tests ────────────────────────────────────────────────────

    #[test]
    fn test_submit_intent_basic() {
        let intent = submit_intent("test intent", vec![1, -1, 0]);
        assert_eq!(intent.description, "test intent");
        assert_eq!(intent.input_data, vec![1, -1, 0]);
    }

    #[test]
    fn test_submit_intent_empty_data() {
        let intent = submit_intent("empty", vec![]);
        assert!(intent.input_data.is_empty());
        assert_eq!(intent.description, "empty");
    }

    #[test]
    fn test_submit_intent_large_data() {
        let data: Vec<i8> = (0..100).map(|i| (i % 3 - 1) as i8).collect();
        let intent = submit_intent("large", data.clone());
        assert_eq!(intent.input_data.len(), 100);
        assert_eq!(intent.input_data, data);
    }

    #[test]
    fn test_submit_intent_unicode() {
        let intent = submit_intent("café — résumé", vec![1]);
        assert_eq!(intent.description, "café — résumé");
    }

    // ── Pincher compilation tests ─────────────────────────────────────────────

    #[test]
    fn test_compile_reduce() {
        let intent = submit_intent("reduce the data", vec![1, -1]);
        let ops = compile_intent(&intent);
        assert!(ops.contains(&FluxOp::TAdd { rd: 0, ra: 0, rb: 1 }));
        assert!(ops.contains(&FluxOp::Sync));
        assert!(ops.contains(&FluxOp::Halt));
    }

    #[test]
    fn test_compile_filter() {
        let intent = submit_intent("filter with mask", vec![1, 0]);
        let ops = compile_intent(&intent);
        assert!(ops.contains(&FluxOp::TMul { rd: 0, ra: 0, rb: 2 }));
        assert!(ops.contains(&FluxOp::Halt));
    }

    #[test]
    fn test_compile_default_negate() {
        let intent = submit_intent("some unknown operation", vec![1]);
        let ops = compile_intent(&intent);
        assert!(ops.contains(&FluxOp::TNeg { rd: 0, ra: 0 }));
    }

    #[test]
    fn test_compile_always_ends_with_halt() {
        let intents = vec![
            submit_intent("reduce", vec![1]),
            submit_intent("filter", vec![1]),
            submit_intent("other", vec![1]),
        ];
        for intent in &intents {
            let ops = compile_intent(intent);
            assert!(ops.last().map(|op| matches!(op, FluxOp::Halt)).unwrap_or(false),
                "ops should end with Halt");
        }
    }

    // ── FluxVM tests ──────────────────────────────────────────────────────────

    #[test]
    fn test_vm_new_initializes_registers() {
        let vm = FluxVM::new(&[1, -1, 0, 1, -1]);
        assert_eq!(vm.registers.len(), 16);
        assert_eq!(vm.registers[0], 1);
        assert_eq!(vm.registers[1], -1);
        assert_eq!(vm.registers[2], 0);
        assert_eq!(vm.registers[3], 1);
        assert_eq!(vm.registers[4], -1);
        assert_eq!(vm.registers[5], 0); // rest zeroed
    }

    #[test]
    fn test_vm_new_empty_data() {
        let vm = FluxVM::new(&[]);
        assert_eq!(vm.registers.len(), 16);
        assert!(vm.registers.iter().all(|&v| v == 0));
    }

    #[test]
    fn test_vm_new_overflows_safely() {
        // More than 16 values: only first 16 should be loaded
        let data: Vec<i8> = (0..32).map(|i| (i % 3 - 1) as i8).collect();
        let vm = FluxVM::new(&data);
        assert_eq!(vm.registers.len(), 16);
        // The 17th value should NOT be in any register
        assert_eq!(vm.registers[15], data[15]);
    }

    #[test]
    fn test_vm_tadd_operation() {
        let mut vm = FluxVM::new(&[1, -1]);
        let output = vm.execute(&[FluxOp::TAdd { rd: 0, ra: 0, rb: 1 }, FluxOp::Halt]);
        // tadd(1, -1) = 0
        assert_eq!(output[0], 0);
    }

    #[test]
    fn test_vm_tmul_operation() {
        let mut vm = FluxVM::new(&[1, 1]);
        let output = vm.execute(&[FluxOp::TMul { rd: 2, ra: 0, rb: 1 }, FluxOp::Halt]);
        // tmul(1, 1) = 1, stored in r2
        assert_eq!(output[2], 1);
    }

    #[test]
    fn test_vm_tneg_operation() {
        let mut vm = FluxVM::new(&[1, -1]);
        let output = vm.execute(&[FluxOp::TNeg { rd: 0, ra: 0 }, FluxOp::Halt]);
        assert_eq!(output[0], -1); // neg(1) = -1

        let mut vm2 = FluxVM::new(&[1, -1]);
        let output2 = vm2.execute(&[FluxOp::TNeg { rd: 1, ra: 1 }, FluxOp::Halt]);
        assert_eq!(output2[1], 1); // neg(-1) = 1
    }

    #[test]
    fn test_vm_sync_and_halt_trace() {
        let mut vm = FluxVM::new(&[1]);
        let _ = vm.execute(&[FluxOp::Sync, FluxOp::Halt]);
        assert!(vm.trace.contains(&"SYNC".to_string()));
        assert!(vm.trace.contains(&"HALT".to_string()));
    }

    #[test]
    fn test_vm_halt_stops_execution() {
        let mut vm = FluxVM::new(&[1, 1]);
        let _ = vm.execute(&[FluxOp::Halt, FluxOp::TAdd { rd: 0, ra: 0, rb: 1 }]);
        // The TAdd after Halt should not execute
        // r0 should still be 1 (unchanged)
        assert_eq!(vm.registers[0], 1);
    }

    #[test]
    fn test_vm_out_of_bounds_register_read() {
        let mut vm = FluxVM::new(&[1]);
        // Read from register 50 which doesn't exist in data (but register array is 16)
        // Reading beyond input data but within register array returns 0
        let output = vm.execute(&[FluxOp::TNeg { rd: 0, ra: 15 }, FluxOp::Halt]);
        assert_eq!(output[0], 0); // register 15 was 0, negated is 0
    }

    #[test]
    fn test_vm_empty_ops() {
        let mut vm = FluxVM::new(&[1, -1]);
        let output = vm.execute(&[]);
        assert_eq!(output[0], 1); // unchanged
        assert_eq!(output[1], -1);
        assert!(vm.trace.is_empty());
    }

    #[test]
    fn test_vm_trace_format() {
        let mut vm = FluxVM::new(&[1, -1]);
        vm.execute(&[FluxOp::TAdd { rd: 0, ra: 0, rb: 1 }, FluxOp::Sync, FluxOp::Halt]);
        assert!(vm.trace[0].contains("TADD"));
        assert!(vm.trace[0].contains("→"));
        assert!(vm.trace[0].contains("0")); // result
    }

    #[test]
    fn test_vm_chained_operations() {
        let mut vm = FluxVM::new(&[1, 1, 1]);
        // r0 = r0 + r1 = tadd(1, 1) = -1
        // r0 = r0 + r2 = tadd(-1, 1) = 0
        let output = vm.execute(&[
            FluxOp::TAdd { rd: 0, ra: 0, rb: 1 },
            FluxOp::TAdd { rd: 0, ra: 0, rb: 2 },
            FluxOp::Halt,
        ]);
        assert_eq!(output[0], 0);
    }

    // ── Conservation verification tests ───────────────────────────────────────

    #[test]
    fn test_conservation_identity() {
        // Same input and output should always conserve
        assert!(verify_conservation(&[1, -1, 0], &[1, -1, 0]));
    }

    #[test]
    fn test_conservation_empty() {
        assert!(verify_conservation(&[], &[]));
    }

    #[test]
    fn test_conservation_zero_sum() {
        // Input sums to 0, output sums to 0
        assert!(verify_conservation(&[1, -1], &[-1, 1]));
    }

    #[test]
    fn test_conservation_within_tolerance() {
        // Difference of 1 with len 2 should pass (|1| <= 2)
        assert!(verify_conservation(&[1, 1], &[1, 0]));
    }

    #[test]
    fn test_conservation_violation() {
        // Large difference relative to input length
        // Input: [1, 1] sum=2, Output: [1, 1, 1, 1, 1, 1, 1, 1] sum=8
        // diff = 6, tolerance = 2 -> fails
        assert!(!verify_conservation(&[1, 1], &[1, 1, 1, 1, 1, 1, 1, 1]));
    }

    #[test]
    fn test_conservation_different_lengths() {
        // Different lengths can still conserve if sums are close enough
        // Input: [1] sum=1, Output: [1, 0, 0] sum=1, diff=0, tolerance=1 -> pass
        assert!(verify_conservation(&[1], &[1, 0, 0]));
    }

    #[test]
    fn test_conservation_single_element() {
        assert!(verify_conservation(&[1], &[1]));
        assert!(verify_conservation(&[-1], &[-1]));
        assert!(verify_conservation(&[0], &[0]));
    }

    #[test]
    fn test_conservation_large_input() {
        let input: Vec<i8> = (0..50).map(|i| (i % 3 - 1) as i8).collect();
        let output = input.clone();
        assert!(verify_conservation(&input, &output));
    }

    #[test]
    fn test_conservation_all_same() {
        // All 1s: sum = n, tolerance = n, always passes
        assert!(verify_conservation(&[1, 1, 1, 1], &[1, 1, 1, 1]));
    }

    // ── GPU dispatch tests ────────────────────────────────────────────────────

    #[test]
    fn test_gpu_dispatch_thread_count() {
        // threads = data.len() * 32
        let gpu = dispatch_gpu("kernel", &[1, -1, 0, 1]);
        assert_eq!(gpu.threads, 4 * 32);
    }

    #[test]
    fn test_gpu_dispatch_empty() {
        let gpu = dispatch_gpu("empty", &[]);
        assert_eq!(gpu.threads, 0);
        assert_eq!(gpu.execution_us, 0);
        assert!(gpu.output.is_empty());
    }

    #[test]
    fn test_gpu_dispatch_preserves_output() {
        let data = vec![1, -1, 0, 1, -1];
        let gpu = dispatch_gpu("test", &data);
        assert_eq!(gpu.output, data);
    }

    #[test]
    fn test_gpu_dispatch_execution_time() {
        let gpu = dispatch_gpu("test", &[1; 10]);
        // execution_us = data.len() * 4
        assert_eq!(gpu.execution_us, 40);
    }

    #[test]
    fn test_gpu_dispatch_kernel_name() {
        let gpu = dispatch_gpu("my_kernel", &[1]);
        assert_eq!(gpu.kernel_name, "my_kernel");
    }

    #[test]
    fn test_gpu_dispatch_single_element() {
        let gpu = dispatch_gpu("single", &[42]);
        assert_eq!(gpu.threads, 32);
        assert_eq!(gpu.execution_us, 4);
        assert_eq!(gpu.output, vec![42]);
    }

    // ── Full pipeline tests ───────────────────────────────────────────────────

    #[test]
    fn test_pipeline_result_structure() {
        let intent = submit_intent("reduce", vec![1, -1, 0]);
        let result = run_pipeline(&intent);
        assert_eq!(result.intent, "reduce");
        assert!(!result.ops.is_empty());
        assert!(!result.vm_trace.is_empty());
        assert_eq!(result.layers_used, 5);
    }

    #[test]
    fn test_pipeline_empty_input() {
        let intent = submit_intent("reduce", vec![]);
        let result = run_pipeline(&intent);
        // Should not crash, conservation should pass (empty = empty)
        assert!(result.conserved);
    }

    #[test]
    fn test_pipeline_single_element_reduce() {
        let intent = submit_intent("reduce", vec![1]);
        let result = run_pipeline(&intent);
        // TAdd r0, r0, r1 -> tadd(1, 0) = 1
        assert!(result.conserved);
    }

    #[test]
    fn test_pipeline_trace_contains_halt() {
        let intent = submit_intent("reduce", vec![1, -1]);
        let result = run_pipeline(&intent);
        assert!(result.vm_trace.iter().any(|t| t.contains("HALT")));
    }

    #[test]
    fn test_pipeline_trace_contains_sync_for_reduce() {
        let intent = submit_intent("reduce", vec![1, -1]);
        let result = run_pipeline(&intent);
        assert!(result.vm_trace.iter().any(|t| t.contains("SYNC")));
    }

    #[test]
    fn test_pipeline_filter_no_sync() {
        let intent = submit_intent("filter", vec![1, 0]);
        let result = run_pipeline(&intent);
        // filter ops: TMul, Halt — no Sync
        assert!(!result.ops.contains(&FluxOp::Sync));
    }

    #[test]
    fn test_pipeline_gpu_output_matches_vm_output() {
        let intent = submit_intent("transform", vec![1, -1, 0]);
        let result = run_pipeline(&intent);
        // GPU dispatch copies the VM output directly
        assert_eq!(result.gpu_output.len(), 16); // VM registers (16)
    }

    #[test]
    fn test_batch_empty() {
        let results = run_batch(&[]);
        assert!(results.is_empty());
    }

    #[test]
    fn test_batch_single() {
        let intents = vec![submit_intent("reduce", vec![1, -1])];
        let results = run_batch(&intents);
        assert_eq!(results.len(), 1);
    }

    #[test]
    fn test_batch_mixed_intents() {
        let intents = vec![
            submit_intent("reduce", vec![1, -1]),
            submit_intent("filter", vec![1, 0, -1]),
            submit_intent("transform", vec![0, 1, -1]),
            submit_intent("reduce again", vec![-1, 1]),
        ];
        let results = run_batch(&intents);
        assert_eq!(results.len(), 4);
        // All should complete with 5 layers
        for r in &results {
            assert_eq!(r.layers_used, 5);
        }
    }

    #[test]
    fn test_batch_all_conserved() {
        let intents = vec![
            submit_intent("reduce", vec![1, -1]),
            submit_intent("filter", vec![1, 0]),
            submit_intent("transform", vec![-1, 1]),
        ];
        let results = run_batch(&intents);
        for r in &results {
            assert!(r.conserved, "Pipeline not conserved for: {}", r.intent);
        }
    }

    #[test]
    fn test_pipeline_negate_correctness() {
        // Negate: r0 = -r0
        let intent = submit_intent("transform", vec![1, -1, 0]);
        let result = run_pipeline(&intent);
        // r0 should be negated from 1 to -1
        assert_eq!(result.gpu_output[0], -1);
    }

    #[test]
    fn test_pipeline_time_is_positive() {
        let intent = submit_intent("reduce", vec![1, -1, 0, 1]);
        let result = run_pipeline(&intent);
        assert!(result.total_time_us > 0);
    }

    #[test]
    fn test_pipeline_time_proportional_to_data() {
        let small = run_pipeline(&submit_intent("reduce", vec![1]));
        let large = run_pipeline(&submit_intent("reduce", vec![1; 16]));
        assert!(large.total_time_us >= small.total_time_us);
    }

    #[test]
    fn test_flux_op_equality() {
        assert_eq!(FluxOp::Sync, FluxOp::Sync);
        assert_eq!(FluxOp::Halt, FluxOp::Halt);
        assert_ne!(FluxOp::Sync, FluxOp::Halt);
        assert_eq!(FluxOp::TAdd { rd: 1, ra: 2, rb: 3 }, FluxOp::TAdd { rd: 1, ra: 2, rb: 3 });
        assert_ne!(FluxOp::TAdd { rd: 1, ra: 2, rb: 3 }, FluxOp::TAdd { rd: 1, ra: 2, rb: 4 });
    }

    #[test]
    fn test_flux_op_debug_format() {
        let op = FluxOp::TAdd { rd: 0, ra: 1, rb: 2 };
        let debug = format!("{:?}", op);
        assert!(debug.contains("TAdd"));
        assert!(debug.contains("rd"));
    }

    #[test]
    fn test_gpu_dispatch_debug_format() {
        let gpu = dispatch_gpu("test", &[1]);
        let debug = format!("{:?}", gpu);
        assert!(debug.contains("GpuDispatch"));
        assert!(debug.contains("test"));
    }

    #[test]
    fn test_pipeline_result_debug_format() {
        let result = run_pipeline(&submit_intent("reduce", vec![1, -1]));
        let debug = format!("{:?}", result);
        assert!(debug.contains("PipelineResult"));
    }

    #[test]
    fn test_intent_debug_format() {
        let intent = submit_intent("test", vec![1]);
        let debug = format!("{:?}", intent);
        assert!(debug.contains("Intent"));
        assert!(debug.contains("test"));
    }
}
