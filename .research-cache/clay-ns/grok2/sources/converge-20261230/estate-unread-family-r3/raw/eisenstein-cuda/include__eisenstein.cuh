#ifndef EISENSTEIN_CUH
#define EISENSTEIN_CUH

// Eisenstein integer constraint math — works in CUDA kernels and bare-metal C
// z = a + b*omega, omega = e^(2*pi*i/3) = (-1 + i*sqrt(3))/2
// Norm: N(a,b) = a^2 - a*b + b^2

#ifdef __cplusplus
extern "C" {
#endif

// --- Core types ---

typedef struct {
    int a;  // real component
    int b;  // omega component
} EisensteinInt;

typedef struct {
    int norm;       // N(a,b) = a^2 - a*b + b^2
    int is_on_disk; // norm <= disk_radius^2
} EisensteinNorm;

typedef struct {
    int satisfied;
    int margin;     // Q12.0 fixed point
} ConstraintCheck;

// --- Core operations (inline for CUDA/bare-metal) ---

__host__ __device__ __attribute__((always_inline))
static inline EisensteinInt eis_make(int a, int b) {
    EisensteinInt z;
    z.a = a;
    z.b = b;
    return z;
}

__host__ __device__ __attribute__((always_inline))
static inline int eis_norm(EisensteinInt z) {
    // N(a,b) = a^2 - a*b + b^2
    // No overflow for |a|,|b| < ~23170 (fits in int32)
    return z.a * z.a - z.a * z.b + z.b * z.b;
}

__host__ __device__ __attribute__((always_inline))
static inline EisensteinInt eis_multiply(EisensteinInt z1, EisensteinInt z2) {
    // (a1 + b1*w)(a2 + b2*w) = (a1*a2 - b1*b2) + (a1*b2 + b1*a2 - b1*b2)*w
    EisensteinInt result;
    result.a = z1.a * z2.a - z1.b * z2.b;
    result.b = z1.a * z2.b + z1.b * z2.a - z1.b * z2.b;
    return result;
}

__host__ __device__ __attribute__((always_inline))
static inline EisensteinInt eis_conjugate(EisensteinInt z) {
    EisensteinInt result;
    result.a = z.a - z.b;
    result.b = -z.b;
    return result;
}

__host__ __device__ __attribute__((always_inline))
static inline int eis_disk_check(EisensteinInt z, int disk_radius_sq) {
    return eis_norm(z) <= disk_radius_sq;
}

__host__ __device__ __attribute__((always_inline))
static inline ConstraintCheck eis_constraint_check(EisensteinInt z, int disk_radius_sq) {
    int norm = eis_norm(z);
    ConstraintCheck result;
    result.satisfied = (norm <= disk_radius_sq) ? 1 : 0;
    result.margin = disk_radius_sq - norm;  // positive = safe, negative = violated
    return result;
}

// --- XOR dual-path constraint check ---

__host__ __device__ __attribute__((always_inline))
static inline int eis_xor_dual(EisensteinInt z1, EisensteinInt z2, int radius_sq) {
    // XOR of two independent constraint checks
    // Returns 1 if exactly one satisfies (anomaly signal)
    int c1 = eis_disk_check(z1, radius_sq);
    int c2 = eis_disk_check(z2, radius_sq);
    return c1 ^ c2;
}

// --- Batch constraint evaluation kernel ---

#ifdef __CUDACC__
__global__ void eis_batch_constraint_check(
    const EisensteinInt* __restrict__ points,
    int n_points,
    int disk_radius_sq,
    ConstraintCheck* __restrict__ results
) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n_points) {
        results[idx] = eis_constraint_check(points[idx], disk_radius_sq);
    }
}

__global__ void eis_batch_xor_dual(
    const EisensteinInt* __restrict__ z1,
    const EisensteinInt* __restrict__ z2,
    int n,
    int radius_sq,
    int* __restrict__ xor_results
) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx < n) {
        xor_results[idx] = eis_xor_dual(z1[idx], z2[idx], radius_sq);
    }
}
#endif // __CUDACC__

#ifdef __cplusplus
}
#endif

#endif // EISENSTEIN_CUH
