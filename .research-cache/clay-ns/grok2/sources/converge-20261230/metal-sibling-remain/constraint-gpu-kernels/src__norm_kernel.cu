#include "ct_gpu.h"

/* ---- Eisenstein Norm: N(a,b) = a² + ab + b² ---- */

__global__ void norm_kernel_int8(const int8_t* __restrict__ a,
                                  const int8_t* __restrict__ b,
                                  int32_t* __restrict__ out, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        int32_t av = a[idx], bv = b[idx];
        out[idx] = av * av + av * bv + bv * bv;
    }
}

__global__ void norm_kernel_int16(const int16_t* __restrict__ a,
                                   const int16_t* __restrict__ b,
                                   int32_t* __restrict__ out, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        int32_t av = a[idx], bv = b[idx];
        out[idx] = av * av + av * bv + bv * bv;
    }
}

__global__ void norm_kernel_int32(const int32_t* __restrict__ a,
                                   const int32_t* __restrict__ b,
                                   int32_t* __restrict__ out, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        int64_t av = a[idx], bv = b[idx];
        out[idx] = (int32_t)(av * av + av * bv + bv * bv);
    }
}

__global__ void norm_kernel_int64(const int64_t* __restrict__ a,
                                   const int64_t* __restrict__ b,
                                   int64_t* __restrict__ out, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        int64_t av = a[idx], bv = b[idx];
        out[idx] = av * av + av * bv + bv * bv;
    }
}

__global__ void norm_kernel_fp32(const float* __restrict__ a,
                                  const float* __restrict__ b,
                                  float* __restrict__ out, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        float av = a[idx], bv = b[idx];
        out[idx] = av * av + av * bv + bv * bv;
    }
}

__global__ void norm_kernel_fp64(const double* __restrict__ a,
                                  const double* __restrict__ b,
                                  double* __restrict__ out, int n) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        double av = a[idx], bv = b[idx];
        out[idx] = av * av + av * bv + bv * bv;
    }
}

/* ---- Packed INT8: process 4 elements per thread ---- */
__global__ void norm_kernel_int8_packed(const int8_t* __restrict__ a,
                                         const int8_t* __restrict__ b,
                                         int32_t* __restrict__ out, int n) {
    int idx = blockIdx.x * blockDim.x * 4 + threadIdx.x * 4;
    #pragma unroll
    for (int i = 0; i < 4 && idx + i < n; i++) {
        int32_t av = a[idx + i], bv = b[idx + i];
        out[idx + i] = av * av + av * bv + bv * bv;
    }
}

/* ---- Launcher wrappers ---- */

static const int BLOCK = 256;

void ct_norm_int8(const int8_t* d_a, const int8_t* d_b, int32_t* d_out, int n) {
    int grid = (n + BLOCK - 1) / BLOCK;
    norm_kernel_int8<<<grid, BLOCK>>>(d_a, d_b, d_out, n);
}

void ct_norm_int32(const int32_t* d_a, const int32_t* d_b, int32_t* d_out, int n) {
    int grid = (n + BLOCK - 1) / BLOCK;
    norm_kernel_int32<<<grid, BLOCK>>>(d_a, d_b, d_out, n);
}

void ct_norm_fp32(const float* d_a, const float* d_b, float* d_out, int n) {
    int grid = (n + BLOCK - 1) / BLOCK;
    norm_kernel_fp32<<<grid, BLOCK>>>(d_a, d_b, d_out, n);
}

void ct_norm_fp64(const double* d_a, const double* d_b, double* d_out, int n) {
    int grid = (n + BLOCK - 1) / BLOCK;
    norm_kernel_fp64<<<grid, BLOCK>>>(d_a, d_b, d_out, n);
}
