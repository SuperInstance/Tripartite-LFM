#include "ct_gpu.h"
#include <cstdio>
#include <cstdlib>

int main() {
    printf("=== Quickstart: Eisenstein Norm on GPU ===\n\n");

    const int N = 16;
    int8_t h_a[N], h_b[N];
    int32_t h_out[N];

    /* Eisenstein integers: (a + bω) where ω = e^(2πi/3) */
    printf("Input Eisenstein integers:\n");
    for (int i = 0; i < N; i++) {
        h_a[i] = (int8_t)(i - 8);
        h_b[i] = (int8_t)(i % 5 - 2);
        printf("  z[%2d] = (%d) + (%d)ω\n", i, h_a[i], h_b[i]);
    }

    /* Allocate GPU memory */
    int8_t *d_a = (int8_t*)ct_gpu_alloc(N);
    int8_t *d_b = (int8_t*)ct_gpu_alloc(N);
    int32_t *d_out = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));

    /* Copy to GPU */
    ct_gpu_memcpy_h2d(d_a, h_a, N);
    ct_gpu_memcpy_h2d(d_b, h_b, N);

    /* Compute norms: N(a,b) = a² + ab + b² */
    CudaTimer t;
    ct_timer_create(&t);
    ct_timer_start(&t);
    ct_norm_int8(d_a, d_b, d_out, N);
    float ms = ct_timer_stop(&t);
    ct_timer_destroy(&t);

    /* Copy back */
    ct_gpu_memcpy_d2h(h_out, d_out, N * sizeof(int32_t));

    printf("\nEisenstein norms N(a,b) = a² + ab + b²:\n");
    for (int i = 0; i < N; i++) {
        int32_t a = h_a[i], b = h_b[i];
        printf("  N(%3d, %3d) = %d\n", a, b, h_out[i]);
    }
    printf("\nKernel time: %.3f ms\n", ms);

    /* Disk membership: which points lie within radius √7? */
    printf("\nDisk check: ||z||² ≤ 7 ?\n");
    uint8_t *d_res = (uint8_t*)ct_gpu_alloc(N);
    /* Need int32 version of a, b */
    int32_t *h_a32 = (int32_t*)malloc(N * sizeof(int32_t));
    int32_t *h_b32 = (int32_t*)malloc(N * sizeof(int32_t));
    uint8_t *h_res = (uint8_t*)malloc(N);
    for (int i = 0; i < N; i++) { h_a32[i] = h_a[i]; h_b32[i] = h_b[i]; }

    int32_t *d_a32 = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    int32_t *d_b32 = (int32_t*)ct_gpu_alloc(N * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_a32, h_a32, N * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_b32, h_b32, N * sizeof(int32_t));
    ct_check_disk(d_a32, d_b32, 7, d_res, N);
    ct_gpu_memcpy_d2h(h_res, d_res, N);

    int inside = 0;
    for (int i = 0; i < N; i++) {
        if (h_res[i]) {
            printf("  z[%2d] = (%d, %d) INSIDE disk (norm=%d)\n",
                   i, h_a[i], h_b[i], h_out[i]);
            inside++;
        }
    }
    printf("  %d/%d points inside disk of radius √7\n", inside, N);

    /* Cleanup */
    free(h_a32); free(h_b32); free(h_res);
    ct_gpu_free(d_a); ct_gpu_free(d_b); ct_gpu_free(d_out);
    ct_gpu_free(d_a32); ct_gpu_free(d_b32); ct_gpu_free(d_res);

    printf("\nDone. ✓\n");
    return 0;
}
