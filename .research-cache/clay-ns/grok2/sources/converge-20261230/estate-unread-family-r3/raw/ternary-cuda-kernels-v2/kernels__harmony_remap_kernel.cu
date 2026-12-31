/**
 * harmony_remap_kernel.cu — Remap harmony scores to ternary decisions on GPU
 *
 * Uses warp-level reduction to aggregate and classify sessions
 * as productive (+1), stale (-1), or landed (0).
 *
 * Compiles to PTX via: nvcc -ptx -arch=sm_75 -o harmony_remap.ptx kernels/harmony_remap_kernel.cu
 */

#include <cstdint>

// ── Classification thresholds ──────────────────────────────────────
// Productive: harmony score > threshold
// Landed:     |harmony score| <= threshold
// Stale:      harmony score < -threshold
#define PRODUCTIVE_THRESHOLD 0

__device__ __forceinline__
int8_t classify_harmony(int64_t score) {
    if (score > PRODUCTIVE_THRESHOLD) return 1;   // Productive
    if (score < -PRODUCTIVE_THRESHOLD) return -1; // Stale
    return 0;                                      // Landed
}

// Warp-level reduction for sum
__device__ __forceinline__
int64_t warp_reduce_sum(int64_t val) {
    for (int offset = 16; offset > 0; offset >>= 1) {
        val += __shfl_down_sync(0xFFFFFFFF, val, offset);
    }
    return val;
}

/**
 * harmony_remap_kernel
 *
 * Takes per-session harmony scores (consonance - dissonance) and:
 * 1. Classifies each session as productive/stale/landed
 * 2. Aggregates across sessions using warp-level reduction
 * 3. Outputs per-session classification and global aggregate
 *
 * harmony_scores[]: input [n_sessions] — precomputed consonance - dissonance
 * classifications[]: output [n_sessions] — ternary classification per session
 * aggregate[]: output [3] — {total_productive, total_stale, total_landed} counts
 * global_score[]: output [1] — aggregate harmony score across all sessions
 * n_sessions: total sessions
 */
extern "C" __global__
void harmony_remap_kernel(
    const int64_t* __restrict__ harmony_scores,
    int8_t*        __restrict__ classifications,
    int64_t*       __restrict__ aggregate,
    int64_t*       __restrict__ global_score,
    const int      n_sessions
) {
    __shared__ int64_t s_productive;
    __shared__ int64_t s_stale;
    __shared__ int64_t s_landed;
    __shared__ int64_t s_total_score;

    int tid = threadIdx.x;
    int session = blockIdx.x * blockDim.x + tid;

    // Initialize shared counters
    if (tid == 0) {
        s_productive = 0;
        s_stale = 0;
        s_landed = 0;
        s_total_score = 0;
    }
    __syncthreads();

    // Classify and accumulate
    if (session < n_sessions) {
        int64_t score = harmony_scores[session];
        int8_t cls = classify_harmony(score);
        classifications[session] = cls;

        // Atomic accumulation into shared (use global atomics on shared vars)
        if (cls == 1) atomicAdd((unsigned long long*)&s_productive, 1ULL);
        else if (cls == -1) atomicAdd((unsigned long long*)&s_stale, 1ULL);
        else atomicAdd((unsigned long long*)&s_landed, 1ULL);

        atomicAdd((unsigned long long*)&s_total_score, (unsigned long long)score);
    }
    __syncthreads();

    // Warp-level reduction across block for total score
    // First warp aggregates
    if (tid < 32) {
        int64_t my_val = (tid == 0) ? s_total_score : 0;
        my_val = warp_reduce_sum(my_val);
        if (tid == 0) s_total_score = my_val;
    }
    __syncthreads();

    // Write global results (first block wins for aggregate counts)
    if (tid == 0) {
        atomicAdd((unsigned long long*)&aggregate[0], (unsigned long long)s_productive);
        atomicAdd((unsigned long long*)&aggregate[1], (unsigned long long)s_stale);
        atomicAdd((unsigned long long*)&aggregate[2], (unsigned long long)s_landed);
        atomicAdd((unsigned long long*)global_score, (unsigned long long)s_total_score);
    }
}
