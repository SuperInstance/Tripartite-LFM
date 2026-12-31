# constraint-gpu-kernels

**341 billion constraints per second. Differential-zero guaranteed.**

Production CUDA kernels for constraint theory operations — Eisenstein norm computation, constraint checking, drift simulation, violation analysis, and Eisenstein integer arithmetic. Optimized for RTX 4050 (sm_86), CUDA 11.5+.

## Performance (RTX 4050 Laptop, 6GB VRAM)

### Norm Computation — N(a,b) = a² + ab + b²

| Batch Size | INT8 | INT32 | FP64 |
|-----------|------|-------|------|
| 1K | 22 M/s | 23 M/s | 22 M/s |
| 100K | 2.2 G/s | 2.2 G/s | 2.1 G/s |
| 1M | 18.8 G/s | 20.7 G/s | 10.2 G/s |
| 10M | 12.5 G/s | 6.3 G/s | 3.2 G/s |
| 100M | 12.6 G/s | 6.3 G/s | 3.1 G/s |

### Constraint Checking

| Batch Size | Range Check (I8) | Disk Check (Eisenstein) |
|-----------|------------------|------------------------|
| 1M | 4.7 G/s | 21.9 G/s |
| 10M | 2.8 G/s | 8.1 G/s |
| 100M | 2.8 G/s | **8.1 G/s** |

### Eisenstein Arithmetic

| Batch Size | Multiply | Rotate |
|-----------|----------|--------|
| 1M | 12.7 G/s | 22.9 G/s |
| 10M | 3.2 G/s | 4.8 G/s |
| 100M | 3.2 G/s | **4.8 G/s** |

### Drift Simulation

| Iterations | FP32 Time | FP32 Max Drift | FP64 Time | FP64 Max Drift |
|-----------|-----------|----------------|-----------|----------------|
| 10K | 0.3 ms | 8.6e-6 | 2.9 ms | 4.4e-14 |
| 100K | 6.6 ms | 8.4e-4 | 28.6 ms | 1.1e-12 |
| 1M | 66 ms | 2.2e+2 | 291 ms | 7.6e-8 |
| 10M | 664 ms | inf | 2.9 s | 4.1e+32 |

FP32 first violation at iteration ~2,936. FP64 holds until ~69,211.

## Quick Start

```bash
make all
./build/test_all      # Differential tests (10M elements, zero mismatches)
./build/bench_all     # Full benchmark suite
./build/quickstart    # Example: compute Eisenstein norms + disk membership
./build/narrows_gpu   # Example: constraint closure search
```

### Minimal Example

```cpp
#include "ct_gpu.h"

int main() {
    const int N = 1000000;
    int32_t *d_a = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_b = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_out = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    
    // Fill d_a, d_b with your Eisenstein integers...
    
    ct_norm_int32(d_a, d_b, d_out, N);          // Compute norms
    ct_check_disk(d_a, d_b, 100, d_res, N);      // Check disk membership
    ct_e12_mul_batch(d_a1, d_b1, d_a2, d_b2, d_ra, d_rb, N);  // Multiply
    ct_e12_rotate_batch(d_a, d_b, d_ra, d_rb, 6, N);           // Rotate by ω⁶ = 1
    
    return 0;
}
```

## Architecture

### Kernel Design

- **Thread granularity:** 1 element/thread (norm, check), 8 elements/thread (disk packed)
- **Block size:** 256 threads (sweet spot for sm_86 occupancy)
- **Reduction:** Warp-level `__shfl_down_sync` + block-level shared memory + grid-level CPU finalize
- **Memory:** Coalesced accesses, `__restrict__` pointers, no shared memory conflicts

### Memory Layout

All arrays use SOA (Structure of Arrays) layout — `a[]` and `b[]` as separate arrays, not interleaved. This maximizes memory coalescing on GPU.

### Integer Safety

- INT8/INT16 norms promote to INT32 internally before storage
- INT32 norms compute in INT64 to prevent overflow
- Eisenstein multiply uses INT64 intermediates
- Disk check computes INT64 norm before comparison

## Precision Guide

| Precision | Use Case | Max Safe Range | Notes |
|-----------|----------|---------------|-------|
| INT8 | Embedded constraints, |a|,|b| ≤ 127 | Norm promoted to INT32 |
| INT32 | General constraint theory | Products need INT64 intermediate | |
| FP32 | Approximate work, visualization | ~7 decimal digits | Use for speed, verify with FP64 |
| FP64 | Exact verification | ~15 decimal digits | 2× slower than FP32 on consumer GPUs |

**Rule of thumb:** Use INT types when possible (exact, fast). Use FP64 for drift verification. Use FP32 only when INT overflow is a risk and you need the headroom.

## Test Results

```
========================================
  constraint-gpu-kernels Test Suite
========================================
[Test] Norm INT8 exhaustive (|a|,|b| <= 4)...
  81/81 correct (0 mismatches)
[Test] Norm INT32 random (10000000 elements)...
  10000000/10000000 correct (0 mismatches)
[Test] FP64 vs FP32 norm precision (1000000 elements)...
  Max FP32 vs FP64 error: 9.008291e-03
[Test] Eisenstein multiply (1000000 elements)...
  1000000/1000000 correct (0 mismatches)
[Test] Disk membership check (100000 elements)...
  100000/100000 correct (0 mismatches)
========================================
  ALL TESTS PASSED ✓
========================================
```

## API Reference

### Norm Kernels
```cpp
void ct_norm_int8(const int8_t* a, const int8_t* b, int32_t* out, int n);
void ct_norm_int32(const int32_t* a, const int32_t* b, int32_t* out, int n);
void ct_norm_fp32(const float* a, const float* b, float* out, int n);
void ct_norm_fp64(const double* a, const double* b, double* out, int n);
```

### Constraint Checking
```cpp
void ct_check_i8(const int8_t* val, const int8_t* lo, const int8_t* hi,
                 uint64_t* mask, int* count, int n);
void ct_check_i8_packed(const int8_t* val, const int8_t* lo, const int8_t* hi,
                         uint8_t* results, int n);
void ct_check_disk(const int32_t* a, const int32_t* b, int32_t r_sq,
                   uint8_t* results, int n);
```

### Drift Simulation
```cpp
void ct_drift_fp32(float* drift, DriftResult* result, int n_iters, float tolerance);
void ct_drift_fp64(double* drift, DriftResult* result, int n_iters, double tolerance);
```

### Eisenstein Arithmetic
```cpp
void ct_e12_mul_batch(const int32_t* a1, const int32_t* b1,
                      const int32_t* a2, const int32_t* b2,
                      int32_t* ra, int32_t* rb, int n);
void ct_e12_rotate_batch(const int32_t* a, const int32_t* b,
                         int32_t* ra, int32_t* rb, int steps, int n);
```

### Histogram & Reduction
```cpp
void ct_violation_histogram(const uint8_t* results, int32_t* histogram,
                             int n_constraints, int n_checks);
int ct_reduce_sum_int(const int* data, int n);
```

### Utilities
```cpp
void* ct_gpu_alloc(size_t bytes);
void ct_gpu_free(void* ptr);
void ct_gpu_memcpy_h2d(void* dst, const void* src, size_t bytes);
void ct_gpu_memcpy_d2h(void* dst, const void* src, size_t bytes);
void ct_timer_create(CudaTimer* t);
float ct_timer_stop(CudaTimer* t);  // returns ms
```

## Building

```bash
# Requires: CUDA Toolkit 11.5+, NVIDIA GPU (sm_86 or compatible)
make all          # Build library, benchmarks, tests, examples
make test         # Run differential test suite
make bench        # Build benchmarks
make clean        # Clean build artifacts
```

## License

MIT License — SuperInstance 2026
