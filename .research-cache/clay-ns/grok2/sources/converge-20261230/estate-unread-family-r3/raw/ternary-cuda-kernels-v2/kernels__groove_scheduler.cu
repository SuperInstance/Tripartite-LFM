/**
 * groove_scheduler.cu — GPU-accelerated swing scheduling for agent-groove
 *
 * Each thread manages one agent's pocket state.
 * Shared memory for syncopation coordination within a block.
 * Warp-level ballot for detecting stale patterns.
 *
 * Compiles to PTX via: nvcc -ptx -arch=sm_75 -o groove_scheduler.ptx kernels/groove_scheduler.cu
 */

#include <cstdint>

// ── Swing parameters ──────────────────────────────────────────────
#define MAX_AGENTS_PER_BLOCK 256
#define POCKET_HISTORY 16
#define SYNCOPATION_WINDOW 8

// ── Pocket state per agent ─────────────────────────────────────────

__device__ __forceinline__
int8_t swing_offset(int tick, int swing_depth) {
    // Triplet swing: every other note displaced by swing_depth
    // swing_depth in {-1, 0, +1} ternary
    if (tick % 2 == 1) return swing_depth;
    return 0;
}

__device__ __forceinline__
bool is_stale_pattern(int8_t* history, int len) {
    // Check if the last SYNCOPATION_WINDOW values are all the same
    if (len < SYNCOPATION_WINDOW) return false;
    int8_t val = history[len - 1];
    for (int i = len - SYNCOPATION_WINDOW; i < len; i++) {
        if (history[i] != val) return false;
    }
    return true;
}

/**
 * groove_scheduler_kernel
 *
 * Each thread = one agent. Each block = one ensemble.
 *
 * agent_states[]: packed pocket states (2 bits per trit, 16 per u32)
 * swing_depths[]: per-agent swing depth (-1, 0, +1)
 * pocket_histories[]: flattened history buffer [n_agents * POCKET_HISTORY]
 * output[]: scheduled groove decisions per agent per tick
 * stale_flags[]: per-agent stale detection output (1 = stale, 0 = fresh)
 * syncopation_map[]: block-level syncopation coordination
 * n_agents: total agents across all blocks
 * n_ticks: ticks to schedule
 */
extern "C" __global__
void groove_scheduler_kernel(
    const uint32_t* __restrict__ agent_states,
    const int8_t*   __restrict__ swing_depths,
    const int8_t*   __restrict__ pocket_histories_in,
    uint32_t*       __restrict__ output,
    int8_t*         __restrict__ stale_flags,
    int32_t*        __restrict__ syncopation_map,
    const int       n_agents,
    const int       n_ticks
) {
    // Shared memory for syncopation coordination
    __shared__ int8_t  s_pocket[MAX_AGENTS_PER_BLOCK];
    __shared__ int8_t  s_swing[MAX_AGENTS_PER_BLOCK];
    __shared__ int8_t  s_history[MAX_AGENTS_PER_BLOCK * POCKET_HISTORY];
    __shared__ int32_t s_sync_count;  // how many agents syncopating

    int agent_id = blockIdx.x * blockDim.x + threadIdx.x;
    int tid = threadIdx.x;

    // Initialize
    if (tid == 0) s_sync_count = 0;

    if (agent_id < n_agents) {
        s_swing[tid] = swing_depths[agent_id];
        // Load initial pocket state (first trit)
        uint32_t packed = agent_states[agent_id];
        int8_t bits = (packed >> 0) & 0x3;
        s_pocket[tid] = (bits == 0) ? -1 : (bits == 2) ? 1 : 0;

        // Load history
        for (int h = 0; h < POCKET_HISTORY; h++) {
            s_history[tid * POCKET_HISTORY + h] =
                pocket_histories_in[agent_id * POCKET_HISTORY + h];
        }
    }
    __syncthreads();

    // Schedule groove for n_ticks
    for (int tick = 0; tick < n_ticks; tick++) {
        int8_t decision = 0;

        if (agent_id < n_agents) {
            // Apply swing offset
            int8_t offset = swing_offset(tick, s_swing[tid]);

            // Ternary groove decision: pocket + offset
            int8_t pocket = s_pocket[tid];
            // Z3 addition
            if (pocket == 0) decision = offset;
            else if (offset == 0) decision = pocket;
            else if (pocket == offset) decision = -pocket; // wraps
            else decision = 0; // cancellation

            // Update history (circular buffer via shift)
            for (int h = 0; h < POCKET_HISTORY - 1; h++) {
                s_history[tid * POCKET_HISTORY + h] =
                    s_history[tid * POCKET_HISTORY + h + 1];
            }
            s_history[tid * POCKET_HISTORY + POCKET_HISTORY - 1] = decision;

            // Check for stale pattern
            if (is_stale_pattern(&s_history[tid * POCKET_HISTORY], POCKET_HISTORY)) {
                stale_flags[agent_id] = 1;
                // Break out of stale: flip decision
                decision = -decision;
                s_history[tid * POCKET_HISTORY + POCKET_HISTORY - 1] = decision;
            } else {
                stale_flags[agent_id] = 0;
            }

            s_pocket[tid] = decision;

            // Track syncopation (non-zero offset applied)
            if (offset != 0) {
                atomicAdd(&s_sync_count, 1);
            }
        }
        __syncthreads();

        // Warp-level ballot: detect if warp has all-stale agents
        unsigned int ballot = __ballot_sync(0xFFFFFFFF,
            (agent_id < n_agents) ? (stale_flags[agent_id] ? 1u : 0u) : 0u);
        // If all agents in warp are stale, force a collective reset
        if (__popc(ballot) == 32) {
            if (agent_id < n_agents) {
                decision = (tick % 2 == 0) ? 1 : -1; // forced alternation
                s_pocket[tid] = decision;
                stale_flags[agent_id] = 0;
            }
        }

        // Pack output: 2 bits per trit, 16 per u32
        if (agent_id < n_agents) {
            uint32_t trit_bits = (decision == -1) ? 0u :
                                 (decision ==  0) ? 1u : 2u;
            int out_word = agent_id * ((n_ticks + 15) / 16) + tick / 16;
            atomicOr(&output[out_word], trit_bits << ((tick % 16) * 2));
        }
        __syncthreads();

        // Record syncopation for this tick
        if (tid == 0) {
            syncopation_map[blockIdx.x * n_ticks + tick] = s_sync_count;
            s_sync_count = 0;
        }
        __syncthreads();
    }
}
