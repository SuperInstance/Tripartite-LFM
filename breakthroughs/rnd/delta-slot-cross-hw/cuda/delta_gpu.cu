// delta_gpu.cu -- CUDA side of spike P0.3 (delta-slot-cross-hw).
//
// Three integer-only kernels, all built for sm_89 (RTX 4050, Ada Lovelace):
//
//   MODE_LIMB  (1) : two-limb Q32.32 accumulate with the SAME 32-bit carry /
//                    borrow sequence as the published crate's
//                    Q32::add_frac / Q32::sub_frac (PTX add.cc/addc,
//                    sub.cc/subc). Fixed-order butterfly reduction, NO atomics.
//   MODE_WMMA  (2) : the design-doc path -- byte-sliced INT8 Tensor-Core
//                    projection (mma.sync m16n8k16 via the wmma API), one
//                    accumulator plane per (chirp, byte-plane).
//   MODE_PROBE (3) : a magnitude probe (127 x 127) that locates the s32
//                    accumulator wrap boundary of the mma path.
//
// DETERMINISM RULES OBSERVED HERE:
//   * No floating point anywhere (no float, no half, no FMA).
//   * No atomicAdd / atomicMax in any reduction. Global atomics make the
//     reduction order depend on the hardware's scheduling, which is exactly
//     what destroys bit-reproducibility (the fleet measured float atomicAdd
//     100/100 nondeterministic). Every reduction below is a FIXED ORDER.
//   * The FNV-1a128 receipt is a sequential multiply-xor chain, so it is
//     computed by ONE thread over the 48 slot bytes; it cannot be warp
//     reduced (an XOR-shuffle fold would not compute FNV-1a).
//   * No clock, no timestamp, no SM id, no occupancy enters any output.
//
// The reduction order of MODE_LIMB is documented in the RESULTS file:
//   each lane accumulates the trits of the words it owns in ASCENDING trit
//   index, then a 5-step XOR-butterfly folds the 32 lane partials.
//
// NOTE on the ORDER lemma: the two-limb add/sub is exact modulo 2^64, so the
// partitioned sum and the sequential sum are the SAME 64 bits. The fixed order
// above is therefore not a source of luck -- it is belt and braces.

#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <mma.h>

using namespace nvcuda;

#define MODE_LIMB  1
#define MODE_WMMA  2
#define MODE_PROBE 3

#define TRITS_PER_WORD 16u
#define CHIRP_C  0x9E3779B9u
#define CHIRP_C2 0x85EBCA6Bu

#define ERR(code) do { cudaError_t e_ = (code); if (e_ != cudaSuccess) { \
    fprintf(stderr, "CUDA error %s at %s:%d\n", cudaGetErrorString(e_), __FILE__, __LINE__); \
    return 2; } } while (0)

// ------------------- the certified K bounds, enforced at runtime -------------
//
// MODE_LIMB: the two-limb accumulate is exact modulo 2^64 for ANY K, but the
// checked i64 oracle used as a second CPU implementation is only valid while
// the exact sum fits in i64, i.e. K * 2^32 < 2^63 -> K < 2^31.
//
#define LIMB_MAX_K 2147483648u
//
// MODE_WMMA: the byte-sliced mma path accumulates into an s32 accumulator.
// One operand is a trit weight (|w| <= 1) and the other is a signed byte
// (|b| <= 128), so the per-element product is bounded by 128 and the
// accumulator cannot wrap while K * 128 <= 2^31-1, i.e.
// K <= floor((2^31-1)/128) = 16,777,215.
//
#define WMMA_MAX_K 16777215u
//
// The audit's K=133,144 bound is the s8 x s8 bound (127*127 per element); it
// is what MODE_PROBE measures. It is a property of that FORMULATION, not of
// the hardware: with a weight operand of magnitude <= 1 the bound is 25x
// larger.
//
#define PROBE_MAX_K 133152u

// ---------------------------------------------------------------- inputs ---
// These MUST match src/ternary.rs byte-for-byte.
__device__ __forceinline__ uint32_t splitmix32(uint32_t x) {
    uint32_t v = x + 0x9e3779b9u;
    v = (v ^ (v >> 16)) * 0x21f0aaadu;
    v = (v ^ (v >> 15)) * 0x735a2d97u;
    return v ^ (v >> 15);
}

__device__ __forceinline__ uint32_t tile_word(uint32_t base, uint32_t seed) {
    uint32_t w = 0u;
    #pragma unroll
    for (uint32_t j = 0; j < TRITS_PER_WORD; ++j) {
        uint32_t code = splitmix32(base + j + seed) & 3u;
        if (code == 3u) code = 0u;
        w |= (code & 3u) << (2u * j);
    }
    return w;
}

__device__ __forceinline__ int32_t code_weight(uint32_t code) {
    return (code == 1u) ? 1 : ((code == 2u) ? -1 : 0);
}

// ------------------------------------------------- Q32.32 two-limb add/sub ---
// The EXACT carry/borrow sequence of Q32::add_frac / Q32::sub_frac.
__device__ __forceinline__ void q32_add_frac(uint32_t &lo, uint32_t &hi, uint32_t f) {
    uint32_t z = 0u, nlo, nhi;
    // Operand numbering: %0 nlo (out), %1 nhi (out), %2 lo, %3 f, %4 hi, %5 z.
    // The two instructions live in ONE asm block so the carry flag cannot be
    // clobbered by anything in between.
    asm volatile("{\n\t"
                 "add.cc.u32 %0, %2, %3;\n\t"
                 "addc.u32 %1, %4, %5;\n\t"
                 "}\n"
                 : "=r"(nlo), "=r"(nhi)
                 : "r"(lo), "r"(f), "r"(hi), "r"(z));
    lo = nlo; hi = nhi;
}

__device__ __forceinline__ void q32_sub_frac(uint32_t &lo, uint32_t &hi, uint32_t f) {
    uint32_t z = 0u, nlo, nhi;
    // %0 nlo (out), %1 nhi (out), %2 lo, %3 f, %4 hi, %5 z.
    asm volatile("{\n\t"
                 "sub.cc.u32 %0, %2, %3;\n\t"
                 "subc.u32 %1, %4, %5;\n\t"
                 "}\n"
                 : "=r"(nlo), "=r"(nhi)
                 : "r"(lo), "r"(f), "r"(hi), "r"(z));
    lo = nlo; hi = nhi;
}

// 64-bit wrapping add of two two-limb values (same semantics, explicit carry).
__device__ __forceinline__ void q64_add(uint32_t &lo, uint32_t &hi, uint32_t olo, uint32_t ohi) {
    uint32_t nlo = lo + olo;
    uint32_t carry = (nlo < lo) ? 1u : 0u;
    lo = nlo;
    hi = hi + ohi + carry;
}

// ----------------------------------------------------------- FNV-1a 128 ---
// The published crate's 32-bit-limb algorithm, verbatim. Non-cryptographic.
//
// TRAP (measured on this box, see RESULTS-P03.md finding 3): the prime
// multiply's carry out of a 64-bit half is up to 0x13b (315), NOT 1. A
// "two 64-bit halves" reformulation that captures a single carry bit computes
// the low 64 bits CORRECTLY and the high 64 bits WRONG (observed delta 0x99 on
// the golden slot). Hence: same 32-bit limbs as the CPU, no reformulation.
__device__ __forceinline__ void fnv1a128_gpu(const uint8_t *bytes, int n, uint8_t out[16]) {
    uint32_t l0 = 0x6295c58du, l1 = 0x62b82175u, l2 = 0x07bb0142u, l3 = 0x6c62272eu;
    for (int i = 0; i < n; ++i) {
        l0 ^= (uint32_t)bytes[i];
        const uint32_t h0 = l0, h1 = l1, h2 = l2, h3 = l3;
        uint64_t t = (uint64_t)h0 * 0x13bULL;
        const uint32_t r0 = (uint32_t)t;
        uint32_t carry = (uint32_t)(t >> 32);
        t = (uint64_t)h1 * 0x13bULL + carry;
        const uint32_t r1 = (uint32_t)t;
        carry = (uint32_t)(t >> 32);
        t = (uint64_t)h2 * 0x13bULL + carry;
        const uint32_t r2 = (uint32_t)t;
        carry = (uint32_t)(t >> 32);
        t = (uint64_t)h3 * 0x13bULL + carry;
        const uint32_t r3 = (uint32_t)t;
        const uint32_t s2 = (h0 & 0xFFu) << 24;
        const uint32_t s3 = (h0 >> 8) | ((h1 & 0xFFu) << 24);
        const uint32_t a2 = r2 + s2;
        const uint32_t cy = (a2 < r2) ? 1u : 0u;
        const uint32_t a3 = r3 + s3 + cy;
        l0 = r0; l1 = r1; l2 = a2; l3 = a3;
    }
    #pragma unroll
    for (int i = 0; i < 4; ++i) {
        out[0 + i] = (uint8_t)((l3 >> (24 - 8 * i)) & 0xFFu);
        out[4 + i] = (uint8_t)((l2 >> (24 - 8 * i)) & 0xFFu);
        out[8 + i] = (uint8_t)((l1 >> (24 - 8 * i)) & 0xFFu);
        out[12 + i] = (uint8_t)((l0 >> (24 - 8 * i)) & 0xFFu);
    }
}

__device__ __forceinline__ void put_u32(uint8_t *p, uint32_t v) {
    p[0] = (uint8_t)(v & 0xFFu); p[1] = (uint8_t)((v >> 8) & 0xFFu);
    p[2] = (uint8_t)((v >> 16) & 0xFFu); p[3] = (uint8_t)((v >> 24) & 0xFFu);
}
__device__ __forceinline__ void put_u64(uint8_t *p, uint64_t v) {
    put_u32(p, (uint32_t)(v & 0xFFFFFFFFULL));
    put_u32(p + 4, (uint32_t)(v >> 32));
}

// Build the 48-byte DELTA_SLOT: cmd_type 11, id = seed, timestamp = t,
// data_a = dot, data_b = dot2, result = 0, batch_data = (tie<<32)|replica.
__device__ __forceinline__ void build_slot(uint8_t slot[48], uint32_t seed, uint64_t ts,
                                           uint64_t dot, uint64_t dot2) {
    put_u32(slot + 0, 11u);
    put_u32(slot + 4, seed);
    put_u64(slot + 8, ts);
    put_u64(slot + 16, dot);
    put_u64(slot + 24, dot2);
    put_u64(slot + 32, 0ULL);
    put_u64(slot + 40, 1ULL);   // tie = 0, replica = 1
}

// ------------------------------------------------------------- the jobs ---
struct Job { uint32_t seed, k, t, flags; };

// =========================================================== MODE_LIMB =====
// One warp per job. Each lane owns whole words (16 trits), strided by 32.
__global__ void kern_limb(const Job *jobs, int n_jobs, uint64_t *out) {
    const int lane = threadIdx.x & 31;
    const int warps_per_block = blockDim.x >> 5;
    const int warp_in_block = threadIdx.x >> 5;
    const int total_warps = gridDim.x * warps_per_block;
    const int warp_id = blockIdx.x * warps_per_block + warp_in_block;

    for (int job = warp_id; job < n_jobs; job += total_warps) {
        const uint32_t seed = jobs[job].seed;
        const uint32_t K = jobs[job].k;
        const uint32_t T = jobs[job].t;

        uint32_t lo1 = 0u, hi1 = 0u, lo2 = 0u, hi2 = 0u;
        const uint32_t nwords = (K + 15u) / 16u;

        for (uint32_t w = lane; w < nwords; w += 32u) {
            const uint32_t word = tile_word(w * 16u, seed);
            #pragma unroll
            for (uint32_t j = 0; j < 16u; ++j) {
                const uint32_t i = w * 16u + j;
                if (i >= K) break;
                const uint32_t code = (word >> (2u * j)) & 3u;
                if (code == 0u) continue;
                const uint32_t base = i + T;
                const uint32_t x1 = base * CHIRP_C;
                const uint32_t x2 = base * CHIRP_C2;
                if (code == 1u) {
                    q32_add_frac(lo1, hi1, x1);
                    q32_add_frac(lo2, hi2, x2);
                } else {
                    q32_sub_frac(lo1, hi1, x1);
                    q32_sub_frac(lo2, hi2, x2);
                }
            }
        }
        __syncwarp();

        // Fixed-order XOR butterfly: 5 steps, every lane ends with the total.
        for (int off = 1; off < 32; off <<= 1) {
            uint32_t o1 = __shfl_xor_sync(0xffffffffu, lo1, off);
            uint32_t p1 = __shfl_xor_sync(0xffffffffu, hi1, off);
            uint32_t o2 = __shfl_xor_sync(0xffffffffu, lo2, off);
            uint32_t p2 = __shfl_xor_sync(0xffffffffu, hi2, off);
            uint32_t nlo1 = lo1 + o1; uint32_t c1 = (nlo1 < lo1) ? 1u : 0u;
            uint32_t nlo2 = lo2 + o2; uint32_t c2 = (nlo2 < lo2) ? 1u : 0u;
            lo1 = nlo1; hi1 = hi1 + p1 + c1;
            lo2 = nlo2; hi2 = hi2 + p2 + c2;
        }
        if (lane == 0) {
            out[2 * job] = ((uint64_t)hi1 << 32) | (uint64_t)lo1;
            out[2 * job + 1] = ((uint64_t)hi2 << 32) | (uint64_t)lo2;
        }
    }
}

// =========================================================== MODE_WMMA =====
// The design-doc path: byte-sliced INT8 Tensor-Core projection.
//   * one block per job, 8 warps: warp w -> chirp = (w & 1), plane = (w >> 1)
//   * plane j holds the byte j of x_i, held as a SIGNED byte
//   * the sign correction is U_j = sum_i w_i * bit(8j+7 of x_i)
//       T_j_unsigned = T_j_signed + 256 * U_j
//   * the 64-bit accumulator is sum_j ((u64)T_j_unsigned) << (8*j)
__global__ void kern_wmma(const Job *jobs, int n_jobs, int32_t *out_tu) {
    const int lane = threadIdx.x & 31;
    const int warp_in_block = threadIdx.x >> 5;
    const int job = blockIdx.x;
    if (job >= n_jobs) return;

    const uint32_t seed = jobs[job].seed;
    const uint32_t K = jobs[job].k;
    const uint32_t T = jobs[job].t;
    const uint32_t chirp = (warp_in_block & 1) ? CHIRP_C2 : CHIRP_C;
    const int plane = warp_in_block >> 1;

    // RUNTIME ASSERT of the certified K bound for this path. The host refuses
    // to launch above it; this is the in-kernel belt-and-braces guard.
    if (K > WMMA_MAX_K) {
        if (lane == 0) out_tu[job * 16] = INT32_MIN;
        return;
    }

    __shared__ int8_t As[8][16][32];
    __shared__ int8_t Bs[8][16][32];
    __shared__ int32_t Cs[8][16][16];

    int8_t (*A)[32] = As[warp_in_block];
    int8_t (*B)[32] = Bs[warp_in_block];
    int32_t (*C)[16] = Cs[warp_in_block];

    wmma::fragment<wmma::accumulator, 16, 16, 16, int32_t> cf;
    wmma::fill_fragment(cf, 0);

    int32_t ucount = 0;
    const uint32_t ntiles = (K + 15u) / 16u;

    for (uint32_t t = 0; t < ntiles; ++t) {
        const uint32_t word = tile_word(t * 16u, seed);
        if (lane < 16) {
            const uint32_t j = lane;
            const uint32_t code = (word >> (2u * j)) & 3u;
            const uint32_t i = t * 16u + j;
            // The mma always consumes a whole 16-wide tile, so the K limit has
            // to be enforced by ZEROING the weight of the trits beyond K.
            // (Without this the last partial tile would add trits the CPU
            // reference excludes -- a K-limit bug, not an overflow.)
            const int32_t wv = (i < K) ? code_weight(code) : 0;
            const uint32_t x = (i + T) * chirp;
            const uint32_t byte = (x >> (8u * (uint32_t)plane)) & 0xFFu;
            const int8_t sv = (int8_t)((byte >= 128u) ? ((int32_t)byte - 256) : (int32_t)byte);
            for (int m = 0; m < 16; ++m) A[m][j] = (int8_t)wv;
            for (int n = 0; n < 16; ++n) B[n][j] = sv;
            const uint32_t bit = (x >> (8u * (uint32_t)plane + 7u)) & 1u;
            ucount += (bit ? wv : 0);
        }
        __syncwarp();

        wmma::fragment<wmma::matrix_a, 16, 16, 16, int8_t, wmma::row_major> af;
        wmma::fragment<wmma::matrix_b, 16, 16, 16, int8_t, wmma::col_major> bf;
        wmma::load_matrix_sync(af, &A[0][0], 32);
        wmma::load_matrix_sync(bf, &B[0][0], 32);
        wmma::mma_sync(cf, af, bf, cf);
        __syncwarp();
    }

    // Fixed-order warp reduction of the sign-correction count.
    for (int off = 16; off > 0; off >>= 1) ucount += __shfl_down_sync(0xffffffffu, ucount, off);

    wmma::store_matrix_sync(&C[0][0], cf, 16, wmma::mem_row_major);
    __syncwarp();
    if (lane == 0) {
        out_tu[job * 16 + warp_in_block * 2 + 0] = C[0][0];
        out_tu[job * 16 + warp_in_block * 2 + 1] = ucount;
    }
}

// Combine the 8 (T_signed, U) pairs into the two 64-bit projections and
// build the 48-byte DELTA_SLOT + FNV-1a128 receipt, all on the GPU.
__global__ void kern_combine_receipt(const int32_t *tu, const Job *jobs, int n_jobs,
                                     uint64_t *acc_out, uint8_t *rcpt) {
    const int job = blockIdx.x * blockDim.x + threadIdx.x;
    if (job >= n_jobs) return;

    uint64_t acc[2] = {0ULL, 0ULL};
    for (int chirp_idx = 0; chirp_idx < 2; ++chirp_idx) {
        uint64_t a = 0ULL;
        for (int plane = 0; plane < 4; ++plane) {
            const int warp = chirp_idx + 2 * plane;
            const int32_t ts = tu[job * 16 + warp * 2 + 0];
            const int32_t u = tu[job * 16 + warp * 2 + 1];
            const int64_t v = (int64_t)ts + 256LL * (int64_t)u;
            a += ((uint64_t)v) << (8 * plane);
        }
        acc[chirp_idx] = a;
    }

    uint8_t slot[48];
    build_slot(slot, jobs[job].seed, (uint64_t)jobs[job].t, acc[0], acc[1]);
    fnv1a128_gpu(slot, 48, rcpt + 16 * job);
    if (acc_out) {
        acc_out[2 * job] = acc[0];
        acc_out[2 * job + 1] = acc[1];
    }
}

// Slot + receipt for the MODE_LIMB path (dots already reduced).
__global__ void kern_slot_receipt(const uint64_t *dots, const Job *jobs, int n_jobs,
                                  uint8_t *rcpt) {
    const int job = blockIdx.x * blockDim.x + threadIdx.x;
    if (job >= n_jobs) return;
    uint8_t slot[48];
    build_slot(slot, jobs[job].seed, (uint64_t)jobs[job].t, dots[2 * job], dots[2 * job + 1]);
    fnv1a128_gpu(slot, 48, rcpt + 16 * job);
}

// ========================================================== MODE_PROBE =====
// Magnitude probe: 127 x 127 products through the SAME mma path, to locate
// the s32 accumulator wrap boundary (the audit's K=133,144 claim).
__global__ void kern_probe(const Job *jobs, int n_jobs, int32_t *out) {
    const int lane = threadIdx.x & 31;
    const int job = blockIdx.x;
    if (job >= n_jobs) return;

    __shared__ int8_t A[16][32];
    __shared__ int8_t B[16][32];
    __shared__ int32_t C[16][16];

    if (lane < 16) {
        for (int m = 0; m < 16; ++m) A[m][lane] = (int8_t)127;
        for (int n = 0; n < 16; ++n) B[n][lane] = (int8_t)127;
    }
    __syncwarp();

    wmma::fragment<wmma::accumulator, 16, 16, 16, int32_t> cf;
    wmma::fill_fragment(cf, 0);
    const uint32_t ntiles = (jobs[job].k + 15u) / 16u;
    for (uint32_t t = 0; t < ntiles; ++t) {
        wmma::fragment<wmma::matrix_a, 16, 16, 16, int8_t, wmma::row_major> af;
        wmma::fragment<wmma::matrix_b, 16, 16, 16, int8_t, wmma::col_major> bf;
        wmma::load_matrix_sync(af, &A[0][0], 32);
        wmma::load_matrix_sync(bf, &B[0][0], 32);
        wmma::mma_sync(cf, af, bf, cf);
    }
    wmma::store_matrix_sync(&C[0][0], cf, 16, wmma::mem_row_major);
    __syncwarp();
    if (lane == 0) out[job] = C[0][0];
}

// ============================================================== host ======
struct OutRec { uint64_t a, b; uint8_t rcpt[16]; uint8_t pad[16]; };

static bool read_jobs(const char *path, std::vector<Job> &jobs, uint32_t &mode) {
    FILE *f = fopen(path, "rb");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); return false; }
    uint32_t hdr[4];
    if (fread(hdr, 4, 4, f) != 4) { fclose(f); return false; }
    uint32_t n = hdr[2];
    mode = hdr[1];
    jobs.resize(n);
    if (n && fread(&jobs[0], sizeof(Job), n, f) != n) { fclose(f); return false; }
    fclose(f);
    return true;
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "usage: %s <mode> <jobs.bin> <out.bin>\n", argv[0]);
        return 1;
    }
    std::vector<Job> jobs;
    uint32_t mode = 0;
    if (!read_jobs(argv[2], jobs, mode)) return 1;
    const int n = (int)jobs.size();

    // RUNTIME ASSERT of the certified K bound for the selected path.
    {
        uint32_t max_k = 0;
        for (size_t i = 0; i < jobs.size(); ++i)
            if (jobs[i].k > max_k) max_k = jobs[i].k;
        uint32_t bound = 0;
        const char *name = "";
        if (mode == MODE_LIMB) { bound = LIMB_MAX_K; name = "limb"; }
        else if (mode == MODE_WMMA) { bound = WMMA_MAX_K; name = "wmma"; }
        else if (mode == MODE_PROBE) { bound = PROBE_MAX_K; name = "probe"; }
        if (max_k > bound) {
            fprintf(stderr,
                    "K BOUND EXCEEDED: mode %s max_k=%u > certified bound %u\n",
                    name, max_k, bound);
            return 3;
        }
    }
    if (mode != (uint32_t)atoi(argv[1])) {
        fprintf(stderr, "mode mismatch: file=%u argv=%s\n", mode, argv[1]);
        return 1;
    }

    Job *d_jobs = nullptr;
    uint64_t *d_dots = nullptr;
    int32_t *d_tu = nullptr;
    int32_t *d_probe = nullptr;
    uint64_t *d_acc = nullptr;
    uint8_t *d_rcpt = nullptr;
    std::vector<OutRec> out(n);

    ERR(cudaMalloc(&d_jobs, sizeof(Job) * (n ? n : 1)));
    ERR(cudaMemcpy(d_jobs, &jobs[0], sizeof(Job) * n, cudaMemcpyHostToDevice));

    if (mode == MODE_LIMB) {
        ERR(cudaMalloc(&d_dots, sizeof(uint64_t) * 2 * (n ? n : 1)));
        ERR(cudaMalloc(&d_rcpt, 16 * (n ? n : 1)));
        const int threads = 256;
        const int warps = threads / 32;
        const int blocks = (n + warps - 1) / warps;
        kern_limb<<<blocks, threads>>>(d_jobs, n, d_dots);
        ERR(cudaGetLastError());
        ERR(cudaDeviceSynchronize());
        kern_slot_receipt<<<(n + 127) / 128, 128>>>(d_dots, d_jobs, n, d_rcpt);
        ERR(cudaGetLastError());
        ERR(cudaDeviceSynchronize());
        std::vector<uint64_t> dots(2 * n);
        ERR(cudaMemcpy(&dots[0], d_dots, sizeof(uint64_t) * 2 * n, cudaMemcpyDeviceToHost));
        std::vector<uint8_t> rcpt(16 * n);
        ERR(cudaMemcpy(&rcpt[0], d_rcpt, 16 * n, cudaMemcpyDeviceToHost));
        for (int i = 0; i < n; ++i) {
            out[i].a = dots[2 * i];
            out[i].b = dots[2 * i + 1];
            memcpy(out[i].rcpt, &rcpt[16 * i], 16);
        }
    } else if (mode == MODE_WMMA) {
        ERR(cudaMalloc(&d_tu, sizeof(int32_t) * 16 * (n ? n : 1)));
        ERR(cudaMalloc(&d_rcpt, 16 * (n ? n : 1)));
        kern_wmma<<<n ? n : 1, 256>>>(d_jobs, n, d_tu);
        ERR(cudaGetLastError());
        ERR(cudaDeviceSynchronize());
        ERR(cudaMalloc(&d_acc, sizeof(uint64_t) * 2 * (n ? n : 1)));
        kern_combine_receipt<<<(n + 127) / 128, 128>>>(d_tu, d_jobs, n, d_acc, d_rcpt);
        ERR(cudaGetLastError());
        ERR(cudaDeviceSynchronize());
        std::vector<uint8_t> rcpt(16 * n);
        ERR(cudaMemcpy(&rcpt[0], d_rcpt, 16 * n, cudaMemcpyDeviceToHost));
        std::vector<uint64_t> accs(2 * n);
        ERR(cudaMemcpy(&accs[0], d_acc, sizeof(uint64_t) * 2 * n, cudaMemcpyDeviceToHost));
        for (int i = 0; i < n; ++i) {
            memcpy(out[i].rcpt, &rcpt[16 * i], 16);
            out[i].a = accs[2 * i];
            out[i].b = accs[2 * i + 1];
        }
    } else if (mode == MODE_PROBE) {
        ERR(cudaMalloc(&d_probe, sizeof(int32_t) * (n ? n : 1)));
        kern_probe<<<n ? n : 1, 32>>>(d_jobs, n, d_probe);
        ERR(cudaGetLastError());
        ERR(cudaDeviceSynchronize());
        std::vector<int32_t> probe(n);
        ERR(cudaMemcpy(&probe[0], d_probe, sizeof(int32_t) * n, cudaMemcpyDeviceToHost));
        for (int i = 0; i < n; ++i) out[i].a = (uint64_t)(uint32_t)probe[i];
    } else {
        fprintf(stderr, "unknown mode %u\n", mode);
        return 1;
    }

    FILE *f = fopen(argv[3], "wb");
    if (!f) { fprintf(stderr, "cannot write %s\n", argv[3]); return 1; }
    uint32_t hdr[4] = {0x4f435344u, (uint32_t)n, 0u, 0u};
    fwrite(hdr, 4, 4, f);
    if (n) fwrite(&out[0], sizeof(OutRec), n, f);
    fclose(f);

    cudaFree(d_jobs);
    if (d_dots) cudaFree(d_dots);
    if (d_tu) cudaFree(d_tu);
    if (d_probe) cudaFree(d_probe);
    if (d_rcpt) cudaFree(d_rcpt);
    if (d_acc) cudaFree(d_acc);
    return 0;
}
