/* Sequential integer replay of first-life minds.
 * Host and device share this header. No floating point.
 * Ported from dianoia-core 0.2.0, dianoia-worlds 0.2.0 bandit and grid,
 * first-life 0.1.1, receipt-ledger 0.1.0, plato-room-core Canonical.
 * Bandit terminal_is_outcome is false. Grid terminal_is_outcome is true,
 * so a nonzero grid terminal calls apply_terminal.
 * Iteration order is source order. The integer island does not license reordering. */
#pragma once
#include <stdint.h>
#include "life_sha.h"

#define OBS_BITS 512
#define OBS_WORDS 8
#define ACTION_BASE 448
#define CAND_SLOTS 512
#define CONCEPT_BUDGET 512
#define COUNT_CAP (0xFFFFFFFFu / 4u)
#define WEIGHT_GAIN 8
#define WEIGHT_MAX 65535
#define SCORE_QUANTUM 16
#define GOLDEN_GAMMA 0x9E3779B97F4A7C15ULL
#define MIN_SUPPORT 24u
#define MI_ABS 128
#define MI_DENSITY 20
#define ELIG_CAP 2048u
#define SESSIONS 20
#define EVALS 8
#define PULLS 64
#define ARMS 8
#define GRID_COLS 4
#define GRID_ROWS 4
#define GRID_TRAPS 1
#define GRID_GOAL 33
#define GRID_TRAP (-15)
#define GRID_CAP 24
#define WORLD_BANDIT 0
#define WORLD_GRID 1
#define REASON_CAP 192
#define TRANSCRIPT_CAP 16384
#define MIND_CAP 131072
#define CHAIN_CAP 4096
#define ROW_CAP 256

typedef struct {
  uint64_t w[OBS_WORDS];
} Obs;

typedef struct {
  Obs mask;
  Obs pattern;
  uint32_t pos, neg, born, seen;
} Concept;

typedef struct {
  Obs mask;
  Obs pattern;
  uint32_t seen, pos, neg;
} Candidate;

typedef struct {
  uint8_t world[32];
  uint32_t steps, pos_total, neg_total;
  uint32_t bit_pos[OBS_BITS];
  uint32_t bit_neg[OBS_BITS];
  int32_t bit_w[OBS_BITS];
  uint64_t wordmask[OBS_WORDS];
  Concept concepts[CONCEPT_BUDGET];
  uint32_t nconcepts;
  Candidate cands[CAND_SLOTS];
} Facet;

typedef struct {
  uint64_t seed;
  int has_facet;
  Facet facet;
} Mind;

typedef struct {
  uint64_t state;
} SplitMix;

typedef struct {
  uint64_t seed;
  int lucky0, lucky1;
  SplitMix rng;
  uint32_t pulls;
  uint8_t last_arm;
  int last_win;
} Bandit;

typedef struct {
  uint64_t seed;
  int trap;
  int x, y;
  uint32_t steps;
  int done;
} Grid;

typedef struct {
  Obs world_obs;
  uint32_t tag;
  uint16_t count;
  uint32_t t;
} EligibleMove;

typedef struct {
  uint8_t root[32];
  uint8_t chain[CHAIN_CAP];
  uint32_t chain_len;
  uint8_t id_before[32];
  uint8_t id_after[32];
  uint8_t session_id[SESSIONS][32];
  uint8_t session_tr[SESSIONS][32];
  int64_t session_reward[SESSIONS];
  uint32_t session_concepts[SESSIONS];
  uint32_t session_steps[SESSIONS];
  uint32_t steps;
  uint32_t concepts;
  int64_t train_reward;
  int64_t baseline_reward;
  int64_t trained_reward;
  int64_t eval_blank[EVALS];
  int64_t eval_trained[EVALS];
  uint32_t concept_referential;
  uint32_t total_steps;
  uint32_t apply_terminal_calls;
  uint32_t fault;
} LifeOut;

typedef struct {
  Mind mind;
  Mind mind_saved;
  Bandit bandit;
  Grid grid;
  int world_kind;
  char world_name[8];
  int world_name_len;
  int learn;
  uint32_t apply_terminal_calls;
  uint32_t concept_referential;
  uint32_t total_steps;
  int elig_bits[ELIG_CAP];
  int elig_nbits;
  int elig_concepts[ELIG_CAP];
  int elig_nconcepts;
  EligibleMove elig_moves[ELIG_CAP];
  int elig_nmoves;
  uint8_t seen_bits[OBS_BITS];
  int term_touched[OBS_BITS];
  int nterm_touched;
  int term_slots[CAND_SLOTS];
  int nterm_slots;
  uint8_t transcript[TRANSCRIPT_CAP];
  uint32_t transcript_len;
  uint8_t mind_bytes[MIND_CAP];
  uint32_t mind_len;
  uint8_t row[ROW_CAP];
  uint32_t row_len;
  uint8_t payload[128];
  uint32_t payload_len;
  char reason[REASON_CAP];
  int reason_len;
  uint8_t head[32];
  int64_t scores[ARMS];
  uint32_t tags[ARMS];
  int active[ARMS][CONCEPT_BUDGET];
  int nactive[ARMS];
  int set_bits[OBS_BITS];
  int nset;
  int touched[64];
  int ntouched;
} LifeState;

LIFE_HD static void life_zero(void* p, uint32_t n) {
  uint8_t* b = (uint8_t*)p;
  for (uint32_t i = 0; i < n; i++) b[i] = 0;
}

LIFE_HD static void life_copy(void* dst, const void* src, uint32_t n) {
  uint8_t* d = (uint8_t*)dst;
  const uint8_t* s = (const uint8_t*)src;
  for (uint32_t i = 0; i < n; i++) d[i] = s[i];
}

LIFE_HD static int life_eq(const void* a, const void* b, uint32_t n) {
  const uint8_t* x = (const uint8_t*)a;
  const uint8_t* y = (const uint8_t*)b;
  for (uint32_t i = 0; i < n; i++)
    if (x[i] != y[i]) return 0;
  return 1;
}

LIFE_HD static uint64_t rotl64(uint64_t x, int n) {
  return (x << n) | (x >> (64 - n));
}

LIFE_HD static uint32_t sat_add_u32(uint32_t a, uint32_t b) {
  uint32_t s = a + b;
  return s < a ? 0xFFFFFFFFu : s;
}

LIFE_HD static uint64_t sat_mul_u64(uint64_t a, uint64_t b) {
  if (a == 0 || b == 0) return 0;
  if (a > 0xFFFFFFFFFFFFFFFFULL / b) return 0xFFFFFFFFFFFFFFFFULL;
  return a * b;
}

LIFE_HD static int32_t log2_fp_u32(uint32_t n) {
  static const int32_t M[64] = {
      0, 1, 3, 4, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29,
      30, 31, 32, 34, 35, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 47, 48, 49, 50, 51, 52,
      52, 53, 54, 55, 56, 56, 57, 58, 59, 60, 60, 61, 62, 63, 63};
  if (n == 0) return 0;
#ifdef __CUDA_ARCH__
  int e = 31 - __clz(n);
#else
  int e = 31 - __builtin_clz(n);
#endif
  uint32_t m = (e >= 6) ? ((n >> (e - 6)) & 63u) : ((n << (6 - e)) & 63u);
  return e * 64 + M[m];
}

LIFE_HD static int32_t log2_fp_u64(uint64_t n) {
  static const int32_t M[64] = {
      0, 1, 3, 4, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29,
      30, 31, 32, 34, 35, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 47, 48, 49, 50, 51, 52,
      52, 53, 54, 55, 56, 56, 57, 58, 59, 60, 60, 61, 62, 63, 63};
  if (n == 0) return 0;
#ifdef __CUDA_ARCH__
  int e = 63 - __clzll(n);
#else
  int e = 63 - __builtin_clzll(n);
#endif
  uint32_t m = (e >= 6) ? (uint32_t)((n >> (e - 6)) & 63ull) : (uint32_t)((n << (6 - e)) & 63ull);
  return e * 64 + M[m];
}

LIFE_HD static uint64_t splitmix_next(SplitMix* r) {
  r->state += GOLDEN_GAMMA;
  uint64_t z = r->state;
  z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
  z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
  return z ^ (z >> 31);
}

LIFE_HD static uint64_t splitmix_below(SplitMix* r, uint64_t bound) {
  if (bound == 0) return 0;
  return splitmix_next(r) % bound;
}

LIFE_HD static void world_rng_new(SplitMix* out, uint64_t seed, uint64_t tag) {
  SplitMix mix;
  mix.state = seed ^ (tag * GOLDEN_GAMMA);
  out->state = splitmix_next(&mix);
}

LIFE_HD static void obs_zero(Obs* o) {
  for (int i = 0; i < OBS_WORDS; i++) o->w[i] = 0;
}

LIFE_HD static void obs_set(Obs* o, int i) {
  if (i >= 0 && i < OBS_BITS) o->w[i / 64] |= 1ull << (i % 64);
}

LIFE_HD static int obs_get(const Obs* o, int i) {
  if (i < 0 || i >= OBS_BITS) return 0;
  return (int)((o->w[i / 64] >> (i % 64)) & 1ull);
}

LIFE_HD static void obs_clear_action(Obs* o) { o->w[7] = 0; }

LIFE_HD static void obs_write_action(Obs* o, uint32_t tag, uint16_t count) {
  o->w[7] = 0;
  o->w[7] |= (uint64_t)tag;
  o->w[7] |= (uint64_t)count << 32;
}

LIFE_HD static int obs_eq(const Obs* a, const Obs* b) {
  for (int i = 0; i < OBS_WORDS; i++)
    if (a->w[i] != b->w[i]) return 0;
  return 1;
}

LIFE_HD static int obs_is_zero(const Obs* o) {
  for (int i = 0; i < OBS_WORDS; i++)
    if (o->w[i] != 0) return 0;
  return 1;
}

LIFE_HD static int obs_matches(const Obs* obs, const Obs* mask, const Obs* pattern) {
  for (int i = 0; i < OBS_WORDS; i++)
    if ((obs->w[i] & mask->w[i]) != pattern->w[i]) return 0;
  return 1;
}

LIFE_HD static int obs_set_bits(const Obs* o, int* out) {
  int n = 0;
  for (int w = 0; w < OBS_WORDS; w++) {
    uint64_t rest = o->w[w];
    while (rest) {
#ifdef __CUDA_ARCH__
      int low = __ffsll((long long)rest) - 1;
#else
      int low = __builtin_ctzll(rest);
#endif
      out[n++] = w * 64 + low;
      rest &= rest - 1;
    }
  }
  return n;
}

LIFE_HD static void put_u16(uint8_t* buf, uint32_t* n, uint32_t cap, uint16_t v, uint32_t* fault) {
  if (*n + 2 > cap) {
    *fault = 1;
    return;
  }
  buf[(*n)++] = (uint8_t)v;
  buf[(*n)++] = (uint8_t)(v >> 8);
}

LIFE_HD static void put_u32(uint8_t* buf, uint32_t* n, uint32_t cap, uint32_t v, uint32_t* fault) {
  if (*n + 4 > cap) {
    *fault = 1;
    return;
  }
  buf[(*n)++] = (uint8_t)v;
  buf[(*n)++] = (uint8_t)(v >> 8);
  buf[(*n)++] = (uint8_t)(v >> 16);
  buf[(*n)++] = (uint8_t)(v >> 24);
}

LIFE_HD static void put_u64(uint8_t* buf, uint32_t* n, uint32_t cap, uint64_t v, uint32_t* fault) {
  if (*n + 8 > cap) {
    *fault = 1;
    return;
  }
  for (int i = 0; i < 8; i++) buf[(*n)++] = (uint8_t)(v >> (8 * i));
}

LIFE_HD static void put_bytes(uint8_t* buf, uint32_t* n, uint32_t cap, const uint8_t* src, uint32_t len,
                             uint32_t* fault) {
  if (*n + len > cap) {
    *fault = 1;
    return;
  }
  for (uint32_t i = 0; i < len; i++) buf[(*n)++] = src[i];
}

LIFE_HD static void put_lp(uint8_t* buf, uint32_t* n, uint32_t cap, const uint8_t* src, uint32_t len,
                          uint32_t* fault) {
  put_u32(buf, n, cap, len, fault);
  put_bytes(buf, n, cap, src, len, fault);
}

LIFE_HD static int append_char(char* dst, int cap, int n, char c) {
  if (n < cap - 1) dst[n++] = c;
  dst[n < cap ? n : cap - 1] = 0;
  return n;
}

LIFE_HD static int append_u32_dec(char* dst, int cap, int n, uint32_t v) {
  char tmp[10];
  int k = 0;
  if (v == 0) tmp[k++] = '0';
  while (v) {
    tmp[k++] = (char)('0' + (v % 10u));
    v /= 10u;
  }
  while (k--) n = append_char(dst, cap, n, tmp[k]);
  return n;
}

LIFE_HD static int append_str(char* dst, int cap, int n, const char* s) {
  while (*s) n = append_char(dst, cap, n, *s++);
  return n;
}

LIFE_HD static int append_bit(char* dst, int cap, int n, int bit) {
  if (bit >= ACTION_BASE) {
    n = append_char(dst, cap, n, 'a');
    n = append_u32_dec(dst, cap, n, (uint32_t)(bit - ACTION_BASE));
  } else {
    n = append_char(dst, cap, n, 'b');
    n = append_u32_dec(dst, cap, n, (uint32_t)bit);
  }
  return n;
}

LIFE_HD static int32_t clamp_weight(int32_t w) {
  if (w > WEIGHT_MAX) return WEIGHT_MAX;
  if (w < -WEIGHT_MAX) return -WEIGHT_MAX;
  return w;
}

LIFE_HD static int32_t bit_weight_from_counts(uint32_t pos, uint32_t neg) {
  if (pos > COUNT_CAP) pos = COUNT_CAP;
  if (neg > COUNT_CAP) neg = COUNT_CAP;
  int32_t raw = log2_fp_u32(pos + 1) - log2_fp_u32(neg + 1);
  return raw * WEIGHT_GAIN;
}

LIFE_HD static int32_t concept_weight(const Concept* c) {
  return clamp_weight(bit_weight_from_counts(c->pos, c->neg));
}

LIFE_HD static void facet_add(uint32_t* counter, uint32_t weight) {
  uint32_t s = sat_add_u32(*counter, weight);
  *counter = s < COUNT_CAP ? s : COUNT_CAP;
}

LIFE_HD static void facet_bump(uint32_t* counter) {
  if (*counter < COUNT_CAP) *counter += 1;
}

LIFE_HD static void refresh_bit(Facet* f, int bit) {
  if (bit < 0 || bit >= OBS_BITS) return;
  f->bit_w[bit] = clamp_weight(bit_weight_from_counts(f->bit_pos[bit], f->bit_neg[bit]));
  if (f->bit_pos[bit] != 0 || f->bit_neg[bit] != 0)
    f->wordmask[bit / 64] |= 1ull << (bit % 64);
}

LIFE_HD static int64_t exact_score(const Facet* f, const Obs* obs) {
  int64_t acc = 0;
  for (int i = 0; i < OBS_WORDS; i++) {
    uint64_t rest = obs->w[i] & f->wordmask[i];
    while (rest) {
#ifdef __CUDA_ARCH__
      int low = __ffsll((long long)rest) - 1;
#else
      int low = __builtin_ctzll(rest);
#endif
      int bit = i * 64 + low;
      acc += (int64_t)f->bit_w[bit];
      rest &= rest - 1;
    }
  }
  for (uint32_t c = 0; c < f->nconcepts; c++) {
    if (obs_matches(obs, &f->concepts[c].mask, &f->concepts[c].pattern))
      acc += (int64_t)concept_weight(&f->concepts[c]);
  }
  return acc;
}

LIFE_HD static int64_t div_euclid_16(int64_t s) {
  int64_t q = s / SCORE_QUANTUM;
  int64_t r = s % SCORE_QUANTUM;
  if (r < 0) q -= 1;
  return q;
}

LIFE_HD static void world_id_bandit(uint8_t out[32], uint32_t* fault) {
  uint8_t buf[64];
  uint32_t n = 0;
  const uint8_t name[6] = {'b', 'a', 'n', 'd', 'i', 't'};
  put_lp(buf, &n, 64, name, 6, fault);
  put_u64(buf, &n, 64, 1, fault); /* seed 1 */
  put_u32(buf, &n, 64, 2, fault); /* two params */
  put_u64(buf, &n, 64, 8, fault); /* ARMS */
  put_u64(buf, &n, 64, 64, fault); /* PULLS */
  life_sha256(buf, n, out);
}

LIFE_HD static void world_id_grid(uint8_t out[32], uint32_t* fault) {
  uint8_t buf[64];
  uint32_t n = 0;
  const uint8_t name[4] = {'g', 'r', 'i', 'd'};
  put_lp(buf, &n, 64, name, 4, fault);
  put_u64(buf, &n, 64, 0, fault); /* layout-independent seed */
  put_u32(buf, &n, 64, 3, fault);
  put_u64(buf, &n, 64, GRID_COLS, fault);
  put_u64(buf, &n, 64, GRID_ROWS, fault);
  put_u64(buf, &n, 64, GRID_TRAPS, fault);
  life_sha256(buf, n, out);
}

LIFE_HD static void bandit_new(Bandit* b, uint64_t seed) {
  SplitMix pick;
  world_rng_new(&pick, seed, 7);
  int a = (int)splitmix_below(&pick, ARMS);
  int c = (int)splitmix_below(&pick, ARMS);
  if (c == a) c = (c + 1) % ARMS;
  b->seed = seed;
  b->lucky0 = a;
  b->lucky1 = c;
  world_rng_new(&b->rng, seed, 8);
  b->pulls = 0;
  b->last_arm = 255;
  b->last_win = 0;
}

LIFE_HD static void bandit_begin(Bandit* b, uint64_t episode) {
  world_rng_new(&b->rng, b->seed ^ (episode + 1), 8);
  b->pulls = 0;
  b->last_arm = 255;
  b->last_win = 0;
}

LIFE_HD static void bandit_observe(const Bandit* b, Obs* out) {
  int bucket = 0;
  uint32_t width = 1;
  while (bucket < 5 && b->pulls >= width * 2u) {
    width *= 2u;
    bucket += 1;
  }
  if (bucket < 6) obs_set(out, bucket);
  if (b->last_win) obs_set(out, 6);
  if (b->last_arm != 255) obs_set(out, 7 + (int)b->last_arm);
}

LIFE_HD static uint16_t bandit_action_count(const Bandit* b) {
  return b->pulls >= PULLS ? 0 : (uint16_t)ARMS;
}

LIFE_HD static uint32_t bandit_tag(uint16_t a) { return 1u << ((int)a % ARMS); }

LIFE_HD static void bandit_act(Bandit* b, uint16_t action, int16_t* reward, int* terminal) {
  int arm = (int)action % ARMS;
  uint64_t num = (arm == b->lucky0 || arm == b->lucky1) ? 3 : 1;
  int win = (splitmix_next(&b->rng) % 4ull) < num;
  b->pulls += 1;
  b->last_arm = (uint8_t)arm;
  b->last_win = win;
  *reward = win ? 1 : -1;
  *terminal = b->pulls >= PULLS;
}

LIFE_HD static int clamp_i(int v, int lo, int hi) {
  if (v < lo) return lo;
  if (v > hi) return hi;
  return v;
}

LIFE_HD static int iabs(int v) { return v < 0 ? -v : v; }

LIFE_HD static void obs_one_hot(Obs* o, int base, int n, int i) {
  if (i >= 0 && i < n) obs_set(o, base + i);
}

LIFE_HD static void obs_bucket(Obs* o, int base, int n, uint32_t count) {
  int bucket = 0;
  uint32_t width = 1;
  while (bucket < n - 1 && count >= width * 2u) {
    width *= 2u;
    bucket += 1;
  }
  if (bucket < n) obs_set(o, base + bucket);
}

LIFE_HD static void grid_roll_traps(Grid* g, uint64_t mix_seed) {
  SplitMix rng;
  world_rng_new(&rng, mix_seed, 1);
  int goal = (GRID_ROWS - 1) * GRID_COLS + (GRID_COLS - 1);
  int placed = 0;
  g->trap = 0;
  while (placed < GRID_TRAPS) {
    int cell = (int)splitmix_below(&rng, (uint64_t)(GRID_COLS * GRID_ROWS));
    if (cell != 0 && cell != goal && cell != g->trap) {
      g->trap = cell;
      placed += 1;
    }
  }
}

LIFE_HD static void grid_new(Grid* g, uint64_t seed) {
  g->seed = seed;
  g->x = 0;
  g->y = 0;
  g->steps = 0;
  g->done = 0;
  grid_roll_traps(g, seed);
}

LIFE_HD static void grid_begin(Grid* g, uint64_t episode) {
  grid_roll_traps(g, g->seed ^ (episode + 1));
  g->x = 0;
  g->y = 0;
  g->steps = 0;
  g->done = 0;
}

LIFE_HD static void grid_observe(const Grid* g, Obs* out) {
  int gx = GRID_COLS - 1;
  int gy = GRID_ROWS - 1;
  obs_one_hot(out, 0, GRID_COLS, g->x);
  obs_one_hot(out, GRID_COLS, GRID_ROWS, g->y);
  if (gx > g->x) obs_set(out, 11);
  if (gx < g->x) obs_set(out, 12);
  if (gy > g->y) obs_set(out, 13);
  if (gy < g->y) obs_set(out, 14);
  if (g->y + 1 >= GRID_ROWS) obs_set(out, 15);
  if (g->x + 1 >= GRID_COLS) obs_set(out, 16);
  if (g->y == 0) obs_set(out, 17);
  if (g->x == 0) obs_set(out, 18);
  {
    const int dx[4] = {0, 1, 0, -1};
    const int dy[4] = {1, 0, -1, 0};
    for (int i = 0; i < 4; i++) {
      int nx = g->x + dx[i];
      int ny = g->y + dy[i];
      int inside = nx >= 0 && nx < GRID_COLS && ny >= 0 && ny < GRID_ROWS;
      if (inside && (ny * GRID_COLS + nx) == g->trap) obs_set(out, 19 + i);
    }
  }
  obs_bucket(out, 23, 6, g->steps);
}

LIFE_HD static uint16_t grid_action_count(const Grid* g) { return g->done ? 0 : 4; }

LIFE_HD static uint32_t grid_tag(uint16_t a) { return 1u << ((int)a % 4); }

LIFE_HD static void grid_act(Grid* g, uint16_t action, int16_t* reward, int* terminal) {
  if (g->done) {
    *reward = 0;
    *terminal = 1;
    return;
  }
  int dx = 0, dy = 0;
  switch ((int)action % 4) {
    case 0: dy = 1; break;
    case 1: dx = 1; break;
    case 2: dy = -1; break;
    default: dx = -1; break;
  }
  int nx = clamp_i(g->x + dx, 0, GRID_COLS - 1);
  int ny = clamp_i(g->y + dy, 0, GRID_ROWS - 1);
  int before = iabs((GRID_COLS - 1) - g->x) + iabs((GRID_ROWS - 1) - g->y);
  int after = iabs((GRID_COLS - 1) - nx) + iabs((GRID_ROWS - 1) - ny);
  int moved = nx != g->x || ny != g->y;
  g->x = nx;
  g->y = ny;
  g->steps += 1;
  int cell = g->y * GRID_COLS + g->x;
  int goal = (GRID_ROWS - 1) * GRID_COLS + (GRID_COLS - 1);
  if (cell == goal) {
    g->done = 1;
    *reward = GRID_GOAL;
    *terminal = 1;
  } else if (cell == g->trap) {
    g->done = 1;
    *reward = (int16_t)GRID_TRAP;
    *terminal = 1;
  } else if (g->steps >= GRID_CAP) {
    g->done = 1;
    *reward = 0;
    *terminal = 1;
  } else if (moved && after < before) {
    *reward = 1;
    *terminal = 0;
  } else {
    *reward = -1;
    *terminal = 0;
  }
}

LIFE_HD static void mind_blank(Mind* m, uint64_t seed) {
  life_zero(m, (uint32_t)sizeof(Mind));
  m->seed = seed;
  m->has_facet = 0;
}

LIFE_HD static void facet_new(Facet* f, const uint8_t world[32]) {
  life_zero(f, (uint32_t)sizeof(Facet));
  life_copy(f->world, world, 32);
}

LIFE_HD static void encode_mind(LifeState* st, uint32_t* fault) {
  uint8_t* buf = st->mind_bytes;
  uint32_t n = 0;
  const uint8_t magic[4] = {'D', 'M', 'N', 'D'};
  put_lp(buf, &n, MIND_CAP, magic, 4, fault);
  if (n + 1 > MIND_CAP) {
    *fault = 1;
    return;
  }
  buf[n++] = 2; /* canonical version */
  put_u64(buf, &n, MIND_CAP, st->mind.seed, fault);
  put_u32(buf, &n, MIND_CAP, CONCEPT_BUDGET, fault);
  put_u32(buf, &n, MIND_CAP, MIN_SUPPORT, fault);
  put_u64(buf, &n, MIND_CAP, (uint64_t)MI_ABS, fault);
  put_u64(buf, &n, MIND_CAP, (uint64_t)MI_DENSITY, fault);
  put_u32(buf, &n, MIND_CAP, ELIG_CAP, fault);
  if (n + 1 > MIND_CAP) {
    *fault = 1;
    return;
  }
  buf[n++] = 0; /* admit_negative false */
  put_u32(buf, &n, MIND_CAP, st->mind.has_facet ? 1u : 0u, fault);
  if (st->mind.has_facet) {
    const Facet* f = &st->mind.facet;
    put_bytes(buf, &n, MIND_CAP, f->world, 32, fault);
    put_lp(buf, &n, MIND_CAP, (const uint8_t*)st->world_name, (uint32_t)st->world_name_len, fault);
    put_u32(buf, &n, MIND_CAP, f->steps, fault);
    put_u32(buf, &n, MIND_CAP, f->pos_total, fault);
    put_u32(buf, &n, MIND_CAP, f->neg_total, fault);
    for (int i = 0; i < OBS_BITS; i++) put_u32(buf, &n, MIND_CAP, f->bit_pos[i], fault);
    for (int i = 0; i < OBS_BITS; i++) put_u32(buf, &n, MIND_CAP, f->bit_neg[i], fault);
    put_u32(buf, &n, MIND_CAP, f->nconcepts, fault);
    for (uint32_t c = 0; c < f->nconcepts; c++) {
      for (int w = 0; w < OBS_WORDS; w++) put_u64(buf, &n, MIND_CAP, f->concepts[c].mask.w[w], fault);
      for (int w = 0; w < OBS_WORDS; w++) put_u64(buf, &n, MIND_CAP, f->concepts[c].pattern.w[w], fault);
      put_u32(buf, &n, MIND_CAP, f->concepts[c].pos, fault);
      put_u32(buf, &n, MIND_CAP, f->concepts[c].neg, fault);
      put_u32(buf, &n, MIND_CAP, f->concepts[c].born, fault);
      put_u32(buf, &n, MIND_CAP, f->concepts[c].seen, fault);
    }
  }
  st->mind_len = n;
}

LIFE_HD static void identity_digest(LifeState* st, uint8_t out[32], uint32_t* fault) {
  encode_mind(st, fault);
  life_sha256(st->mind_bytes, st->mind_len, out);
}

LIFE_HD static int slot_of(const Obs* mask, const Obs* pattern) {
  uint64_t z = 0x243F6A8885A308D3ULL;
  for (int i = 0; i < OBS_WORDS; i++) {
    z ^= rotl64(mask->w[i] * 0x9E3779B97F4A7C15ULL, 17);
    z ^= rotl64(pattern->w[i] * 0xC2B2AE3D27D4EB4FULL, 31);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
  }
  return (int)(z % (uint64_t)CAND_SLOTS);
}

LIFE_HD static int place_candidate(const Facet* f, const Obs* mask, const Obs* pattern) {
  int start = slot_of(mask, pattern);
  int weakest = start;
  uint32_t weakest_seen = 0xFFFFFFFFu;
  for (int k = 0; k < 8; k++) {
    int slot = (start + k) % CAND_SLOTS;
    const Candidate* cand = &f->cands[slot];
    if (obs_is_zero(&cand->mask) || (obs_eq(&cand->mask, mask) && obs_eq(&cand->pattern, pattern)))
      return slot;
    if (cand->seen < weakest_seen) {
      weakest = slot;
      weakest_seen = cand->seen;
    }
  }
  return weakest;
}

LIFE_HD static int64_t candidate_llr(const Facet* f, const Candidate* cand) {
  uint64_t p = (uint64_t)cand->pos + 1ull;
  uint64_t n = (uint64_t)cand->neg + 1ull;
  uint64_t s = p + n;
  uint64_t gp = (uint64_t)f->pos_total + 1ull;
  uint64_t gn = (uint64_t)f->neg_total + 1ull;
  uint64_t g = gp + gn;
  int64_t tp = (int64_t)(log2_fp_u64(sat_mul_u64(p, g)) - log2_fp_u64(sat_mul_u64(s, gp)));
  int64_t tn = (int64_t)(log2_fp_u64(sat_mul_u64(n, g)) - log2_fp_u64(sat_mul_u64(s, gn)));
  return (int64_t)p * tp + (int64_t)n * tn;
}

LIFE_HD static void admit_candidate(Facet* f, int slot) {
  Candidate cand = f->cands[slot];
  for (uint32_t i = 0; i < f->nconcepts; i++) {
    if (obs_eq(&f->concepts[i].mask, &cand.mask) && obs_eq(&f->concepts[i].pattern, &cand.pattern)) {
      life_zero(&f->cands[slot], (uint32_t)sizeof(Candidate));
      return;
    }
  }
  Concept concept;
  concept.mask = cand.mask;
  concept.pattern = cand.pattern;
  concept.pos = cand.pos;
  concept.neg = cand.neg;
  concept.born = f->steps;
  concept.seen = 0;
  if (f->nconcepts < CONCEPT_BUDGET) {
    f->concepts[f->nconcepts++] = concept;
  } else {
    uint32_t weakest = 0;
    int32_t weakest_w = 0x7fffffff;
    for (uint32_t i = 0; i < f->nconcepts; i++) {
      int32_t w = concept_weight(&f->concepts[i]);
      if (w < 0) w = -w;
      int32_t ww = concept_weight(&f->concepts[weakest]);
      if (ww < 0) ww = -ww;
      if (w < weakest_w || (w == weakest_w && f->concepts[i].born < f->concepts[weakest].born)) {
        weakest = i;
        weakest_w = w;
      }
    }
    int32_t newcomer = concept_weight(&concept);
    if (newcomer < 0) newcomer = -newcomer;
    if (newcomer > weakest_w) f->concepts[weakest] = concept;
  }
  life_zero(&f->cands[slot], (uint32_t)sizeof(Candidate));
}

LIFE_HD static void admit_pass(Facet* f, int slot) {
  Candidate* cand = &f->cands[slot];
  if (obs_is_zero(&cand->mask)) return;
  if (cand->seen < MIN_SUPPORT) return;
  int64_t llr = candidate_llr(f, cand);
  int64_t s = (int64_t)(cand->pos + cand->neg + 2u);
  int64_t density = s > 0 ? (llr * 64) / s : 0;
  int strong_positive = llr >= MI_ABS && density >= MI_DENSITY;
  if (strong_positive) {
    admit_candidate(f, slot);
  } else if (cand->seen >= MIN_SUPPORT * 2u) {
    life_zero(cand, (uint32_t)sizeof(Candidate));
  }
}

LIFE_HD static void sort_salient(int32_t* abs_w, int* bits, int n) {
  for (int i = 1; i < n; i++) {
    int32_t aw = abs_w[i];
    int b = bits[i];
    int j = i;
    while (j > 0 && (abs_w[j - 1] < aw || (abs_w[j - 1] == aw && bits[j - 1] > b))) {
      abs_w[j] = abs_w[j - 1];
      bits[j] = bits[j - 1];
      j--;
    }
    abs_w[j] = aw;
    bits[j] = b;
  }
}

LIFE_HD static void sort_ints(int* a, int n) {
  for (int i = 1; i < n; i++) {
    int v = a[i];
    int j = i;
    while (j > 0 && a[j - 1] > v) {
      a[j] = a[j - 1];
      j--;
    }
    a[j] = v;
  }
}

LIFE_HD static void count_candidates(LifeState* st, const int* set_bits, int nset, int positive,
                                    uint32_t weight) {
  Facet* f = &st->mind.facet;
  int32_t abs_w[OBS_BITS];
  int salient[OBS_BITS];
  int ns = 0;
  for (int i = 0; i < nset; i++) {
    int b = set_bits[i];
    if (b < ACTION_BASE) {
      int32_t w = f->bit_w[b];
      abs_w[ns] = w < 0 ? -w : w;
      salient[ns] = b;
      ns++;
    }
  }
  sort_salient(abs_w, salient, ns);
  if (ns > 3) ns = 3;

  int action_bits[32];
  int na = 0;
  for (int i = 0; i < nset; i++) {
    int b = set_bits[i];
    if (b >= ACTION_BASE && b < ACTION_BASE + 32) action_bits[na++] = b;
  }
  sort_ints(action_bits, na);
  if (na > 8) na = 8;

  int px[64], py[64], np = 0;
  for (int i = 0; i < ns; i++)
    for (int j = 0; j < na; j++) {
      px[np] = salient[i];
      py[np] = action_bits[j];
      np++;
    }
  for (int i = 0; i < ns; i++)
    for (int j = i + 1; j < ns; j++) {
      px[np] = salient[i];
      py[np] = salient[j];
      np++;
    }

  st->ntouched = 0;
  for (int p = 0; p < np; p++) {
    int x = px[p], y = py[p];
    if (x == y) continue;
    Obs mask, pattern;
    obs_zero(&mask);
    obs_zero(&pattern);
    obs_set(&mask, x);
    obs_set(&mask, y);
    obs_set(&pattern, x);
    obs_set(&pattern, y);
    int slot = place_candidate(f, &mask, &pattern);
    Candidate* cand = &f->cands[slot];
    if (obs_is_zero(&cand->mask) || !obs_eq(&cand->mask, &mask) || !obs_eq(&cand->pattern, &pattern)) {
      cand->mask = mask;
      cand->pattern = pattern;
      cand->seen = 1;
      cand->pos = positive ? weight : 0;
      cand->neg = positive ? 0 : weight;
    } else {
      facet_bump(&cand->seen);
      if (positive) facet_add(&cand->pos, weight);
      else facet_add(&cand->neg, weight);
    }
    if (st->ntouched < 64) st->touched[st->ntouched++] = slot;
  }
}

LIFE_HD static void learn_step(LifeState* st, const Obs* world_obs, uint32_t tag, uint16_t count,
                              const int* active, int nactive, int16_t reward) {
  Facet* f = &st->mind.facet;
  f->steps = sat_add_u32(f->steps, 1);
  if (reward == 0) return;
  int positive = reward > 0;
  int negative = reward < 0;
  if (positive) f->pos_total = sat_add_u32(f->pos_total, 64);
  if (negative) f->neg_total = sat_add_u32(f->neg_total, 64);

  Obs obs = *world_obs;
  obs_clear_action(&obs);
  obs_write_action(&obs, tag, count);
  int nset = obs_set_bits(&obs, st->set_bits);

  for (int i = 0; i < nset; i++) {
    int b = st->set_bits[i];
    if (positive) facet_add(&f->bit_pos[b], 64);
    else if (negative) facet_add(&f->bit_neg[b], 64);
  }
  for (int i = 0; i < nactive; i++) {
    int id = active[i];
    if (id >= 0 && (uint32_t)id < f->nconcepts) {
      Concept* c = &f->concepts[id];
      c->seen = sat_add_u32(c->seen, 1);
      if (positive) facet_add(&c->pos, 64);
      else if (negative) facet_add(&c->neg, 64);
    }
  }
  count_candidates(st, st->set_bits, nset, positive, 64);
  for (int i = 0; i < st->ntouched; i++) admit_pass(f, st->touched[i]);
  for (int i = 0; i < nset; i++) refresh_bit(f, st->set_bits[i]);
}

LIFE_HD static uint64_t step_seed(uint64_t seed, const uint8_t world[32], uint32_t step) {
  uint64_t world_word = 0;
  for (int i = 0; i < 8; i++) world_word |= (uint64_t)world[i] << (8 * i);
  return seed ^ world_word ^ (((uint64_t)step + 1ull) * GOLDEN_GAMMA);
}

LIFE_HD static void derive_salt(uint64_t seed, const uint8_t world[32], uint32_t step, uint8_t out[32]) {
  SplitMix rng;
  rng.state = step_seed(seed, world, step);
  for (int c = 0; c < 4; c++) {
    uint64_t v = splitmix_next(&rng);
    for (int i = 0; i < 8; i++) out[c * 8 + i] = (uint8_t)(v >> (8 * i));
  }
}

LIFE_HD static int choose_action(LifeState* st, int count, SplitMix* rng) {
  if (count <= 0) return -1;
  int64_t best = div_euclid_16(st->scores[0]);
  for (int i = 1; i < count; i++) {
    int64_t q = div_euclid_16(st->scores[i]);
    if (q > best) best = q;
  }
  int ties = 0;
  for (int i = 0; i < count; i++)
    if (div_euclid_16(st->scores[i]) == best) ties++;
  if (ties == 1) {
    for (int i = 0; i < count; i++)
      if (div_euclid_16(st->scores[i]) == best) return i;
  }
  int pick = (int)splitmix_below(rng, (uint64_t)ties);
  int seen = 0;
  for (int i = 0; i < count; i++) {
    if (div_euclid_16(st->scores[i]) == best) {
      if (seen == pick) return i;
      seen++;
    }
  }
  return -1;
}

LIFE_HD static void render_reason(LifeState* st, const Obs* chosen_obs, int chosen, uint32_t step) {
  Facet* f = &st->mind.facet;
  int best_c = -1;
  int32_t best_cw = 0;
  for (int i = 0; i < st->nactive[chosen]; i++) {
    int id = st->active[chosen][i];
    if (id >= 0 && (uint32_t)id < f->nconcepts) {
      int32_t w = concept_weight(&f->concepts[id]);
      if (w < 0) w = -w;
      if (w > best_cw) {
        best_cw = w;
        best_c = id;
      }
    }
  }
  int n = 0;
  n = append_str(st->reason, REASON_CAP, n, st->world_name);
  n = append_str(st->reason, REASON_CAP, n, " p");
  n = append_u32_dec(st->reason, REASON_CAP, n, step);
  n = append_char(st->reason, REASON_CAP, n, ' ');
  if (best_c >= 0) {
    int32_t w = concept_weight(&f->concepts[best_c]);
    const char* stance = w > 0 ? "seek" : (w < 0 ? "avoid" : "explore");
    n = append_str(st->reason, REASON_CAP, n, stance);
    n = append_str(st->reason, REASON_CAP, n, " concept ");
    n = append_u32_dec(st->reason, REASON_CAP, n, (uint32_t)best_c);
    n = append_str(st->reason, REASON_CAP, n, " bits ");
    int bits[OBS_BITS];
    int nb = obs_set_bits(&f->concepts[best_c].mask, bits);
    for (int i = 0; i < nb; i++) {
      if (i) n = append_char(st->reason, REASON_CAP, n, ',');
      n = append_bit(st->reason, REASON_CAP, n, bits[i]);
    }
    n = append_str(st->reason, REASON_CAP, n, " evidence ");
    n = append_u32_dec(st->reason, REASON_CAP, n, f->concepts[best_c].pos);
    n = append_char(st->reason, REASON_CAP, n, '-');
    n = append_u32_dec(st->reason, REASON_CAP, n, f->concepts[best_c].neg);
  } else {
    int best_b = -1;
    int32_t best_bw = 0;
    int set[OBS_BITS];
    int ns = obs_set_bits(chosen_obs, set);
    for (int i = 0; i < ns; i++) {
      int32_t w = f->bit_w[set[i]];
      if (w < 0) w = -w;
      if (w > best_bw) {
        best_bw = w;
        best_b = set[i];
      }
    }
    if (best_b < 0) {
      n = append_str(st->reason, REASON_CAP, n, "explore blank");
    } else {
      int32_t w = f->bit_w[best_b];
      n = append_str(st->reason, REASON_CAP, n, w > 0 ? "seek" : "avoid");
      n = append_str(st->reason, REASON_CAP, n, " signal bits ");
      int32_t abs_w[OBS_BITS];
      int order[OBS_BITS];
      for (int i = 0; i < ns; i++) {
        int32_t aw = f->bit_w[set[i]];
        abs_w[i] = aw < 0 ? -aw : aw;
        order[i] = set[i];
      }
      sort_salient(abs_w, order, ns);
      int top = ns < 3 ? ns : 3;
      for (int i = 0; i < top; i++) {
        if (i) n = append_char(st->reason, REASON_CAP, n, ',');
        n = append_bit(st->reason, REASON_CAP, n, order[i]);
      }
      n = append_str(st->reason, REASON_CAP, n, " evidence ");
      n = append_u32_dec(st->reason, REASON_CAP, n, f->bit_pos[best_b]);
      n = append_char(st->reason, REASON_CAP, n, '-');
      n = append_u32_dec(st->reason, REASON_CAP, n, f->bit_neg[best_b]);
    }
  }
  st->reason_len = n;
}

LIFE_HD static void transcript_step(LifeState* st, uint32_t step, uint16_t action, uint32_t tag,
                                   int64_t score, const uint8_t commitment[32], uint32_t* fault) {
  put_u32(st->transcript, &st->transcript_len, TRANSCRIPT_CAP, step, fault);
  put_u16(st->transcript, &st->transcript_len, TRANSCRIPT_CAP, action, fault);
  put_u32(st->transcript, &st->transcript_len, TRANSCRIPT_CAP, tag, fault);
  put_u64(st->transcript, &st->transcript_len, TRANSCRIPT_CAP, (uint64_t)score, fault);
  put_lp(st->transcript, &st->transcript_len, TRANSCRIPT_CAP, (const uint8_t*)st->reason,
         (uint32_t)st->reason_len, fault);
  put_bytes(st->transcript, &st->transcript_len, TRANSCRIPT_CAP, commitment, 32, fault);
}

LIFE_HD static int reason_has_concept(const char* reason, int n) {
  for (int i = 0; i + 7 <= n; i++) {
    if (reason[i] == 'c' && reason[i + 1] == 'o' && reason[i + 2] == 'n' && reason[i + 3] == 'c' &&
        reason[i + 4] == 'e' && reason[i + 5] == 'p' && reason[i + 6] == 't')
      return 1;
  }
  return 0;
}

LIFE_HD static void elig_clear(LifeState* st) {
  st->elig_nbits = 0;
  st->elig_nconcepts = 0;
  st->elig_nmoves = 0;
}

LIFE_HD static void elig_push_bits(LifeState* st, const int* bits, int n) {
  for (int i = 0; i < n; i++) {
    if (st->elig_nbits < (int)ELIG_CAP) {
      st->elig_bits[st->elig_nbits++] = bits[i];
    } else {
      for (int k = 1; k < (int)ELIG_CAP; k++) st->elig_bits[k - 1] = st->elig_bits[k];
      st->elig_bits[ELIG_CAP - 1] = bits[i];
    }
  }
}

LIFE_HD static void elig_push_concepts(LifeState* st, const int* ids, int n) {
  for (int i = 0; i < n; i++) {
    if (st->elig_nconcepts < (int)ELIG_CAP) {
      st->elig_concepts[st->elig_nconcepts++] = ids[i];
    } else {
      for (int k = 1; k < (int)ELIG_CAP; k++) st->elig_concepts[k - 1] = st->elig_concepts[k];
      st->elig_concepts[ELIG_CAP - 1] = ids[i];
    }
  }
}

LIFE_HD static void elig_record(LifeState* st, const Obs* world_obs, uint32_t tag, uint16_t count,
                               const int* active, int nactive, uint32_t t, const Obs* chosen_obs) {
  int bits[OBS_BITS];
  int nbits = obs_set_bits(chosen_obs, bits);
  elig_push_bits(st, bits, nbits);
  elig_push_concepts(st, active, nactive);
  if (st->elig_nmoves >= (int)ELIG_CAP && ELIG_CAP > 0) {
    for (int k = 1; k < (int)ELIG_CAP; k++) st->elig_moves[k - 1] = st->elig_moves[k];
    st->elig_nmoves = (int)ELIG_CAP - 1;
  }
  if (st->elig_nmoves < (int)ELIG_CAP) {
    EligibleMove* mv = &st->elig_moves[st->elig_nmoves++];
    mv->world_obs = *world_obs;
    mv->tag = tag;
    mv->count = count;
    mv->t = t;
  }
}

LIFE_HD static uint32_t step_weight(uint32_t age) {
  if (age >= 6) return 1;
  return 64u >> age;
}

LIFE_HD static void apply_terminal(LifeState* st, int16_t credit, uint32_t episode_len) {
  if (credit == 0) return;
  Facet* f = &st->mind.facet;
  int positive = credit > 0;
  if (positive) f->pos_total = sat_add_u32(f->pos_total, 64);
  else f->neg_total = sat_add_u32(f->neg_total, 64);

  for (int i = 0; i < OBS_BITS; i++) st->seen_bits[i] = 0;
  st->nterm_touched = 0;
  for (int i = 0; i < st->elig_nbits; i++) {
    int b = st->elig_bits[i];
    if (b >= 0 && b < OBS_BITS && !st->seen_bits[b]) {
      st->seen_bits[b] = 1;
      st->term_touched[st->nterm_touched++] = b;
    }
    if (b >= 0 && b < OBS_BITS) {
      if (positive) facet_add(&f->bit_pos[b], 64);
      else facet_add(&f->bit_neg[b], 64);
    }
  }
  for (int i = 0; i < st->elig_nconcepts; i++) {
    int id = st->elig_concepts[i];
    if (id >= 0 && (uint32_t)id < f->nconcepts) {
      Concept* c = &f->concepts[id];
      c->seen = sat_add_u32(c->seen, 1);
      if (positive) facet_add(&c->pos, 64);
      else facet_add(&c->neg, 64);
    }
  }
  for (int i = 0; i < st->nterm_touched; i++) refresh_bit(f, st->term_touched[i]);

  st->nterm_slots = 0;
  for (int m = 0; m < st->elig_nmoves; m++) {
    EligibleMove* mv = &st->elig_moves[m];
    uint32_t age = episode_len - (mv->t + 1u);
    if (episode_len < mv->t + 1u) age = 0;
    uint32_t weight = step_weight(age);
    Obs obs = mv->world_obs;
    obs_clear_action(&obs);
    obs_write_action(&obs, mv->tag, mv->count);
    int nset = obs_set_bits(&obs, st->set_bits);
    count_candidates(st, st->set_bits, nset, positive, weight);
    for (int i = 0; i < st->ntouched; i++) {
      int slot = st->touched[i];
      int seen = 0;
      for (int k = 0; k < st->nterm_slots; k++)
        if (st->term_slots[k] == slot) seen = 1;
      if (!seen && st->nterm_slots < CAND_SLOTS) st->term_slots[st->nterm_slots++] = slot;
    }
  }
  for (int i = 0; i < st->nterm_slots; i++) admit_pass(f, st->term_slots[i]);
  st->apply_terminal_calls += 1;
}

LIFE_HD static void world_begin(LifeState* st, uint64_t episode) {
  if (st->world_kind == WORLD_GRID) grid_begin(&st->grid, episode);
  else bandit_begin(&st->bandit, episode);
}

LIFE_HD static void world_observe(LifeState* st, Obs* out) {
  if (st->world_kind == WORLD_GRID) grid_observe(&st->grid, out);
  else bandit_observe(&st->bandit, out);
}

LIFE_HD static uint16_t world_action_count(LifeState* st) {
  if (st->world_kind == WORLD_GRID) return grid_action_count(&st->grid);
  return bandit_action_count(&st->bandit);
}

LIFE_HD static uint32_t world_tag(LifeState* st, uint16_t a) {
  if (st->world_kind == WORLD_GRID) return grid_tag(a);
  return bandit_tag(a);
}

LIFE_HD static void world_act(LifeState* st, uint16_t action, int16_t* reward, int* terminal) {
  if (st->world_kind == WORLD_GRID) grid_act(&st->grid, action, reward, terminal);
  else bandit_act(&st->bandit, action, reward, terminal);
}

LIFE_HD static uint32_t world_cap(LifeState* st) {
  uint32_t world_max = st->world_kind == WORLD_GRID ? GRID_CAP : PULLS;
  return world_max < 200u ? world_max : 200u;
}

LIFE_HD static int world_terminal_is_outcome(LifeState* st) {
  return st->world_kind == WORLD_GRID;
}

LIFE_HD static void world_new_for_session(LifeState* st, uint64_t seed) {
  if (st->world_kind == WORLD_GRID) grid_new(&st->grid, seed);
  else bandit_new(&st->bandit, seed);
}

LIFE_HD static int64_t run_session(LifeState* st, uint64_t episode, int learn, uint32_t* fault,
                                  uint8_t id_out[32], uint8_t tr_out[32], uint32_t* steps_out,
                                  uint32_t* concepts_out) {
  if (!st->mind.has_facet) {
    uint8_t wid[32];
    if (st->world_kind == WORLD_GRID) world_id_grid(wid, fault);
    else world_id_bandit(wid, fault);
    facet_new(&st->mind.facet, wid);
    st->mind.has_facet = 1;
  }
  world_begin(st, episode);
  st->transcript_len = 0;
  elig_clear(st);
  int64_t total_reward = 0;
  uint32_t step = 0;
  uint32_t cap = world_cap(st);
  while (step < cap) {
    uint16_t count = world_action_count(st);
    if (count == 0) break;
    Obs obs;
    obs_zero(&obs);
    world_observe(st, &obs);
    obs_clear_action(&obs);
    for (uint16_t a = 0; a < count; a++) {
      uint32_t tag = world_tag(st, a);
      Obs aobs = obs;
      obs_clear_action(&aobs);
      obs_write_action(&aobs, tag, count);
      st->tags[a] = tag;
      st->scores[a] = exact_score(&st->mind.facet, &aobs);
      st->nactive[a] = 0;
      for (uint32_t c = 0; c < st->mind.facet.nconcepts; c++) {
        if (obs_matches(&aobs, &st->mind.facet.concepts[c].mask, &st->mind.facet.concepts[c].pattern)) {
          if (st->nactive[a] < CONCEPT_BUDGET) st->active[a][st->nactive[a]++] = (int)c;
        }
      }
    }
    SplitMix rng;
    rng.state = step_seed(st->mind.seed, st->mind.facet.world, step);
    int index = choose_action(st, count, &rng);
    if (index < 0) {
      *fault = 2;
      return total_reward;
    }
    Obs chosen_obs = obs;
    obs_clear_action(&chosen_obs);
    obs_write_action(&chosen_obs, st->tags[index], count);
    render_reason(st, &chosen_obs, index, step);
    if (learn) {
      st->total_steps += 1;
      if (reason_has_concept(st->reason, st->reason_len)) st->concept_referential += 1;
    }
    uint8_t salt[32];
    derive_salt(st->mind.seed, st->mind.facet.world, step, salt);
    uint8_t pre[32 + REASON_CAP];
    life_copy(pre, salt, 32);
    life_copy(pre + 32, st->reason, (uint32_t)st->reason_len);
    uint8_t commitment[32];
    life_sha256(pre, 32u + (uint32_t)st->reason_len, commitment);

    if (learn) {
      elig_record(st, &obs, st->tags[index], count, st->active[index], st->nactive[index], step,
                  &chosen_obs);
    }

    int16_t reward = 0;
    int terminal = 0;
    world_act(st, (uint16_t)index, &reward, &terminal);
    total_reward += (int64_t)reward;
    if (learn) {
      learn_step(st, &obs, st->tags[index], count, st->active[index], st->nactive[index], reward);
    }
    transcript_step(st, step, (uint16_t)index, st->tags[index], st->scores[index], commitment, fault);
    step += 1;
    if (terminal) {
      if (learn && world_terminal_is_outcome(st) && reward != 0) {
        apply_terminal(st, reward, step + 1u);
      }
      break;
    }
  }
  uint8_t tr[32];
  life_sha256(st->transcript, st->transcript_len, tr);
  uint8_t id[32];
  identity_digest(st, id, fault);
  if (id_out) life_copy(id_out, id, 32);
  if (tr_out) life_copy(tr_out, tr, 32);
  if (steps_out) *steps_out = step;
  if (concepts_out) *concepts_out = st->mind.has_facet ? st->mind.facet.nconcepts : 0;
  return total_reward;
}

LIFE_HD static void encode_receipt(LifeState* st, uint64_t seq, const uint8_t payload_digest[32],
                                  uint64_t ts, uint32_t* fault) {
  uint8_t* buf = st->row;
  uint32_t n = 0;
  const uint8_t tag[5] = {'R', 'C', 'P', 'T', '1'};
  put_bytes(buf, &n, ROW_CAP, tag, 5, fault);
  put_u64(buf, &n, ROW_CAP, seq, fault);
  const uint8_t actor[4] = {'m', 'i', 'n', 'd'};
  put_lp(buf, &n, ROW_CAP, actor, 4, fault);
  const uint8_t kind[13] = {'t', 'r', 'a', 'i', 'n', '-', 's', 'e', 's', 's', 'i', 'o', 'n'};
  put_lp(buf, &n, ROW_CAP, kind, 13, fault);
  put_bytes(buf, &n, ROW_CAP, payload_digest, 32, fault);
  if (n + 1 > ROW_CAP) {
    *fault = 1;
    return;
  }
  buf[n++] = 0; /* Accept */
  put_u64(buf, &n, ROW_CAP, ts, fault);
  if (n + 1 > ROW_CAP) {
    *fault = 1;
    return;
  }
  buf[n++] = 0; /* no locus */
  st->row_len = n;
}

LIFE_HD static void chain_append(LifeState* st, uint8_t head[32], uint32_t* fault) {
  uint8_t buf[32 + 16 + 32 + ROW_CAP];
  uint32_t n = 0;
  const uint8_t domain[17] = {'r', 'e', 'c', 'e', 'i', 'p', 't', '-', 'l', 'e',
                             'd', 'g', 'e', 'r', '/', 'v', '1'};
  const uint8_t rec[7] = {'/', 'r', 'e', 'c', 'o', 'r', 'd'};
  put_bytes(buf, &n, (uint32_t)sizeof(buf), domain, 17, fault);
  put_bytes(buf, &n, (uint32_t)sizeof(buf), rec, 7, fault);
  put_bytes(buf, &n, (uint32_t)sizeof(buf), head, 32, fault);
  put_bytes(buf, &n, (uint32_t)sizeof(buf), st->row, st->row_len, fault);
  life_sha256(buf, n, head);
}

LIFE_HD static void genesis_head(uint8_t out[32], uint32_t* fault) {
  uint8_t buf[64];
  uint32_t n = 0;
  const uint8_t domain[17] = {'r', 'e', 'c', 'e', 'i', 'p', 't', '-', 'l', 'e',
                             'd', 'g', 'e', 'r', '/', 'v', '1'};
  const uint8_t gen[8] = {'/', 'g', 'e', 'n', 'e', 's', 'i', 's'};
  const uint8_t gbytes[13] = {'f', 'i', 'r', 's', 't', '-', 'l', 'i', 'f', 'e', '/', 'v', '1'};
  put_bytes(buf, &n, 64, domain, 17, fault);
  put_bytes(buf, &n, 64, gen, 8, fault);
  put_bytes(buf, &n, 64, gbytes, 13, fault);
  life_sha256(buf, n, out);
}

LIFE_HD static void set_world(LifeState* st, int kind) {
  st->world_kind = kind;
  if (kind == WORLD_GRID) {
    st->world_name[0] = 'g';
    st->world_name[1] = 'r';
    st->world_name[2] = 'i';
    st->world_name[3] = 'd';
    st->world_name[4] = 0;
    st->world_name_len = 4;
  } else {
    st->world_name[0] = 'b';
    st->world_name[1] = 'a';
    st->world_name[2] = 'n';
    st->world_name[3] = 'd';
    st->world_name[4] = 'i';
    st->world_name[5] = 't';
    st->world_name[6] = 0;
    st->world_name_len = 6;
  }
}

LIFE_HD static int64_t evaluate_mind(LifeState* st, uint32_t* fault, int64_t* each) {
  life_copy(&st->mind_saved, &st->mind, (uint32_t)sizeof(Mind));
  int64_t total = 0;
  for (uint32_t i = 0; i < EVALS; i++) {
    life_copy(&st->mind, &st->mind_saved, (uint32_t)sizeof(Mind));
    uint64_t wseed = 1;
    if (st->world_kind == WORLD_GRID) wseed = 1ull + 1000000ull + (uint64_t)i * 13ull;
    world_new_for_session(st, wseed);
    int64_t reward = run_session(st, 100000ull + (uint64_t)i, 0, fault, 0, 0, 0, 0);
    if (each) each[i] = reward;
    total += reward;
  }
  life_copy(&st->mind, &st->mind_saved, (uint32_t)sizeof(Mind));
  return total;
}

LIFE_HD static void run_world_life(LifeState* st, LifeOut* out, int kind) {
  life_zero(st, (uint32_t)sizeof(LifeState));
  life_zero(out, (uint32_t)sizeof(LifeOut));
  uint32_t fault = 0;
  set_world(st, kind);
  mind_blank(&st->mind, 1);
  identity_digest(st, out->id_before, &fault);
  out->baseline_reward = evaluate_mind(st, &fault, out->eval_blank);

  mind_blank(&st->mind, 1);
  st->concept_referential = 0;
  st->total_steps = 0;
  st->apply_terminal_calls = 0;

  genesis_head(st->head, &fault);
  uint32_t chain_n = 0;
  const uint8_t magic[4] = {'R', 'L', 'D', 'G'};
  put_bytes(out->chain, &chain_n, CHAIN_CAP, magic, 4, &fault);
  if (chain_n + 1 <= CHAIN_CAP) out->chain[chain_n++] = 1;
  else fault = 1;
  put_u64(out->chain, &chain_n, CHAIN_CAP, SESSIONS, &fault);
  uint32_t root_at = chain_n;
  put_bytes(out->chain, &chain_n, CHAIN_CAP, st->head, 32, &fault);

  for (uint32_t session = 0; session < SESSIONS; session++) {
    world_new_for_session(st, 1);
    uint32_t steps = 0;
    uint32_t concepts = 0;
    int64_t reward = run_session(st, session, 1, &fault, out->session_id[session],
                                 out->session_tr[session], &steps, &concepts);
    out->session_reward[session] = reward;
    out->session_concepts[session] = concepts;
    out->session_steps[session] = steps;
    out->train_reward += reward;
    uint32_t pn = 0;
    const uint8_t life1[5] = {'L', 'I', 'F', 'E', '1'};
    put_bytes(st->payload, &pn, 128, life1, 5, &fault);
    put_u32(st->payload, &pn, 128, session, &fault);
    put_bytes(st->payload, &pn, 128, out->session_id[session], 32, &fault);
    put_bytes(st->payload, &pn, 128, out->session_tr[session], 32, &fault);
    put_u64(st->payload, &pn, 128, (uint64_t)out->session_reward[session], &fault);
    put_u64(st->payload, &pn, 128, (uint64_t)out->session_concepts[session], &fault);
    put_u32(st->payload, &pn, 128, out->session_steps[session], &fault);
    st->payload_len = pn;
    uint8_t pd[32];
    life_sha256(st->payload, st->payload_len, pd);
    encode_receipt(st, session, pd, session, &fault);
    chain_append(st, st->head, &fault);
    put_u64(out->chain, &chain_n, CHAIN_CAP, st->row_len, &fault);
    put_bytes(out->chain, &chain_n, CHAIN_CAP, st->row, st->row_len, &fault);
    put_bytes(out->chain, &chain_n, CHAIN_CAP, st->head, 32, &fault);
  }
  life_copy(out->root, st->head, 32);
  life_copy(out->chain + root_at, st->head, 32);
  out->chain_len = chain_n;
  out->concept_referential = st->concept_referential;
  out->total_steps = st->total_steps;
  out->apply_terminal_calls = st->apply_terminal_calls;
  out->trained_reward = evaluate_mind(st, &fault, out->eval_trained);
  identity_digest(st, out->id_after, &fault);
  out->steps = st->mind.has_facet ? st->mind.facet.steps : 0;
  out->concepts = st->mind.has_facet ? st->mind.facet.nconcepts : 0;
  out->fault = fault;
}

LIFE_HD static void run_bandit_life(LifeState* st, LifeOut* out) {
  run_world_life(st, out, WORLD_BANDIT);
}

LIFE_HD static void run_grid_life(LifeState* st, LifeOut* out) {
  run_world_life(st, out, WORLD_GRID);
}
