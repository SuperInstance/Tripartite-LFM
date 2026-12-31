#include "ct_gpu.h"
#include <cstdio>
#include <cstdlib>

/* Benchmark constraint check kernels */

static void bench_check_i8(int n) {
    size_t bytes = n * sizeof(int8_t);
    int8_t *h_val = (int8_t*)malloc(bytes);
    int8_t *h_lo  = (int8_t*)malloc(bytes);
    int8_t *h_hi  = (int8_t*)malloc(bytes);

    for (int i = 0; i < n; i++) {
        h_val[i] = (int8_t)(rand() % 256 - 128);
        h_lo[i]  = (int8_t)(rand() % 128 - 64);
        h_hi[i]  = (int8_t)(h_lo[i] + rand() % 64);
    }

    int8_t *d_val = (int8_t*)ct_gpu_alloc(bytes);
    int8_t *d_lo  = (int8_t*)ct_gpu_alloc(bytes);
    int8_t *d_hi  = (int8_t*)ct_gpu_alloc(bytes);
    uint64_t *d_mask = (uint64_t*)ct_gpu_alloc(((n + 63) / 64) * sizeof(uint64_t));
    int *d_count = (int*)ct_gpu_alloc(sizeof(int));

    ct_gpu_memcpy_h2d(d_val, h_val, bytes);
    ct_gpu_memcpy_h2d(d_lo, h_lo, bytes);
    ct_gpu_memcpy_h2d(d_hi, h_hi, bytes);
    CT_GPU_CHECK(cudaMemset(d_mask, 0, ((n + 63) / 64) * sizeof(uint64_t)));
    CT_GPU_CHECK(cudaMemset(d_count, 0, sizeof(int)));

    /* Warmup */
    for (int i = 0; i < 5; i++) {
        CT_GPU_CHECK(cudaMemset(d_count, 0, sizeof(int)));
        ct_check_i8(d_val, d_lo, d_hi, d_mask, d_count, n);
    }
    CT_GPU_CHECK(cudaDeviceSynchronize());

    CudaTimer t; ct_timer_create(&t);
    int iters = 100;
    ct_timer_start(&t);
    for (int i = 0; i < iters; i++) {
        CT_GPU_CHECK(cudaMemset(d_count, 0, sizeof(int)));
        ct_check_i8(d_val, d_lo, d_hi, d_mask, d_count, n);
    }
    float ms = ct_timer_stop(&t) / iters;
    ct_timer_destroy(&t);

    double ops = (double)n / (ms * 1e-3);
    printf("  Check-I8  %10d: %8.3f ms  %10.3f M checks/s\n", n, ms, ops / 1e6);

    free(h_val); free(h_lo); free(h_hi);
    ct_gpu_free(d_val); ct_gpu_free(d_lo); ct_gpu_free(d_hi);
    ct_gpu_free(d_mask); ct_gpu_free(d_count);
}

static void bench_check_disk(int n) {
    size_t bytes = n * sizeof(int32_t);
    int32_t *h_a = (int32_t*)malloc(bytes);
    int32_t *h_b = (int32_t*)malloc(bytes);

    for (int i = 0; i < n; i++) {
        h_a[i] = (int32_t)(rand() % 200 - 100);
        h_b[i] = (int32_t)(rand() % 200 - 100);
    }

    int32_t *d_a = (int32_t*)ct_gpu_alloc(bytes);
    int32_t *d_b = (int32_t*)ct_gpu_alloc(bytes);
    uint8_t *d_res = (uint8_t*)ct_gpu_alloc(n);
    ct_gpu_memcpy_h2d(d_a, h_a, bytes);
    ct_gpu_memcpy_h2d(d_b, h_b, bytes);

    for (int i = 0; i < 5; i++) ct_check_disk(d_a, d_b, 10000, d_res, n);
    CT_GPU_CHECK(cudaDeviceSynchronize());

    CudaTimer t; ct_timer_create(&t);
    int iters = 100;
    ct_timer_start(&t);
    for (int i = 0; i < iters; i++) ct_check_disk(d_a, d_b, 10000, d_res, n);
    float ms = ct_timer_stop(&t) / iters;
    ct_timer_destroy(&t);

    double ops = (double)n / (ms * 1e-3);
    printf("  Disk-Chk  %10d: %8.3f ms  %10.3f M checks/s\n", n, ms, ops / 1e6);

    free(h_a); free(h_b);
    ct_gpu_free(d_a); ct_gpu_free(d_b); ct_gpu_free(d_res);
}

int main() {
    int sizes[] = {1000, 10000, 100000, 1000000, 10000000, 100000000};
    int nsizes = 6;

    printf("=== Check Kernel Benchmarks (RTX 4050) ===\n\n");

    for (int i = 0; i < nsizes; i++) {
        int n = sizes[i];
        printf("[Batch size: %d]\n", n);
        bench_check_i8(n);
        bench_check_disk(n);
        printf("\n");
    }

    return 0;
}
