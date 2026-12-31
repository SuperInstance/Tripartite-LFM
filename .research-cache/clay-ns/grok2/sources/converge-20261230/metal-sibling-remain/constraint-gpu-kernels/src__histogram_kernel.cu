#include "ct_gpu.h"

/* ---- Violation histogram ----
   results[n_constraints * n_checks]: 0/1 per constraint per check
   histogram[n_constraints]: count of violations
*/

__global__ void violation_histogram_kernel(const uint8_t* __restrict__ results,
                                            int32_t* __restrict__ histogram,
                                            int n_constraints, int n_checks) {
    int c = blockIdx.x * blockDim.x + threadIdx.x;
    if (c >= n_constraints) return;

    int count = 0;
    for (int j = 0; j < n_checks; j++) {
        count += (results[c * n_checks + j] == 0) ? 1 : 0;  /* 0 = violation */
    }
    histogram[c] = count;
}

/* ---- Warp-level histogram with reduction ---- */
__global__ void violation_histogram_warp_kernel(const uint8_t* __restrict__ results,
                                                  int32_t* __restrict__ histogram,
                                                  int n_constraints, int n_checks) {
    int c = blockIdx.x * blockDim.x + threadIdx.x;
    if (c >= n_constraints) return;

    int count = 0;
    /* Each thread processes one constraint, unrolled loop */
    const int base = c * n_checks;
    for (int j = 0; j < n_checks; j++) {
        count += 1 - results[base + j];  /* 0 = violation → +1 */
    }
    histogram[c] = count;
}

static const int BLOCK = 256;

void ct_violation_histogram(const uint8_t* d_results, int32_t* d_histogram,
                             int n_constraints, int n_checks) {
    int grid = (n_constraints + BLOCK - 1) / BLOCK;
    violation_histogram_warp_kernel<<<grid, BLOCK>>>(d_results, d_histogram,
                                                      n_constraints, n_checks);
}
