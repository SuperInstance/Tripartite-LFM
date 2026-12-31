#include "ct_gpu.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>

/* Benchmark norm kernels across multiple batch sizes */

static void fill_random_i8(int8_t* arr, int n) {
    for (int i = 0; i < n; i++) arr[i] = (int8_t)(rand() % 256 - 128);
}
static void fill_random_i32(int32_t* arr, int n) {
    for (int i = 0; i < n; i++) arr[i] = (int32_t)(rand() % 2000 - 1000);
}
static void fill_random_fp64(double* arr, int n) {
    for (int i = 0; i < n; i++) arr[i] = (double)(rand() % 2000 - 1000) / 100.0;
}

static void bench_norm_int8(int n) {
    size_t bytes = n * sizeof(int8_t);
    int8_t *h_a = (int8_t*)malloc(bytes), *h_b = (int8_t*)malloc(bytes);
    int32_t* h_out = (int32_t*)malloc(n * sizeof(int32_t));
    fill_random_i8(h_a, n); fill_random_i8(h_b, n);

    int8_t *d_a = (int8_t*)ct_gpu_alloc(bytes);
    int8_t *d_b = (int8_t*)ct_gpu_alloc(bytes);
    int32_t *d_out = (int32_t*)ct_gpu_alloc(n * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_a, h_a, bytes);
    ct_gpu_memcpy_h2d(d_b, h_b, bytes);

    /* Warmup */
    for (int i = 0; i < 5; i++) ct_norm_int8(d_a, d_b, d_out, n);
    CT_GPU_CHECK(cudaDeviceSynchronize());

    CudaTimer t; ct_timer_create(&t);
    int iters = 100;
    ct_timer_start(&t);
    for (int i = 0; i < iters; i++) ct_norm_int8(d_a, d_b, d_out, n);
    float ms = ct_timer_stop(&t) / iters;
    ct_timer_destroy(&t);

    double ops = (double)n / (ms * 1e-3);
    printf("  INT8  %10d: %8.3f ms  %10.3f M ops/s\n", n, ms, ops / 1e6);

    free(h_a); free(h_b); free(h_out);
    ct_gpu_free(d_a); ct_gpu_free(d_b); ct_gpu_free(d_out);
}

static void bench_norm_int32(int n) {
    size_t bytes = n * sizeof(int32_t);
    int32_t *h_a = (int32_t*)malloc(bytes), *h_b = (int32_t*)malloc(bytes);
    int32_t* h_out = (int32_t*)malloc(bytes);
    fill_random_i32(h_a, n); fill_random_i32(h_b, n);

    int32_t *d_a = (int32_t*)ct_gpu_alloc(bytes);
    int32_t *d_b = (int32_t*)ct_gpu_alloc(bytes);
    int32_t *d_out = (int32_t*)ct_gpu_alloc(bytes);
    ct_gpu_memcpy_h2d(d_a, h_a, bytes);
    ct_gpu_memcpy_h2d(d_b, h_b, bytes);

    for (int i = 0; i < 5; i++) ct_norm_int32(d_a, d_b, d_out, n);
    CT_GPU_CHECK(cudaDeviceSynchronize());

    CudaTimer t; ct_timer_create(&t);
    int iters = 100;
    ct_timer_start(&t);
    for (int i = 0; i < iters; i++) ct_norm_int32(d_a, d_b, d_out, n);
    float ms = ct_timer_stop(&t) / iters;
    ct_timer_destroy(&t);

    double ops = (double)n / (ms * 1e-3);
    printf("  INT32 %10d: %8.3f ms  %10.3f M ops/s\n", n, ms, ops / 1e6);

    free(h_a); free(h_b); free(h_out);
    ct_gpu_free(d_a); ct_gpu_free(d_b); ct_gpu_free(d_out);
}

static void bench_norm_fp64(int n) {
    size_t bytes = n * sizeof(double);
    double *h_a = (double*)malloc(bytes), *h_b = (double*)malloc(bytes);
    double* h_out = (double*)malloc(bytes);
    fill_random_fp64(h_a, n); fill_random_fp64(h_b, n);

    double *d_a = (double*)ct_gpu_alloc(bytes);
    double *d_b = (double*)ct_gpu_alloc(bytes);
    double *d_out = (double*)ct_gpu_alloc(bytes);
    ct_gpu_memcpy_h2d(d_a, h_a, bytes);
    ct_gpu_memcpy_h2d(d_b, h_b, bytes);

    for (int i = 0; i < 5; i++) ct_norm_fp64(d_a, d_b, d_out, n);
    CT_GPU_CHECK(cudaDeviceSynchronize());

    CudaTimer t; ct_timer_create(&t);
    int iters = 50;
    ct_timer_start(&t);
    for (int i = 0; i < iters; i++) ct_norm_fp64(d_a, d_b, d_out, n);
    float ms = ct_timer_stop(&t) / iters;
    ct_timer_destroy(&t);

    double ops = (double)n / (ms * 1e-3);
    printf("  FP64  %10d: %8.3f ms  %10.3f M ops/s\n", n, ms, ops / 1e6);

    free(h_a); free(h_b); free(h_out);
    ct_gpu_free(d_a); ct_gpu_free(d_b); ct_gpu_free(d_out);
}

int main() {
    int sizes[] = {1000, 10000, 100000, 1000000, 10000000, 100000000};
    int nsizes = 6;

    printf("=== Norm Kernel Benchmarks (RTX 4050) ===\n\n");

    for (int i = 0; i < nsizes; i++) {
        int n = sizes[i];
        printf("[Batch size: %d]\n", n);
        bench_norm_int8(n);
        bench_norm_int32(n);
        bench_norm_fp64(n);
        printf("\n");
    }

    return 0;
}
