// roofline_common.h -- shared helpers for the gpu-mma-roofline lane (E1..E4).
//
// Self-contained: CUDA runtime + the C standard library only. The generator
// here is byte-for-byte the same as the one in cpu_oracle.c; both sides print
// an FNV-1a digest of the generated input so a generation mismatch shows up
// as a DIGEST MISMATCH, never as a determinism failure.
//
// SPDX-License-Identifier: MIT
#pragma once

#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cuda_runtime.h>

#define CUDA_CHECK(call)                                                    \
  do {                                                                      \
    cudaError_t e_ = (call);                                                \
    if (e_ != cudaSuccess) {                                                \
      fprintf(stderr, "CUDA_ERROR %s at %s:%d\n", cudaGetErrorString(e_),   \
              __FILE__, __LINE__);                                          \
      exit(2);                                                              \
    }                                                                       \
  } while (0)

// ---------------------------------------------------------------- generator
// SplitMix64. Identical in cpu_oracle.c.
static inline uint64_t splitmix64(uint64_t* s) {
  uint64_t z = (*s += 0x9E3779B97F4A7C15ULL);
  z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
  z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
  return z ^ (z >> 31);
}

static const uint64_t kSeed = 0x5EED0000C0FFEE01ULL;
static const int kReduceN = 1 << 20;  // 1,048,576 elements

// Integer element: [-500, 500]. The sum over 1e6 elements stays inside int32
// (|sum| <= 5.0e8 < 2^31), so the integer path never wraps: the island test
// is about determinism, not about overflow.
static inline int32_t gen_int_elem(uint64_t r) {
  return (int32_t)((r >> 48) % 1001ULL) - 500;
}

// Float element: exactly representable in binary32. 1 in 8 elements is 2^-20
// scale, the rest are O(1). A float32 sum therefore loses the tiny terms --
// or keeps them -- depending on the summation order. That is the lever E4
// pulls on.
static inline float gen_float_elem(uint64_t r) {
  uint32_t tag = (uint32_t)(r >> 60);
  float m = (float)((r >> 8) & 0xFFFu) * (1.0f / 4096.0f);
  if (tag & 1u) return (tag & 2u) ? (1.0f + m) : -(1.0f + m);
  float t = m * (1.0f / 1048576.0f);
  return (tag & 2u) ? t : -t;
}

// FNV-1a 64 over a byte range.
static inline uint64_t fnv1a64(const void* data, size_t n) {
  const uint8_t* p = (const uint8_t*)data;
  uint64_t h = 0xcbf29ce484222325ULL;
  for (size_t i = 0; i < n; i++) {
    h ^= p[i];
    h *= 0x100000001b3ULL;
  }
  return h;
}

// ------------------------------------------------------------- MMA wrappers
// INT8 tensor core, sm_89: mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32
//   A: 4 x b32 (16 int8 per thread), B: 2 x b32 (8 int8 per thread),
//   C/D: 4 x s32.
__device__ __forceinline__ void mma_s8_k32(int32_t (&d)[4], const uint32_t (&a)[4],
                                           const uint32_t (&b)[2]) {
  asm volatile(
      "mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32 "
      "{%0,%1,%2,%3},{%4,%5,%6,%7},{%8,%9},{%0,%1,%2,%3};"
      : "+r"(d[0]), "+r"(d[1]), "+r"(d[2]), "+r"(d[3])
      : "r"(a[0]), "r"(a[1]), "r"(a[2]), "r"(a[3]), "r"(b[0]), "r"(b[1]));
}

// FP16 tensor core, sm_89: mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32
//   A: 4 x b32 (8 half per thread), B: 2 x b32 (4 half per thread),
//   C/D: 4 x f32.
__device__ __forceinline__ void mma_f16_k16(float (&d)[4], const uint32_t (&a)[4],
                                            const uint32_t (&b)[2]) {
  asm volatile(
      "mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32 "
      "{%0,%1,%2,%3},{%4,%5,%6,%7},{%8,%9},{%0,%1,%2,%3};"
      : "+f"(d[0]), "+f"(d[1]), "+f"(d[2]), "+f"(d[3])
      : "r"(a[0]), "r"(a[1]), "r"(a[2]), "r"(a[3]), "r"(b[0]), "r"(b[1]));
}


// FP16 tensor core, m16n8k8 (sm_89): A 2 x b32 (4 half per thread),
// B 1 x b32 (2 half per thread), C/D 4 x f32.
__device__ __forceinline__ void mma_f16_k8(float (&d)[4], const uint32_t (&a)[2],
                                           const uint32_t (&b)[1]) {
  asm volatile(
      "mma.sync.aligned.m16n8k8.row.col.f32.f16.f16.f32 "
      "{%0,%1,%2,%3},{%4,%5},{%6},{%0,%1,%2,%3};"
      : "+f"(d[0]), "+f"(d[1]), "+f"(d[2]), "+f"(d[3])
      : "r"(a[0]), "r"(a[1]), "r"(b[0]));
}

// --------------------------------------------------- fragment packing (host)
// INT8 m16n8k32. A is 16x32 row-major, B is 32x8 row-major.
//   a0: row=g     k=(t%4)*4 + 0..3
//   a1: row=g+8   k=(t%4)*4 + 0..3
//   a2: row=g     k=(t%4)*4 + 16 + 0..3
//   a3: row=g+8   k=(t%4)*4 + 16 + 0..3
//   b0: col=g     k=(t%4)*4 + 0..3
//   b1: col=g     k=(t%4)*4 + 16 + 0..3
static inline void pack_a_s8_k32(const int8_t* A, int lane, uint32_t out[4]) {
  const int g = lane >> 2, t = lane & 3;
  for (int j = 0; j < 4; ++j) {
    const int row = (j & 1) ? (g + 8) : g;
    const int kb = t * 4 + ((j >= 2) ? 16 : 0);
    uint32_t w = 0;
    for (int b = 0; b < 4; ++b)
      w |= (uint32_t)(uint8_t)A[(size_t)row * 32 + (kb + b)] << (8 * b);
    out[j] = w;
  }
}
static inline void pack_b_s8_k32(const int8_t* B, int lane, uint32_t out[2]) {
  const int g = lane >> 2, t = lane & 3;
  for (int j = 0; j < 2; ++j) {
    const int kb = t * 4 + (j ? 16 : 0);
    uint32_t w = 0;
    for (int b = 0; b < 4; ++b)
      w |= (uint32_t)(uint8_t)B[(size_t)(kb + b) * 8 + g] << (8 * b);
    out[j] = w;
  }
}

// FP16 m16n8k16. A is 16x16 row-major (raw half bits), B is 16x8 row-major.
//   a0: row=g     k=2t + 0..1
//   a1: row=g+8   k=2t + 0..1
//   a2: row=g     k=8 + 2t + 0..1
//   a3: row=g+8   k=8 + 2t + 0..1
//   b0: col=g     k=2t + 0..1
//   b1: col=g     k=8 + 2t + 0..1
static inline void pack_a_f16_k16(const uint16_t* A, int lane, uint32_t out[4]) {
  const int g = lane >> 2, t = lane & 3;
  for (int j = 0; j < 4; ++j) {
    const int row = (j & 1) ? (g + 8) : g;
    const int kb = t * 2 + ((j >= 2) ? 8 : 0);
    out[j] = (uint32_t)A[(size_t)row * 16 + kb] |
             ((uint32_t)A[(size_t)row * 16 + kb + 1] << 16);
  }
}
static inline void pack_b_f16_k16(const uint16_t* B, int lane, uint32_t out[2]) {
  const int g = lane >> 2, t = lane & 3;
  for (int j = 0; j < 2; ++j) {
    const int kb = t * 2 + (j ? 8 : 0);
    out[j] = (uint32_t)B[(size_t)kb * 8 + g] |
             ((uint32_t)B[(size_t)(kb + 1) * 8 + g] << 16);
  }
}


// FP16 m16n8k8 (used by E4's split-K arm). A is 16x16 row-major, B is 16x8.
// koff selects the K window: 0 -> k in 0..7, 8 -> k in 8..15.
//   a0: row=g     k=koff+2t + 0..1
//   a1: row=g+8   k=koff+2t + 0..1
//   b0: col=g     k=koff+2t + 0..1
static inline void pack_a_f16_k8(const uint16_t* A, int koff, int lane, uint32_t out[2]) {
  const int g = lane >> 2, t = lane & 3;
  out[0] = (uint32_t)A[(size_t)g * 16 + koff + 2 * t] |
           ((uint32_t)A[(size_t)g * 16 + koff + 2 * t + 1] << 16);
  out[1] = (uint32_t)A[(size_t)(g + 8) * 16 + koff + 2 * t] |
           ((uint32_t)A[(size_t)(g + 8) * 16 + koff + 2 * t + 1] << 16);
}
static inline void pack_b_f16_k8(const uint16_t* B, int koff, int lane, uint32_t out[1]) {
  const int g = lane >> 2, t = lane & 3;
  out[0] = (uint32_t)B[(size_t)(koff + 2 * t) * 8 + g] |
           ((uint32_t)B[(size_t)(koff + 2 * t + 1) * 8 + g] << 16);
}

// C/D fragment (16x8): d0=(g,2t) d1=(g,2t+1) d2=(g+8,2t) d3=(g+8,2t+1).
static inline void store_d_16x8_i32(const int32_t (&d)[4], int lane, int32_t C[16][8]) {
  const int g = lane >> 2, t = lane & 3;
  C[g][2 * t] = d[0];
  C[g][2 * t + 1] = d[1];
  C[g + 8][2 * t] = d[2];
  C[g + 8][2 * t + 1] = d[3];
}
static inline void store_d_16x8_f32(const float (&d)[4], int lane, float C[16][8]) {
  const int g = lane >> 2, t = lane & 3;
  C[g][2 * t] = d[0];
  C[g][2 * t + 1] = d[1];
  C[g + 8][2 * t] = d[2];
  C[g + 8][2 * t + 1] = d[3];
}
// ------------------------------------------------------------------- kernels
// STREAM-like triad: the memory roof. float4, grid-stride.
__global__ void triad_f32(const float4* __restrict__ a, const float4* __restrict__ b,
                          float4* __restrict__ c, float s, long long n4) {
  long long stride = (long long)gridDim.x * blockDim.x;
  for (long long i = (long long)blockIdx.x * blockDim.x + threadIdx.x; i < n4; i += stride) {
    float4 av = a[i];
    float4 bv = b[i];
    float4 cv;
    cv.x = av.x + s * bv.x;
    cv.y = av.y + s * bv.y;
    cv.z = av.z + s * bv.z;
    cv.w = av.w + s * bv.w;
    c[i] = cv;
  }
}

// Integer accumulation, streaming: the integer non-tensor path.
__global__ void int_stream_accum(const int32_t* __restrict__ x, int32_t* __restrict__ out,
                                 long long n) {
  long long stride = (long long)gridDim.x * blockDim.x;
  int32_t acc = 0;
  long long i = (long long)blockIdx.x * blockDim.x + threadIdx.x;
  for (; i < n; i += stride) acc += x[i];
  if (acc == 0x7fffffff) out[0] = acc;  // never taken; keeps the loads live
}

// ------------------------------------------------------- reduction kernels
// Fixed order, documented in RUNBOOK.md:
//   thread tid sums indices tid, tid+T, tid+2T, ... in ascending order;
//   within a warp a XOR butterfly (offsets 16,8,4,2,1) folds the 32 lanes;
//   across warps thread 0 adds the 8 warp totals in ascending warp order.
template <typename T>
__global__ void reduce_fixed_order(const T* __restrict__ x, T* __restrict__ out, long long n) {
  const int tid = threadIdx.x;
  const long long stride = blockDim.x;
  T p = 0;
  for (long long i = tid; i < n; i += stride) p = p + x[i];
#pragma unroll
  for (int off = 16; off > 0; off >>= 1) {
    T q = __shfl_xor_sync(0xffffffffu, p, off);
    p = p + q;
  }
  __shared__ T warp_s[32];
  const int lane = tid & 31, warp = tid >> 5;
  if (lane == 0) warp_s[warp] = p;
  __syncthreads();
  if (tid == 0) {
    T s = 0;
    for (int w = 0; w < (int)(blockDim.x >> 5); w++) s = s + warp_s[w];
    out[0] = s;
  }
}

// Order-varying variant: thread tid owns a CONTIGUOUS chunk instead of a
// strided slice. The summation tree changes; a float sum may change bits.
template <typename T>
__global__ void reduce_chunked_order(const T* __restrict__ x, T* __restrict__ out, long long n) {
  const int tid = threadIdx.x;
  const long long nthr = blockDim.x;
  const long long chunk = (n + nthr - 1) / nthr;
  const long long begin = (long long)tid * chunk;
  const long long end = min(begin + chunk, n);
  T p = 0;
  for (long long i = begin; i < end; i++) p = p + x[i];
#pragma unroll
  for (int off = 16; off > 0; off >>= 1) {
    T q = __shfl_xor_sync(0xffffffffu, p, off);
    p = p + q;
  }
  __shared__ T warp_s[32];
  const int lane = tid & 31, warp = tid >> 5;
  if (lane == 0) warp_s[warp] = p;
  __syncthreads();
  if (tid == 0) {
    T s = 0;
    for (int w = 0; w < (int)(blockDim.x >> 5); w++) s = s + warp_s[w];
    out[0] = s;
  }
}

// ------------------------------------------------------------ host helpers
struct Rep {
  double ms;    // wall time of the launch (cudaEvent)
  double cyc;   // median over blocks of the in-kernel clock64 span
};

// Runs launch(rep) reps times after warmup untimed launches and records
// per-block clock64 spans plus wall time. Pre-registered measurement method:
// warmup 3, N=30 timed reps, median over blocks then median over reps.
template <class Launch>
static void measure(int reps, int warmup, unsigned long long* cyc_dev, int nblocks,
                    Launch launch, std::vector<Rep>& out) {
  for (int i = 0; i < warmup; i++) launch(i);
  CUDA_CHECK(cudaDeviceSynchronize());
  out.clear();
  out.reserve(reps);
  std::vector<unsigned long long> h(nblocks);
  cudaEvent_t e0, e1;
  CUDA_CHECK(cudaEventCreate(&e0));
  CUDA_CHECK(cudaEventCreate(&e1));
  for (int r = 0; r < reps; r++) {
    CUDA_CHECK(cudaMemset(cyc_dev, 0, (size_t)nblocks * sizeof(unsigned long long)));
    CUDA_CHECK(cudaEventRecord(e0));
    launch(r);
    CUDA_CHECK(cudaEventRecord(e1));
    CUDA_CHECK(cudaDeviceSynchronize());
    float ms = 0;
    CUDA_CHECK(cudaEventElapsedTime(&ms, e0, e1));
    CUDA_CHECK(cudaMemcpy(h.data(), cyc_dev, (size_t)nblocks * sizeof(unsigned long long),
                          cudaMemcpyDeviceToHost));
    std::vector<unsigned long long> v(h);
    std::sort(v.begin(), v.end());
    out.push_back(Rep{(double)ms, (double)v[nblocks / 2]});
  }
  CUDA_CHECK(cudaEventDestroy(e0));
  CUDA_CHECK(cudaEventDestroy(e1));
}

static inline double median_of(std::vector<double> v) {
  if (v.empty()) return 0.0;
  std::sort(v.begin(), v.end());
  size_t n = v.size();
  return (n % 2) ? v[n / 2] : 0.5 * (v[n / 2 - 1] + v[n / 2]);
}
static inline double min_of(std::vector<double> v) {
  if (v.empty()) return 0.0;
  return *std::min_element(v.begin(), v.end());
}
