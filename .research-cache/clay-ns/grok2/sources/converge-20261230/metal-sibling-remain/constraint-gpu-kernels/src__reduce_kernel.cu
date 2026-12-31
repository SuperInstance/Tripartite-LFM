#include "ct_gpu.h"

/* ---- Warp-level sum reduction using __shfl_down_sync ---- */

__device__ __forceinline__ int warp_reduce_sum(int val) {
    for (int offset = 16; offset > 0; offset >>= 1) {
        val += __shfl_down_sync(0xFFFFFFFF, val, offset);
    }
    return val;
}

__device__ __forceinline__ int64_t warp_reduce_sum64(int64_t val) {
    for (int offset = 16; offset > 0; offset >>= 1) {
        val += __shfl_down_sync(0xFFFFFFFF, val, offset);
    }
    return val;
}

__global__ void reduce_sum_int_kernel(const int* __restrict__ data,
                                       int* __restrict__ block_results, int n) {
    __shared__ int sdata[256];
    int tid = threadIdx.x;
    int idx = blockIdx.x * blockDim.x * 2 + tid;

    int sum = 0;
    if (idx < n) sum = data[idx];
    if (idx + blockDim.x < n) sum += data[idx + blockDim.x];

    sdata[tid] = sum;
    __syncthreads();

    /* Block reduction */
    for (int s = blockDim.x / 2; s > 32; s >>= 1) {
        if (tid < s) sdata[tid] += sdata[tid + s];
        __syncthreads();
    }

    /* Warp reduction for last warp */
    if (tid < 32) {
        int val = sdata[tid];
        val = warp_reduce_sum(val);
        if (tid == 0) block_results[blockIdx.x] = val;
    }
}

__global__ void reduce_sum_int64_kernel(const int64_t* __restrict__ data,
                                         int64_t* __restrict__ block_results, int n) {
    __shared__ int64_t sdata[256];
    int tid = threadIdx.x;
    int idx = blockIdx.x * blockDim.x * 2 + tid;

    int64_t sum = 0;
    if (idx < n) sum = data[idx];
    if (idx + blockDim.x < n) sum += data[idx + blockDim.x];

    sdata[tid] = sum;
    __syncthreads();

    for (int s = blockDim.x / 2; s > 32; s >>= 1) {
        if (tid < s) sdata[tid] += sdata[tid + s];
        __syncthreads();
    }

    if (tid < 32) {
        int64_t val = sdata[tid];
        val = warp_reduce_sum64(val);
        if (tid == 0) block_results[blockIdx.x] = val;
    }
}

static const int BLOCK = 256;

int ct_reduce_sum_int(const int* d_data, int n) {
    int grid = (n + BLOCK * 2 - 1) / (BLOCK * 2);
    int* d_block_res = (int*)ct_gpu_alloc(grid * sizeof(int));
    reduce_sum_int_kernel<<<grid, BLOCK>>>(d_data, d_block_res, n);

    /* Final reduction on CPU (small array) */
    int* h_block_res = (int*)malloc(grid * sizeof(int));
    ct_gpu_memcpy_d2h(h_block_res, d_block_res, grid * sizeof(int));
    int total = 0;
    for (int i = 0; i < grid; i++) total += h_block_res[i];
    free(h_block_res);
    ct_gpu_free(d_block_res);
    return total;
}

int64_t ct_reduce_sum_int64(const int64_t* d_data, int n) {
    int grid = (n + BLOCK * 2 - 1) / (BLOCK * 2);
    int64_t* d_block_res = (int64_t*)ct_gpu_alloc(grid * sizeof(int64_t));
    reduce_sum_int64_kernel<<<grid, BLOCK>>>(d_data, d_block_res, n);

    int64_t* h_block_res = (int64_t*)malloc(grid * sizeof(int64_t));
    ct_gpu_memcpy_d2h(h_block_res, d_block_res, grid * sizeof(int64_t));
    int64_t total = 0;
    for (int i = 0; i < grid; i++) total += h_block_res[i];
    free(h_block_res);
    ct_gpu_free(d_block_res);
    return total;
}
