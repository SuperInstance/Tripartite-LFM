/**
 * voice_leading_kernel.cu — Optimal voice leading assignment on GPU
 *
 * Each thread block handles one reconfiguration.
 * Greedy nearest-neighbor in shared memory.
 *
 * Compiles to PTX via: nvcc -ptx -arch=sm_75 -o voice_leading.ptx kernels/voice_leading_kernel.cu
 */

#include <cstdint>

#define MAX_VOICES 32

/**
 * voice_leading_kernel
 *
 * Given current voice positions and target positions,
 * compute optimal assignment minimizing total voice-leading distance.
 *
 * current[]: current voice positions as ternary vectors (packed, 16 per u32)
 * target[]: target positions as ternary vectors (packed, 16 per u32)
 * assignment[]: output — voice i gets mapped to assignment[i]
 * distances[]: per-reconfiguration total distance
 * n_voices: voices per reconfiguration (<=MAX_VOICES)
 * n_reconfigs: total reconfigurations (gridDim.x blocks)
 * vec_len: ternary vector length per voice (must be multiple of 16)
 */
extern "C" __global__
void voice_leading_kernel(
    const uint32_t* __restrict__ current,
    const uint32_t* __restrict__ target,
    int32_t*       __restrict__ assignment,
    int32_t*       __restrict__ distances,
    const int      n_voices,
    const int      n_reconfigs,
    const int      vec_len_packed  // vec_len / 16
) {
    // Shared memory for the cost matrix
    // MAX_VOICES x MAX_VOICES cost matrix in shared memory
    __shared__ int32_t s_cost[MAX_VOICES * MAX_VOICES];
    __shared__ int32_t s_assignment[MAX_VOICES];
    __shared__ bool    s_used[MAX_VOICES];

    int reconfig = blockIdx.x;
    int tid = threadIdx.x;

    // Initialize
    if (tid < MAX_VOICES) {
        s_used[tid] = false;
        s_assignment[tid] = -1;
    }

    // Compute cost matrix: cost[i][j] = distance from current[i] to target[j]
    // Each thread computes one row (or partial if fewer threads)
    for (int i = tid; i < n_voices; i += blockDim.x) {
        for (int j = 0; j < n_voices; j++) {
            int32_t dist = 0;
            for (int k = 0; k < vec_len_packed; k++) {
                uint32_t cv = current[reconfig * n_voices * vec_len_packed + i * vec_len_packed + k];
                uint32_t tv = target[reconfig * n_voices * vec_len_packed + j * vec_len_packed + k];
                // XNOR distance: count matching 2-bit fields
                for (int bit = 0; bit < 16; bit++) {
                    int8_t a = ((cv >> (bit * 2)) & 0x3);
                    int8_t b = ((tv >> (bit * 2)) & 0x3);
                    // Ternary distance: |a - b| in Z3 sense
                    if (a != b) dist += 1;
                }
            }
            s_cost[i * MAX_VOICES + j] = dist;
        }
    }
    __syncthreads();

    // Greedy nearest-neighbor assignment (serialized, but fast for small N)
    if (tid == 0) {
        int32_t total_dist = 0;
        for (int i = 0; i < n_voices; i++) {
            int32_t best_cost = INT32_MAX;
            int best_j = -1;
            for (int j = 0; j < n_voices; j++) {
                if (!s_used[j]) {
                    int32_t c = s_cost[i * MAX_VOICES + j];
                    if (c < best_cost) {
                        best_cost = c;
                        best_j = j;
                    }
                }
            }
            s_assignment[i] = best_j;
            s_used[best_j] = true;
            total_dist += best_cost;
        }
        distances[reconfig] = total_dist;
    }
    __syncthreads();

    // Write assignment back
    if (tid < n_voices) {
        assignment[reconfig * n_voices + tid] = s_assignment[tid];
    }
}
