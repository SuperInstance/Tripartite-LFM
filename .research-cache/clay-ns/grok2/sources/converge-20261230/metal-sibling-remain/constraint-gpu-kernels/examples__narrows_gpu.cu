#include "ct_gpu.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>

/*
 * Narrows GPU Example
 * Find all Eisenstein integers within a given norm bound,
 * multiply them in all pairs, and check which products remain in-bounds.
 * Demonstrates constraint-gpu-kernels in a real constraint-theory workflow.
 */

int main() {
    printf("=== Narrows: Eisenstein Constraint Search on GPU ===\n\n");

    /* Step 1: Generate Eisenstein integers with |a|,|b| ≤ R */
    const int R = 20;
    const int MAXN = (2*R+1) * (2*R+1);  /* max candidates */
    int32_t *h_a = (int32_t*)malloc(MAXN * sizeof(int32_t));
    int32_t *h_b = (int32_t*)malloc(MAXN * sizeof(int32_t));
    int n_points = 0;

    for (int a = -R; a <= R; a++) {
        for (int b = -R; b <= R; b++) {
            h_a[n_points] = a;
            h_b[n_points] = b;
            n_points++;
        }
    }
    printf("Generated %d Eisenstein integers with |a|,|b| ≤ %d\n", n_points, R);

    /* Step 2: Compute norms */
    int32_t *h_norms = (int32_t*)malloc(n_points * sizeof(int32_t));
    int32_t *d_a = (int32_t*)ct_gpu_alloc(n_points * sizeof(int32_t));
    int32_t *d_b = (int32_t*)ct_gpu_alloc(n_points * sizeof(int32_t));
    int32_t *d_norms = (int32_t*)ct_gpu_alloc(n_points * sizeof(int32_t));

    ct_gpu_memcpy_h2d(d_a, h_a, n_points * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_b, h_b, n_points * sizeof(int32_t));
    ct_norm_int32(d_a, d_b, d_norms, n_points);
    ct_gpu_memcpy_d2h(h_norms, d_norms, n_points * sizeof(int32_t));

    /* Step 3: Filter by norm bound */
    const int32_t NORM_BOUND = 100;
    int32_t *h_fa = (int32_t*)malloc(n_points * sizeof(int32_t));
    int32_t *h_fb = (int32_t*)malloc(n_points * sizeof(int32_t));
    int n_filtered = 0;

    for (int i = 0; i < n_points; i++) {
        if (h_norms[i] <= NORM_BOUND) {
            h_fa[n_filtered] = h_a[i];
            h_fb[n_filtered] = h_b[i];
            n_filtered++;
        }
    }
    printf("Filtered to %d points with N(a,b) ≤ %d\n", n_filtered, NORM_BOUND);

    /* Step 4: Pairwise multiply all filtered points with themselves (self-product) */
    printf("\nComputing self-products on GPU...\n");
    int32_t *d_fa = (int32_t*)ct_gpu_alloc(n_filtered * sizeof(int32_t));
    int32_t *d_fb = (int32_t*)ct_gpu_alloc(n_filtered * sizeof(int32_t));
    int32_t *d_ra = (int32_t*)ct_gpu_alloc(n_filtered * sizeof(int32_t));
    int32_t *d_rb = (int32_t*)ct_gpu_alloc(n_filtered * sizeof(int32_t));
    int32_t *d_prod_norms = (int32_t*)ct_gpu_alloc(n_filtered * sizeof(int32_t));

    ct_gpu_memcpy_h2d(d_fa, h_fa, n_filtered * sizeof(int32_t));
    ct_gpu_memcpy_h2d(d_fb, h_fb, n_filtered * sizeof(int32_t));

    CudaTimer t; ct_timer_create(&t);
    ct_timer_start(&t);

    /* z² = z × z */
    ct_e12_mul_batch(d_fa, d_fb, d_fa, d_fb, d_ra, d_rb, n_filtered);
    ct_norm_int32(d_ra, d_rb, d_prod_norms, n_filtered);

    float ms = ct_timer_stop(&t);
    ct_timer_destroy(&t);

    /* Step 5: Check how many products remain in bounds */
    uint8_t *d_in_bounds = (uint8_t*)ct_gpu_alloc(n_filtered);
    ct_check_disk(d_ra, d_rb, NORM_BOUND, d_in_bounds, n_filtered);

    int32_t *h_prod_norms = (int32_t*)malloc(n_filtered * sizeof(int32_t));
    uint8_t *h_in_bounds = (uint8_t*)malloc(n_filtered);
    ct_gpu_memcpy_d2h(h_prod_norms, d_prod_norms, n_filtered * sizeof(int32_t));
    ct_gpu_memcpy_d2h(h_in_bounds, d_in_bounds, n_filtered);

    int n_in_bounds = 0;
    int32_t max_prod_norm = 0;
    for (int i = 0; i < n_filtered; i++) {
        if (h_in_bounds[i]) n_in_bounds++;
        if (h_prod_norms[i] > max_prod_norm) max_prod_norm = h_prod_norms[i];
    }

    printf("\nResults:\n");
    printf("  Points with N ≤ %d:       %d\n", NORM_BOUND, n_filtered);
    printf("  Self-products with N ≤ %d: %d\n", NORM_BOUND, n_in_bounds);
    printf("  Max product norm:          %d\n", max_prod_norm);
    printf("  Constraint closure ratio:  %.1f%%\n",
           100.0 * n_in_bounds / n_filtered);
    printf("  GPU time: %.3f ms\n", ms);

    /* Step 6: Apply all 6 rotations and check each */
    printf("\nRotation check (all 6 symmetries of ω):\n");
    int32_t *d_rot_a = (int32_t*)ct_gpu_alloc(n_filtered * sizeof(int32_t));
    int32_t *d_rot_b = (int32_t*)ct_gpu_alloc(n_filtered * sizeof(int32_t));
    int32_t *d_rot_norms = (int32_t*)ct_gpu_alloc(n_filtered * sizeof(int32_t));

    for (int step = 1; step <= 6; step++) {
        ct_e12_rotate_batch(d_fa, d_fb, d_rot_a, d_rot_b, step, n_filtered);
        ct_norm_int32(d_rot_a, d_rot_b, d_rot_norms, n_filtered);

        uint8_t *d_rot_ok = (uint8_t*)ct_gpu_alloc(n_filtered);
        ct_check_disk(d_rot_a, d_rot_b, NORM_BOUND, d_rot_ok, n_filtered);

        uint8_t *h_rot_ok = (uint8_t*)malloc(n_filtered);
        ct_gpu_memcpy_d2h(h_rot_ok, d_rot_ok, n_filtered);
        int ok = 0;
        for (int i = 0; i < n_filtered; i++) ok += h_rot_ok[i];
        printf("  ω^%d: %d/%d in bounds (%.1f%%)\n",
               step, ok, n_filtered, 100.0 * ok / n_filtered);
        free(h_rot_ok);
        ct_gpu_free(d_rot_ok);
    }

    /* Cleanup */
    free(h_a); free(h_b); free(h_norms); free(h_fa); free(h_fb);
    free(h_prod_norms); free(h_in_bounds);
    ct_gpu_free(d_a); ct_gpu_free(d_b); ct_gpu_free(d_norms);
    ct_gpu_free(d_fa); ct_gpu_free(d_fb); ct_gpu_free(d_ra); ct_gpu_free(d_rb);
    ct_gpu_free(d_prod_norms); ct_gpu_free(d_in_bounds);
    ct_gpu_free(d_rot_a); ct_gpu_free(d_rot_b); ct_gpu_free(d_rot_norms);

    printf("\nDone. ✓\n");
    return 0;
}
