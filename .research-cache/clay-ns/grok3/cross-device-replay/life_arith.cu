/* GPU integer replay of the first-life arithmetic primitives.
 * Pre-registered in PRE-REGISTRATION.md. 100 launches per arm.
 * Kill: any launch differs from launch 1, or launch 1 differs from the CPU oracle. */
#include <cuda_runtime.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "life_sha.h"

#define CUDA_CHECK(call)                                                                      \
  do {                                                                                        \
    cudaError_t e_ = (call);                                                                  \
    if (e_ != cudaSuccess) {                                                                  \
      fprintf(stderr, "CUDA_ERROR %s at %s:%d\n", cudaGetErrorString(e_), __FILE__, __LINE__); \
      exit(2);                                                                                \
    }                                                                                         \
  } while (0)

static const int kLaunches = 100;

__constant__ int32_t d_mantissa[64] = {
    0, 1, 3, 4, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29,
    30, 31, 32, 34, 35, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 47, 48, 49, 50, 51, 52,
    52, 53, 54, 55, 56, 56, 57, 58, 59, 60, 60, 61, 62, 63, 63};

__device__ int32_t log2_fp_u32(uint32_t n) {
  if (n == 0) return 0;
  int e = 31 - __clz(n);
  uint32_t m = (e >= 6) ? ((n >> (e - 6)) & 63u) : ((n << (6 - e)) & 63u);
  return e * 64 + d_mantissa[m];
}

__device__ int32_t log2_fp_u64(uint64_t n) {
  if (n == 0) return 0;
  int e = 63 - __clzll(n);
  uint32_t m = (e >= 6) ? (uint32_t)((n >> (e - 6)) & 63ull) : (uint32_t)((n << (6 - e)) & 63ull);
  return e * 64 + d_mantissa[m];
}

__device__ uint64_t splitmix_next(uint64_t* state) {
  *state += 0x9E3779B97F4A7C15ULL;
  uint64_t z = *state;
  z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
  z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
  return z ^ (z >> 31);
}

__global__ void k_l1(const uint32_t* in, int32_t* out, int n) {
  int i = blockIdx.x * blockDim.x + threadIdx.x;
  if (i < n) out[i] = log2_fp_u32(in[i]);
}

__global__ void k_l2(const uint64_t* in, int32_t* out, int n) {
  int i = blockIdx.x * blockDim.x + threadIdx.x;
  if (i < n) out[i] = log2_fp_u64(in[i]);
}

__global__ void k_l3(const uint32_t* pairs, int32_t* out, int n) {
  int i = blockIdx.x * blockDim.x + threadIdx.x;
  if (i >= n) return;
  uint32_t pos = pairs[i * 2];
  uint32_t neg = pairs[i * 2 + 1];
  const uint32_t cap = 0xFFFFFFFFu / 4u;
  if (pos > cap) pos = cap;
  if (neg > cap) neg = cap;
  int32_t raw = log2_fp_u32(pos + 1) - log2_fp_u32(neg + 1);
  int32_t w = raw * 8;
  if (w > 65535) w = 65535;
  if (w < -65535) w = -65535;
  out[i] = w;
}

__global__ void k_sum_i32(const int32_t* w, int n, int64_t* out) {
  if (threadIdx.x != 0 || blockIdx.x != 0) return;
  int64_t s = 0;
  for (int i = 0; i < n; i++) s += (int64_t)w[i];
  int64_t q = s / 16;
  int64_t r = s % 16;
  if (r < 0) q -= 1;
  out[0] = s;
  out[1] = q;
}

__global__ void k_l5_draws(uint64_t* out) {
  if (threadIdx.x != 0 || blockIdx.x != 0) return;
  uint64_t st = 1;
  for (int i = 0; i < 4096; i++) out[i] = splitmix_next(&st);
}

__global__ void k_l5_salts(uint64_t world_word, uint8_t* out) {
  int step = blockIdx.x * blockDim.x + threadIdx.x;
  if (step >= 1280) return;
  uint64_t st = 1ull ^ world_word ^ ((uint64_t)(step + 1) * 0x9E3779B97F4A7C15ULL);
  for (int c = 0; c < 4; c++) {
    uint64_t v = splitmix_next(&st);
    memcpy(out + step * 32 + c * 8, &v, 8);
  }
}

__device__ uint64_t sat_mul(uint64_t a, uint64_t b) {
  if (a != 0 && b > UINT64_MAX / a) return UINT64_MAX;
  return a * b;
}

__global__ void k_l6(const uint32_t* pairs, int n, uint32_t gp, uint32_t gn, int64_t* out) {
  int i = blockIdx.x * blockDim.x + threadIdx.x;
  if (i >= n) return;
  uint64_t pp = (uint64_t)pairs[i * 2] + 1;
  uint64_t nn = (uint64_t)pairs[i * 2 + 1] + 1;
  uint64_t s = pp + nn;
  uint64_t g = (uint64_t)gp + (uint64_t)gn;
  int64_t tp = (int64_t)log2_fp_u64(sat_mul(pp, g)) - (int64_t)log2_fp_u64(sat_mul(s, (uint64_t)gp));
  int64_t tn = (int64_t)log2_fp_u64(sat_mul(nn, g)) - (int64_t)log2_fp_u64(sat_mul(s, (uint64_t)gn));
  out[i] = (int64_t)pp * tp + (int64_t)nn * tn;
}

__global__ void k_sha(const uint8_t* data, uint32_t len, uint8_t* out) {
  if (threadIdx.x == 0 && blockIdx.x == 0) life_sha256(data, len, out);
}

__global__ void k_f32_sum(const float* x, int n, int reverse, float* out) {
  if (threadIdx.x != 0 || blockIdx.x != 0) return;
  float s = 0.f;
  if (!reverse) {
    for (int i = 0; i < n; i++) s += x[i];
  } else {
    for (int i = n - 1; i >= 0; i--) s += x[i];
  }
  out[0] = s;
}

static uint8_t* read_all(const char* path, size_t* n) {
  FILE* f = fopen(path, "rb");
  if (!f) {
    fprintf(stderr, "missing %s\n", path);
    exit(2);
  }
  fseek(f, 0, SEEK_END);
  long sz = ftell(f);
  fseek(f, 0, SEEK_SET);
  uint8_t* buf = (uint8_t*)malloc((size_t)sz);
  if (!buf || fread(buf, 1, (size_t)sz, f) != (size_t)sz) exit(2);
  fclose(f);
  *n = (size_t)sz;
  return buf;
}

static void write_all(const char* path, const void* p, size_t n) {
  FILE* f = fopen(path, "wb");
  if (!f || fwrite(p, 1, n, f) != n) exit(2);
  fclose(f);
}

static char* join(const char* dir, const char* name, char* buf) {
  snprintf(buf, 512, "%s/%s", dir, name);
  return buf;
}

static int diverged(const void* a, const void* b, size_t n) { return memcmp(a, b, n) != 0; }

int main(int argc, char** argv) {
  if (argc != 2) {
    fprintf(stderr, "usage: life_arith DIR\n");
    return 2;
  }
  const char* dir = argv[1];
  char p[512], q[512];
  int dev = 0;
  CUDA_CHECK(cudaSetDevice(dev));
  cudaDeviceProp prop;
  CUDA_CHECK(cudaGetDeviceProperties(&prop, dev));
  printf("# life-arith GPU replay device=%s launches=%d\n", prop.name, kLaunches);

  /* L1 */
  size_t n = 0;
  uint8_t* raw = read_all(join(dir, "l1_in.bin", p), &n);
  int l1n = (int)(n / 4);
  uint32_t* d_in;
  int32_t* d_out;
  CUDA_CHECK(cudaMalloc(&d_in, n));
  CUDA_CHECK(cudaMalloc(&d_out, (size_t)l1n * 4));
  CUDA_CHECK(cudaMemcpy(d_in, raw, n, cudaMemcpyHostToDevice));
  int32_t* first = (int32_t*)malloc((size_t)l1n * 4);
  int32_t* cur = (int32_t*)malloc((size_t)l1n * 4);
  int div = 0;
  int threads = 256;
  int blocks = (l1n + threads - 1) / threads;
  for (int L = 0; L < kLaunches; L++) {
    k_l1<<<blocks, threads>>>(d_in, d_out, l1n);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(cur, d_out, (size_t)l1n * 4, cudaMemcpyDeviceToHost));
    if (L == 0) memcpy(first, cur, (size_t)l1n * 4);
    else if (diverged(first, cur, (size_t)l1n * 4)) div++;
  }
  write_all(join(dir, "gpu_l1.bin", q), first, (size_t)l1n * 4);
  printf("L1_LAUNCHES=%d\nL1_DIVERGENT=%d\nL1_COUNT=%d\n", kLaunches, div, l1n);
  free(raw);
  free(first);
  free(cur);
  cudaFree(d_in);
  cudaFree(d_out);

  /* L2 */
  raw = read_all(join(dir, "l2_in.bin", p), &n);
  int l2n = (int)(n / 8);
  uint64_t* d_in2;
  CUDA_CHECK(cudaMalloc(&d_in2, n));
  CUDA_CHECK(cudaMalloc(&d_out, (size_t)l2n * 4));
  CUDA_CHECK(cudaMemcpy(d_in2, raw, n, cudaMemcpyHostToDevice));
  first = (int32_t*)malloc((size_t)l2n * 4);
  cur = (int32_t*)malloc((size_t)l2n * 4);
  div = 0;
  blocks = (l2n + threads - 1) / threads;
  for (int L = 0; L < kLaunches; L++) {
    k_l2<<<blocks, threads>>>(d_in2, d_out, l2n);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(cur, d_out, (size_t)l2n * 4, cudaMemcpyDeviceToHost));
    if (L == 0) memcpy(first, cur, (size_t)l2n * 4);
    else if (diverged(first, cur, (size_t)l2n * 4)) div++;
  }
  write_all(join(dir, "gpu_l2.bin", q), first, (size_t)l2n * 4);
  printf("L2_LAUNCHES=%d\nL2_DIVERGENT=%d\nL2_COUNT=%d\n", kLaunches, div, l2n);
  free(raw);
  free(first);
  free(cur);
  cudaFree(d_in2);
  cudaFree(d_out);

  /* L3 */
  raw = read_all(join(dir, "l3_in.bin", p), &n);
  int l3n = (int)(n / 8);
  CUDA_CHECK(cudaMalloc(&d_in, n));
  CUDA_CHECK(cudaMalloc(&d_out, (size_t)l3n * 4));
  CUDA_CHECK(cudaMemcpy(d_in, raw, n, cudaMemcpyHostToDevice));
  first = (int32_t*)malloc((size_t)l3n * 4);
  cur = (int32_t*)malloc((size_t)l3n * 4);
  div = 0;
  blocks = (l3n + threads - 1) / threads;
  for (int L = 0; L < kLaunches; L++) {
    k_l3<<<blocks, threads>>>(d_in, d_out, l3n);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(cur, d_out, (size_t)l3n * 4, cudaMemcpyDeviceToHost));
    if (L == 0) memcpy(first, cur, (size_t)l3n * 4);
    else if (diverged(first, cur, (size_t)l3n * 4)) div++;
  }
  write_all(join(dir, "gpu_l3.bin", q), first, (size_t)l3n * 4);
  printf("L3_LAUNCHES=%d\nL3_DIVERGENT=%d\nL3_COUNT=%d\n", kLaunches, div, l3n);
  free(raw);
  free(first);
  free(cur);
  cudaFree(d_in);
  cudaFree(d_out);

  /* L4 life and synth */
  auto run_sum = [&](const char* infile, int64_t* host_first, int* divergent) {
    size_t nn = 0;
    uint8_t* rr = read_all(join(dir, infile, p), &nn);
    int count = (int)(nn / 4);
    int32_t* dw;
    int64_t* dout;
    CUDA_CHECK(cudaMalloc(&dw, nn));
    CUDA_CHECK(cudaMalloc(&dout, 16));
    CUDA_CHECK(cudaMemcpy(dw, rr, nn, cudaMemcpyHostToDevice));
    int64_t cur2[2];
    *divergent = 0;
    for (int L = 0; L < kLaunches; L++) {
      k_sum_i32<<<1, 1>>>(dw, count, dout);
      CUDA_CHECK(cudaDeviceSynchronize());
      CUDA_CHECK(cudaMemcpy(cur2, dout, 16, cudaMemcpyDeviceToHost));
      if (L == 0) {
        host_first[0] = cur2[0];
        host_first[1] = cur2[1];
      } else if (cur2[0] != host_first[0] || cur2[1] != host_first[1]) {
        (*divergent)++;
      }
    }
    free(rr);
    cudaFree(dw);
    cudaFree(dout);
  };
  int64_t life4[2], synth4[2];
  int dlife = 0, dsynth = 0;
  run_sum("l4_life_w.bin", life4, &dlife);
  run_sum("l4_synth_w.bin", synth4, &dsynth);
  int64_t l4[4] = {life4[0], life4[1], synth4[0], synth4[1]};
  write_all(join(dir, "gpu_l4.bin", q), l4, sizeof l4);
  printf("L4_LAUNCHES=%d\nL4_DIVERGENT=%d\n", kLaunches, dlife + dsynth);
  printf("L4_LIFE_SUM=%lld\nL4_LIFE_Q=%lld\nL4_SYNTH_SUM=%lld\nL4_SYNTH_Q=%lld\n",
         (long long)life4[0], (long long)life4[1], (long long)synth4[0], (long long)synth4[1]);

  /* L5 */
  uint64_t* d_draws;
  CUDA_CHECK(cudaMalloc(&d_draws, 4096 * 8));
  uint64_t draws_first[4096], draws_cur[4096];
  div = 0;
  for (int L = 0; L < kLaunches; L++) {
    k_l5_draws<<<1, 1>>>(d_draws);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(draws_cur, d_draws, sizeof draws_cur, cudaMemcpyDeviceToHost));
    if (L == 0) memcpy(draws_first, draws_cur, sizeof draws_cur);
    else if (diverged(draws_first, draws_cur, sizeof draws_cur)) div++;
  }
  write_all(join(dir, "gpu_l5_draws.bin", q), draws_first, sizeof draws_first);
  printf("L5_DRAW_LAUNCHES=%d\nL5_DRAW_DIVERGENT=%d\n", kLaunches, div);

  size_t dn = 0;
  uint8_t* world = read_all(join(dir, "world_digest.bin", p), &dn);
  uint64_t world_word;
  memcpy(&world_word, world, 8);
  free(world);
  uint8_t* d_salts;
  CUDA_CHECK(cudaMalloc(&d_salts, 1280 * 32));
  uint8_t* salts_first = (uint8_t*)malloc(1280 * 32);
  uint8_t* salts_cur = (uint8_t*)malloc(1280 * 32);
  div = 0;
  blocks = (1280 + threads - 1) / threads;
  for (int L = 0; L < kLaunches; L++) {
    k_l5_salts<<<blocks, threads>>>(world_word, d_salts);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(salts_cur, d_salts, 1280 * 32, cudaMemcpyDeviceToHost));
    if (L == 0) memcpy(salts_first, salts_cur, 1280 * 32);
    else if (diverged(salts_first, salts_cur, 1280 * 32)) div++;
  }
  write_all(join(dir, "gpu_l5_salts.bin", q), salts_first, 1280 * 32);
  printf("L5_SALT_LAUNCHES=%d\nL5_SALT_DIVERGENT=%d\n", kLaunches, div);
  free(salts_first);
  free(salts_cur);
  cudaFree(d_draws);
  cudaFree(d_salts);

  /* L6 */
  raw = read_all(join(dir, "l6_in.bin", p), &n);
  int l6n = (int)(n / 8);
  size_t bn = 0;
  uint8_t* base = read_all(join(dir, "l6_base.bin", p), &bn);
  uint32_t gp, gn;
  memcpy(&gp, base, 4);
  memcpy(&gn, base + 4, 4);
  free(base);
  uint32_t* d_pairs;
  int64_t* d_l6;
  CUDA_CHECK(cudaMalloc(&d_pairs, n));
  CUDA_CHECK(cudaMalloc(&d_l6, (size_t)l6n * 8));
  CUDA_CHECK(cudaMemcpy(d_pairs, raw, n, cudaMemcpyHostToDevice));
  int64_t* l6_first = (int64_t*)malloc((size_t)l6n * 8);
  int64_t* l6_cur = (int64_t*)malloc((size_t)l6n * 8);
  div = 0;
  blocks = (l6n + threads - 1) / threads;
  if (blocks < 1) blocks = 1;
  for (int L = 0; L < kLaunches; L++) {
    k_l6<<<blocks, threads>>>(d_pairs, l6n, gp, gn, d_l6);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(l6_cur, d_l6, (size_t)l6n * 8, cudaMemcpyDeviceToHost));
    if (L == 0) memcpy(l6_first, l6_cur, (size_t)l6n * 8);
    else if (diverged(l6_first, l6_cur, (size_t)l6n * 8)) div++;
  }
  write_all(join(dir, "gpu_l6.bin", q), l6_first, (size_t)l6n * 8);
  printf("L6_LAUNCHES=%d\nL6_DIVERGENT=%d\nL6_COUNT=%d\n", kLaunches, div, l6n);
  free(raw);
  free(l6_first);
  free(l6_cur);
  cudaFree(d_pairs);
  cudaFree(d_l6);

  /* L7 */
  auto run_sha = [&](const uint8_t* bytes, uint32_t len, uint8_t out_first[32], int* divergent) {
    uint8_t* d_bytes;
    uint8_t* d_dig;
    CUDA_CHECK(cudaMalloc(&d_bytes, len ? len : 1));
    CUDA_CHECK(cudaMalloc(&d_dig, 32));
    if (len) CUDA_CHECK(cudaMemcpy(d_bytes, bytes, len, cudaMemcpyHostToDevice));
    uint8_t curd[32];
    *divergent = 0;
    for (int L = 0; L < kLaunches; L++) {
      k_sha<<<1, 1>>>(d_bytes, len, d_dig);
      CUDA_CHECK(cudaDeviceSynchronize());
      CUDA_CHECK(cudaMemcpy(curd, d_dig, 32, cudaMemcpyDeviceToHost));
      if (L == 0) memcpy(out_first, curd, 32);
      else if (diverged(out_first, curd, 32)) (*divergent)++;
    }
    cudaFree(d_bytes);
    cudaFree(d_dig);
  };
  uint8_t abc_dig[32], chain_dig[32];
  int dabc = 0, dchain = 0;
  run_sha((const uint8_t*)"abc", 3, abc_dig, &dabc);
  size_t cn = 0;
  uint8_t* chain = read_all(join(dir, "life-chain.bin", p), &cn);
  run_sha(chain, (uint32_t)cn, chain_dig, &dchain);
  write_all(join(dir, "gpu_l7_abc.bin", q), abc_dig, 32);
  write_all(join(dir, "gpu_l7_chain.bin", q), chain_dig, 32);
  printf("L7_LAUNCHES=%d\nL7_DIVERGENT=%d\nL7_CHAIN_BYTES=%zu\n", kLaunches, dabc + dchain, cn);
  printf("L7_CHAIN_SHA=");
  for (int i = 0; i < 32; i++) printf("%02x", chain_dig[i]);
  printf("\n");
  free(chain);

  /* F1 float control */
  float* hx = (float*)malloc(4096 * sizeof(float));
  uint64_t st = 1;
  for (int i = 0; i < 4096; i++) {
    st += 0x9E3779B97F4A7C15ULL;
    uint64_t z = st;
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    z ^= (z >> 31);
    int32_t v = (int32_t)(z >> 40);
    hx[i] = (float)v / 1024.0f;
  }
  float* dx;
  float* ds;
  CUDA_CHECK(cudaMalloc(&dx, 4096 * sizeof(float)));
  CUDA_CHECK(cudaMalloc(&ds, sizeof(float)));
  CUDA_CHECK(cudaMemcpy(dx, hx, 4096 * sizeof(float), cudaMemcpyHostToDevice));
  float fwd0 = 0, rev0 = 0, fwd, rev;
  int dfwd = 0, drev = 0;
  for (int L = 0; L < kLaunches; L++) {
    k_f32_sum<<<1, 1>>>(dx, 4096, 0, ds);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(&fwd, ds, 4, cudaMemcpyDeviceToHost));
    k_f32_sum<<<1, 1>>>(dx, 4096, 1, ds);
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(&rev, ds, 4, cudaMemcpyDeviceToHost));
    if (L == 0) {
      fwd0 = fwd;
      rev0 = rev;
    } else {
      if (memcmp(&fwd, &fwd0, 4) != 0) dfwd++;
      if (memcmp(&rev, &rev0, 4) != 0) drev++;
    }
  }
  uint32_t fwd_bits, rev_bits;
  memcpy(&fwd_bits, &fwd0, 4);
  memcpy(&rev_bits, &rev0, 4);
  printf("F1_LAUNCHES=%d\nF1_FWD_DIVERGENT=%d\nF1_REV_DIVERGENT=%d\n", kLaunches, dfwd, drev);
  printf("F1_FWD_BITS=%08x\nF1_REV_BITS=%08x\nF1_ORDER_DIFFERS=%d\n", fwd_bits, rev_bits,
         fwd_bits != rev_bits);
  free(hx);
  cudaFree(dx);
  cudaFree(ds);
  printf("# life-arith done\n");
  return 0;
}
