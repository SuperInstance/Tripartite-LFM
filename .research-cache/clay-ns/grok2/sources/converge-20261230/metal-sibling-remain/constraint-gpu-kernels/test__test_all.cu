#include "ct_gpu.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>

/* ---- CPU reference implementations ---- */

static int32_t cpu_norm_i8(int8_t a, int8_t b) {
    int32_t av = a, bv = b;
    return av * av + av * bv + bv * bv;
}

static int32_t cpu_norm_i32(int32_t a, int32_t b) {
    int64_t av = a, bv = b;
    return (int32_t)(av * av + av * bv + bv * bv);
}

static double cpu_norm_fp64(double a, double b) {
    return a * a + a * b + b * b;
}

static void cpu_e12_mul(int32_t a1, int32_t b1, int32_t a2, int32_t b2,
                         int32_t* ra, int32_t* rb) {
    int64_t A1 = a1, B1 = b1, A2 = a2, B2 = b2;
    *ra = (int32_t)(A1 * A2 - B1 * B2);
    *rb = (int32_t)(A1 * B2 + B1 * A2 - B1 * B2);
}

static int test_failures = 0;
static void check(bool cond, const char* msg) {
    if (!cond) {
        printf("  FAIL: %s\n", msg);
        test_failures++;
    }
}

/* ---- Test: Norm INT8 exhaustive |a|,|b| ≤ 4 ---- */
static void test_norm_i8_exhaustive() {
    printf("[Test] Norm INT8 exhaustive (|a|,|b| <= 4)...\n");
    const int N = 81; /* 9×9 */
    int8_t h_a[N], h_b[N];
    int32_t h_out[N], expected[N];
    int idx = 0;
    for (int a = -4; a <= 4; a++) {
        for (int b = -4; b <= 4; b++) {
            h_a[idx] = (int8_t)a;
            h_b[idx] = (int8_t)b;
            expected[idx] = cpu_norm_i8((int8_t)a, (int8_t)b);
            idx++;
        }
    }

    int8_t *d_a = (int8_t*)ct_gpu_alloc(N);
    int8_t *d_b = (int8_t*)ct_gpu_alloc(N);
    int32_t *d_out = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_a, h_a, N);
    ct_gpu_memcpy_h2d(d_b, h_b, N);
    ct_norm_int8(d_a, d_b, d_out, N);
    ct_gpu_memcpy_d2h(h_out, d_out, N * sizeof(int32_t));

    int mismatches = 0;
    for (int i = 0; i < N; i++) {
        if (h_out[i] != expected[i]) mismatches++;
    }
    check(mismatches == 0, "INT8 exhaustive norm mismatch");
    printf("  %d/81 correct (%d mismatches)\n", N - mismatches, mismatches);

    ct_gpu_free(d_a); ct_gpu_free(d_b); ct_gpu_free(d_out);
}

/* ---- Test: Norm INT32 random 10M ---- */
static void test_norm_i32_random() {
    const int N = 10000000;
    printf("[Test] Norm INT32 random (%d elements)...\n", N);

    int32_t *h_a = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *h_b = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *h_out = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *expected = (int32_t*)malloc(N * sizeof(int32_t));

    srand(42);
    for (int i = 0; i < N; i++) {
        h_a[i] = (int32_t)(rand() % 2000 - 1000);
        h_b[i] = (int32_t)(rand() % 2000 - 1000);
        expected[i] = cpu_norm_i32(h_a[i], h_b[i]);
    }

    int32_t *d_a = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_b = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_out = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_a, h_a, N * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_b, h_b, N * sizeof(int32_t));
    ct_norm_int32(d_a, d_b, d_out, N);
    ct_gpu_memcpy_d2h(h_out, d_out, N * sizeof(int32_t));

    int mismatches = 0;
    for (int i = 0; i < N; i++) {
        if (h_out[i] != expected[i]) mismatches++;
    }
    check(mismatches == 0, "INT32 random norm mismatch");
    printf("  %d/%d correct (%d mismatches)\n", N - mismatches, N, mismatches);

    free(h_a); free(h_b); free(h_out); free(expected);
    ct_gpu_free(d_a); ct_gpu_free(d_b); ct_gpu_free(d_out);
}

/* ---- Test: Norm FP64 vs FP32 drift verification ---- */
static void test_norm_fp64_vs_fp32() {
    const int N = 1000000;
    printf("[Test] FP64 vs FP32 norm precision (%d elements)...\n", N);

    double *h_a = (double*)malloc(N * sizeof(double));
    double *h_b = (double*)malloc(N * sizeof(double));
    double *h_out_fp64 = (double*)malloc(N * sizeof(double));
    float  *h_out_fp32 = (float*)malloc(N * sizeof(float));

    srand(123);
    for (int i = 0; i < N; i++) {
        h_a[i] = (double)(rand() % 2000 - 1000) / 7.0;
        h_b[i] = (double)(rand() % 2000 - 1000) / 7.0;
    }

    /* FP64 on GPU */
    double *d_a64 = (double*)ct_gpu_alloc(N * sizeof(double));
    double *d_b64 = (double*)ct_gpu_alloc(N * sizeof(double));
    double *d_out64 = (double*)ct_gpu_alloc(N * sizeof(double));
    ct_gpu_memcpy_h2d(d_a64, h_a, N * sizeof(double));
    ct_gpu_memcpy_h2d(d_b64, h_b, N * sizeof(double));
    ct_norm_fp64(d_a64, d_b64, d_out64, N);
    ct_gpu_memcpy_d2h(h_out_fp64, d_out64, N * sizeof(double));

    /* FP32 on GPU */
    float *h_a32 = (float*)malloc(N * sizeof(float));
    float *h_b32 = (float*)malloc(N * sizeof(float));
    for (int i = 0; i < N; i++) { h_a32[i] = (float)h_a[i]; h_b32[i] = (float)h_b[i]; }

    float *d_a32 = (float*)ct_gpu_alloc(N * sizeof(float));
    float *d_b32 = (float*)ct_gpu_alloc(N * sizeof(float));
    float *d_out32 = (float*)ct_gpu_alloc(N * sizeof(float));
    ct_gpu_memcpy_h2d(d_a32, h_a32, N * sizeof(float));
    ct_gpu_memcpy_h2d(d_b32, h_b32, N * sizeof(float));
    ct_norm_fp32(d_a32, d_b32, d_out32, N);
    ct_gpu_memcpy_d2h(h_out_fp32, d_out32, N * sizeof(float));

    double max_err = 0;
    for (int i = 0; i < N; i++) {
        double err = fabs(h_out_fp64[i] - (double)h_out_fp32[i]);
        if (err > max_err) max_err = err;
    }
    printf("  Max FP32 vs FP64 error: %.6e\n", max_err);
    check(max_err < 0.1, "FP32 drift exceeds 0.1");

    free(h_a); free(h_b); free(h_out_fp64); free(h_out_fp32);
    free(h_a32); free(h_b32);
    ct_gpu_free(d_a64); ct_gpu_free(d_b64); ct_gpu_free(d_out64);
    ct_gpu_free(d_a32); ct_gpu_free(d_b32); ct_gpu_free(d_out32);
}

/* ---- Test: Eisenstein multiply ---- */
static void test_e12_mul() {
    const int N = 1000000;
    printf("[Test] Eisenstein multiply (%d elements)...\n", N);

    int32_t *h_a1 = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *h_b1 = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *h_a2 = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *h_b2 = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *h_ra = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *h_rb = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *exp_a = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *exp_b = (int32_t*)malloc(N * sizeof(int32_t));

    srand(77);
    for (int i = 0; i < N; i++) {
        h_a1[i] = rand() % 200 - 100;
        h_b1[i] = rand() % 200 - 100;
        h_a2[i] = rand() % 200 - 100;
        h_b2[i] = rand() % 200 - 100;
        cpu_e12_mul(h_a1[i], h_b1[i], h_a2[i], h_b2[i], &exp_a[i], &exp_b[i]);
    }

    int32_t *d_a1 = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_b1 = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_a2 = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_b2 = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_ra = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_rb = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));

    ct_gpu_memcpy_h2d(d_a1, h_a1, N * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_b1, h_b1, N * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_a2, h_a2, N * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_b2, h_b2, N * sizeof(int32_t));

    ct_e12_mul_batch(d_a1, d_b1, d_a2, d_b2, d_ra, d_rb, N);
    ct_gpu_memcpy_d2h(h_ra, d_ra, N * sizeof(int32_t));
    ct_gpu_memcpy_d2h(h_rb, d_rb, N * sizeof(int32_t));

    int mismatches = 0;
    for (int i = 0; i < N; i++) {
        if (h_ra[i] != exp_a[i] || h_rb[i] != exp_b[i]) mismatches++;
    }
    check(mismatches == 0, "Eisenstein multiply mismatch");
    printf("  %d/%d correct (%d mismatches)\n", N - mismatches, N, mismatches);

    free(h_a1); free(h_b1); free(h_a2); free(h_b2);
    free(h_ra); free(h_rb); free(exp_a); free(exp_b);
    ct_gpu_free(d_a1); ct_gpu_free(d_b1); ct_gpu_free(d_a2); ct_gpu_free(d_b2);
    ct_gpu_free(d_ra); ct_gpu_free(d_rb);
}

/* ---- Test: Disk check ---- */
static void test_disk_check() {
    const int N = 100000;
    printf("[Test] Disk membership check (%d elements)...\n", N);

    int32_t *h_a = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *h_b = (int32_t*)malloc(N * sizeof(int32_t));
    uint8_t *h_res = (uint8_t*)malloc(N);
    uint8_t *expected = (uint8_t*)malloc(N);

    int32_t r_sq = 100;
    srand(99);
    for (int i = 0; i < N; i++) {
        h_a[i] = rand() % 40 - 20;
        h_b[i] = rand() % 40 - 20;
        int64_t av = h_a[i], bv = h_b[i];
        int64_t norm = av * av + av * bv + bv * bv;
        expected[i] = (norm <= r_sq) ? 1 : 0;
    }

    int32_t *d_a = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_b = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    uint8_t *d_res = (uint8_t*)ct_gpu_alloc(N);
    ct_gpu_memcpy_h2d(d_a, h_a, N * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_b, h_b, N * sizeof(int32_t));
    ct_check_disk(d_a, d_b, r_sq, d_res, N);
    ct_gpu_memcpy_d2h(h_res, d_res, N);

    int mismatches = 0;
    for (int i = 0; i < N; i++) {
        if (h_res[i] != expected[i]) mismatches++;
    }
    check(mismatches == 0, "Disk check mismatch");
    printf("  %d/%d correct (%d mismatches)\n", N - mismatches, N, mismatches);

    free(h_a); free(h_b); free(h_res); free(expected);
    ct_gpu_free(d_a); ct_gpu_free(d_b); ct_gpu_free(d_res);
}

int main() {
    printf("========================================\n");
    printf("  constraint-gpu-kernels Test Suite\n");
    printf("========================================\n\n");

    test_norm_i8_exhaustive();
    test_norm_i32_random();
    test_norm_fp64_vs_fp32();
    test_e12_mul();
    test_disk_check();

    printf("\n========================================\n");
    if (test_failures == 0) {
        printf("  ALL TESTS PASSED ✓\n");
    } else {
        printf("  %d TEST(S) FAILED ✗\n", test_failures);
    }
    printf("========================================\n");

    return test_failures;
}
