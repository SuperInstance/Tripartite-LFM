/* Independent C oracle for the life-arithmetic replay. Reads the corpora
 * written by the Rust oracle and writes cpu_l*.bin. No CUDA. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "life_sha.h"

static const int32_t MANTISSA[64] = {
    0, 1, 3, 4, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29,
    30, 31, 32, 34, 35, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 47, 48, 49, 50, 51, 52,
    52, 53, 54, 55, 56, 56, 57, 58, 59, 60, 60, 61, 62, 63, 63};

static const uint32_t COUNT_CAP = 0xFFFFFFFFu / 4u;
static const int32_t WEIGHT_GAIN = 8;
static const int32_t WEIGHT_MAX = 65535;

static void die(const char* m) {
  fprintf(stderr, "cpu_oracle: %s\n", m);
  exit(2);
}

static uint8_t* read_all(const char* path, size_t* n) {
  FILE* f = fopen(path, "rb");
  if (!f) die(path);
  fseek(f, 0, SEEK_END);
  long sz = ftell(f);
  fseek(f, 0, SEEK_SET);
  uint8_t* buf = (uint8_t*)malloc((size_t)sz);
  if (!buf || fread(buf, 1, (size_t)sz, f) != (size_t)sz) die("read");
  fclose(f);
  *n = (size_t)sz;
  return buf;
}

static void write_all(const char* path, const void* p, size_t n) {
  FILE* f = fopen(path, "wb");
  if (!f || fwrite(p, 1, n, f) != n) die("write");
  fclose(f);
}

static int32_t log2_fp_u32(uint32_t n) {
  if (n == 0) return 0;
  int e = 31 - __builtin_clz(n);
  uint32_t m = (e >= 6) ? ((n >> (e - 6)) & 63u) : ((n << (6 - e)) & 63u);
  return e * 64 + MANTISSA[m];
}

static int32_t log2_fp_u64(uint64_t n) {
  if (n == 0) return 0;
  int e = 63 - __builtin_clzll(n);
  uint32_t m = (e >= 6) ? (uint32_t)((n >> (e - 6)) & 63ull) : (uint32_t)((n << (6 - e)) & 63ull);
  return e * 64 + MANTISSA[m];
}

static int32_t clamp_weight(int32_t w) {
  if (w > WEIGHT_MAX) return WEIGHT_MAX;
  if (w < -WEIGHT_MAX) return -WEIGHT_MAX;
  return w;
}

static int32_t bit_weight(uint32_t pos, uint32_t neg) {
  uint32_t p = pos < COUNT_CAP ? pos : COUNT_CAP;
  uint32_t n = neg < COUNT_CAP ? neg : COUNT_CAP;
  int32_t raw = log2_fp_u32(p + 1) - log2_fp_u32(n + 1);
  return clamp_weight(raw * WEIGHT_GAIN);
}

static int64_t div_euclid_16(int64_t a) {
  int64_t q = a / 16;
  int64_t r = a % 16;
  if (r < 0) q -= 1;
  return q;
}

static uint64_t splitmix_next(uint64_t* state) {
  *state += 0x9E3779B97F4A7C15ULL;
  uint64_t z = *state;
  z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
  z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
  return z ^ (z >> 31);
}

static uint64_t sat_mul(uint64_t a, uint64_t b) {
  if (a != 0 && b > UINT64_MAX / a) return UINT64_MAX;
  return a * b;
}

static char* join(const char* dir, const char* name, char* buf) {
  snprintf(buf, 512, "%s/%s", dir, name);
  return buf;
}

int main(int argc, char** argv) {
  if (argc != 2) die("usage: cpu_oracle DIR");
  const char* dir = argv[1];
  char p[512], q[512];

  size_t n = 0;
  uint8_t* raw = read_all(join(dir, "l1_in.bin", p), &n);
  size_t l1n = n / 4;
  int32_t* l1 = (int32_t*)malloc(l1n * 4);
  for (size_t i = 0; i < l1n; i++) {
    uint32_t v;
    memcpy(&v, raw + i * 4, 4);
    l1[i] = log2_fp_u32(v);
  }
  write_all(join(dir, "cpu_l1.bin", q), l1, l1n * 4);
  free(raw);
  free(l1);

  raw = read_all(join(dir, "l2_in.bin", p), &n);
  size_t l2n = n / 8;
  int32_t* l2 = (int32_t*)malloc(l2n * 4);
  for (size_t i = 0; i < l2n; i++) {
    uint64_t v;
    memcpy(&v, raw + i * 8, 8);
    l2[i] = log2_fp_u64(v);
  }
  write_all(join(dir, "cpu_l2.bin", q), l2, l2n * 4);
  free(raw);
  free(l2);

  raw = read_all(join(dir, "l3_in.bin", p), &n);
  size_t l3n = n / 8;
  int32_t* l3 = (int32_t*)malloc(l3n * 4);
  for (size_t i = 0; i < l3n; i++) {
    uint32_t pos, neg;
    memcpy(&pos, raw + i * 8, 4);
    memcpy(&neg, raw + i * 8 + 4, 4);
    l3[i] = bit_weight(pos, neg);
  }
  write_all(join(dir, "cpu_l3.bin", q), l3, l3n * 4);
  free(raw);
  free(l3);

  raw = read_all(join(dir, "l4_life_w.bin", p), &n);
  size_t wn = n / 4;
  int64_t life_sum = 0;
  for (size_t i = 0; i < wn; i++) {
    int32_t w;
    memcpy(&w, raw + i * 4, 4);
    life_sum += (int64_t)w;
  }
  free(raw);
  raw = read_all(join(dir, "l4_synth_w.bin", p), &n);
  size_t sn = n / 4;
  int64_t synth_sum = 0;
  for (size_t i = 0; i < sn; i++) {
    int32_t w;
    memcpy(&w, raw + i * 4, 4);
    synth_sum += (int64_t)w;
  }
  free(raw);
  int64_t l4[4] = {life_sum, div_euclid_16(life_sum), synth_sum, div_euclid_16(synth_sum)};
  write_all(join(dir, "cpu_l4.bin", q), l4, sizeof l4);

  uint64_t st = 1;
  uint64_t draws[4096];
  for (int i = 0; i < 4096; i++) draws[i] = splitmix_next(&st);
  write_all(join(dir, "cpu_l5_draws.bin", q), draws, sizeof draws);

  size_t dn = 0;
  uint8_t* world = read_all(join(dir, "world_digest.bin", p), &dn);
  if (dn != 32) die("world digest");
  uint64_t world_word;
  memcpy(&world_word, world, 8);
  uint8_t* salts = (uint8_t*)malloc(1280 * 32);
  for (uint32_t step = 0; step < 1280; step++) {
    uint64_t seed = 1ull ^ world_word ^ ((uint64_t)(step + 1) * 0x9E3779B97F4A7C15ULL);
    uint64_t s = seed;
    for (int c = 0; c < 4; c++) {
      uint64_t v = splitmix_next(&s);
      memcpy(salts + step * 32 + c * 8, &v, 8);
    }
  }
  write_all(join(dir, "cpu_l5_salts.bin", q), salts, 1280 * 32);
  free(salts);
  free(world);

  raw = read_all(join(dir, "l6_in.bin", p), &n);
  size_t base_n = 0;
  uint8_t* base = read_all(join(dir, "l6_base.bin", p), &base_n);
  uint32_t gp, gn;
  memcpy(&gp, base, 4);
  memcpy(&gn, base + 4, 4);
  free(base);
  size_t l6n = n / 8;
  int64_t* l6 = (int64_t*)malloc(l6n * 8);
  for (size_t i = 0; i < l6n; i++) {
    uint32_t pos, neg;
    memcpy(&pos, raw + i * 8, 4);
    memcpy(&neg, raw + i * 8 + 4, 4);
    uint64_t pp = (uint64_t)pos + 1;
    uint64_t nn = (uint64_t)neg + 1;
    uint64_t s = pp + nn;
    uint64_t g = (uint64_t)gp + (uint64_t)gn;
    uint64_t pg = sat_mul(pp, g);
    uint64_t sgp = sat_mul(s, (uint64_t)gp);
    uint64_t ng = sat_mul(nn, g);
    uint64_t sgn = sat_mul(s, (uint64_t)gn);
    int64_t tp = (int64_t)log2_fp_u64(pg) - (int64_t)log2_fp_u64(sgp);
    int64_t tn = (int64_t)log2_fp_u64(ng) - (int64_t)log2_fp_u64(sgn);
    l6[i] = (int64_t)pp * tp + (int64_t)nn * tn;
  }
  write_all(join(dir, "cpu_l6.bin", q), l6, l6n * 8);
  free(raw);
  free(l6);

  uint8_t dig[32];
  life_sha256((const uint8_t*)"abc", 3, dig);
  write_all(join(dir, "cpu_l7_abc.bin", q), dig, 32);
  size_t cn = 0;
  uint8_t* chain = read_all(join(dir, "life-chain.bin", p), &cn);
  life_sha256(chain, (uint32_t)cn, dig);
  write_all(join(dir, "cpu_l7_chain.bin", q), dig, 32);
  free(chain);

  printf("cpu oracle wrote outputs under %s\n", dir);
  return 0;
}
