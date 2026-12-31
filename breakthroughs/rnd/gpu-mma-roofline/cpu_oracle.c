// cpu_oracle.c -- CPU reference for E3 (integer island) and E4 (float control).
//
// Independent of CUDA: pure C11, no dependencies. It re-derives the SAME
// inputs from the SAME seeds as the GPU programs and computes the SAME
// results under the SAME documented order, so the two can be compared
// byte for byte.
//
// Build:  gcc -O2 -std=c11 -o cpu_oracle cpu_oracle.c
// Run:    ./cpu_oracle
//
// SPDX-License-Identifier: MIT
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define KSEED        0x5EED0000C0FFEE01ULL
#define KMMA_SEED_I  0x5EED0000C0FFEE02ULL
#define KMMA_SEED_F  0x5EED0000C0FFEE03ULL
#define N            (1 << 20)
#define NT           256
#define NW           (NT / 32)

static uint64_t splitmix64(uint64_t* s) {
  uint64_t z = (*s += 0x9E3779B97F4A7C15ULL);
  z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
  z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
  return z ^ (z >> 31);
}

static uint64_t fnv1a64(const void* data, size_t n) {
  const uint8_t* p = (const uint8_t*)data;
  uint64_t h = 0xcbf29ce484222325ULL;
  for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 0x100000001b3ULL; }
  return h;
}

/* same element functions as roofline_common.h */
static int32_t gen_int_elem(uint64_t r) { return (int32_t)((r >> 48) % 1001ULL) - 500; }
static float gen_float_elem(uint64_t r) {
  uint32_t tag = (uint32_t)(r >> 60);
  float m = (float)((r >> 8) & 0xFFFu) * (1.0f / 4096.0f);
  if (tag & 1u) return (tag & 2u) ? (1.0f + m) : -(1.0f + m);
  float t = m * (1.0f / 1048576.0f);
  return (tag & 2u) ? t : -t;
}

/* ---- the documented reduction order, emulated exactly ----
   per-thread: ascending index, stride NT;
   per-warp:   XOR butterfly over offsets 16,8,4,2,1;
   across warps: ascending warp index.                                   */
static int32_t reduce_int_fixed(const int32_t* x, int n) {
  int32_t warp_tot[NW];
  for (int w = 0; w < NW; w++) {
    int32_t v[32];
    for (int l = 0; l < 32; l++) {
      int32_t s = 0;
      for (int i = w * 32 + l; i < n; i += NT) s += x[i];
      v[l] = s;
    }
    for (int off = 16; off > 0; off >>= 1) {
      int32_t nv[32];
      for (int l = 0; l < 32; l++) nv[l] = v[l] + v[l ^ off];
      memcpy(v, nv, sizeof(v));
    }
    warp_tot[w] = v[0];
  }
  int32_t s = 0;
  for (int w = 0; w < NW; w++) s += warp_tot[w];
  return s;
}

static float reduce_float_fixed(const float* x, int n) {
  float warp_tot[NW];
  for (int w = 0; w < NW; w++) {
    float v[32];
    for (int l = 0; l < 32; l++) {
      float s = 0.f;
      for (int i = w * 32 + l; i < n; i += NT) s = s + x[i];
      v[l] = s;
    }
    for (int off = 16; off > 0; off >>= 1) {
      float nv[32];
      for (int l = 0; l < 32; l++) nv[l] = v[l] + v[l ^ off];
      memcpy(v, nv, sizeof(v));
    }
    warp_tot[w] = v[0];
  }
  float s = 0.f;
  for (int w = 0; w < NW; w++) s = s + warp_tot[w];
  return s;
}

/* order-varying variant: thread t owns a CONTIGUOUS chunk */
static float reduce_float_chunked(const float* x, int n) {
  long long chunk = (n + NT - 1) / NT;
  float warp_tot[NW];
  for (int w = 0; w < NW; w++) {
    float v[32];
    for (int l = 0; l < 32; l++) {
      int t = w * 32 + l;
      long long begin = (long long)t * chunk;
      long long end = begin + chunk;
      if (end > n) end = n;
      float s = 0.f;
      for (long long i = begin; i < end; i++) s = s + x[i];
      v[l] = s;
    }
    for (int off = 16; off > 0; off >>= 1) {
      float nv[32];
      for (int l = 0; l < 32; l++) nv[l] = v[l] + v[l ^ off];
      memcpy(v, nv, sizeof(v));
    }
    warp_tot[w] = v[0];
  }
  float s = 0.f;
  for (int w = 0; w < NW; w++) s = s + warp_tot[w];
  return s;
}

/* float -> IEEE half bits (round to nearest even), host side */
static uint16_t f2h(float f) {
  uint32_t x;
  memcpy(&x, &f, 4);
  uint32_t sign = (x >> 16) & 0x8000u;
  int32_t exp = (int32_t)((x >> 23) & 0xFF) - 127 + 15;
  uint32_t man = x & 0x7FFFFFu;
  if (((x >> 23) & 0xFF) == 0xFF) return (uint16_t)(sign | 0x7C00u | (man ? 0x200u : 0u));
  if (exp >= 0x1F) return (uint16_t)(sign | 0x7C00u);
  if (exp <= 0) {
    if (exp < -10) return (uint16_t)sign;
    man |= 0x800000u;
    uint32_t shift = (uint32_t)(14 - exp);
    uint32_t r = man >> shift;
    uint32_t rem = man & ((1u << shift) - 1u);
    uint32_t half = 1u << (shift - 1);
    if (rem > half || (rem == half && (r & 1u))) r++;
    return (uint16_t)(sign | r);
  }
  uint16_t out = (uint16_t)(sign | ((uint32_t)exp << 10) | (man >> 13));
  uint32_t rem = man & 0x1FFFu;
  if (rem > 0x1000u || (rem == 0x1000u && (out & 1u))) out++;
  return out;
}
static float h2f(uint16_t h) {
  uint32_t sign = (uint32_t)(h & 0x8000u) << 16;
  uint32_t exp = (h >> 10) & 0x1Fu;
  uint32_t man = h & 0x3FFu;
  uint32_t bits;
  if (exp == 0) {
    if (man == 0) { bits = sign; }
    else {
      int e = -1;
      uint32_t m = man;
      do { e++; m <<= 1; } while (!(m & 0x400u));
      m &= 0x3FFu;
      bits = sign | ((uint32_t)(127 - 15 - e) << 23) | (m << 13);
    }
  } else if (exp == 0x1F) {
    bits = sign | 0x7F800000u | (man << 13);
  } else {
    bits = sign | ((exp - 15 + 127) << 23) | (man << 13);
  }
  float f;
  memcpy(&f, &bits, 4);
  return f;
}

int main(void) {
  /* ---- integer arm ---- */
  int32_t* xi = (int32_t*)malloc(sizeof(int32_t) * N);
  float* xf = (float*)malloc(sizeof(float) * N);
  uint64_t s = KSEED;
  for (int i = 0; i < N; i++) xi[i] = gen_int_elem(splitmix64(&s));
  s = KSEED;
  for (int i = 0; i < N; i++) xf[i] = gen_float_elem(splitmix64(&s));

  printf("ORACLE_INT_DIGEST=%016llx\n", (unsigned long long)fnv1a64(xi, sizeof(int32_t) * N));
  printf("ORACLE_FLOAT_DIGEST=%016llx\n", (unsigned long long)fnv1a64(xf, sizeof(float) * N));

  int32_t isum = reduce_int_fixed(xi, N);
  uint32_t ibits;
  memcpy(&ibits, &isum, 4);
  printf("ORACLE_INT_FIXED=%08x\n", ibits);
  printf("ORACLE_INT_FIXED_I64=%lld\n", (long long)isum);

  float fsum = reduce_float_fixed(xf, N);
  float csum = reduce_float_chunked(xf, N);
  uint32_t fbits, cbits;
  memcpy(&fbits, &fsum, 4);
  memcpy(&cbits, &csum, 4);
  double ref = 0.0;
  for (int i = 0; i < N; i++) ref += (double)xf[i];
  double scale = fabs(ref) > 0.0 ? fabs(ref) : 1.0;
  printf("ORACLE_FLOAT_FIXED=%08x\n", fbits);
  printf("ORACLE_FLOAT_CHUNKED=%08x\n", cbits);
  printf("ORACLE_FLOAT_ORDER_BITS_DIFFER=%d\n", fbits == cbits ? 0 : 1);
  printf("ORACLE_FLOAT_RELERR_FIXED=%.6g\n", fabs((double)fsum - ref) / scale);
  printf("ORACLE_FLOAT_RELERR_CHUNKED=%.6g\n", fabs((double)csum - ref) / scale);
  printf("ORACLE_FLOAT_REF=%.17g\n", ref);

  /* ---- int MMA arm: 16x32 by 32x8, s32 accumulator ---- */
  {
    int8_t A[16 * 32], B[32 * 8];
    uint64_t m = KMMA_SEED_I;
    for (int i = 0; i < 16 * 32; i++) A[i] = (int8_t)(int)((splitmix64(&m) % 21) - 10);
    for (int i = 0; i < 32 * 8; i++) B[i] = (int8_t)(int)((splitmix64(&m) % 21) - 10);
    int32_t C[16 * 8];
    for (int r = 0; r < 16; r++)
      for (int cc = 0; cc < 8; cc++) {
        int32_t acc = 0;
        for (int k = 0; k < 32; k++)
          acc += (int32_t)A[r * 32 + k] * (int32_t)B[k * 8 + cc];
        C[r * 8 + cc] = acc;
      }
    printf("ORACLE_MMA_INT_A_DIGEST=%016llx\n", (unsigned long long)fnv1a64(A, sizeof(A)));
    printf("ORACLE_MMA_INT_B_DIGEST=%016llx\n", (unsigned long long)fnv1a64(B, sizeof(B)));
    printf("ORACLE_MMA_INT_REF_DIGEST=%016llx\n",
           (unsigned long long)fnv1a64(C, sizeof(C)));
  }

  /* ---- float MMA arm: 16x16 by 16x8, f32 accumulate, double reference ---- */
  {
    uint16_t A[16 * 16], B[16 * 8];
    uint64_t m = KMMA_SEED_F;
    for (int i = 0; i < 16 * 16; i++) {
      float v = (float)((int)(splitmix64(&m) % 41) - 20) * 0.03125f;
      A[i] = f2h(v);
    }
    for (int i = 0; i < 16 * 8; i++) {
      float v = (float)((int)(splitmix64(&m) % 41) - 20) * 0.03125f;
      B[i] = f2h(v);
    }
    double C[16 * 8];
    for (int r = 0; r < 16; r++)
      for (int cc = 0; cc < 8; cc++) {
        double acc = 0.0;
        for (int k = 0; k < 16; k++)
          acc += (double)h2f(A[r * 16 + k]) * (double)h2f(B[k * 8 + cc]);
        C[r * 8 + cc] = acc;
      }
    printf("ORACLE_MMA_FLOAT_A_DIGEST=%016llx\n", (unsigned long long)fnv1a64(A, sizeof(A)));
    printf("ORACLE_MMA_FLOAT_B_DIGEST=%016llx\n", (unsigned long long)fnv1a64(B, sizeof(B)));
    printf("ORACLE_MMA_FLOAT_REF_DIGEST=%016llx\n",
           (unsigned long long)fnv1a64(C, sizeof(C)));
  }

  free(xi);
  free(xf);
  return 0;
}
