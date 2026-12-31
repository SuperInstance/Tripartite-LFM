// roofline_float.cu -- E2: FLOAT-ACCUM ROOFLINE on sm_89 (RTX 4050).
//
// Pre-registered (see RUNBOOK.md). Same measurement method and same clock
// window as E1 so the two rooflines are directly comparable:
//
//   1. triad_f32          -> MEMORY roof (identical kernel to E1).
//   2. float_stream_accum -> the float non-tensor path (streaming add).
//   3. mma_peak_f16       -> COMPUTE roof (register-resident FP16 MMA with
//                            FP32 accumulate: mma.m16n8k16.f32.f16.f16.f32).
//   4. mma_mix_f16<R>     -> the SWEEP, same shape as E1 but FP16.
//   5. gemm_f16_s8        -> a real FP16 matmul anchor (FP32 accumulate).
//
// The MMA stream in (3) and (4) is redundant by construction and is labelled
// SYNTHETIC in the CSV.
//
// SPDX-License-Identifier: MIT
#include "roofline_common.h"
#include <cuda_fp16.h>

// ------------------------------------------------- compute roof: FP16 MMA
__global__ void mma_peak_f16(float* __restrict__ out, unsigned long long* __restrict__ cyc,
                             int iters) {
  uint32_t a[4] = {0x3c003c00u, 0x3c003c00u, 0x3c003c00u, 0x3c003c00u};
  uint32_t b[2] = {0x3c003c00u, 0x3c003c00u};
  float acc[8][4];
#pragma unroll
  for (int i = 0; i < 8; i++)
#pragma unroll
    for (int j = 0; j < 4; j++) acc[i][j] = 0.f;

  unsigned long long t0 = clock64();
#pragma unroll 1
  for (int it = 0; it < iters; it++) {
#pragma unroll
    for (int s = 0; s < 8; s++) mma_f16_k16(acc[s], a, b);
  }
  unsigned long long t1 = clock64();

  if (threadIdx.x == 0) cyc[blockIdx.x] = t1 - t0;
  float sum = 0.f;
#pragma unroll
  for (int i = 0; i < 8; i++)
#pragma unroll
    for (int j = 0; j < 4; j++) sum += acc[i][j];
  if (sum == 3.4e38f) out[0] = sum;  // never taken; keeps the MMAs live
}

// ------------------------------------------------------ sweep: MMA + DRAM
template <int R>
__global__ void mma_mix_f16(const float* __restrict__ stream, float* __restrict__ out,
                            unsigned long long* __restrict__ cyc, int iters, int chunk_words) {
  const int tid = threadIdx.x;
  const int nthr = blockDim.x;
  uint32_t a[4] = {0x3c003c00u, 0x3c003c00u, 0x3c003c00u, 0x3c003c00u};
  uint32_t b[2] = {0x3c003c00u, 0x3c003c00u};
  float acc[8][4];
#pragma unroll
  for (int i = 0; i < 8; i++)
#pragma unroll
    for (int j = 0; j < 4; j++) acc[i][j] = 0.f;

  const long long base = (long long)blockIdx.x * (long long)chunk_words;
  float chk = 0.f;

  unsigned long long t0 = clock64();
#pragma unroll 1
  for (int it = 0; it < iters; it++) {
    const long long off = base + (long long)it * chunk_words;
#pragma unroll 4
    for (int j = 0; j < chunk_words / nthr; j++) {
      chk += stream[off + (long long)j * nthr + tid];
    }
#pragma unroll 1
    for (int r = 0; r < R; r++) mma_f16_k16(acc[r & 7], a, b);
  }
  unsigned long long t1 = clock64();

  if (tid == 0) cyc[blockIdx.x] = t1 - t0;
  float sum = 0.f;
#pragma unroll
  for (int i = 0; i < 8; i++)
#pragma unroll
    for (int j = 0; j < 4; j++) sum += acc[i][j];
  if (chk == 3.4e38f) out[0] = sum;  // never taken; keeps the loads live
}

// ---------------------------------------------- float streaming accumulation
__global__ void float_stream_accum(const float* __restrict__ x, float* __restrict__ out,
                                   long long n) {
  long long stride = (long long)gridDim.x * blockDim.x;
  float acc = 0.f;
  for (long long i = (long long)blockIdx.x * blockDim.x + threadIdx.x; i < n; i += stride)
    acc = acc + x[i];
  if (acc == 3.4e38f) out[0] = acc;  // never taken; keeps the loads live
}

// ------------------------------------------------- real workload: FP16 GEMM
// A: M x K half row-major. Bt: N x K half row-major. C: M x N float.
// One warp computes one 16x8 output tile, K in steps of 16.
__global__ void gemm_f16_s8(const uint16_t* __restrict__ A, const uint16_t* __restrict__ Bt,
                            float* __restrict__ C, int M, int N, int K) {
  const int lane = threadIdx.x & 31;
  const int warps_per_block = blockDim.x >> 5;
  const int tiles_n = N / 8;
  const int warp_id = blockIdx.x * warps_per_block + (threadIdx.x >> 5);
  const int m0 = (warp_id / tiles_n) * 16;
  const int n0 = (warp_id % tiles_n) * 8;
  const int g = lane >> 2, t = lane & 3;

  float acc[4] = {0.f, 0.f, 0.f, 0.f};
  for (int k0 = 0; k0 < K; k0 += 16) {
    uint32_t a[4], b[2];
#pragma unroll
    for (int j = 0; j < 4; j++) {
      const int row = m0 + ((j & 1) ? (g + 8) : g);
      const int kb = k0 + t * 2 + ((j >= 2) ? 8 : 0);
      a[j] = (uint32_t)A[(size_t)row * K + kb] |
             ((uint32_t)A[(size_t)row * K + kb + 1] << 16);
    }
#pragma unroll
    for (int j = 0; j < 2; j++) {
      const int kb = k0 + t * 2 + (j ? 8 : 0);
      b[j] = (uint32_t)Bt[(size_t)(n0 + g) * K + kb] |
             ((uint32_t)Bt[(size_t)(n0 + g) * K + kb + 1] << 16);
    }
    mma_f16_k16(acc, a, b);
  }
  C[(size_t)(m0 + g) * N + n0 + 2 * t] = acc[0];
  C[(size_t)(m0 + g) * N + n0 + 2 * t + 1] = acc[1];
  C[(size_t)(m0 + g + 8) * N + n0 + 2 * t] = acc[2];
  C[(size_t)(m0 + g + 8) * N + n0 + 2 * t + 1] = acc[3];
}

// ------------------------------------------------------------------- host
static const int kReps = 30;      // pre-registered: N = 30 timed reps
static const int kWarmup = 3;     // pre-registered: 3 untimed warmup launches

static void csv_header() {
  printf("exp,config,synthetic,intensity_ops_per_byte,bytes,flops,median_ms,min_ms,"
         "median_cycles,achieved_GBps,achieved_TOPS,note\n");
}

static void emit(const char* config, int synthetic, double intensity, double bytes, double flops,
                 const std::vector<Rep>& reps, const char* note) {
  std::vector<double> ms, cy;
  for (size_t i = 0; i < reps.size(); i++) { ms.push_back(reps[i].ms); cy.push_back(reps[i].cyc); }
  const double mms = median_of(ms), mcy = median_of(cy), mmin = min_of(ms);
  const double secs = mms / 1000.0;
  const double gbps = secs > 0 ? bytes / secs / 1e9 : 0.0;
  const double tops = secs > 0 ? flops / secs / 1e12 : 0.0;
  printf("E2,%s,%d,%.6g,%.0f,%.0f,%.6f,%.6f,%.0f,%.4f,%.4f,%s\n", config, synthetic, intensity,
         bytes, flops, mms, mmin, mcy, gbps, tops, note);
  fflush(stdout);
}

template <int R>
static void measure_mix(unsigned long long* d_cyc, float* d_out, const float* d_stream,
                        int blocks, int threads, int iters, int chunk_words,
                        std::vector<Rep>& out) {
  measure(kReps, kWarmup, d_cyc, blocks,
          [&](int) {
            mma_mix_f16<R><<<blocks, threads>>>(d_stream, d_out, d_cyc, iters, chunk_words);
          },
          out);
}

static void run_mix_case(int R, unsigned long long* d_cyc, float* d_out, const float* d_stream,
                         int blocks, int threads, int iters, int chunk_words) {
  std::vector<Rep> reps;
  switch (R) {
    case 1: measure_mix<1>(d_cyc, d_out, d_stream, blocks, threads, iters, chunk_words, reps); break;
    case 2: measure_mix<2>(d_cyc, d_out, d_stream, blocks, threads, iters, chunk_words, reps); break;
    case 4: measure_mix<4>(d_cyc, d_out, d_stream, blocks, threads, iters, chunk_words, reps); break;
    case 8: measure_mix<8>(d_cyc, d_out, d_stream, blocks, threads, iters, chunk_words, reps); break;
    case 16: measure_mix<16>(d_cyc, d_out, d_stream, blocks, threads, iters, chunk_words, reps); break;
    case 32: measure_mix<32>(d_cyc, d_out, d_stream, blocks, threads, iters, chunk_words, reps); break;
    case 64: measure_mix<64>(d_cyc, d_out, d_stream, blocks, threads, iters, chunk_words, reps); break;
    case 128: measure_mix<128>(d_cyc, d_out, d_stream, blocks, threads, iters, chunk_words, reps); break;
    default: fprintf(stderr, "bad R=%d\n", R); exit(2);
  }
  const double warps = (double)(threads / 32);
  const double bytes = (double)blocks * iters * chunk_words * 4.0;
  const double flops = (double)blocks * warps * iters * R * 4096.0;  // m16n8k16 = 4096 FLOP
  char name[64], note[160];
  snprintf(name, sizeof(name), "mix_R%d", R);
  snprintf(note, sizeof(note), "SYNTHETIC f16 mma stream; %d warps; %d KiB DRAM chunk per iter",
           threads / 32, chunk_words * 4 / 1024);
  emit(name, 1, flops / bytes, bytes, flops, reps, note);
}

// Self-check of the FP16 GEMM anchor against a double-precision host
// reference. FP32 accumulation order inside the MMA is implementation
// defined, so this is a TOLERANCE check, not a bit-identity check. A FAIL is
// an INSTRUMENT failure (pre-registered), never a roofline result.
static int gemm_selfcheck() {
  const int M = 32, N = 16, K = 64;
  std::vector<uint16_t> A((size_t)M * K), Bt((size_t)N * K);
  std::vector<float> Af((size_t)M * K), Bf((size_t)N * K);
  uint64_t s = 0x1234567ULL;
  for (size_t i = 0; i < A.size(); i++) {
    float v = (float)((int)(splitmix64(&s) % 21) - 10) * 0.25f;
    Af[i] = v;
    A[i] = __half_as_ushort(__float2half(v));
  }
  for (size_t i = 0; i < Bt.size(); i++) {
    float v = (float)((int)(splitmix64(&s) % 21) - 10) * 0.25f;
    Bf[i] = v;
    Bt[i] = __half_as_ushort(__float2half(v));
  }
  std::vector<double> ref((size_t)M * N, 0.0);
  double scale = 0.0;
  for (int m = 0; m < M; m++)
    for (int n = 0; n < N; n++) {
      double acc = 0.0;
      for (int k = 0; k < K; k++)
        acc += (double)Af[(size_t)m * K + k] * (double)Bf[(size_t)n * K + k];
      ref[(size_t)m * N + n] = acc;
      if (fabs(acc) > scale) scale = fabs(acc);
    }
  uint16_t *dA, *dB;
  float* dC;
  CUDA_CHECK(cudaMalloc(&dA, A.size() * 2));
  CUDA_CHECK(cudaMalloc(&dB, Bt.size() * 2));
  CUDA_CHECK(cudaMalloc(&dC, ref.size() * 4));
  CUDA_CHECK(cudaMemcpy(dA, A.data(), A.size() * 2, cudaMemcpyHostToDevice));
  CUDA_CHECK(cudaMemcpy(dB, Bt.data(), Bt.size() * 2, cudaMemcpyHostToDevice));
  const int threads = 64;
  const int tiles = (M / 16) * (N / 8);
  const int blocks = tiles / (threads / 32);
  gemm_f16_s8<<<blocks, threads>>>(dA, dB, dC, M, N, K);
  CUDA_CHECK(cudaDeviceSynchronize());
  std::vector<float> got(ref.size());
  CUDA_CHECK(cudaMemcpy(got.data(), dC, got.size() * 4, cudaMemcpyDeviceToHost));
  int bad = 0;
  for (size_t i = 0; i < got.size(); i++)
    if (fabs((double)got[i] - ref[i]) > 1e-2 * scale + 1e-3) bad++;
  cudaFree(dA); cudaFree(dB); cudaFree(dC);
  return bad;
}

int main(void) {
  int dev = 0;
  CUDA_CHECK(cudaSetDevice(dev));
  cudaDeviceProp prop;
  CUDA_CHECK(cudaGetDeviceProperties(&prop, dev));
  int clock_khz = 0;
  CUDA_CHECK(cudaDeviceGetAttribute(&clock_khz, cudaDevAttrClockRate, dev));
  printf("# E2 FLOAT-ACCUM ROOFLINE, device=%s sm=%d clock_kHz=%d l2=%d mem=%zu\n", prop.name,
         prop.multiProcessorCount, clock_khz, prop.l2CacheSize, prop.totalGlobalMem);
  printf("# pre-registered: warmup=%d reps=%d; median over blocks then median over reps\n", kWarmup,
         kReps);
  printf("# pre-registered kill: float and integer MMA share a roofline iff their knees agree "
         "within 25%% and the float plateau is >= 0.80 x the integer plateau (RUNBOOK.md)\n");
  csv_header();

  const int blocks = prop.multiProcessorCount;
  const int threads = 256;
  unsigned long long* d_cyc;
  float* d_out;
  // the cycle counter holds one span per block; the GEMM anchor launches more
  // blocks than there are SMs, so the buffer is sized for the largest grid used.
  const int cyc_capacity = 4096;
  CUDA_CHECK(cudaMalloc(&d_cyc, (size_t)cyc_capacity * sizeof(unsigned long long)));
  CUDA_CHECK(cudaMalloc(&d_out, 4));

  // ---- 1. memory roof: triad (identical kernel to E1) --------------------
  {
    const long long n4 = 4L * 1024 * 1024;  // 64 MiB per array
    float4 *a, *b, *c;
    CUDA_CHECK(cudaMalloc(&a, (size_t)n4 * sizeof(float4)));
    CUDA_CHECK(cudaMalloc(&b, (size_t)n4 * sizeof(float4)));
    CUDA_CHECK(cudaMalloc(&c, (size_t)n4 * sizeof(float4)));
    CUDA_CHECK(cudaMemset(a, 0x3f, (size_t)n4 * sizeof(float4)));
    CUDA_CHECK(cudaMemset(b, 0x3f, (size_t)n4 * sizeof(float4)));
    std::vector<Rep> reps;
    measure(kReps, kWarmup, d_cyc, blocks,
            [&](int) { triad_f32<<<blocks, threads>>>(a, b, c, 1.5f, n4); }, reps);
    const double bytes = (double)n4 * 48.0;
    const double flops = (double)n4 * 8.0;
    emit("triad_f32", 0, flops / bytes, bytes, flops, reps, "MEMORY ROOF; 64 MiB per array");
    cudaFree(a); cudaFree(b); cudaFree(c);
  }

  // ---- 2. float streaming accumulation ----------------------------------
  {
    const long long n = 16L * 1024 * 1024;  // 64 MiB of float
    float* x;
    CUDA_CHECK(cudaMalloc(&x, (size_t)n * 4));
    CUDA_CHECK(cudaMemset(x, 0x3f, (size_t)n * 4));
    std::vector<Rep> reps;
    measure(kReps, kWarmup, d_cyc, blocks,
            [&](int) { float_stream_accum<<<blocks, threads>>>(x, d_out, n); }, reps);
    const double bytes = (double)n * 4.0;
    const double flops = (double)n;
    emit("float_stream_accum", 0, flops / bytes, bytes, flops, reps, "float non-tensor path");
    cudaFree(x);
  }

  // ---- 3. compute roof: register-resident FP16 MMA ------------------------
  {
    const int iters = 2000;
    std::vector<Rep> reps;
    measure(kReps, kWarmup, d_cyc, blocks,
            [&](int) { mma_peak_f16<<<blocks, threads>>>(d_out, d_cyc, iters); }, reps);
    const double flops = (double)blocks * (threads / 32) * iters * 8.0 * 4096.0;
    emit("mma_peak_f16", 1, 1e12, 0.0, flops, reps,
         "COMPUTE ROOF; SYNTHETIC; register resident; intensity treated as infinite");
  }

  // ---- 4. intensity sweep (same intensity ladder as E1) ------------------
  {
    const long long stream_words = 64L * 1024 * 1024;  // 256 MiB
    float* d_stream;
    CUDA_CHECK(cudaMalloc(&d_stream, (size_t)stream_words * 4));
    CUDA_CHECK(cudaMemset(d_stream, 0x3f, (size_t)stream_words * 4));
    const int iters = 1024, chunk_words = 512;  // 2 KiB per iteration per block
    const int Rs[] = {1, 2, 4, 8, 16, 32, 64, 128};
    for (size_t i = 0; i < sizeof(Rs) / sizeof(Rs[0]); i++)
      run_mix_case(Rs[i], d_cyc, d_out, d_stream, blocks, threads, iters, chunk_words);
    cudaFree(d_stream);
  }

  // ---- 5. real workload anchor: FP16 GEMM -------------------------------
  {
    const int bad = gemm_selfcheck();
    printf("# GEMM_SELFCHECK=%s (mismatches=%d, tolerance check vs double reference)\n",
           bad == 0 ? "PASS" : "FAIL", bad);
    const int M = 1024, N = 1024, K = 1024;
    uint16_t *A, *Bt;
    float* C;
    CUDA_CHECK(cudaMalloc(&A, (size_t)M * K * 2));
    CUDA_CHECK(cudaMalloc(&Bt, (size_t)N * K * 2));
    CUDA_CHECK(cudaMalloc(&C, (size_t)M * N * 4));
    CUDA_CHECK(cudaMemset(A, 0x30, (size_t)M * K * 2));
    CUDA_CHECK(cudaMemset(Bt, 0x30, (size_t)N * K * 2));
    const int wpb = threads / 32;
    const int tiles = (M / 16) * (N / 8);
    const int gblocks = tiles / wpb;
    std::vector<Rep> reps;
    measure(kReps, kWarmup, d_cyc, gblocks,
            [&](int) { gemm_f16_s8<<<gblocks, threads>>>(A, Bt, C, M, N, K); }, reps);
    const double tiles_n = (double)(N / 8), tiles_m = (double)(M / 16);
    const double bytes = tiles_n * M * K * 2.0 + tiles_m * N * K * 2.0 + (double)M * N * 4.0;
    const double flops = 2.0 * M * N * K;
    emit("gemm_f16_s8", 0, flops / bytes, bytes, flops, reps,
         "REAL workload; bytes analytic (L2 may absorb re-reads)");
    cudaFree(A); cudaFree(Bt); cudaFree(C);
  }

  printf("# E2 done\n");
  return 0;
}
