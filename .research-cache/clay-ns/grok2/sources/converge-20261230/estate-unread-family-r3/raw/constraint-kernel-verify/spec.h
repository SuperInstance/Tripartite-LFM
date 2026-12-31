/**
 * spec.h — Specification language for CUDA constraint kernels
 *
 * A lightweight spec format for defining constraint kernel behavior.
 * Each spec describes the kernel signature, input ranges, expected
 * outputs, and testing strategy.
 *
 * Usage: Define specs as comments in kernel headers, parsed by the
 * verification harness to drive test generation.
 */

#ifndef CONSTRAINT_KERNEL_SPEC_H
#define CONSTRAINT_KERNEL_SPEC_H

#include <stdint.h>

/* ─── Kernel specification structure ─── */

typedef enum {
    TEST_EXHAUSTIVE,     // Test every possible input (feasible for small domains)
    TEST_DIFFERENTIAL,   // Compare GPU vs CPU on random samples
    TEST_FALSIFICATION,  // Adversarial input search
    TEST_DRIFT,          // Precision drift measurement
    TEST_MEMORY_SAFETY   // Bounds checking
} test_strategy_t;

typedef struct {
    const char *name;
    const char *description;
    test_strategy_t strategy;
    int64_t       sample_count;    // For differential/random tests
    int           is_exhaustive;   // Can we enumerate all inputs?
    double        tolerance;       // Acceptable drift (for float tests)
} kernel_spec_t;

/* ─── Spec definitions for our kernels ─── */

/*
 * kernel: check_i8_packed
 * input:  int8_t val[N], int8_t lo[N], int8_t hi[N]
 * output: uint8_t results[N]
 * spec:   results[i] = (val[i] < lo[i] || val[i] > hi[i]) ? 1 : 0
 * range:  val in [-128, 127], lo in [-128, 127], hi in [lo, 127]
 * exhaustive: 2,097,152 combinations (128^3 for lo <= hi)
 * differential: 10,000,000 random samples
 */
static const kernel_spec_t spec_check_i8_packed = {
    .name         = "check_i8_packed",
    .description  = "INT8 range constraint: flag if val outside [lo, hi]",
    .strategy     = TEST_EXHAUSTIVE,
    .sample_count = 10000000,
    .is_exhaustive = 1,
    .tolerance    = 0.0,
};

/*
 * kernel: eisenstein_norm
 * input:  int8_t a, int8_t b
 * output: int32_t norm
 * spec:   norm = a*a - a*b + b*b
 * range:  a in [-127, 127], b in [-127, 127]
 * exhaustive: 65,025 combinations (255^2)
 */
static const kernel_spec_t spec_eisenstein_norm = {
    .name         = "eisenstein_norm",
    .description  = "Eisenstein integer norm: a^2 - ab + b^2",
    .strategy     = TEST_EXHAUSTIVE,
    .sample_count = 65025,
    .is_exhaustive = 1,
    .tolerance    = 0.0,
};

/*
 * kernel: eisenstein_mul
 * input:  (a1,b1), (a2,b2) — two Eisenstein integers
 * output: (c1,c2) — product in Eisenstein ring
 * spec:   c1 = a1*a2 - b1*b2, c2 = a1*b2 + b1*a2 - b1*b2
 * range:  all coords in [-127, 127]
 * differential: 10,000,000 random pairs
 */
static const kernel_spec_t spec_eisenstein_mul = {
    .name         = "eisenstein_mul",
    .description  = "Eisenstein integer multiplication",
    .strategy     = TEST_DIFFERENTIAL,
    .sample_count = 10000000,
    .is_exhaustive = 0,
    .tolerance    = 0.0,
};

/*
 * kernel: bf16_accumulate
 * input:  bf16 values[]
 * output: bf16 sum
 * spec:   sum = accumulate(values), measure drift vs FP64
 * drift:  track iteration where drift first exceeds threshold
 */
static const kernel_spec_t spec_bf16_drift = {
    .name         = "bf16_accumulate",
    .description  = "BF16 precision drift quantification",
    .strategy     = TEST_DRIFT,
    .sample_count = 10000,
    .is_exhaustive = 0,
    .tolerance    = 1e-2,
};

/*
 * kernel: fp16_accumulate
 * input:  fp16 values[]
 * output: fp16 sum
 * spec:   sum = accumulate(values), measure drift vs FP64
 */
static const kernel_spec_t spec_fp16_drift = {
    .name         = "fp16_accumulate",
    .description  = "FP16 precision drift quantification",
    .strategy     = TEST_DRIFT,
    .sample_count = 10000,
    .is_exhaustive = 0,
    .tolerance    = 1e-3,
};

/* ─── CPU reference implementations ─── */

static inline uint8_t cpu_check_i8(int8_t val, int8_t lo, int8_t hi) {
    return (val < lo || val > hi) ? 1 : 0;
}

static inline int32_t cpu_eisenstein_norm(int8_t a, int8_t b) {
    int32_t ia = a, ib = b;
    return ia * ia - ia * ib + ib * ib;
}

static inline void cpu_eisenstein_mul(int8_t a1, int8_t b1,
                                       int8_t a2, int8_t b2,
                                       int32_t *c1, int32_t *c2) {
    int32_t ia1 = a1, ib1 = b1, ia2 = a2, ib2 = b2;
    *c1 = ia1 * ia2 - ib1 * ib2;
    *c2 = ia1 * ib2 + ib1 * ia2 - ib1 * ib2;
}

#endif /* CONSTRAINT_KERNEL_SPEC_H */
