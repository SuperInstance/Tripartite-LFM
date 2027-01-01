// spasim-gpu-spec/v1 CUDA kernels for sm_89.
// Faithful port of the CPU reference src/sim.rs. Integer only.
// Signed right shifts use the spec §8.5 portable ASR form.
// Phase C pair scan is serial: cell ascending, i ascending, j ascending.
// RNG is consumed in pinned order: 6 draws/entity at init, 1/entity in
// phase A, 5/death in phase D. No atomics. No floats in the update.

#include <cuda_runtime.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define POS_SHIFT 16
#define XMASK ((int64_t)((1LL << 31) - 1))
#define W 32768LL
#define HALF_W 16384LL
#define CELL_SHIFT_FP 24
#define GRID_SIDE 128
#define NCELLS 16384
#define VMAX (1LL << 24)
#define THRUST (1LL << 18)
#define STEER_MAX (1LL << 17)
#define HMAX 1000LL
#define EMAX 1000LL
#define DMG 16LL
#define REGEN_E 2LL
#define REGEN_H 8LL
#define FEED_H 4LL
#define COLL_R_SUM2 2304LL
#define GOLDEN 0x9E3779B97F4A7C15ULL
#define NONE 0xFFFFFFFFu

#define MODE_CLUSTER 1
#define MODE_FAST 2

#define SEEK 5
#define FLEE 6
#define PURSUE 7
#define EVADE 8

__device__ __constant__ int64_t COST[16] = {0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 1, 2, 2, 2, 1, 0};

// Spec §8.5 portable ASR. Non-negative shifts use an unsigned shift so the
// result does not depend on implementation-defined signed >>.
__host__ __device__ static inline int64_t asr(int64_t v, int k) {
    if (v >= 0) {
        return (int64_t)(((uint64_t)v) >> k);
    }
    return (int64_t)(~(((uint64_t)(~v)) >> k));
}

// Left shift through unsigned bits: two's-complement, defined for negatives.
__host__ __device__ static inline int64_t shl1(int64_t v) {
    return (int64_t)(((uint64_t)v) << 1);
}

__host__ __device__ static inline int64_t clamp_v(int64_t v) {
    if (v > VMAX) return VMAX;
    if (v < -VMAX) return -VMAX;
    return v;
}

__host__ __device__ static inline int64_t clamp_steer(int64_t v) {
    if (v > STEER_MAX) return STEER_MAX;
    if (v < -STEER_MAX) return -STEER_MAX;
    return v;
}

__host__ __device__ static inline int64_t wrap_units(int64_t d) {
    if (d >= HALF_W) return d - W;
    if (d < -HALF_W) return d + W;
    return d;
}

__host__ __device__ static inline int64_t torus_and(int64_t v) {
    return (int64_t)(((uint64_t)v) & (uint64_t)XMASK);
}

__host__ __device__ static inline uint64_t smix(uint64_t k) {
    uint64_t z = k + GOLDEN;
    z ^= z >> 30;
    z *= 0xBF58476D1CE4E5B9ULL;
    z ^= z >> 27;
    z *= 0x94D049BB133111EBULL;
    z ^= z >> 31;
    return z;
}

__host__ __device__ static inline uint64_t rng_seed(uint64_t seed, uint64_t u) {
    uint64_t s = smix(seed + u * GOLDEN);
    return s == 0 ? GOLDEN : s;
}

__host__ __device__ static inline uint64_t rng_next(uint64_t *state) {
    uint64_t x = *state;
    x ^= x >> 12;
    x ^= x << 25;
    x ^= x >> 27;
    *state = x;
    return x * 0x2545F4914F6CDD1DULL;
}

__host__ __device__ static inline int better_d2(int64_t d2, uint32_t cand, int64_t cur_d2, uint32_t cur_idx) {
    return d2 < cur_d2 || (d2 == cur_d2 && (cur_idx == NONE || cand < cur_idx));
}

__host__ __device__ static inline int better_h(int64_t h, uint32_t cand, int64_t cur_h, uint32_t cur_idx) {
    return h < cur_h || (h == cur_h && (cur_idx == NONE || cand < cur_idx));
}

struct Dev {
    int U;
    int N;
    int mode;
    int u_base; // scenario universe index of slot 0
    uint64_t seed;
    int64_t *x, *y, *vx, *vy, *health, *energy;
    uint8_t *intent;
    uint64_t *rng, *rng0, *t, *dead, *born;
    uint32_t *cell_of, *counts, *starts, *cursor, *list, *best_idx, *minh_idx;
    int64_t *best_d2, *minh;
    uint8_t *canon;
    int canon_len;
};

static void ck(cudaError_t e, const char *what) {
    if (e != cudaSuccess) {
        fprintf(stderr, "CUDA %s: %s\n", what, cudaGetErrorString(e));
        exit(2);
    }
}

__global__ void k_init(Dev d) {
    int u = blockIdx.x * blockDim.x + threadIdx.x;
    if (u >= d.U) return;
    uint64_t st = rng_seed(d.seed, (uint64_t)(d.u_base + u));
    d.rng0[u] = st;
    int base = u * d.N;
    for (int e = 0; e < d.N; e++) {
        uint64_t r0 = rng_next(&st);
        uint64_t r1 = rng_next(&st);
        uint64_t r2 = rng_next(&st);
        uint64_t r3 = rng_next(&st);
        uint64_t r4 = rng_next(&st);
        (void)rng_next(&st); // r5 discarded, spec §7
        int i = base + e;
        if (d.mode == MODE_CLUSTER) {
            int sel = (int)((r0 >> 2) & 3);
            const int64_t cx[4] = {1LL << 29, 1LL << 29, (1LL << 30) + (1LL << 28), (1LL << 30) + (1LL << 28)};
            const int64_t cy[4] = {1LL << 29, (1LL << 30) + (1LL << 28), 1LL << 29, (1LL << 30) + (1LL << 28)};
            int64_t ox = (int64_t)((r0 >> 4) & ((1ULL << 20) - 1));
            int64_t oy = (int64_t)((r1 >> 4) & ((1ULL << 20) - 1));
            d.x[i] = torus_and(cx[sel] + ox);
            d.y[i] = torus_and(cy[sel] + oy);
        } else {
            d.x[i] = (int64_t)(r0 & (uint64_t)XMASK);
            d.y[i] = (int64_t)(r1 & (uint64_t)XMASK);
        }
        int64_t vx = (int64_t)(r2 & ((1ULL << 24) - 1)) - (1LL << 23);
        int64_t vy = (int64_t)(r3 & ((1ULL << 24) - 1)) - (1LL << 23);
        if (d.mode == MODE_FAST) {
            vx = clamp_v(asr(vx * 3, 1));
            vy = clamp_v(asr(vy * 3, 1));
        }
        d.vx[i] = vx;
        d.vy[i] = vy;
        d.health[i] = 512 + (int64_t)((r4 >> 8) & 255);
        d.intent[i] = (uint8_t)((r4 >> 16) & 15);
        d.energy[i] = EMAX;
    }
    d.rng[u] = st;
    d.t[u] = 0;
    d.dead[u] = 0;
    d.born[u] = 0;
}

// S2 hazard exhibit: rewind the stream to the post-seed position, discarding
// the 6N init draws. Not used by the gate.
__global__ void k_rewind_rng(Dev d) {
    int u = blockIdx.x * blockDim.x + threadIdx.x;
    if (u >= d.U) return;
    d.rng[u] = d.rng0[u];
}

__global__ void k_phase_a(Dev d) {
    int u = blockIdx.x * blockDim.x + threadIdx.x;
    if (u >= d.U) return;
    d.t[u] += 1;
    uint64_t st = d.rng[u];
    int base = u * d.N;
    for (int e = 0; e < d.N; e++) {
        uint64_t r = rng_next(&st);
        int i = base + e;
        if ((r & 7) == 0) {
            d.intent[i] = (uint8_t)((r >> 3) & 15);
        }
        d.energy[i] -= COST[d.intent[i]];
    }
    d.rng[u] = st;
}

__global__ void k_phase_b(Dev d) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    int total = d.U * d.N;
    if (idx >= total) return;
    uint8_t intent = d.intent[idx];
    int64_t vx = d.vx[idx];
    int64_t vy = d.vy[idx];
    int64_t health = d.health[idx];
    int64_t energy = d.energy[idx];
    switch (intent) {
        case 1: vx += THRUST; break;
        case 2: vx -= THRUST; break;
        case 3: vy += THRUST; break;
        case 4: vy -= THRUST; break;
        case 9:
            vx = shl1(vx);
            vy = shl1(vy);
            break;
        case 10:
            vx = asr(vx, 1);
            vy = asr(vy, 1);
            break;
        case 11: {
            int64_t a = vx, b = vy;
            vx = -b;
            vy = a;
            break;
        }
        case 12: {
            int64_t a = vx, b = vy;
            vx = b;
            vy = -a;
            break;
        }
        case 13: {
            int64_t h = health + REGEN_H;
            health = h < HMAX ? h : HMAX;
            break;
        }
        case 14:
            if (energy > 0) {
                int64_t h = health + FEED_H;
                health = h < HMAX ? h : HMAX;
                energy -= 1;
            }
            break;
        case 15:
            vx = 0;
            vy = 0;
            break;
        default:
            break;
    }
    vx = clamp_v(vx);
    vy = clamp_v(vy);
    int64_t x = torus_and(d.x[idx] + vx);
    int64_t y = torus_and(d.y[idx] + vy);
    d.vx[idx] = vx;
    d.vy[idx] = vy;
    d.health[idx] = health;
    d.energy[idx] = energy;
    d.x[idx] = x;
    d.y[idx] = y;
    d.cell_of[idx] = (uint32_t)((asr(y, CELL_SHIFT_FP) << 7) | asr(x, CELL_SHIFT_FP));
}

// One thread per universe. Pair scan order is the spec spine.
__global__ void k_phase_c(Dev d) {
    int u = blockIdx.x * blockDim.x + threadIdx.x;
    if (u >= d.U) return;
    int base = u * d.N;
    int cbase = u * NCELLS;
    int64_t *x = d.x + base;
    int64_t *y = d.y + base;
    int64_t *vx = d.vx + base;
    int64_t *vy = d.vy + base;
    int64_t *health = d.health + base;
    uint8_t *intent = d.intent + base;
    uint32_t *cell_of = d.cell_of + base;
    uint32_t *counts = d.counts + cbase;
    uint32_t *starts = d.starts + cbase;
    uint32_t *cursor = d.cursor + cbase;
    uint32_t *list = d.list + base;
    uint32_t *best_idx = d.best_idx + base;
    uint32_t *minh_idx = d.minh_idx + base;
    int64_t *best_d2 = d.best_d2 + base;
    int64_t *minh = d.minh + base;

    for (int c = 0; c < NCELLS; c++) counts[c] = 0;
    for (int e = 0; e < d.N; e++) counts[cell_of[e]] += 1;
    uint32_t run = 0;
    for (int c = 0; c < NCELLS; c++) {
        starts[c] = run;
        cursor[c] = run;
        run += counts[c];
    }
    for (int e = 0; e < d.N; e++) {
        uint32_t c = cell_of[e];
        list[cursor[c]] = (uint32_t)e;
        cursor[c] += 1;
    }
    for (int e = 0; e < d.N; e++) {
        best_idx[e] = NONE;
        best_d2[e] = INT64_MAX;
        minh_idx[e] = NONE;
        minh[e] = INT64_MAX;
    }
    for (int c = 0; c < NCELLS; c++) {
        int s = (int)starts[c];
        int en = s + (int)counts[c];
        for (int ai = s; ai < en; ai++) {
            int i = (int)list[ai];
            for (int aj = ai + 1; aj < en; aj++) {
                int j = (int)list[aj];
                int64_t dxu = wrap_units(asr(x[j] - x[i], POS_SHIFT));
                int64_t dyu = wrap_units(asr(y[j] - y[i], POS_SHIFT));
                int64_t d2 = dxu * dxu + dyu * dyu;
                if (better_d2(d2, (uint32_t)j, best_d2[i], best_idx[i])) {
                    best_d2[i] = d2;
                    best_idx[i] = (uint32_t)j;
                }
                if (better_d2(d2, (uint32_t)i, best_d2[j], best_idx[j])) {
                    best_d2[j] = d2;
                    best_idx[j] = (uint32_t)i;
                }
                int64_t hi = health[i];
                int64_t hj = health[j];
                if (better_h(hj, (uint32_t)j, minh[i], minh_idx[i])) {
                    minh[i] = hj;
                    minh_idx[i] = (uint32_t)j;
                }
                if (better_h(hi, (uint32_t)i, minh[j], minh_idx[j])) {
                    minh[j] = hi;
                    minh_idx[j] = (uint32_t)i;
                }
                if (d2 < COLL_R_SUM2) {
                    int64_t tx = vx[i];
                    vx[i] = vx[j];
                    vx[j] = tx;
                    int64_t ty = vy[i];
                    vy[i] = vy[j];
                    vy[j] = ty;
                    health[i] -= DMG;
                    health[j] -= DMG;
                }
            }
        }
    }
    for (int e = 0; e < d.N; e++) {
        uint32_t tgt = NONE;
        int64_t sign = 0;
        uint8_t in = intent[e];
        if (in == SEEK || in == FLEE) {
            tgt = best_idx[e];
            sign = (in == SEEK) ? 1 : -1;
        } else if (in == PURSUE || in == EVADE) {
            tgt = minh_idx[e];
            sign = (in == PURSUE) ? 1 : -1;
        }
        if (tgt == NONE) continue;
        int ti = (int)tgt;
        int64_t dxu = wrap_units(asr(x[ti] - x[e], POS_SHIFT));
        int64_t dyu = wrap_units(asr(y[ti] - y[e], POS_SHIFT));
        // Left shift through unsigned bits: dxu/dyu may be negative.
        int64_t sx = (int64_t)(((uint64_t)dxu) << 14);
        int64_t sy = (int64_t)(((uint64_t)dyu) << 14);
        vx[e] = clamp_v(vx[e] + clamp_steer(sign * sx));
        vy[e] = clamp_v(vy[e] + clamp_steer(sign * sy));
    }
}

__global__ void k_phase_d(Dev d) {
    int u = blockIdx.x * blockDim.x + threadIdx.x;
    if (u >= d.U) return;
    uint64_t st = d.rng[u];
    uint64_t dead = d.dead[u];
    uint64_t born = d.born[u];
    int base = u * d.N;
    for (int e = 0; e < d.N; e++) {
        int i = base + e;
        if (d.energy[i] < 0) {
            d.energy[i] = 0;
        } else {
            int64_t en = d.energy[i] + REGEN_E;
            d.energy[i] = en < EMAX ? en : EMAX;
        }
        if (d.health[i] <= 0) {
            dead += 1;
            born += 1;
            uint64_t r0 = rng_next(&st);
            uint64_t r1 = rng_next(&st);
            uint64_t r2 = rng_next(&st);
            uint64_t r3 = rng_next(&st);
            uint64_t r4 = rng_next(&st);
            d.x[i] = (int64_t)(r0 & (uint64_t)XMASK);
            d.y[i] = (int64_t)(r1 & (uint64_t)XMASK);
            d.vx[i] = (int64_t)(r2 & ((1ULL << 24) - 1)) - (1LL << 23);
            d.vy[i] = (int64_t)(r3 & ((1ULL << 24) - 1)) - (1LL << 23);
            d.health[i] = 512 + (int64_t)((r4 >> 8) & 255);
            d.intent[i] = (uint8_t)((r4 >> 16) & 15);
            d.energy[i] = EMAX;
        }
    }
    d.rng[u] = st;
    d.dead[u] = dead;
    d.born[u] = born;
}

__device__ static void put_u16(uint8_t *p, uint16_t v) {
    p[0] = (uint8_t)(v & 0xff);
    p[1] = (uint8_t)((v >> 8) & 0xff);
}

__device__ static void put_u64(uint8_t *p, uint64_t v) {
    for (int i = 0; i < 8; i++) p[i] = (uint8_t)((v >> (8 * i)) & 0xff);
}

__global__ void k_canonical(Dev d) {
    int u = blockIdx.x * blockDim.x + threadIdx.x;
    if (u >= d.U) return;
    uint8_t *b = d.canon + u * d.canon_len;
    b[0] = 'S'; b[1] = 'S'; b[2] = 'G'; b[3] = 'P'; b[4] = 'U'; b[5] = '1';
    put_u16(b + 6, (uint16_t)d.N);
    put_u64(b + 8, d.t[u]);
    put_u64(b + 16, d.dead[u]);
    put_u64(b + 24, d.born[u]);
    int off = 32;
    int base = u * d.N;
    const int64_t *cols[6] = {d.x, d.y, d.vx, d.vy, d.health, d.energy};
    for (int c = 0; c < 6; c++) {
        for (int e = 0; e < d.N; e++) {
            put_u64(b + off, (uint64_t)cols[c][base + e]);
            off += 8;
        }
    }
    for (int e = 0; e < d.N; e++) b[off++] = d.intent[base + e];
}

// ---- host SHA-256 (FIPS 180-4) ----

static const uint32_t SHA_K[64] = {
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2};

static uint32_t rotr(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }

typedef struct {
    uint32_t h[8];
    uint8_t buf[64];
    size_t buflen;
    uint64_t total;
} Sha256;

static void sha_compress(Sha256 *s, const uint8_t block[64]) {
    uint32_t w[64];
    for (int i = 0; i < 16; i++) {
        w[i] = ((uint32_t)block[4 * i] << 24) | ((uint32_t)block[4 * i + 1] << 16) |
               ((uint32_t)block[4 * i + 2] << 8) | (uint32_t)block[4 * i + 3];
    }
    for (int i = 16; i < 64; i++) {
        uint32_t s0 = rotr(w[i - 15], 7) ^ rotr(w[i - 15], 18) ^ (w[i - 15] >> 3);
        uint32_t s1 = rotr(w[i - 2], 17) ^ rotr(w[i - 2], 19) ^ (w[i - 2] >> 10);
        w[i] = w[i - 16] + s0 + w[i - 7] + s1;
    }
    uint32_t a = s->h[0], b = s->h[1], c = s->h[2], d = s->h[3];
    uint32_t e = s->h[4], f = s->h[5], g = s->h[6], hh = s->h[7];
    for (int i = 0; i < 64; i++) {
        uint32_t S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
        uint32_t ch = (e & f) ^ ((~e) & g);
        uint32_t t1 = hh + S1 + ch + SHA_K[i] + w[i];
        uint32_t S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
        uint32_t maj = (a & b) ^ (a & c) ^ (b & c);
        uint32_t t2 = S0 + maj;
        hh = g; g = f; f = e; e = d + t1;
        d = c; c = b; b = a; a = t1 + t2;
    }
    s->h[0] += a; s->h[1] += b; s->h[2] += c; s->h[3] += d;
    s->h[4] += e; s->h[5] += f; s->h[6] += g; s->h[7] += hh;
}

static void sha_init(Sha256 *s) {
    s->h[0] = 0x6a09e667; s->h[1] = 0xbb67ae85; s->h[2] = 0x3c6ef372; s->h[3] = 0xa54ff53a;
    s->h[4] = 0x510e527f; s->h[5] = 0x9b05688c; s->h[6] = 0x1f83d9ab; s->h[7] = 0x5be0cd19;
    s->buflen = 0;
    s->total = 0;
}

static void sha_update(Sha256 *s, const uint8_t *data, size_t n) {
    s->total += n;
    if (s->buflen) {
        size_t want = 64 - s->buflen;
        size_t take = n < want ? n : want;
        memcpy(s->buf + s->buflen, data, take);
        s->buflen += take;
        data += take;
        n -= take;
        if (s->buflen == 64) {
            sha_compress(s, s->buf);
            s->buflen = 0;
        }
    }
    while (n >= 64) {
        sha_compress(s, data);
        data += 64;
        n -= 64;
    }
    if (n) {
        memcpy(s->buf, data, n);
        s->buflen = n;
    }
}

static void sha_final(Sha256 *s, uint8_t out[32]) {
    uint64_t bit_len = s->total * 8;
    uint8_t pad[72];
    size_t r = s->buflen;
    size_t zeros = (55 + 64 - r) % 64;
    size_t padlen = 1 + zeros + 8;
    memset(pad, 0, sizeof pad);
    pad[0] = 0x80;
    for (int i = 0; i < 8; i++) pad[padlen - 1 - i] = (uint8_t)((bit_len >> (8 * i)) & 0xff);
    // padding must not count toward total; feed raw
    uint64_t saved = s->total;
    sha_update(s, pad, padlen);
    s->total = saved;
    for (int i = 0; i < 8; i++) {
        out[4 * i] = (uint8_t)(s->h[i] >> 24);
        out[4 * i + 1] = (uint8_t)(s->h[i] >> 16);
        out[4 * i + 2] = (uint8_t)(s->h[i] >> 8);
        out[4 * i + 3] = (uint8_t)(s->h[i]);
    }
}

static void hex32(const uint8_t d[32], char out[65]) {
    static const char *H = "0123456789abcdef";
    for (int i = 0; i < 32; i++) {
        out[2 * i] = H[d[i] >> 4];
        out[2 * i + 1] = H[d[i] & 15];
    }
    out[64] = 0;
}

static int sha_selftest(void) {
    Sha256 s;
    uint8_t out[32];
    char hex[65];
    sha_init(&s);
    sha_update(&s, (const uint8_t *)"abc", 3);
    sha_final(&s, out);
    hex32(out, hex);
    return strcmp(hex, "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad") == 0;
}

static int asr_selftest(void) {
    // Portable form must equal floor division by 2^k on sampled negatives and positives.
    const int64_t samples[] = {0, 1, -1, 2, -2, 3, -3, 255, -255, (1LL << 23), -(1LL << 23),
                               (1LL << 31) - 1, -((1LL << 31) - 1), 123456789LL, -123456789LL,
                               INT64_MIN + 1, INT64_MAX};
    int ks[] = {0, 1, 16, 24, 31, 63};
    int checked = 0;
    for (size_t i = 0; i < sizeof samples / sizeof samples[0]; i++) {
        for (size_t j = 0; j < sizeof ks / sizeof ks[0]; j++) {
            int64_t v = samples[i];
            int k = ks[j];
            int64_t got = asr(v, k);
            // floor div by 2^k via unsigned reconstruction of the spec identity
            int64_t want;
            if (k == 0) {
                want = v;
            } else if (k == 63) {
                want = (v >= 0) ? 0 : -1;
            } else if (v >= 0) {
                want = v / (1LL << k);
            } else {
                int64_t p = 1LL << k;
                int64_t q = v / p; // toward zero
                int64_t r = v % p;
                want = (r == 0) ? q : q - 1;
            }
            if (got != want) {
                fprintf(stderr, "ASR mismatch v=%lld k=%d got=%lld want=%lld\n",
                        (long long)v, k, (long long)got, (long long)want);
                return 0;
            }
            checked++;
        }
    }
    printf("ASR_SELFTEST checked=%d ok=1\n", checked);
    return 1;
}

static void *dalloc(size_t n) {
    void *p = NULL;
    ck(cudaMalloc(&p, n), "malloc");
    return p;
}

static Dev dev_alloc(int U, int N, int mode, uint64_t seed, int u_base) {
    Dev d;
    memset(&d, 0, sizeof d);
    d.U = U;
    d.N = N;
    d.mode = mode;
    d.u_base = u_base;
    d.seed = seed;
    d.canon_len = 32 + 49 * N;
    size_t un = (size_t)U * (size_t)N;
    size_t uc = (size_t)U * (size_t)NCELLS;
    d.x = (int64_t *)dalloc(un * 8);
    d.y = (int64_t *)dalloc(un * 8);
    d.vx = (int64_t *)dalloc(un * 8);
    d.vy = (int64_t *)dalloc(un * 8);
    d.health = (int64_t *)dalloc(un * 8);
    d.energy = (int64_t *)dalloc(un * 8);
    d.intent = (uint8_t *)dalloc(un);
    d.rng = (uint64_t *)dalloc((size_t)U * 8);
    d.rng0 = (uint64_t *)dalloc((size_t)U * 8);
    d.t = (uint64_t *)dalloc((size_t)U * 8);
    d.dead = (uint64_t *)dalloc((size_t)U * 8);
    d.born = (uint64_t *)dalloc((size_t)U * 8);
    d.cell_of = (uint32_t *)dalloc(un * 4);
    d.counts = (uint32_t *)dalloc(uc * 4);
    d.starts = (uint32_t *)dalloc(uc * 4);
    d.cursor = (uint32_t *)dalloc(uc * 4);
    d.list = (uint32_t *)dalloc(un * 4);
    d.best_idx = (uint32_t *)dalloc(un * 4);
    d.minh_idx = (uint32_t *)dalloc(un * 4);
    d.best_d2 = (int64_t *)dalloc(un * 8);
    d.minh = (int64_t *)dalloc(un * 8);
    d.canon = (uint8_t *)dalloc((size_t)U * (size_t)d.canon_len);
    return d;
}

static void dev_free(Dev *d) {
    cudaFree(d->x); cudaFree(d->y); cudaFree(d->vx); cudaFree(d->vy);
    cudaFree(d->health); cudaFree(d->energy); cudaFree(d->intent);
    cudaFree(d->rng); cudaFree(d->rng0); cudaFree(d->t); cudaFree(d->dead); cudaFree(d->born);
    cudaFree(d->cell_of); cudaFree(d->counts); cudaFree(d->starts); cudaFree(d->cursor);
    cudaFree(d->list); cudaFree(d->best_idx); cudaFree(d->minh_idx);
    cudaFree(d->best_d2); cudaFree(d->minh); cudaFree(d->canon);
}

static void snapshot(Dev d, uint8_t *host) {
    k_canonical<<<(d.U + 63) / 64, 64>>>(d);
    ck(cudaGetLastError(), "canonical");
    ck(cudaDeviceSynchronize(), "sync canon");
    ck(cudaMemcpy(host, d.canon, (size_t)d.U * (size_t)d.canon_len, cudaMemcpyDeviceToHost), "D2H");
}

// Run U universes. finals[u], tapes[u] filled. hazard!=0 rewinds RNG after init.
static void run_gpu_at(uint64_t seed, int mode, int N, int U, int u_base, int ticks, int hazard,
                       uint8_t finals[][32], uint8_t tapes[][32]) {
    Dev d = dev_alloc(U, N, mode, seed, u_base);
    uint8_t *host = (uint8_t *)malloc((size_t)U * (size_t)d.canon_len);
    if (!host) { fprintf(stderr, "host alloc\n"); exit(2); }
    Sha256 *tape = (Sha256 *)malloc((size_t)U * sizeof(Sha256));
    if (!tape) { fprintf(stderr, "tape alloc\n"); exit(2); }

    k_init<<<(U + 63) / 64, 64>>>(d);
    ck(cudaGetLastError(), "init");
    ck(cudaDeviceSynchronize(), "sync init");
    if (hazard) {
        k_rewind_rng<<<(U + 63) / 64, 64>>>(d);
        ck(cudaGetLastError(), "rewind");
        ck(cudaDeviceSynchronize(), "sync rewind");
    }
    snapshot(d, host);
    for (int u = 0; u < U; u++) {
        sha_init(&tape[u]);
        uint8_t dig[32];
        Sha256 one;
        sha_init(&one);
        sha_update(&one, host + (size_t)u * (size_t)d.canon_len, (size_t)d.canon_len);
        sha_final(&one, dig);
        sha_update(&tape[u], dig, 32);
        memcpy(finals[u], dig, 32);
    }
    for (int step = 0; step < ticks; step++) {
        k_phase_a<<<(U + 63) / 64, 64>>>(d);
        ck(cudaGetLastError(), "A");
        int total = U * N;
        k_phase_b<<<(total + 255) / 256, 256>>>(d);
        ck(cudaGetLastError(), "B");
        k_phase_c<<<(U + 63) / 64, 64>>>(d);
        ck(cudaGetLastError(), "C");
        k_phase_d<<<(U + 63) / 64, 64>>>(d);
        ck(cudaGetLastError(), "D");
        ck(cudaDeviceSynchronize(), "sync tick");
        snapshot(d, host);
        for (int u = 0; u < U; u++) {
            uint8_t dig[32];
            Sha256 one;
            sha_init(&one);
            sha_update(&one, host + (size_t)u * (size_t)d.canon_len, (size_t)d.canon_len);
            sha_final(&one, dig);
            sha_update(&tape[u], dig, 32);
            memcpy(finals[u], dig, 32);
        }
    }
    for (int u = 0; u < U; u++) sha_final(&tape[u], tapes[u]);
    free(host);
    free(tape);
    dev_free(&d);
}

// ---- golden parser (one KAT per line, frozen file) ----

typedef struct {
    char name[64];
    uint64_t seed;
    int mode, n, ticks, u, batched;
    char final_digest[65];
    char run_digest[65];
    char per_final[64][65];
    char per_run[64][65];
    int n_final;
} Kat;

static const char *field_str(const char *line, const char *key, char *out, size_t cap) {
    char pat[64];
    snprintf(pat, sizeof pat, "\"%s\": \"", key);
    const char *p = strstr(line, pat);
    if (!p) return NULL;
    p += strlen(pat);
    size_t i = 0;
    while (*p && *p != '"' && i + 1 < cap) out[i++] = *p++;
    out[i] = 0;
    return out;
}

static long field_num(const char *line, const char *key) {
    char pat[64];
    snprintf(pat, sizeof pat, "\"%s\": ", key);
    const char *p = strstr(line, pat);
    if (!p) { fprintf(stderr, "missing %s\n", key); exit(2); }
    p += strlen(pat);
    return strtol(p, NULL, 10);
}

static int field_hex_array(const char *line, const char *key, char out[][65], int maxn) {
    char pat[64];
    snprintf(pat, sizeof pat, "\"%s\": [", key);
    const char *p = strstr(line, pat);
    if (!p) return 0;
    p += strlen(pat);
    int n = 0;
    while (*p && *p != ']' && n < maxn) {
        if (*p == '"') {
            p++;
            int i = 0;
            while (*p && *p != '"' && i < 64) out[n][i++] = *p++;
            out[n][i] = 0;
            if (i == 64) n++;
            if (*p == '"') p++;
        } else {
            p++;
        }
    }
    return n;
}

static int load_kats(const char *path, Kat kats[10]) {
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); exit(2); }
    char *line = NULL;
    size_t cap = 0;
    int n = 0;
    while (getline(&line, &cap, f) != -1) {
        if (!strstr(line, "\"name\":")) continue;
        if (n >= 10) break;
        Kat *k = &kats[n];
        memset(k, 0, sizeof *k);
        field_str(line, "name", k->name, sizeof k->name);
        // seed is a bare number; field_num stops at non-digit via strtol
        k->seed = (uint64_t)field_num(line, "seed");
        k->mode = (int)field_num(line, "mode");
        k->n = (int)field_num(line, "n");
        k->ticks = (int)field_num(line, "ticks");
        k->u = (int)field_num(line, "u");
        k->batched = strstr(line, "\"batched\": true") != NULL;
        field_str(line, "final_digest", k->final_digest, sizeof k->final_digest);
        field_str(line, "run_digest", k->run_digest, sizeof k->run_digest);
        k->n_final = field_hex_array(line, "per_universe_final", k->per_final, 64);
        int nr = field_hex_array(line, "per_universe_run", k->per_run, 64);
        if (k->n_final != k->u || nr != k->u) {
            fprintf(stderr, "KAT %s universe digest count mismatch\n", k->name);
            exit(2);
        }
        n++;
    }
    free(line);
    fclose(f);
    return n;
}

static void warmup(void) {
    // Non-KAT device warmup. Shape is outside the golden set.
    uint8_t finals[1][32];
    uint8_t tapes[1][32];
    run_gpu_at(1, 0, 4, 1, 0, 2, 0, finals, tapes);
}

typedef struct {
    uint8_t finals[64][32];
    uint8_t tapes[64][32];
} DigSet;

static int same_set(const DigSet *a, const DigSet *b, int U) {
    for (int u = 0; u < U; u++) {
        if (memcmp(a->finals[u], b->finals[u], 32) || memcmp(a->tapes[u], b->tapes[u], 32)) return 0;
    }
    return 1;
}

// One universe whose scenario index is u_index (spec §5).
static void run_gpu_index(uint64_t seed, int u_index, int mode, int N, int ticks,
                          uint8_t final_d[32], uint8_t tape_d[32]) {
    uint8_t finals[1][32];
    uint8_t tapes[1][32];
    run_gpu_at(seed, mode, N, 1, u_index, ticks, 0, finals, tapes);
    memcpy(final_d, finals[0], 32);
    memcpy(tape_d, tapes[0], 32);
}

static int report_kat(const Kat *k, const DigSet *got) {
    int ok = 1;
    int U = k->batched ? k->u : 1;
    for (int i = 0; i < U; i++) {
        char fh[65], th[65];
        hex32(got->finals[i], fh);
        hex32(got->tapes[i], th);
        int hit = strcmp(fh, k->per_final[i]) == 0 && strcmp(th, k->per_run[i]) == 0;
        ok &= hit;
        printf("%s u%d final=%s tape=%s ok=%d\n", k->name, i, fh, th, hit);
    }
    return ok;
}

static int cmd_gate(const char *goldens, const char *only_name) {
    if (!sha_selftest()) {
        fprintf(stderr, "SHA-256 self-test failed\n");
        return 2;
    }
    if (!asr_selftest()) return 2;
    Kat kats[10];
    int nk = load_kats(goldens, kats);
    if (nk != 10) {
        fprintf(stderr, "expected 10 KATs, got %d\n", nk);
        return 2;
    }
    warmup();
    int ok_n = 0, fail_n = 0;
    for (int ki = 0; ki < 10; ki++) {
        Kat *k = &kats[ki];
        if (only_name && strcmp(only_name, k->name) != 0) continue;
        DigSet got;
        int rerun_ok = 0, identity_ok = 1;
        if (k->batched) {
            DigSet again;
            run_gpu_at(k->seed, k->mode, k->n, k->u, 0, k->ticks, 0, got.finals, got.tapes);
            run_gpu_at(k->seed, k->mode, k->n, k->u, 0, k->ticks, 0, again.finals, again.tapes);
            rerun_ok = same_set(&got, &again, k->u);
            for (int i = 0; i < k->u; i++) {
                uint8_t f[32], t[32];
                run_gpu_index(k->seed, i, k->mode, k->n, k->ticks, f, t);
                if (memcmp(f, got.finals[i], 32) || memcmp(t, got.tapes[i], 32)) identity_ok = 0;
            }
        } else {
            DigSet again;
            run_gpu_at(k->seed, k->mode, k->n, 1, 0, k->ticks, 0, got.finals, got.tapes);
            run_gpu_at(k->seed, k->mode, k->n, 1, 0, k->ticks, 0, again.finals, again.tapes);
            rerun_ok = same_set(&got, &again, 1);
        }
        int golden_ok = report_kat(k, &got);
        if (golden_ok && rerun_ok && identity_ok) {
            ok_n++;
            printf("%s PASS golden=1 rerun=1 batch_vs_singles=1\n", k->name);
        } else {
            fail_n++;
            printf("%s FAIL golden=%d rerun=%d batch_vs_singles=%d\n",
                   k->name, golden_ok, rerun_ok, identity_ok);
        }
    }
    int scored = only_name ? 1 : 10;
    printf("RESULT ok=%d failed=%d scored=%d\n", ok_n, fail_n, scored);
    return fail_n == 0 ? 0 : 1;
}

static int cmd_hazard(const char *goldens) {
    Kat kats[10];
    if (load_kats(goldens, kats) != 10) return 2;
    Kat *k = &kats[0];
    DigSet honest, hazard;
    run_gpu_at(k->seed, k->mode, k->n, 1, 0, k->ticks, 0, honest.finals, honest.tapes);
    run_gpu_at(k->seed, k->mode, k->n, 1, 0, 1, 1, hazard.finals, hazard.tapes);
    char hf[65], ht[65], zf[65];
    hex32(honest.finals[0], hf);
    hex32(honest.tapes[0], ht);
    hex32(hazard.finals[0], zf);
    int honest_ok = strcmp(hf, k->final_digest) == 0 && strcmp(ht, k->run_digest) == 0;
    int diverged = strcmp(zf, k->final_digest) != 0;
    // Also compare hazard tick-1 final against honest tick-1 by running honest 1 tick.
    DigSet honest1;
    run_gpu_at(k->seed, k->mode, k->n, 1, 0, 1, 0, honest1.finals, honest1.tapes);
    char h1[65];
    hex32(honest1.finals[0], h1);
    int tick1_diverged = strcmp(zf, h1) != 0;
    printf("HAZARD honest_kat01 final=%s tape=%s match_golden=%d\n", hf, ht, honest_ok);
    printf("HAZARD rewind_after_init tick1_final=%s honest_tick1=%s diverged_from_honest_tick1=%d\n",
           zf, h1, tick1_diverged);
    printf("HAZARD_RESULT diverged=%d honest_match=%d\n", tick1_diverged, honest_ok);
    (void)diverged;
    return (honest_ok && tick1_diverged) ? 0 : 1;
}

// F_1 = sha256(SSGPU1 bytes after tick 1 || rng_state little-endian u64).
static void finer_digest(const uint8_t *canon, int canon_len, uint64_t rng, uint8_t out[32]) {
    Sha256 s;
    sha_init(&s);
    sha_update(&s, canon, (size_t)canon_len);
    uint8_t le[8];
    for (int i = 0; i < 8; i++) le[i] = (uint8_t)((rng >> (8 * i)) & 0xffu);
    sha_update(&s, le, 8);
    sha_final(&s, out);
}

// Tick-1 D_1, post-tick RNG state, and F_1. hazard!=0 rewinds after init.
static void run_tick1_obs(uint64_t seed, int mode, int N, int U, int hazard,
                          uint8_t d1[][32], uint64_t rng_out[], uint8_t f1[][32]) {
    Dev d = dev_alloc(U, N, mode, seed, 0);
    uint8_t *host = (uint8_t *)malloc((size_t)U * (size_t)d.canon_len);
    if (!host) { fprintf(stderr, "host alloc\n"); exit(2); }

    k_init<<<(U + 63) / 64, 64>>>(d);
    ck(cudaGetLastError(), "init");
    ck(cudaDeviceSynchronize(), "sync init");
    if (hazard) {
        k_rewind_rng<<<(U + 63) / 64, 64>>>(d);
        ck(cudaGetLastError(), "rewind");
        ck(cudaDeviceSynchronize(), "sync rewind");
    }
    k_phase_a<<<(U + 63) / 64, 64>>>(d);
    ck(cudaGetLastError(), "A");
    int total = U * N;
    k_phase_b<<<(total + 255) / 256, 256>>>(d);
    ck(cudaGetLastError(), "B");
    k_phase_c<<<(U + 63) / 64, 64>>>(d);
    ck(cudaGetLastError(), "C");
    k_phase_d<<<(U + 63) / 64, 64>>>(d);
    ck(cudaGetLastError(), "D");
    ck(cudaDeviceSynchronize(), "sync tick");
    snapshot(d, host);
    uint64_t rng_host[64];
    ck(cudaMemcpy(rng_host, d.rng, (size_t)U * sizeof(uint64_t), cudaMemcpyDeviceToHost), "D2H rng");
    for (int u = 0; u < U; u++) {
        Sha256 one;
        sha_init(&one);
        sha_update(&one, host + (size_t)u * (size_t)d.canon_len, (size_t)d.canon_len);
        sha_final(&one, d1[u]);
        rng_out[u] = rng_host[u];
        finer_digest(host + (size_t)u * (size_t)d.canon_len, d.canon_len, rng_host[u], f1[u]);
    }
    free(host);
    dev_free(&d);
}

// Strengthened S2 observable: tick-1 F_1 plus spec tape over TICKS.
static int cmd_s2fine(int argc, char **argv) {
    if (argc != 7) {
        fprintf(stderr, "usage: spasim_sm89 s2fine SEED MODE N U TICKS\n");
        return 2;
    }
    uint64_t seed = strtoull(argv[2], NULL, 10);
    int mode = atoi(argv[3]);
    int N = atoi(argv[4]);
    int U = atoi(argv[5]);
    int ticks = atoi(argv[6]);
    if (N < 1 || N > 4096 || U < 1 || U > 64 || ticks < 1 || mode < 0 || mode > 2) {
        fprintf(stderr, "s2fine bounds: mode 0..2, N 1..4096, U 1..64, ticks >= 1\n");
        return 2;
    }
    warmup();
    uint8_t p_d1[64][32], r_d1[64][32], p_f1[64][32], r_f1[64][32];
    uint64_t p_rng[64], r_rng[64];
    uint8_t p_final[64][32], r_final[64][32], p_tape[64][32], r_tape[64][32];
    run_tick1_obs(seed, mode, N, U, 0, p_d1, p_rng, p_f1);
    run_tick1_obs(seed, mode, N, U, 1, r_d1, r_rng, r_f1);
    run_gpu_at(seed, mode, N, U, 0, ticks, 0, p_final, p_tape);
    run_gpu_at(seed, mode, N, U, 0, ticks, 1, r_final, r_tape);
    int f1_caught = 0, tape_caught = 0, d1_caught = 0;
    for (int u = 0; u < U; u++) {
        char pd1[65], rd1[65], pf1[65], rf1[65], pfin[65], rfin[65], pt[65], rt[65];
        hex32(p_d1[u], pd1); hex32(r_d1[u], rd1);
        hex32(p_f1[u], pf1); hex32(r_f1[u], rf1);
        hex32(p_final[u], pfin); hex32(r_final[u], rfin);
        hex32(p_tape[u], pt); hex32(r_tape[u], rt);
        int d1_div = memcmp(p_d1[u], r_d1[u], 32) != 0;
        int f1_div = memcmp(p_f1[u], r_f1[u], 32) != 0;
        int tape_div = memcmp(p_tape[u], r_tape[u], 32) != 0;
        d1_caught += d1_div;
        f1_caught += f1_div;
        tape_caught += tape_div;
        printf("s2fine u%d pinned_D1=%s rewind_D1=%s D1_diverged=%d pinned_rng=%llu rewind_rng=%llu pinned_F1=%s rewind_F1=%s F1_diverged=%d\n",
               u, pd1, rd1, d1_div,
               (unsigned long long)p_rng[u], (unsigned long long)r_rng[u],
               pf1, rf1, f1_div);
        printf("s2tape u%d ticks=%d pinned_final=%s rewind_final=%s pinned_tape=%s rewind_tape=%s tape_diverged=%d\n",
               u, ticks, pfin, rfin, pt, rt, tape_div);
    }
    printf("RESULT scored=%d d1_caught=%d f1_caught=%d tape_caught=%d\n",
           U, d1_caught, f1_caught, tape_caught);
    return 0;
}

// Host runner for shapes outside the golden file.
// hazard 0: pinned order. hazard 1: rewind the stream after init.
static int cmd_run(int argc, char **argv) {
    if (argc < 7 || argc > 8) {
        fprintf(stderr, "usage: spasim_sm89 run SEED MODE N U TICKS [hazard]\n");
        return 2;
    }
    uint64_t seed = strtoull(argv[2], NULL, 10);
    int mode = atoi(argv[3]);
    int N = atoi(argv[4]);
    int U = atoi(argv[5]);
    int ticks = atoi(argv[6]);
    int hazard = (argc == 8) ? atoi(argv[7]) : 0;
    if (N < 1 || N > 4096 || U < 1 || U > 64 || ticks < 0 || mode < 0 || mode > 2 ||
        (hazard != 0 && hazard != 1)) {
        fprintf(stderr, "run bounds: mode 0..2, N 1..4096, U 1..64, ticks >= 0, hazard 0|1\n");
        return 2;
    }
    warmup();
    uint8_t finals[64][32];
    uint8_t tapes[64][32];
    run_gpu_at(seed, mode, N, U, 0, ticks, hazard, finals, tapes);
    for (int u = 0; u < U; u++) {
        char fh[65], th[65];
        hex32(finals[u], fh);
        hex32(tapes[u], th);
        printf("run u%d final=%s tape=%s hazard=%d\n", u, fh, th, hazard);
    }
    printf("RESULT ok=1 u=%d hazard=%d\n", U, hazard);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: spasim_sm89 gate GOLDENS [KATNAME] | hazard GOLDENS | run SEED MODE N U TICKS [hazard] | s2fine SEED MODE N U TICKS | selftest\n");
        return 2;
    }
    if (strcmp(argv[1], "selftest") == 0) {
        int sha = sha_selftest();
        int asr_ok = asr_selftest();
        printf("SELFTEST sha=%d asr=%d\n", sha, asr_ok);
        return (sha && asr_ok) ? 0 : 1;
    }
    if (strcmp(argv[1], "gate") == 0 && (argc == 3 || argc == 4)) {
        return cmd_gate(argv[2], argc == 4 ? argv[3] : NULL);
    }
    if (strcmp(argv[1], "hazard") == 0 && argc == 3) {
        return cmd_hazard(argv[2]);
    }
    if (strcmp(argv[1], "run") == 0) {
        return cmd_run(argc, argv);
    }
    if (strcmp(argv[1], "s2fine") == 0) {
        return cmd_s2fine(argc, argv);
    }
    fprintf(stderr, "usage: spasim_sm89 gate GOLDENS [KATNAME] | hazard GOLDENS | run SEED MODE N U TICKS [hazard] | s2fine SEED MODE N U TICKS | selftest\n");
    return 2;
}
