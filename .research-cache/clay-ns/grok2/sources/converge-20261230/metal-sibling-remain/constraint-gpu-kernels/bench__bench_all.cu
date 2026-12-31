#include "ct_gpu.h"
#include <cstdio>
#include <cstdlib>

/* ---- Eisenstein arithmetic benchmarks ---- */

static void bench_e12_mul(int n) {
    size_t bytes = n * sizeof(int32_t);
    int32_t *h_a1 = (int32_t*)malloc(bytes), *h_b1 = (int32_t*)malloc(bytes);
    int32_t *h_a2 = (int32_t*)malloc(bytes), *h_b2 = (int32_t*)malloc(bytes);
    for (int i = 0; i < n; i++) {
        h_a1[i] = rand() % 1000 - 500;
        h_b1[i] = rand() % 1000 - 500;
        h_a2[i] = rand() % 1000 - 500;
        h_b2[i] = rand() % 1000 - 500;
    }

    int32_t *d_a1 = (int32_t*)ct_gpu_alloc(bytes), *d_b1 = (int32_t*)ct_gpu_alloc(bytes);
    int32_t *d_a2 = (int32_t*)ct_gpu_alloc(bytes), *d_b2 = (int32_t*)ct_gpu_alloc(bytes);
    int32_t *d_ra = (int32_t*)ct_gpu_alloc(bytes), *d_rb = (int32_t*)ct_gpu_alloc(bytes);

    ct_gpu_memcpy_h2d(d_a1, h_a1, bytes); ct_gpu_memcpy_h2d(d_b1, h_b1, bytes);
    ct_gpu_memcpy_h2d(d_a2, h_a2, bytes); ct_gpu_memcpy_h2d(d_b2, h_b2, bytes);

    for (int i = 0; i < 5; i++) ct_e12_mul_batch(d_a1, d_b1, d_a2, d_b2, d_ra, d_rb, n);
    CT_GPU_CHECK(cudaDeviceSynchronize());

    CudaTimer t; ct_timer_create(&t);
    int iters = 100;
    ct_timer_start(&t);
    for (int i = 0; i < iters; i++) ct_e12_mul_batch(d_a1, d_b1, d_a2, d_b2, d_ra, d_rb, n);
    float ms = ct_timer_stop(&t) / iters;
    ct_timer_destroy(&t);

    double ops = (double)n / (ms * 1e-3);
    printf("  E12-Mul     %10d: %8.3f ms  %10.3f M mul/s\n", n, ms, ops / 1e6);

    free(h_a1); free(h_b1); free(h_a2); free(h_b2);
    ct_gpu_free(d_a1); ct_gpu_free(d_b1); ct_gpu_free(d_a2); ct_gpu_free(d_b2);
    ct_gpu_free(d_ra); ct_gpu_free(d_rb);
}

static void bench_e12_rotate(int n) {
    size_t bytes = n * sizeof(int32_t);
    int32_t *h_a = (int32_t*)malloc(bytes), *h_b = (int32_t*)malloc(bytes);
    for (int i = 0; i < n; i++) {
        h_a[i] = rand() % 1000 - 500;
        h_b[i] = rand() % 1000 - 500;
    }

    int32_t *d_a = (int32_t*)ct_gpu_alloc(bytes), *d_b = (int32_t*)ct_gpu_alloc(bytes);
    int32_t *d_ra = (int32_t*)ct_gpu_alloc(bytes), *d_rb = (int32_t*)ct_gpu_alloc(bytes);
    ct_gpu_memcpy_h2d(d_a, h_a, bytes); ct_gpu_memcpy_h2d(d_b, h_b, bytes);

    for (int i = 0; i < 5; i++) ct_e12_rotate_batch(d_a, d_b, d_ra, d_rb, 6, n);
    CT_GPU_CHECK(cudaDeviceSynchronize());

    CudaTimer t; ct_timer_create(&t);
    int iters = 100;
    ct_timer_start(&t);
    for (int i = 0; i < iters; i++) ct_e12_rotate_batch(d_a, d_b, d_ra, d_rb, 6, n);
    float ms = ct_timer_stop(&t) / iters;
    ct_timer_destroy(&t);

    double ops = (double)n / (ms * 1e-3);
    printf("  E12-Rotate  %10d: %8.3f ms  %10.3f M rot/s\n", n, ms, ops / 1e6);

    free(h_a); free(h_b);
    ct_gpu_free(d_a); ct_gpu_free(d_b); ct_gpu_free(d_ra); ct_gpu_free(d_rb);
}

static void bench_histogram(int n_constraints, int n_checks) {
    int total = n_constraints * n_checks;
    uint8_t *h_res = (uint8_t*)malloc(total);
    for (int i = 0; i < total; i++) h_res[i] = rand() % 2;

    uint8_t *d_res = (uint8_t*)ct_gpu_alloc(total);
    int32_t *d_hist = (int32_t*)ct_gpu_alloc(n_constraints * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_res, h_res, total);

    for (int i = 0; i < 5; i++) ct_violation_histogram(d_res, d_hist, n_constraints, n_checks);
    CT_GPU_CHECK(cudaDeviceSynchronize());

    CudaTimer t; ct_timer_create(&t);
    int iters = 100;
    ct_timer_start(&t);
    for (int i = 0; i < iters; i++) ct_violation_histogram(d_res, d_hist, n_constraints, n_checks);
    float ms = ct_timer_stop(&t) / iters;
    ct_timer_destroy(&t);

    printf("  Histogram   %d×%d: %8.3f ms\n", n_constraints, n_checks, ms);

    free(h_res);
    ct_gpu_free(d_res); ct_gpu_free(d_hist);
}

static void bench_reduce(int n) {
    size_t bytes = n * sizeof(int);
    int *h_data = (int*)malloc(bytes);
    for (int i = 0; i < n; i++) h_data[i] = rand() % 2;

    int *d_data = (int*)ct_gpu_alloc(bytes);
    ct_gpu_memcpy_h2d(d_data, h_data, bytes);

    for (int i = 0; i < 5; i++) ct_reduce_sum_int(d_data, n);
    CT_GPU_CHECK(cudaDeviceSynchronize());

    CudaTimer t; ct_timer_create(&t);
    int iters = 100;
    ct_timer_start(&t);
    for (int i = 0; i < iters; i++) ct_reduce_sum_int(d_data, n);
    float ms = ct_timer_stop(&t) / iters;
    ct_timer_destroy(&t);

    printf("  Reduce-Sum  %10d: %8.3f ms\n", n, ms);

    free(h_data);
    ct_gpu_free(d_data);
}

int main() {
    printf("========================================\n");
    printf("  constraint-gpu-kernels Full Benchmark\n");
    printf("  RTX 4050 Laptop (sm_86, CUDA 11.5)\n");
    printf("========================================\n\n");

    int sizes[] = {1000, 10000, 100000, 1000000, 10000000, 100000000};
    int nsizes = 6;

    /* Eisenstein Arithmetic */
    printf("--- Eisenstein Arithmetic ---\n");
    for (int i = 0; i < nsizes; i++) {
        bench_e12_mul(sizes[i]);
        bench_e12_rotate(sizes[i]);
    }
    printf("\n");

    /* Histogram */
    printf("--- Violation Histogram ---\n");
    bench_histogram(1000, 1000);
    bench_histogram(10000, 1000);
    bench_histogram(100000, 1000);
    bench_histogram(1000000, 1000);
    printf("\n");

    /* Reduction */
    printf("--- Reduction ---\n");
    for (int i = 0; i < nsizes; i++) bench_reduce(sizes[i]);
    printf("\n");

    printf("Benchmark complete.\n");
    return 0;
}
