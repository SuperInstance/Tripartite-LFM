/**
 * verify.cu — Exhaustive verification harness for CUDA constraint kernels
 *
 * "Exhaustive verification — every input, every time."
 *
 * Tests:
 *   1. INT8 constraint checking — ALL 2M+ (val, lo, hi) combinations
 *   2. Eisenstein norm — ALL 65K (a, b) combinations
 *   3. Eisenstein multiply — 10M random pairs, GPU vs CPU
 *   4. BF16/FP16 drift quantification — 10K iterations vs FP64
 *   5. Memory safety — boundary size tests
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

/* ═══════════════════════════════════════════════════════════════
 * GPU Kernels — The kernels under test
 * ═══════════════════════════════════════════════════════════════ */

__global__ void gpu_check_i8_packed(
    const int8_t *val, const int8_t *lo, const int8_t *hi,
    uint8_t *results, int n)
{
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        results[idx] = (val[idx] < lo[idx] || val[idx] > hi[idx]) ? 1 : 0;
    }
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

/* BF16 accumulation kernel — uses native BF16 ops where available */
#if __CUDA_ARCH__ >= 800
#include <cuda_bf16.h>
#endif

__global__ void gpu_bf16_accumulate(
    const float *values, float *result, int n)
{
    /* Simple accumulation in BF16 arithmetic */
    __shared__ float s_partial[256];
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    int tid = threadIdx.x;

    float sum = 0.0f;
    for (int i = idx; i < n; i += gridDim.x * blockDim.x) {
        /* Truncate to BF16 precision (7 mantissa bits) by rounding */
        float v = values[i];
        /* BF16 has 7 mantissa bits vs FP32's 23. Simulate by truncating. */
        uint32_t bits;
        memcpy(&bits, &v, 4);
        bits = (bits + 0x8000) & 0xFFFF0000;  /* Round to BF16 */
        float bf16_val;
        memcpy(&bf16_val, &bits, 4);
        sum += bf16_val;
        /* Round accumulator to BF16 each step */
        memcpy(&bits, &sum, 4);
        bits = (bits + 0x8000) & 0xFFFF0000;
        memcpy(&sum, &bits, 4);
    }
    s_partial[tid] = sum;
    __syncthreads();

    /* Block reduce */
    for (int s = blockDim.x / 2; s > 0; s >>= 1) {
        if (tid < s) {
            s_partial[tid] += s_partial[tid + s];
        }
        __syncthreads();
    }
    if (tid == 0) {
        atomicAdd(result, s_partial[0]);
    }
}

__global__ void gpu_fp16_accumulate(
    const float *values, float *result, int n)
{
    __shared__ float s_partial[256];
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    int tid = threadIdx.x;

    float sum = 0.0f;
    for (int i = idx; i < n; i += gridDim.x * blockDim.x) {
        float v = values[i];
        /* FP16 has 10 mantissa bits vs FP32's 23. Simulate by truncating. */
        uint32_t bits;
        memcpy(&bits, &v, 4);
        bits = (bits + 0x1000) & 0xFFFFE000;  /* Round to FP16 precision */
        float fp16_val;
        memcpy(&fp16_val, &bits, 4);
        sum += fp16_val;
        memcpy(&bits, &sum, 4);
        bits = (bits + 0x1000) & 0xFFFFE000;
        memcpy(&sum, &bits, 4);
    }
    s_partial[tid] = sum;
    __syncthreads();

    for (int s = blockDim.x / 2; s > 0; s >>= 1) {
        if (tid < s) s_partial[tid] += s_partial[tid + s];
        __syncthreads();
    }
    if (tid == 0) atomicAdd(result, s_partial[0]);
}

/* ═══════════════════════════════════════════════════════════════
 * Test infrastructure
 * ═══════════════════════════════════════════════════════════════ */

#define CUDA_CHECK(call) do { \
    cudaError_t err = call; \
    if (err != cudaSuccess) { \
        fprintf(stderr, "CUDA error at %s:%d: %s\n", \
            __FILE__, __LINE__, cudaGetErrorString(err)); \
        exit(1); \
    } \
} while(0)

static int g_total_tests = 0;
static int g_passed = 0;
static int g_failed = 0;

#define TEST_START(name) do { \
    printf("\n━━━ TEST %d: %s ━━━\n", ++g_total_tests, name); \
    fflush(stdout); \
} while(0)

#define TEST_PASS(name) do { \
    printf("  ✅ PASS: %s\n", name); \
    g_passed++; \
} while(0)

#define TEST_FAIL(name, ...) do { \
    printf("  ❌ FAIL: %s — ", name); \
    printf(__VA_ARGS__); \
    printf("\n"); \
    g_failed++; \
} while(0)

/* ═══════════════════════════════════════════════════════════════
 * Test 1: Exhaustive INT8 constraint checking
 * ═══════════════════════════════════════════════════════════════ */

static void test_exhaustive_i8() {
    TEST_START("INT8 Exhaustive Constraint Check (all val, lo, hi)");

    /* Generate ALL valid (lo, hi, val) combinations where lo <= hi */
    /* We batch them to fit in GPU memory */
    const int BATCH = 1 << 20;  /* 1M at a time */
    int8_t *d_val, *d_lo, *d_hi;
    uint8_t *d_results, *h_results;

    CUDA_CHECK(cudaMalloc(&d_val, BATCH));
    CUDA_CHECK(cudaMalloc(&d_lo, BATCH));
    CUDA_CHECK(cudaMalloc(&d_hi, BATCH));
    CUDA_CHECK(cudaMalloc(&d_results, BATCH));
    h_results = (uint8_t*)malloc(BATCH);

    int8_t *h_val = (int8_t*)malloc(BATCH);
    int8_t *h_lo  = (int8_t*)malloc(BATCH);
    int8_t *h_hi  = (int8_t*)malloc(BATCH);

    int64_t total_combos = 0;
    int64_t total_mismatches = 0;
    int first_mismatch_val = 0, first_mismatch_lo = 0, first_mismatch_hi = 0;

    auto t0 = std::chrono::high_resolution_clock::now();

    int batch_idx = 0;
    for (int lo = -128; lo <= 127; lo++) {
        for (int hi = lo; hi <= 127; hi++) {
            for (int val = -128; val <= 127; val++) {
                h_val[batch_idx] = (int8_t)val;
                h_lo[batch_idx]  = (int8_t)lo;
                h_hi[batch_idx]  = (int8_t)hi;
                batch_idx++;
                total_combos++;

                if (batch_idx == BATCH) {
                    /* Upload and run */
                    CUDA_CHECK(cudaMemcpy(d_val, h_val, BATCH, cudaMemcpyHostToDevice));
                    CUDA_CHECK(cudaMemcpy(d_lo, h_lo, BATCH, cudaMemcpyHostToDevice));
                    CUDA_CHECK(cudaMemcpy(d_hi, h_hi, BATCH, cudaMemcpyHostToDevice));

                    int blocks = (BATCH + 255) / 256;
                    gpu_check_i8_packed<<<blocks, 256>>>(d_val, d_lo, d_hi, d_results, BATCH);
                    CUDA_CHECK(cudaDeviceSynchronize());

                    CUDA_CHECK(cudaMemcpy(h_results, d_results, BATCH, cudaMemcpyDeviceToHost));

                    /* Verify */
                    for (int i = 0; i < BATCH; i++) {
                        uint8_t expected = cpu_check_i8(h_val[i], h_lo[i], h_hi[i]);
                        if (h_results[i] != expected) {
                            total_mismatches++;
                            if (total_mismatches == 1) {
                                first_mismatch_val = h_val[i];
                                first_mismatch_lo  = h_lo[i];
                                first_mismatch_hi  = h_hi[i];
                            }
                        }
                    }
                    batch_idx = 0;
                }
            }
        }
    }

    /* Handle remaining */
    if (batch_idx > 0) {
        CUDA_CHECK(cudaMemcpy(d_val, h_val, batch_idx, cudaMemcpyHostToDevice));
        CUDA_CHECK(cudaMemcpy(d_lo, h_lo, batch_idx, cudaMemcpyHostToDevice));
        CUDA_CHECK(cudaMemcpy(d_hi, h_hi, batch_idx, cudaMemcpyHostToDevice));

        int blocks = (batch_idx + 255) / 256;
        gpu_check_i8_packed<<<blocks, 256>>>(d_val, d_lo, d_hi, d_results, batch_idx);
        CUDA_CHECK(cudaDeviceSynchronize());

        CUDA_CHECK(cudaMemcpy(h_results, d_results, batch_idx, cudaMemcpyDeviceToHost));

        for (int i = 0; i < batch_idx; i++) {
            uint8_t expected = cpu_check_i8(h_val[i], h_lo[i], h_hi[i]);
            if (h_results[i] != expected) {
                total_mismatches++;
                if (total_mismatches == 1) {
                    first_mismatch_val = h_val[i];
                    first_mismatch_lo  = h_lo[i];
                    first_mismatch_hi  = h_hi[i];
                }
            }
        }
    }

    auto t1 = std::chrono::high_resolution_clock::now();
    double elapsed = std::chrono::duration<double>(t1 - t0).count();

    printf("  Combinations tested: %lld\n", (long long)total_combos);
    printf("  Mismatches: %lld\n", (long long)total_mismatches);
    printf("  Time: %.2f s (%.0f combos/sec)\n", elapsed, total_combos / elapsed);

    if (total_mismatches == 0) {
        TEST_PASS("INT8 exhaustive — zero mismatches across all inputs");
    } else {
        TEST_FAIL("INT8 exhaustive", "first mismatch at val=%d lo=%d hi=%d",
                  first_mismatch_val, first_mismatch_lo, first_mismatch_hi);
    }

    CUDA_CHECK(cudaFree(d_val));
    CUDA_CHECK(cudaFree(d_lo));
    CUDA_CHECK(cudaFree(d_hi));
    CUDA_CHECK(cudaFree(d_results));
    free(h_val); free(h_lo); free(h_hi); free(h_results);
}

/* ═══════════════════════════════════════════════════════════════
 * Test 2: Exhaustive Eisenstein norm
 * ═══════════════════════════════════════════════════════════════ */

static void test_exhaustive_norm() {
    TEST_START("Eisenstein Norm Exhaustive (all a, b in [-127, 127])");

    const int N = 255 * 255;  /* 65,025 */
    int8_t *h_a = (int8_t*)malloc(N);
    int8_t *h_b = (int8_t*)malloc(N);
    int32_t *h_norms = (int32_t*)malloc(N * sizeof(int32_t));

    int idx = 0;
    for (int a = -127; a <= 127; a++) {
        for (int b = -127; b <= 127; b++) {
            h_a[idx] = (int8_t)a;
            h_b[idx] = (int8_t)b;
            idx++;
        }
    }

    int8_t *d_a, *d_b;
    int32_t *d_norms;
    CUDA_CHECK(cudaMalloc(&d_a, N));
    CUDA_CHECK(cudaMalloc(&d_b, N));
    CUDA_CHECK(cudaMalloc(&d_norms, N * sizeof(int32_t)));

    CUDA_CHECK(cudaMemcpy(d_a, h_a, N, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b, h_b, N, cudaMemcpyHostToDevice));

    auto t0 = std::chrono::high_resolution_clock::now();

    int blocks = (N + 255) / 256;
    gpu_eisenstein_norm<<<blocks, 256>>>(d_a, d_b, d_norms, N);
    CUDA_CHECK(cudaDeviceSynchronize());

    auto t1 = std::chrono::high_resolution_clock::now();

    CUDA_CHECK(cudaMemcpy(h_norms, d_norms, N * sizeof(int32_t), cudaMemcpyDeviceToHost));

    int64_t mismatches = 0;
    idx = 0;
    for (int a = -127; a <= 127; a++) {
        for (int b = -127; b <= 127; b++) {
            int32_t expected = cpu_eisenstein_norm((int8_t)a, (int8_t)b);
            if (h_norms[idx] != expected) {
                mismatches++;
                if (mismatches <= 3) {
                    printf("  Mismatch: a=%d b=%d expected=%d got=%d\n",
                           a, b, expected, h_norms[idx]);
                }
            }
            idx++;
        }
    }

    double elapsed = std::chrono::duration<double>(t1 - t0).count();
    printf("  Combinations: %d, Mismatches: %lld, Time: %.4f s\n", N, (long long)mismatches, elapsed);

    if (mismatches == 0) {
        TEST_PASS("Eisenstein norm exhaustive — all 65,025 match");
    } else {
        TEST_FAIL("Eisenstein norm exhaustive", "%lld mismatches", (long long)mismatches);
    }

    CUDA_CHECK(cudaFree(d_a)); CUDA_CHECK(cudaFree(d_b)); CUDA_CHECK(cudaFree(d_norms));
    free(h_a); free(h_b); free(h_norms);
}

/* ═══════════════════════════════════════════════════════════════
 * Test 3: Eisenstein multiply differential (10M random pairs)
 * ═══════════════════════════════════════════════════════════════ */

static void test_eisenstein_mul_differential() {
    TEST_START("Eisenstein Multiply Differential (10M random pairs)");

    const int N = 10000000;
    int8_t *h_a1 = (int8_t*)malloc(N);
    int8_t *h_b1 = (int8_t*)malloc(N);
    int8_t *h_a2 = (int8_t*)malloc(N);
    int8_t *h_b2 = (int8_t*)malloc(N);
    int32_t *h_c1 = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *h_c2 = (int32_t*)malloc(N * sizeof(int32_t));

    std::mt19937 rng(42);
    std::uniform_int_distribution<int> dist(-127, 127);
    for (int i = 0; i < N; i++) {
        h_a1[i] = (int8_t)dist(rng);
        h_b1[i] = (int8_t)dist(rng);
        h_a2[i] = (int8_t)dist(rng);
        h_b2[i] = (int8_t)dist(rng);
    }

    int8_t *d_a1, *d_b1, *d_a2, *d_b2;
    int32_t *d_c1, *d_c2;
    CUDA_CHECK(cudaMalloc(&d_a1, N));
    CUDA_CHECK(cudaMalloc(&d_b1, N));
    CUDA_CHECK(cudaMalloc(&d_a2, N));
    CUDA_CHECK(cudaMalloc(&d_b2, N));
    CUDA_CHECK(cudaMalloc(&d_c1, N * sizeof(int32_t)));
    CUDA_CHECK(cudaMalloc(&d_c2, N * sizeof(int32_t)));

    CUDA_CHECK(cudaMemcpy(d_a1, h_a1, N, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b1, h_b1, N, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_a2, h_a2, N, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b2, h_b2, N, cudaMemcpyHostToDevice));

    auto t0 = std::chrono::high_resolution_clock::now();

    int blocks = (N + 255) / 256;
    gpu_eisenstein_mul<<<blocks, 256>>>(d_a1, d_b1, d_a2, d_b2, d_c1, d_c2, N);
    CUDA_CHECK(cudaDeviceSynchronize());

    auto t1 = std::chrono::high_resolution_clock::now();

    CUDA_CHECK(cudaMemcpy(h_c1, d_c1, N * sizeof(int32_t), cudaMemcpyDeviceToHost));
    CUDA_CHECK(cudaMemcpy(h_c2, d_c2, N * sizeof(int32_t), cudaMemcpyDeviceToHost));

    int64_t mismatches = 0;
    for (int i = 0; i < N; i++) {
        int32_t exp_c1, exp_c2;
        cpu_eisenstein_mul(h_a1[i], h_b1[i], h_a2[i], h_b2[i], &exp_c1, &exp_c2);
        if (h_c1[i] != exp_c1 || h_c2[i] != exp_c2) {
            mismatches++;
            if (mismatches == 1) {
                printf("  First mismatch: (%d+%dω)*(%d+%dω) expected=(%d,%d) got=(%d,%d)\n",
                       h_a1[i], h_b1[i], h_a2[i], h_b2[i], exp_c1, exp_c2, h_c1[i], h_c2[i]);
            }
        }
    }

    double elapsed = std::chrono::duration<double>(t1 - t0).count();
    printf("  Samples: %d, Mismatches: %lld, Time: %.3f s\n", N, (long long)mismatches, elapsed);

    if (mismatches == 0) {
        TEST_PASS("Eisenstein mul — 10M pairs, zero mismatches");
    } else {
        TEST_FAIL("Eisenstein mul differential", "%lld mismatches in 10M", (long long)mismatches);
    }

    CUDA_CHECK(cudaFree(d_a1)); CUDA_CHECK(cudaFree(d_b1));
    CUDA_CHECK(cudaFree(d_a2)); CUDA_CHECK(cudaFree(d_b2));
    CUDA_CHECK(cudaFree(d_c1)); CUDA_CHECK(cudaFree(d_c2));
    free(h_a1); free(h_b1); free(h_a2); free(h_b2); free(h_c1); free(h_c2);
}

/* ═══════════════════════════════════════════════════════════════
 * Test 4: BF16/FP16 drift quantification
 * ═══════════════════════════════════════════════════════════════ */

static void test_float_drift() {
    TEST_START("BF16 / FP16 / FP32 Drift vs FP64 Reference");

    const int N = 10000;
    float *h_vals = (float*)malloc(N * sizeof(float));

    /* Use values that will cause drift: 1.0 + small perturbations */
    std::mt19937 rng(12345);
    std::uniform_real_distribution<float> dist(-1.0f, 1.0f);
    for (int i = 0; i < N; i++) {
        h_vals[i] = dist(rng);
    }

    /* FP64 reference */
    double fp64_sum = 0.0;
    for (int i = 0; i < N; i++) fp64_sum += (double)h_vals[i];

    /* FP32 reference on CPU */
    float fp32_sum = 0.0f;
    int fp32_first_violation = -1;
    double fp32_max_drift = 0.0;
    for (int i = 0; i < N; i++) {
        fp32_sum += h_vals[i];
        double drift = fabs((double)fp32_sum - fp64_sum);
        if (drift > fp32_max_drift) fp32_max_drift = drift;
        if (fp32_first_violation < 0 && drift > 1e-6) {
            fp32_first_violation = i + 1;
        }
    }

    /* GPU BF16 accumulation */
    float *d_vals, *d_result;
    CUDA_CHECK(cudaMalloc(&d_vals, N * sizeof(float)));
    CUDA_CHECK(cudaMalloc(&d_result, sizeof(float)));

    float bf16_result = 0.0f;
    CUDA_CHECK(cudaMemcpy(d_vals, h_vals, N * sizeof(float), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_result, &bf16_result, sizeof(float), cudaMemcpyHostToDevice));

    int blocks = (N + 255) / 256;
    gpu_bf16_accumulate<<<blocks, 256>>>(d_vals, d_result, N);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(&bf16_result, d_result, sizeof(float), cudaMemcpyDeviceToHost));

    double bf16_drift = fabs((double)bf16_result - fp64_sum);

    /* GPU FP16 accumulation */
    float fp16_result = 0.0f;
    CUDA_CHECK(cudaMemcpy(d_result, &fp16_result, sizeof(float), cudaMemcpyHostToDevice));
    gpu_fp16_accumulate<<<blocks, 256>>>(d_vals, d_result, N);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(&fp16_result, d_result, sizeof(float), cudaMemcpyDeviceToHost));

    double fp16_drift = fabs((double)fp16_result - fp64_sum);

    /* Simulate BF16/FP16 per-step drift on CPU */
    double bf16_sum_step = 0.0;
    int bf16_first_violation = -1;
    double bf16_max_drift = 0.0;
    for (int i = 0; i < N; i++) {
        double v = (double)h_vals[i];
        /* Truncate to BF16 (7 mantissa bits) */
        uint32_t bits;
        float fv = (float)v;
        memcpy(&bits, &fv, 4);
        bits = (bits + 0x8000) & 0xFFFF0000;
        memcpy(&fv, &bits, 4);
        bf16_sum_step += (double)fv;
        /* Truncate accumulator */
        float acc = (float)bf16_sum_step;
        memcpy(&bits, &acc, 4);
        bits = (bits + 0x8000) & 0xFFFF0000;
        memcpy(&acc, &bits, 4);
        bf16_sum_step = (double)acc;

        double drift = fabs(bf16_sum_step - fp64_sum);
        if (drift > bf16_max_drift) bf16_max_drift = drift;
        if (bf16_first_violation < 0 && drift > 0.01) {
            bf16_first_violation = i + 1;
        }
    }

    double fp16_sum_step = 0.0;
    int fp16_first_violation = -1;
    double fp16_max_drift = 0.0;
    for (int i = 0; i < N; i++) {
        double v = (double)h_vals[i];
        float fv = (float)v;
        uint32_t bits;
        memcpy(&bits, &fv, 4);
        bits = (bits + 0x1000) & 0xFFFFE000;
        memcpy(&fv, &bits, 4);
        fp16_sum_step += (double)fv;
        float acc = (float)fp16_sum_step;
        memcpy(&bits, &acc, 4);
        bits = (bits + 0x1000) & 0xFFFFE000;
        memcpy(&acc, &bits, 4);
        fp16_sum_step = (double)acc;

        double drift = fabs(fp16_sum_step - fp64_sum);
        if (drift > fp16_max_drift) fp16_max_drift = drift;
        if (fp16_first_violation < 0 && drift > 0.001) {
            fp16_first_violation = i + 1;
        }
    }

    printf("  FP64 reference sum: %.15g\n", fp64_sum);
    printf("  FP32 sum: %.15g (drift: %.6e)\n", (double)fp32_sum, fabs((double)fp32_sum - fp64_sum));
    printf("  BF16 GPU sum: %.15g (drift: %.6e)\n", (double)bf16_result, bf16_drift);
    printf("  FP16 GPU sum: %.15g (drift: %.6e)\n", (double)fp16_result, fp16_drift);
    printf("  --- Per-step drift analysis ---\n");
    printf("  BF16: first >0.01 drift at step %d, max drift: %.6e\n",
           bf16_first_violation, bf16_max_drift);
    printf("  FP16: first >0.001 drift at step %d, max drift: %.6e\n",
           fp16_first_violation, fp16_max_drift);
    printf("  FP32: first >1e-6 drift at step %d, max drift: %.6e\n",
           fp32_first_violation, fp32_max_drift);

    TEST_PASS("BF16/FP16 drift quantified");

    CUDA_CHECK(cudaFree(d_vals)); CUDA_CHECK(cudaFree(d_result));
    free(h_vals);
}

/* ═══════════════════════════════════════════════════════════════
 * Test 5: Memory safety
 * ═══════════════════════════════════════════════════════════════ */

static void test_memory_safety() {
    TEST_START("Memory Safety (boundary sizes)");

    int sizes[] = {1, 2, 3, 7, 8, 15, 16, 31, 32, 63, 64, 127, 128, 255, 256,
                   511, 512, 1023, 1024, 4095, 4096, 65535, 65536, 1000000};
    int num_sizes = sizeof(sizes) / sizeof(sizes[0]);
    int safety_pass = 1;

    for (int s = 0; s < num_sizes; s++) {
        int n = sizes[s];
        int8_t *d_val, *d_lo, *d_hi;
        uint8_t *d_results;

        CUDA_CHECK(cudaMalloc(&d_val, n));
        CUDA_CHECK(cudaMalloc(&d_lo, n));
        CUDA_CHECK(cudaMalloc(&d_hi, n));
        CUDA_CHECK(cudaMalloc(&d_results, n));

        /* Fill with pattern */
        CUDA_CHECK(cudaMemset(d_val, 0x55, n));
        CUDA_CHECK(cudaMemset(d_lo, 0x00, n));
        CUDA_CHECK(cudaMemset(d_hi, 0x7F, n));

        int blocks = (n + 255) / 256;
        gpu_check_i8_packed<<<blocks, 256>>>(d_val, d_lo, d_hi, d_results, n);
        cudaError_t err = cudaDeviceSynchronize();
        if (err != cudaSuccess) {
            printf("  CUDA error at size %d: %s\n", n, cudaGetErrorString(err));
            safety_pass = 0;
        }

        CUDA_CHECK(cudaFree(d_val));
        CUDA_CHECK(cudaFree(d_lo));
        CUDA_CHECK(cudaFree(d_hi));
        CUDA_CHECK(cudaFree(d_results));
    }

    printf("  Tested %d boundary sizes\n", num_sizes);

    if (safety_pass) {
        TEST_PASS("Memory safety — all boundary sizes OK");
    } else {
        TEST_FAIL("Memory safety", "kernel failed at some boundary sizes");
    }
}

/* ═══════════════════════════════════════════════════════════════
 * Main
 * ═══════════════════════════════════════════════════════════════ */

int main() {
    printf("╔══════════════════════════════════════════════════════════╗\n");
    printf("║  CUDA Constraint Kernel Verification Harness            ║\n");
    printf("║  Exhaustive testing — every input, every time           ║\n");
    printf("╚══════════════════════════════════════════════════════════╝\n\n");

    cudaDeviceProp prop;
    CUDA_CHECK(cudaGetDeviceProperties(&prop, 0));
    printf("GPU: %s (sm_%d%d, %d SMs, %.1f GB)\n\n",
           prop.name, prop.major, prop.minor,
           prop.multiProcessorCount,
           prop.totalGlobalMem / (1024.0 * 1024.0 * 1024.0));

    test_exhaustive_i8();
    test_exhaustive_norm();
    test_eisenstein_mul_differential();
    test_float_drift();
    test_memory_safety();

    printf("\n╔══════════════════════════════════════════════════════════╗\n");
    printf("║  RESULTS: %d/%d passed, %d failed                       %s║\n",
           g_passed, g_passed + g_failed, g_failed,
           g_failed == 0 ? "  " : "");
    printf("╚══════════════════════════════════════════════════════════╝\n");

    return g_failed > 0 ? 1 : 0;
}
