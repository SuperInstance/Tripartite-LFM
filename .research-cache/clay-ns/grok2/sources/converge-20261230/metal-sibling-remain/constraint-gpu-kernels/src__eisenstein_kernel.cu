#include "ct_gpu.h"

/* ---- Eisenstein integer arithmetic on GPU ----
   An Eisenstein integer is z = a + bω where ω = e^(2πi/3)
   Multiplication: (a1,b1)×(a2,b2) = (a1a2 - b1b2, a1b2 + b1a2 - b1b2)
   Rotation by ω: (a,b) → (-b, a+b)
   Conjugate: (a,b) → (a+b, -b)
*/

__global__ void e12_mul_batch_kernel(const int32_t* __restrict__ a1,
                                      const int32_t* __restrict__ b1,
                                      const int32_t* __restrict__ a2,
                                      const int32_t* __restrict__ b2,
                                      int32_t* __restrict__ ra,
                                      int32_t* __restrict__ rb, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        int64_t A1 = a1[idx], B1 = b1[idx];
        int64_t A2 = a2[idx], B2 = b2[idx];
        /* (a1+b1ω)(a2+b2ω) = a1a2 + (a1b2+b1a2)ω + b1b2ω²
           ω² = -1-ω, so:
           real part = a1a2 - b1b2
           ω coeff  = a1b2 + b1a2 - b1b2 */
        ra[idx] = (int32_t)(A1 * A2 - B1 * B2);
        rb[idx] = (int32_t)(A1 * B2 + B1 * A2 - B1 * B2);
    }
}

__global__ void e12_add_batch_kernel(const int32_t* __restrict__ a1,
                                      const int32_t* __restrict__ b1,
                                      const int32_t* __restrict__ a2,
                                      const int32_t* __restrict__ b2,
                                      int32_t* __restrict__ ra,
                                      int32_t* __restrict__ rb, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        ra[idx] = a1[idx] + a2[idx];
        rb[idx] = b1[idx] + b2[idx];
    }
}

__global__ void e12_rotate_batch_kernel(const int32_t* __restrict__ a,
                                         const int32_t* __restrict__ b,
                                         int32_t* __restrict__ ra,
                                         int32_t* __restrict__ rb,
                                         int steps, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        int32_t av = a[idx], bv = b[idx];
        /* Rotate by ω: (a,b) → (-b, a+b) */
        for (int s = 0; s < steps; s++) {
            int32_t na = -bv;
            int32_t nb = av + bv;
            av = na;
            bv = nb;
        }
        ra[idx] = av;
        rb[idx] = bv;
    }
}

__global__ void e12_conjugate_batch_kernel(const int32_t* __restrict__ a,
                                            const int32_t* __restrict__ b,
                                            int32_t* __restrict__ ra,
                                            int32_t* __restrict__ rb, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        ra[idx] = a[idx] + b[idx];
        rb[idx] = -b[idx];
    }
}

__global__ void e12_norm_batch_kernel(const int32_t* __restrict__ a,
                                       const int32_t* __restrict__ b,
                                       int32_t* __restrict__ out, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        int64_t av = a[idx], bv = b[idx];
        out[idx] = (int32_t)(av * av + av * bv + bv * bv);
    }
}

static const int BLOCK = 256;

void ct_e12_mul_batch(const int32_t* d_a1, const int32_t* d_b1,
                      const int32_t* d_a2, const int32_t* d_b2,
                      int32_t* d_ra, int32_t* d_rb, int n) {
    int grid = (n + BLOCK - 1) / BLOCK;
    e12_mul_batch_kernel<<<grid, BLOCK>>>(d_a1, d_b1, d_a2, d_b2, d_ra, d_rb, n);
}

void ct_e12_rotate_batch(const int32_t* d_a, const int32_t* d_b,
                         int32_t* d_ra, int32_t* d_rb, int steps, int n) {
    int grid = (n + BLOCK - 1) / BLOCK;
    e12_rotate_batch_kernel<<<grid, BLOCK>>>(d_a, d_b, d_ra, d_rb, steps, n);
}
