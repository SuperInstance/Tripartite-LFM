/**
 * falsify.cu — Adversarial falsification engine for CUDA constraint kernels
 *
 * "Try to BREAK the kernel. Report what you find."
 *
 * Strategies:
 *   1. Boundary values (INT8 min/max, zero, -1)
 *   2. Random adversarial (random bytes)
 *   3. Pattern-based (all same, alternating, counting)
 *   4. Overflow-triggering (near INT8 bounds)
 *   5. Precision edge cases (denormals, NaN, inf for FP)
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <float.h>
#include <chrono>
#include <random>

#include "spec.h"

#define CUDA_CHECK(call) do { \
    cudaError_t err = call; \
    if (err != cudaSuccess) { \
        fprintf(stderr, "CUDA error at %s:%d: %s\n", \
            __FILE__, __LINE__, cudaGetErrorString(err)); \
        exit(1); \
    } \
} while(0)

/* ═══════════════════════════════════════════════════════════════
 * GPU Kernels (same as verify.cu — duplicated for self-containment)
 * ═══════════════════════════════════════════════════════════════ */

__global__ void gpu_check_i8(
    const int8_t *val, const int8_t *lo, const int8_t *hi,
    uint8_t *results, int n)
{
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n)
        results[idx] = (val[idx] < lo[idx] || val[idx] > hi[idx]) ? 1 : 0;
}

__global__ void gpu_eisenstein_norm(
    const int8_t *a, const int8_t *b, int32_t *norms, int n)
{
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        int32_t ia = a[idx], ib = b[idx];
        norms[idx] = ia * ia - ia * ib + ib * ib;
    }
}

__global__ void gpu_eisenstein_mul(
    const int8_t *a1, const int8_t *b1,
    const int8_t *a2, const int8_t *b2,
    int32_t *c1, int32_t *c2, int n)
{
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        int32_t ia1 = a1[idx], ib1 = b1[idx];
        int32_t ia2 = a2[idx], ib2 = b2[idx];
        c1[idx] = ia1 * ia2 - ib1 * ib2;
        c2[idx] = ia1 * ib2 + ib1 * ia2 - ib1 * ib2;
    }
}

/* ═══════════════════════════════════════════════════════════════
 * Result reporting
 * ═══════════════════════════════════════════════════════════════ */

typedef enum {
    RESULT_PASS,
    RESULT_FAIL,
    RESULT_INCONCLUSIVE
} falsify_result_t;

static int g_total = 0, g_pass = 0, g_fail = 0, g_incon = 0;

static void report(const char *strategy, falsify_result_t result,
                   const char *detail = nullptr) {
    g_total++;
    const char *tag = result == RESULT_PASS ? "✅ PASS" :
                      result == RESULT_FAIL ? "❌ FAIL" : "❓ INCONCLUSIVE";
    if (result == RESULT_PASS) g_pass++;
    else if (result == RESULT_FAIL) g_fail++;
    else g_incon++;

    printf("  %s [%s]", tag, strategy);
    if (detail) printf(" — %s", detail);
    printf("\n");
}

/* ═══════════════════════════════════════════════════════════════
 * Helpers
 * ═══════════════════════════════════════════════════════════════ */

static bool run_i8_check(int8_t *h_val, int8_t *h_lo, int8_t *h_hi,
                         int n, uint8_t *h_results) {
    int8_t *d_val, *d_lo, *d_hi;
    uint8_t *d_results;
    CUDA_CHECK(cudaMalloc(&d_val, n));
    CUDA_CHECK(cudaMalloc(&d_lo, n));
    CUDA_CHECK(cudaMalloc(&d_hi, n));
    CUDA_CHECK(cudaMalloc(&d_results, n));

    CUDA_CHECK(cudaMemcpy(d_val, h_val, n, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_lo, h_lo, n, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_hi, h_hi, n, cudaMemcpyHostToDevice));

    int blocks = (n + 255) / 256;
    gpu_check_i8<<<blocks, 256>>>(d_val, d_lo, d_hi, d_results, n);
    CUDA_CHECK(cudaDeviceSynchronize());

    CUDA_CHECK(cudaMemcpy(h_results, d_results, n, cudaMemcpyDeviceToHost));

    bool ok = true;
    for (int i = 0; i < n; i++) {
        uint8_t expected = cpu_check_i8(h_val[i], h_lo[i], h_hi[i]);
        if (h_results[i] != expected) { ok = false; break; }
    }

    CUDA_CHECK(cudaFree(d_val)); CUDA_CHECK(cudaFree(d_lo));
    CUDA_CHECK(cudaFree(d_hi)); CUDA_CHECK(cudaFree(d_results));
    return ok;
}

/* ═══════════════════════════════════════════════════════════════
 * Strategy 1: Boundary values
 * ═══════════════════════════════════════════════════════════════ */

static void strategy_boundary() {
    printf("\n── Strategy 1: Boundary Values ──\n");

    const int N = 1024;
    int8_t *val = (int8_t*)malloc(N), *lo = (int8_t*)malloc(N), *hi = (int8_t*)malloc(N);
    uint8_t *res = (uint8_t*)malloc(N);

    /* Edge cases: min, max, -1, 0, 1 */
    int8_t edges[] = {-128, -127, -1, 0, 1, 126, 127};
    int ne = sizeof(edges) / sizeof(edges[0]);
    int idx = 0;

    /* All triples of edge values */
    for (int i = 0; i < ne && idx < N; i++)
        for (int j = 0; j < ne && idx < N; j++)
            for (int k = j; k < ne && idx < N; k++) {
                val[idx] = edges[i]; lo[idx] = edges[j]; hi[idx] = edges[k];
                idx++;
            }

    bool ok = run_i8_check(val, lo, hi, idx, res);
    report("boundary-values", ok ? RESULT_PASS : RESULT_FAIL,
           ok ? "all boundary triples match" : "mismatch found");

    free(val); free(lo); free(hi); free(res);
}

/* ═══════════════════════════════════════════════════════════════
 * Strategy 2: Random adversarial
 * ═══════════════════════════════════════════════════════════════ */

static void strategy_random() {
    printf("\n── Strategy 2: Random Adversarial (1M random bytes) ──\n");

    const int N = 1000000;
    int8_t *val = (int8_t*)malloc(N), *lo = (int8_t*)malloc(N), *hi = (int8_t*)malloc(N);
    uint8_t *res = (uint8_t*)malloc(N);

    /* Fill with truly random bytes */
    std::mt19937 rng(0xDEADBEEF);
    std::uniform_int_distribution<int> dist(-128, 127);
    for (int i = 0; i < N; i++) {
        val[i] = (int8_t)dist(rng);
        lo[i]  = (int8_t)dist(rng);
        hi[i]  = (int8_t)dist(rng);
    }

    bool ok = run_i8_check(val, lo, hi, N, res);
    report("random-adversarial", ok ? RESULT_PASS : RESULT_FAIL,
           ok ? "1M random inputs, all match" : "mismatch found");

    /* Also test Eisenstein with random data */
    int8_t *h_a = (int8_t*)malloc(N), *h_b = (int8_t*)malloc(N);
    int32_t *h_norms = (int32_t*)malloc(N * sizeof(int32_t));
    for (int i = 0; i < N; i++) {
        h_a[i] = (int8_t)dist(rng);
        h_b[i] = (int8_t)dist(rng);
    }

    int8_t *d_a, *d_b;
    int32_t *d_norms;
    CUDA_CHECK(cudaMalloc(&d_a, N));
    CUDA_CHECK(cudaMalloc(&d_b, N));
    CUDA_CHECK(cudaMalloc(&d_norms, N * sizeof(int32_t)));

    CUDA_CHECK(cudaMemcpy(d_a, h_a, N, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b, h_b, N, cudaMemcpyHostToDevice));

    int blocks = (N + 255) / 256;
    gpu_eisenstein_norm<<<blocks, 256>>>(d_a, d_b, d_norms, N);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(h_norms, d_norms, N * sizeof(int32_t), cudaMemcpyDeviceToHost));

    bool norm_ok = true;
    for (int i = 0; i < N; i++) {
        if (h_norms[i] != cpu_eisenstein_norm(h_a[i], h_b[i])) {
            norm_ok = false; break;
        }
    }
    report("random-eisenstein-norm", norm_ok ? RESULT_PASS : RESULT_FAIL,
           norm_ok ? "1M random pairs, all match" : "mismatch found");

    CUDA_CHECK(cudaFree(d_a)); CUDA_CHECK(cudaFree(d_b)); CUDA_CHECK(cudaFree(d_norms));
    free(val); free(lo); free(hi); free(res);
    free(h_a); free(h_b); free(h_norms);
}

/* ═══════════════════════════════════════════════════════════════
 * Strategy 3: Pattern-based
 * ═══════════════════════════════════════════════════════════════ */

static void strategy_patterns() {
    printf("\n── Strategy 3: Pattern-Based ──\n");

    const int N = 10000;
    int8_t *val = (int8_t*)malloc(N), *lo = (int8_t*)malloc(N), *hi = (int8_t*)malloc(N);
    uint8_t *res = (uint8_t*)malloc(N);

    /* Pattern 1: All same value */
    memset(val, 0x42, N); memset(lo, 0x00, N); memset(hi, 0x7F, N);
    bool ok = run_i8_check(val, lo, hi, N, res);
    report("pattern-all-same", ok ? RESULT_PASS : RESULT_FAIL);

    /* Pattern 2: Alternating */
    for (int i = 0; i < N; i++) {
        val[i] = (i & 1) ? 127 : -128;
        lo[i]  = (i & 1) ? -128 : 0;
        hi[i]  = (i & 1) ? 0 : 127;
    }
    ok = run_i8_check(val, lo, hi, N, res);
    report("pattern-alternating", ok ? RESULT_PASS : RESULT_FAIL);

    /* Pattern 3: Counting sequence */
    for (int i = 0; i < N; i++) {
        val[i] = (int8_t)(i & 0xFF);
        lo[i]  = (int8_t)((i >> 1) & 0xFF);
        hi[i]  = (int8_t)((i | 0x7F) & 0xFF);
    }
    ok = run_i8_check(val, lo, hi, N, res);
    report("pattern-counting", ok ? RESULT_PASS : RESULT_FAIL);

    /* Pattern 4: All zeros */
    memset(val, 0, N); memset(lo, 0, N); memset(hi, 0, N);
    ok = run_i8_check(val, lo, hi, N, res);
    report("pattern-all-zero", ok ? RESULT_PASS : RESULT_FAIL);

    free(val); free(lo); free(hi); free(res);
}

/* ═══════════════════════════════════════════════════════════════
 * Strategy 4: Overflow-triggering
 * ═══════════════════════════════════════════════════════════════ */

static void strategy_overflow() {
    printf("\n── Strategy 4: Overflow-Triggering ──\n");

    /* Test Eisenstein norm at boundaries — check for integer overflow */
    const int N = 256;
    int8_t *h_a = (int8_t*)malloc(N), *h_b = (int8_t*)malloc(N);
    int32_t *h_norms = (int32_t*)malloc(N * sizeof(int32_t));

    /* a and b near max magnitude */
    int idx = 0;
    for (int a = -128; a <= 127 && idx < N; a++) {
        h_a[idx] = (int8_t)a;
        h_b[idx] = (int8_t)(-a);  /* Paired to maximize norm */
        idx++;
    }

    int8_t *d_a, *d_b;
    int32_t *d_norms;
    CUDA_CHECK(cudaMalloc(&d_a, idx));
    CUDA_CHECK(cudaMalloc(&d_b, idx));
    CUDA_CHECK(cudaMalloc(&d_norms, idx * sizeof(int32_t)));

    CUDA_CHECK(cudaMemcpy(d_a, h_a, idx, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b, h_b, idx, cudaMemcpyHostToDevice));

    int blocks = (idx + 255) / 256;
    gpu_eisenstein_norm<<<blocks, 256>>>(d_a, d_b, d_norms, idx);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(h_norms, d_norms, idx * sizeof(int32_t), cudaMemcpyDeviceToHost));

    bool ok = true;
    int32_t max_norm = 0;
    for (int i = 0; i < idx; i++) {
        int32_t expected = cpu_eisenstein_norm(h_a[i], h_b[i]);
        if (h_norms[i] != expected) { ok = false; }
        if (h_norms[i] > max_norm) max_norm = h_norms[i];
    }
    printf("  Max Eisenstein norm: %d (expected max ~48,771)\n", max_norm);
    report("overflow-eisenstein-norm", ok ? RESULT_PASS : RESULT_FAIL,
           ok ? "boundary values, no overflow" : "overflow detected");

    /* Test Eisenstein mul overflow */
    const int M = 100000;
    int8_t *h_a1 = (int8_t*)malloc(M), *h_b1 = (int8_t*)malloc(M);
    int8_t *h_a2 = (int8_t*)malloc(M), *h_b2 = (int8_t*)malloc(M);
    int32_t *h_c1 = (int32_t*)malloc(M * sizeof(int32_t));
    int32_t *h_c2 = (int32_t*)malloc(M * sizeof(int32_t));

    /* Near-boundary pairs */
    std::mt19937 rng(0xCAFEBABE);
    std::uniform_int_distribution<int> dist(-128, 127);
    for (int i = 0; i < M; i++) {
        /* Bias toward extreme values */
        int r = rng() % 4;
        h_a1[i] = r < 2 ? (int8_t)(r == 0 ? 127 : -128) : (int8_t)dist(rng);
        h_b1[i] = r < 2 ? (int8_t)(r == 0 ? -128 : 127) : (int8_t)dist(rng);
        h_a2[i] = r < 2 ? (int8_t)(r == 0 ? -128 : 127) : (int8_t)dist(rng);
        h_b2[i] = r < 2 ? (int8_t)(r == 0 ? 127 : -128) : (int8_t)dist(rng);
    }

    int8_t *d_a1, *d_b1, *d_a2, *d_b2;
    int32_t *d_c1, *d_c2;
    CUDA_CHECK(cudaMalloc(&d_a1, M)); CUDA_CHECK(cudaMalloc(&d_b1, M));
    CUDA_CHECK(cudaMalloc(&d_a2, M)); CUDA_CHECK(cudaMalloc(&d_b2, M));
    CUDA_CHECK(cudaMalloc(&d_c1, M * sizeof(int32_t)));
    CUDA_CHECK(cudaMalloc(&d_c2, M * sizeof(int32_t)));

    CUDA_CHECK(cudaMemcpy(d_a1, h_a1, M, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b1, h_b1, M, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_a2, h_a2, M, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b2, h_b2, M, cudaMemcpyHostToDevice));

    blocks = (M + 255) / 256;
    gpu_eisenstein_mul<<<blocks, 256>>>(d_a1, d_b1, d_a2, d_b2, d_c1, d_c2, M);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(h_c1, d_c1, M * sizeof(int32_t), cudaMemcpyDeviceToHost));
    CUDA_CHECK(cudaMemcpy(h_c2, d_c2, M * sizeof(int32_t), cudaMemcpyDeviceToHost));

    ok = true;
    for (int i = 0; i < M; i++) {
        int32_t ec1, ec2;
        cpu_eisenstein_mul(h_a1[i], h_b1[i], h_a2[i], h_b2[i], &ec1, &ec2);
        if (h_c1[i] != ec1 || h_c2[i] != ec2) { ok = false; break; }
    }
    report("overflow-eisenstein-mul", ok ? RESULT_PASS : RESULT_FAIL,
           ok ? "100K boundary pairs, no overflow" : "overflow detected");

    CUDA_CHECK(cudaFree(d_a)); CUDA_CHECK(cudaFree(d_b)); CUDA_CHECK(cudaFree(d_norms));
    CUDA_CHECK(cudaFree(d_a1)); CUDA_CHECK(cudaFree(d_b1));
    CUDA_CHECK(cudaFree(d_a2)); CUDA_CHECK(cudaFree(d_b2));
    CUDA_CHECK(cudaFree(d_c1)); CUDA_CHECK(cudaFree(d_c2));
    free(h_a); free(h_b); free(h_norms);
    free(h_a1); free(h_b1); free(h_a2); free(h_b2); free(h_c1); free(h_c2);
}

/* ═══════════════════════════════════════════════════════════════
 * Strategy 5: Precision edge cases
 * ═══════════════════════════════════════════════════════════════ */

static void strategy_precision() {
    printf("\n── Strategy 5: Precision Edge Cases ──\n");

    /* We can't test NaN/Inf in INT8, but we verify the integer kernels
       handle all bit patterns correctly */
    const int N = 256;
    int8_t *val = (int8_t*)malloc(N), *lo = (int8_t*)malloc(N), *hi = (int8_t*)malloc(N);
    uint8_t *res = (uint8_t*)malloc(N);

    /* Every possible byte value as val, with lo=-128, hi=127 (always in range) */
    for (int i = 0; i < 256; i++) {
        val[i] = (int8_t)i;
        lo[i] = -128;
        hi[i] = 127;
    }
    bool ok = run_i8_check(val, lo, hi, 256, res);
    report("precision-all-in-range", ok ? RESULT_PASS : RESULT_FAIL,
           ok ? "all 256 byte patterns in [-128,127], all pass" : "mismatch");

    /* Every possible byte value as val, with lo=hi=val (point constraint) */
    for (int i = 0; i < 256; i++) {
        val[i] = (int8_t)i;
        lo[i] = (int8_t)i;
        hi[i] = (int8_t)i;
    }
    ok = run_i8_check(val, lo, hi, 256, res);
    report("precision-point-constraint", ok ? RESULT_PASS : RESULT_FAIL,
           ok ? "all 256 point constraints, all pass" : "mismatch");

    /* lo > hi (degenerate ranges) — every value should fail */
    for (int i = 0; i < 256; i++) {
        val[i] = (int8_t)i;
        lo[i] = 127;
        hi[i] = -128;
    }
    ok = run_i8_check(val, lo, hi, 256, res);
    bool all_fail = true;
    for (int i = 0; i < 256; i++) {
        uint8_t expected = cpu_check_i8(val[i], lo[i], hi[i]);
        if (res[i] != expected) { all_fail = false; break; }
    }
    report("precision-degenerate-range", all_fail ? RESULT_PASS : RESULT_FAIL,
           all_fail ? "degenerate ranges correctly flagged" : "mismatch");

    free(val); free(lo); free(hi); free(res);
}

/* ═══════════════════════════════════════════════════════════════
 * Main
 * ═══════════════════════════════════════════════════════════════ */

int main() {
    printf("╔══════════════════════════════════════════════════════════╗\n");
    printf("║  CUDA Constraint Kernel Falsification Engine             ║\n");
    printf("║  Try to BREAK the kernel. Report what you find.         ║\n");
    printf("╚══════════════════════════════════════════════════════════╝\n\n");

    cudaDeviceProp prop;
    CUDA_CHECK(cudaGetDeviceProperties(&prop, 0));
    printf("GPU: %s (sm_%d%d)\n\n", prop.name, prop.major, prop.minor);

    strategy_boundary();
    strategy_random();
    strategy_patterns();
    strategy_overflow();
    strategy_precision();

    printf("\n╔══════════════════════════════════════════════════════════╗\n");
    printf("║  FALSIFICATION: %d/%d PASS, %d FAIL, %d INCONCLUSIVE      %s║\n",
           g_pass, g_total, g_fail, g_incon, g_total < 10 ? "  " : "");
    printf("╚══════════════════════════════════════════════════════════╝\n");

    return g_fail > 0 ? 1 : 0;
}
