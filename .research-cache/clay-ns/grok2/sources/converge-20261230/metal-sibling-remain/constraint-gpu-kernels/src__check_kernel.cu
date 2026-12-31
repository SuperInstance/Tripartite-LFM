#include "ct_gpu.h"

/* ---- Constraint checking: val in [lo, hi]? ---- */

__global__ void check_i8_kernel(const int8_t* __restrict__ val,
                                 const int8_t* __restrict__ lo,
                                 const int8_t* __restrict__ hi,
                                 uint64_t* __restrict__ mask,
                                 int* __restrict__ count, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    __shared__ int s_count;
    if (threadIdx.x == 0) s_count = 0;
    __syncthreads();

    int local_viol = 0;
    if (idx < n) {
        int8_t v = val[idx], l = lo[idx], h = hi[idx];
        if (v < l || v > h) {
            atomicOr((unsigned long long*)&mask[idx / 64], 1ULL << (idx % 64));
            local_viol = 1;
        }
    }
    atomicAdd(&s_count, local_viol);
    __syncthreads();
    if (threadIdx.x == 0) atomicAdd(count, s_count);
}

__global__ void check_i8_packed_kernel(const int8_t* __restrict__ val,
                                        const int8_t* __restrict__ lo,
                                        const int8_t* __restrict__ hi,
                                        uint8_t* __restrict__ results, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        results[idx] = (val[idx] >= lo[idx] && val[idx] <= hi[idx]) ? 1 : 0;
    }
}

__global__ void check_disk_kernel(const int32_t* __restrict__ a,
                                   const int32_t* __restrict__ b,
                                   int32_t r_sq,
                                   uint8_t* __restrict__ results, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        int64_t av = a[idx], bv = b[idx];
        int64_t norm = av * av + av * bv + bv * bv;
        results[idx] = (norm <= r_sq) ? 1 : 0;
    }
}

/* ---- Packed disk check: process 8 per thread ---- */
__global__ void check_disk_packed_kernel(const int32_t* __restrict__ a,
                                          const int32_t* __restrict__ b,
                                          int32_t r_sq,
                                          uint8_t* __restrict__ results, int n) {
    int base = blockIdx.x * blockDim.x * 8 + threadIdx.x * 8;
    #pragma unroll
    for (int i = 0; i < 8 && base + i < n; i++) {
        int64_t av = a[base + i], bv = b[base + i];
        int64_t norm = av * av + av * bv + bv * bv;
        results[base + i] = (norm <= r_sq) ? 1 : 0;
    }
}

static const int BLOCK = 256;

void ct_check_i8(const int8_t* d_val, const int8_t* d_lo, const int8_t* d_hi,
                 uint64_t* d_mask, int* d_count, int n) {
    int grid = (n + BLOCK - 1) / BLOCK;
    check_i8_kernel<<<grid, BLOCK>>>(d_val, d_lo, d_hi, d_mask, d_count, n);
}

void ct_check_i8_packed(const int8_t* d_val, const int8_t* d_lo, const int8_t* d_hi,
                         uint8_t* d_results, int n) {
    int grid = (n + BLOCK - 1) / BLOCK;
    check_i8_packed_kernel<<<grid, BLOCK>>>(d_val, d_lo, d_hi, d_results, n);
}

void ct_check_disk(const int32_t* d_a, const int32_t* d_b, int32_t r_sq,
                   uint8_t* d_results, int n) {
    int grid = (n + BLOCK * 8 - 1) / (BLOCK * 8);
    check_disk_packed_kernel<<<grid, BLOCK>>>(d_a, d_b, r_sq, d_results, n);
}
