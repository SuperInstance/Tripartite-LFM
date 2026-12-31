// determinism_float.cu -- E4: FLOAT NON-DETERMINISM CONTROL on sm_89 (RTX 4050).
//
// Pre-registered (see RUNBOOK.md). This arm exists to show WHY the integer
// island matters. It is a CONTROL: it is allowed to come out either way and
// the outcome is recorded as it comes out.
//
// Pre-registered divergence metrics:
//
//   D1  launches (of 100) whose result bits differ from launch 1, fixed
//       order. (launch-to-launch instability)
//   D2  bit-difference flag + ULP distance between the FIXED order (strided
//       per thread) and the CHUNKED order (contiguous per thread). The two
//       compute the same mathematical sum through different summation trees.
//       ORDER SENSITIVITY METRIC.
//   D3  relative error of each ordering against a double-precision reference.
//   D4  bit-difference flag + ULP distance between the SAME FP16 matmul
//       computed with one m16n8k16 MMA and with two m16n8k8 MMA steps.
//       ORDER SENSITIVITY AT THE TENSOR-CORE LEVEL.
//
// CONTROL FIRES (the island's justification is demonstrated) iff
//   (D2 bits differ OR D4 bits differ) AND at least one float path shows a
//   non-zero error against the double reference.
// CONTROL DOES NOT FIRE (honest negative) if neither ordering differs in bits
//   AND every float path is exact against the double reference: on this card
//   and this data the float path happened to be order-insensitive, so this
//   dataset does not demonstrate the island's necessity.
//
// SPDX-License-Identifier: MIT
#include "roofline_common.h"
#include <cuda_fp16.h>

static const uint64_t kMmaSeed = 0x5EED0000C0FFEE03ULL;
static const int kLaunches = 100;  // pre-registered

// One m16n8k16 FP16 MMA (FP32 accumulate), 16x8 output.
__global__ void mma_matmul_f16_k16(const uint32_t* __restrict__ a_frag,
                                   const uint32_t* __restrict__ b_frag, float* __restrict__ C) {
  const int lane = threadIdx.x;
  uint32_t a[4], b[2];
#pragma unroll
  for (int j = 0; j < 4; j++) a[j] = a_frag[lane * 4 + j];
#pragma unroll
  for (int j = 0; j < 2; j++) b[j] = b_frag[lane * 2 + j];
  float d[4] = {0.f, 0.f, 0.f, 0.f};
  mma_f16_k16(d, a, b);
  const int g = lane >> 2, t = lane & 3;
  C[g * 8 + 2 * t] = d[0];
  C[g * 8 + 2 * t + 1] = d[1];
  C[(g + 8) * 8 + 2 * t] = d[2];
  C[(g + 8) * 8 + 2 * t + 1] = d[3];
}

// The SAME 16-long dot product computed as two m16n8k8 steps: same maths,
// different accumulation granularity (and therefore a different summation
// tree inside the tensor core).
__global__ void mma_matmul_f16_k8_split(const uint32_t* __restrict__ a_lo,
                                         const uint32_t* __restrict__ a_hi,
                                         const uint32_t* __restrict__ b_lo,
                                         const uint32_t* __restrict__ b_hi,
                                         float* __restrict__ C) {
  const int lane = threadIdx.x;
  uint32_t alo[2], ahi[2], blo[1], bhi[1];
#pragma unroll
  for (int j = 0; j < 2; j++) alo[j] = a_lo[lane * 2 + j];
#pragma unroll
  for (int j = 0; j < 2; j++) ahi[j] = a_hi[lane * 2 + j];
  blo[0] = b_lo[lane];
  bhi[0] = b_hi[lane];
  float d[4] = {0.f, 0.f, 0.f, 0.f};
  mma_f16_k8(d, alo, blo);
  mma_f16_k8(d, ahi, bhi);
  const int g = lane >> 2, t = lane & 3;
  C[g * 8 + 2 * t] = d[0];
  C[g * 8 + 2 * t + 1] = d[1];
  C[(g + 8) * 8 + 2 * t] = d[2];
  C[(g + 8) * 8 + 2 * t + 1] = d[3];
}

// ------------------------------------------------------------------- host
static void print_u64(const char* key, uint64_t v) { printf("%s=%016llx\n", key, (unsigned long long)v); }

// ULP distance between two floats (0 if bit-identical).
static double ulp_distance(double a, double b) {
  if (a == b) return 0.0;
  const double m = fabs(a) > fabs(b) ? fabs(a) : fabs(b);
  double ulp = std::nextafter(m, 1e300) - m;
  if (ulp <= 0.0) ulp = 1e-45;
  return fabs(a - b) / ulp;
}
static bool same_bits(float a, float b) {
  uint32_t x, y;
  memcpy(&x, &a, 4);
  memcpy(&y, &b, 4);
  return x == y;
}

int main(void) {
  int dev = 0;
  CUDA_CHECK(cudaSetDevice(dev));
  cudaDeviceProp prop;
  CUDA_CHECK(cudaGetDeviceProperties(&prop, dev));
  printf("# E4 FLOAT NON-DETERMINISM CONTROL, device=%s sm=%d\n", prop.name,
         prop.multiProcessorCount);
  printf("# pre-registered: %d launches per arm; D1 launch instability; D2/D4 order sensitivity "
         "(bit diff + ULP); D3 error vs double reference\n",
         kLaunches);

  // ---- shared inputs (same generator as cpu_oracle.c) --------------------
  std::vector<float> x(kReduceN);
  double ref_sum = 0.0;
  {
    uint64_t s = kSeed;
    for (int i = 0; i < kReduceN; i++) {
      x[i] = gen_float_elem(splitmix64(&s));
      ref_sum += (double)x[i];
    }
  }
  print_u64("INPUT_DIGEST_FLOAT", fnv1a64(x.data(), x.size() * sizeof(float)));

  float* d_x;
  float* d_out;
  CUDA_CHECK(cudaMalloc(&d_x, (size_t)kReduceN * sizeof(float)));
  CUDA_CHECK(cudaMalloc(&d_out, 4));
  CUDA_CHECK(cudaMemcpy(d_x, x.data(), (size_t)kReduceN * sizeof(float), cudaMemcpyHostToDevice));

  // ---- ARM C: float reduction, fixed order --------------------------------
  float fixed_first = 0.f, fixed_last = 0.f;
  int d1 = 0;
  for (int i = 0; i < kLaunches; i++) {
    reduce_fixed_order<float><<<1, 256>>>(d_x, d_out, kReduceN);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(&fixed_last, d_out, 4, cudaMemcpyDeviceToHost));
    if (i == 0) fixed_first = fixed_last;
    else if (!same_bits(fixed_first, fixed_last)) d1++;
  }
  printf("E4_FLOAT_LAUNCHES=%d\n", kLaunches);
  printf("E4_D1_LAUNCH_DIVERGENT=%d\n", d1);
  uint32_t fixed_bits;
  memcpy(&fixed_bits, &fixed_first, 4);
  print_u64("E4_FIXED_BITS", (uint64_t)fixed_bits);

  // ---- ARM D: float reduction, CHUNKED (order-varying) --------------------
  float chunk_first = 0.f;
  for (int i = 0; i < 3; i++) {
    reduce_chunked_order<float><<<1, 256>>>(d_x, d_out, kReduceN);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(&chunk_first, d_out, 4, cudaMemcpyDeviceToHost));
  }
  uint32_t chunk_bits;
  memcpy(&chunk_bits, &chunk_first, 4);
  print_u64("E4_CHUNK_BITS", (uint64_t)chunk_bits);
  const bool d2_diff = !same_bits(fixed_first, chunk_first);
  const double d2_ulp = ulp_distance((double)fixed_first, (double)chunk_first);
  printf("E4_D2_ORDER_BITS_DIFFER=%d\n", d2_diff ? 1 : 0);
  printf("E4_D2_ORDER_ULP=%.6g\n", d2_ulp);

  // ---- D3: error against the double-precision reference -------------------
  const double scale = fabs(ref_sum) > 0.0 ? fabs(ref_sum) : 1.0;
  const double err_fixed = fabs((double)fixed_first - ref_sum) / scale;
  const double err_chunk = fabs((double)chunk_first - ref_sum) / scale;
  printf("E4_D3_RELERR_FIXED=%.6g\n", err_fixed);
  printf("E4_D3_RELERR_CHUNKED=%.6g\n", err_chunk);
  print_u64("E4_REF_SUM_DOUBLE", fnv1a64(&ref_sum, sizeof(ref_sum)));

  // ---- ARM E: FP16 MMA, one m16n8k16 vs two m16n8k8 steps ---------------
  {
    uint16_t A[16 * 16], B[16 * 8];
    uint64_t s = kMmaSeed;
    for (int i = 0; i < 16 * 16; i++) {
      float v = (float)((int)(splitmix64(&s) % 41) - 20) * 0.03125f;  // exactly representable
      A[i] = __half_as_ushort(__float2half(v));
    }
    for (int i = 0; i < 16 * 8; i++) {
      float v = (float)((int)(splitmix64(&s) % 41) - 20) * 0.03125f;
      B[i] = __half_as_ushort(__float2half(v));
    }
    print_u64("MMA_A_DIGEST", fnv1a64(A, sizeof(A)));
    print_u64("MMA_B_DIGEST", fnv1a64(B, sizeof(B)));

    uint32_t a16[128], b16[64], a_lo[64], a_hi[64], b_lo[32], b_hi[32];
    for (int lane = 0; lane < 32; lane++) {
      pack_a_f16_k16(A, lane, &a16[lane * 4]);
      pack_b_f16_k16(B, lane, &b16[lane * 2]);
      pack_a_f16_k8(A, 0, lane, &a_lo[lane * 2]);
      pack_a_f16_k8(A, 8, lane, &a_hi[lane * 2]);
      pack_b_f16_k8(B, 0, lane, &b_lo[lane]);
      pack_b_f16_k8(B, 8, lane, &b_hi[lane]);
    }
    uint32_t *d_a16, *d_b16, *d_alo, *d_ahi, *d_blo, *d_bhi;
    float* d_C;
    CUDA_CHECK(cudaMalloc(&d_a16, sizeof(a16)));
    CUDA_CHECK(cudaMalloc(&d_b16, sizeof(b16)));
    CUDA_CHECK(cudaMalloc(&d_alo, sizeof(a_lo)));
    CUDA_CHECK(cudaMalloc(&d_ahi, sizeof(a_hi)));
    CUDA_CHECK(cudaMalloc(&d_blo, sizeof(b_lo)));
    CUDA_CHECK(cudaMalloc(&d_bhi, sizeof(b_hi)));
    CUDA_CHECK(cudaMalloc(&d_C, 16 * 8 * sizeof(float)));
    CUDA_CHECK(cudaMemcpy(d_a16, a16, sizeof(a16), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b16, b16, sizeof(b16), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_alo, a_lo, sizeof(a_lo), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_ahi, a_hi, sizeof(a_hi), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_blo, b_lo, sizeof(b_lo), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_bhi, b_hi, sizeof(b_hi), cudaMemcpyHostToDevice));

    float c16[16 * 8], c8[16 * 8], c16_first[16 * 8], c8_first[16 * 8];
    int div16 = 0, div8 = 0;
    for (int i = 0; i < kLaunches; i++) {
      mma_matmul_f16_k16<<<1, 32>>>(d_a16, d_b16, d_C);
      CUDA_CHECK(cudaDeviceSynchronize());
      CUDA_CHECK(cudaMemcpy(c16, d_C, sizeof(c16), cudaMemcpyDeviceToHost));
      mma_matmul_f16_k8_split<<<1, 32>>>(d_alo, d_ahi, d_blo, d_bhi, d_C);
      CUDA_CHECK(cudaDeviceSynchronize());
      CUDA_CHECK(cudaMemcpy(c8, d_C, sizeof(c8), cudaMemcpyDeviceToHost));
      if (i == 0) {
        memcpy(c16_first, c16, sizeof(c16));
        memcpy(c8_first, c8, sizeof(c8));
      } else {
        if (memcmp(c16_first, c16, sizeof(c16)) != 0) div16++;
        if (memcmp(c8_first, c8, sizeof(c8)) != 0) div8++;
      }
    }
    printf("E4_D1_MMA_LAUNCH_DIVERGENT_K16=%d\n", div16);
    printf("E4_D1_MMA_LAUNCH_DIVERGENT_K8SPLIT=%d\n", div8);
    bool any_diff = false;
    double max_ulp = 0.0;
    double max_abs = 0.0;
    double ref_max = 0.0;
    double dref_m[16 * 8];
    for (int m = 0; m < 16; m++)
      for (int n = 0; n < 8; n++) {
        double dref = 0.0;
        for (int k = 0; k < 16; k++)
          dref += (double)__half2float(A[m * 16 + k]) * (double)__half2float(B[k * 8 + n]);
        dref_m[m * 8 + n] = dref;
        if (fabs(dref) > ref_max) ref_max = fabs(dref);
        if (!same_bits(c16_first[m * 8 + n], c8_first[m * 8 + n])) any_diff = true;
        double u = ulp_distance((double)c16_first[m * 8 + n], (double)c8_first[m * 8 + n]);
        if (u > max_ulp) max_ulp = u;
        double ae = fabs((double)c16_first[m * 8 + n] - dref);
        if (ae > max_abs) max_abs = ae;
      }
    printf("E4_D4_MMA_ORDER_BITS_DIFFER=%d\n", any_diff ? 1 : 0);
    printf("E4_D4_MMA_ORDER_ULP=%.6g\n", max_ulp);
    printf("E4_D4_MMA_MAX_ABS_ERR_VS_DOUBLE=%.6g\n", max_abs);
    printf("E4_D4_MMA_REF_SCALE=%.6g\n", ref_max);
    print_u64("MMA_FLOAT_REF_DIGEST", fnv1a64(dref_m, sizeof(dref_m)));
    print_u64("MMA_C16_DIGEST", fnv1a64(c16, sizeof(c16)));
    print_u64("MMA_C8_DIGEST", fnv1a64(c8, sizeof(c8)));
    cudaFree(d_a16); cudaFree(d_b16); cudaFree(d_alo); cudaFree(d_ahi); cudaFree(d_blo);
    cudaFree(d_bhi); cudaFree(d_C);
  }

  printf("# E4 done\n");
  return 0;
}
