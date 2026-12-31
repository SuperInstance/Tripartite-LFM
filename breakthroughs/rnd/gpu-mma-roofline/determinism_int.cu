// determinism_int.cu -- E3: INTEGER DETERMINISM ISLAND on sm_89 (RTX 4050).
//
// Pre-registered (see RUNBOOK.md). Two arms, both byte-exact by construction
// because integer accumulation is exact (no rounding, so the summation order
// cannot change a bit):
//
//   ARM A -- integer reduction (int32) over 1,048,576 seeded elements,
//            1 block x 256 threads, fixed documented order, 100 launches.
//            Kill: ANY launch differs bitwise from launch 1 -> determinism
//            falsified for this path.
//
//   ARM B -- INT8 tensor-core matmul (mma.m16n8k32.s32.s8.s8.s32) of a
//            16x32 by 32x8 product with an s32 accumulator, 100 launches.
//            Kill: ANY launch differs bitwise from launch 1 -> determinism
//            falsified for this path.
//
//   CROSS-CHECK -- the GPU results are compared against the independent CPU
//            oracle (cpu_oracle.c) by check_determinism.py. The oracle
//            re-derives the same inputs from the same seed and the same
//            documented order, so a mismatch is either a determinism failure
//            or a generator mismatch (the digests separate the two).
//
//   INSTRUMENT -- the MMA arm carries a host-mathematical self-check. If it
//            FAILS the run is an INSTRUMENT FAILURE, not a kill.
//
// SPDX-License-Identifier: MIT
#include "roofline_common.h"

static const uint64_t kMmaSeed = 0x5EED0000C0FFEE02ULL;

// ARM B kernel: one warp, one MMA, store the 16x8 s32 result.
__global__ void mma_matmul_int(const uint32_t* __restrict__ a_frag, const uint32_t* __restrict__ b_frag,
                               int32_t* __restrict__ C) {
  const int lane = threadIdx.x;
  uint32_t a[4], b[2];
#pragma unroll
  for (int j = 0; j < 4; j++) a[j] = a_frag[lane * 4 + j];
#pragma unroll
  for (int j = 0; j < 2; j++) b[j] = b_frag[lane * 2 + j];
  int32_t d[4] = {0, 0, 0, 0};
  mma_s8_k32(d, a, b);
  const int g = lane >> 2, t = lane & 3;
  C[g * 8 + 2 * t] = d[0];
  C[g * 8 + 2 * t + 1] = d[1];
  C[(g + 8) * 8 + 2 * t] = d[2];
  C[(g + 8) * 8 + 2 * t + 1] = d[3];
}

// ------------------------------------------------------------------- host
static const int kLaunches = 100;  // pre-registered: N = 100 launches per arm

static void print_u64(const char* key, uint64_t v) { printf("%s=%016llx\n", key, (unsigned long long)v); }

int main(void) {
  int dev = 0;
  CUDA_CHECK(cudaSetDevice(dev));
  cudaDeviceProp prop;
  CUDA_CHECK(cudaGetDeviceProperties(&prop, dev));
  printf("# E3 INTEGER DETERMINISM ISLAND, device=%s sm=%d\n", prop.name,
         prop.multiProcessorCount);
  printf("# pre-registered: %d launches per arm; fixed documented order; kill = any bit "
         "divergence across launches, or any mismatch with the CPU oracle\n",
         kLaunches);

  // ---- shared inputs (same generator as cpu_oracle.c) --------------------
  std::vector<int32_t> x(kReduceN);
  {
    uint64_t s = kSeed;
    for (int i = 0; i < kReduceN; i++) x[i] = gen_int_elem(splitmix64(&s));
  }
  print_u64("INPUT_DIGEST_INT", fnv1a64(x.data(), x.size() * sizeof(int32_t)));

  int32_t* d_x;
  int32_t* d_out;
  CUDA_CHECK(cudaMalloc(&d_x, (size_t)kReduceN * sizeof(int32_t)));
  CUDA_CHECK(cudaMalloc(&d_out, 4));
  CUDA_CHECK(cudaMemcpy(d_x, x.data(), (size_t)kReduceN * sizeof(int32_t), cudaMemcpyHostToDevice));

  // ---- ARM A: integer reduction -----------------------------------------
  {
    int32_t first = 0, cur = 0;
    int divergent = 0;
    for (int i = 0; i < kLaunches; i++) {
      reduce_fixed_order<int32_t><<<1, 256>>>(d_x, d_out, kReduceN);
      CUDA_CHECK(cudaDeviceSynchronize());
      CUDA_CHECK(cudaMemcpy(&cur, d_out, 4, cudaMemcpyDeviceToHost));
      if (i == 0) first = cur;
      else if (cur != first) divergent++;
    }
    printf("E3_INT_LAUNCHES=%d\n", kLaunches);
    printf("E3_INT_DIVERGENT=%d\n", divergent);
    printf("E3_INT_FIRST=%08x\n", (unsigned)first);
    printf("E3_INT_DIGEST=%016llx\n",
           (unsigned long long)fnv1a64(&first, sizeof(int32_t)));
    printf("# ARM_A %s\n", divergent == 0 ? "DETERMINISTIC" : "DIVERGED");
  }

  // ---- ARM B: INT8 MMA matmul -------------------------------------------
  {
    int8_t A[16 * 32], B[32 * 8];
    uint64_t s = kMmaSeed;
    for (int i = 0; i < 16 * 32; i++) A[i] = (int8_t)(int)((splitmix64(&s) % 21) - 10);
    for (int i = 0; i < 32 * 8; i++) B[i] = (int8_t)(int)((splitmix64(&s) % 21) - 10);
    print_u64("MMA_A_DIGEST", fnv1a64(A, sizeof(A)));
    print_u64("MMA_B_DIGEST", fnv1a64(B, sizeof(B)));

    uint32_t a_frag[128], b_frag[64];
    for (int lane = 0; lane < 32; lane++) {
      pack_a_s8_k32(A, lane, &a_frag[lane * 4]);
      pack_b_s8_k32(B, lane, &b_frag[lane * 2]);
    }
    uint32_t *d_a, *d_b;
    int32_t* d_C;
    CUDA_CHECK(cudaMalloc(&d_a, sizeof(a_frag)));
    CUDA_CHECK(cudaMalloc(&d_b, sizeof(b_frag)));
    CUDA_CHECK(cudaMalloc(&d_C, 16 * 8 * sizeof(int32_t)));
    CUDA_CHECK(cudaMemcpy(d_a, a_frag, sizeof(a_frag), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b, b_frag, sizeof(b_frag), cudaMemcpyHostToDevice));

    // host mathematical reference (independent of any fragment layout)
    int32_t ref[16 * 8];
    for (int m = 0; m < 16; m++)
      for (int n = 0; n < 8; n++) {
        int32_t acc = 0;
        for (int k = 0; k < 32; k++) acc += (int32_t)A[m * 32 + k] * (int32_t)B[k * 8 + n];
        ref[m * 8 + n] = acc;
      }
    print_u64("MMA_REF_DIGEST", fnv1a64(ref, sizeof(ref)));

    int32_t first[16 * 8], cur[16 * 8];
    int divergent = 0, mism = 0;
    for (int i = 0; i < kLaunches; i++) {
      mma_matmul_int<<<1, 32>>>(d_a, d_b, d_C);
      CUDA_CHECK(cudaDeviceSynchronize());
      CUDA_CHECK(cudaMemcpy(cur, d_C, sizeof(cur), cudaMemcpyDeviceToHost));
      if (i == 0) memcpy(first, cur, sizeof(cur));
      else if (memcmp(first, cur, sizeof(cur)) != 0) divergent++;
    }
    for (int i = 0; i < 16 * 8; i++) if (first[i] != ref[i]) mism++;
    print_u64("MMA_C_DIGEST", fnv1a64(first, sizeof(first)));
    printf("E3_MMA_LAUNCHES=%d\n", kLaunches);
    printf("E3_MMA_DIVERGENT=%d\n", divergent);
    printf("E3_MMA_SELFCHECK=%s\n", mism == 0 ? "PASS" : "FAIL");
    printf("E3_MMA_SELFCHECK_MISMATCHES=%d\n", mism);
    printf("# ARM_B %s\n", divergent == 0 ? "DETERMINISTIC" : "DIVERGED");
    cudaFree(d_a); cudaFree(d_b); cudaFree(d_C);
  }

  printf("# E3 done\n");
  return 0;
}
