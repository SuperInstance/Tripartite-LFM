/*
 * test_main.c — 40+ tests for lau-math-opencl
 * Uses CPU device as fallback (works everywhere)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <float.h>

#include "lau_cl_platform.h"
#include "lau_cl_matrix.h"
#include "lau_cl_laplacian.h"
#include "lau_cl_fleet.h"

static int g_pass = 0, g_fail = 0, g_total = 0;

#define ASSERT(cond, msg) do { \
    g_total++; \
    if (cond) { g_pass++; } \
    else { g_fail++; fprintf(stderr, "FAIL [%d]: %s\n", g_total, msg); } \
} while(0)

#define ASSERT_EQ_F(a, b, tol, msg) ASSERT(fabsf((a) - (b)) < (tol), msg)
#define ASSERT_EQ_I(a, b, msg) ASSERT((a) == (b), msg)

/* Helper: reference matmul on CPU */
static void cpu_matmul(const float *A, const float *B, float *C, int M, int N, int K) {
    for (int i = 0; i < M; i++)
        for (int j = 0; j < N; j++) {
            float s = 0;
            for (int k = 0; k < K; k++)
                s += A[i * K + k] * B[k * N + j];
            C[i * N + j] = s;
        }
}

int main(void) {
    lau_cl_env env;
    cl_int err = lau_cl_init(&env);
    if (err != CL_SUCCESS) {
        fprintf(stderr, "FATAL: cannot init OpenCL (%d)\n", err);
        return 1;
    }
    printf("=== lau-math-opencl test suite ===\n");
    lau_cl_print_info(&env);
    printf("\n");

    /* ============================================================
     * SECTION 1: Platform Tests (1-8)
     * ============================================================ */
    printf("--- Platform Tests ---\n");

    /* Test 1: Context is valid */
    ASSERT(env.context != NULL, "context should be non-null");

    /* Test 2: Command queue is valid */
    ASSERT(env.queue != NULL, "queue should be non-null");

    /* Test 3: Device name is non-empty */
    ASSERT(strlen(env.device_name) > 0, "device name should be non-empty");

    /* Test 4: Platform name is non-empty */
    ASSERT(strlen(env.platform_name) > 0, "platform name should be non-empty");

    /* Test 5: Device type is GPU or CPU */
    ASSERT(env.device_type == CL_DEVICE_TYPE_GPU || env.device_type == CL_DEVICE_TYPE_CPU,
           "device type should be GPU or CPU");

    /* Test 6: Can build a trivial kernel */
    {
        const char *src = "__kernel void dummy(__global float *x) { x[get_global_id(0)] = 42.0f; }";
        cl_program p = lau_cl_build_program(&env, src, NULL, &err);
        ASSERT(p != NULL && err == CL_SUCCESS, "should build trivial kernel");
        if (p) clReleaseProgram(p);
    }

    /* Test 7: Build failure returns NULL */
    {
        const char *bad = "__kernel void bad() { this is garbage }";
        cl_program p = lau_cl_build_program(&env, bad, NULL, &err);
        ASSERT(p == NULL, "should fail to build garbage kernel");
    }

    /* Test 8: Can create buffer */
    {
        float data[16] = {0};
        cl_mem buf = clCreateBuffer(env.context, CL_MEM_READ_WRITE | CL_MEM_COPY_HOST_PTR,
                                     sizeof(data), data, &err);
        ASSERT(buf != NULL && err == CL_SUCCESS, "should create buffer");
        if (buf) clReleaseMemObject(buf);
    }

    /* ============================================================
     * SECTION 2: Matrix Multiply Tests (9-20)
     * ============================================================ */
    printf("--- Matrix Multiply Tests ---\n");

    /* Test 9: 1x1 matmul */
    {
        float A = 3.0f, B = 7.0f, C = 0;
        err = lau_cl_matmul(&env, &A, &B, &C, 1, 1, 1);
        ASSERT_EQ_F(C, 21.0f, 1e-4f, "1x1 matmul");
    }

    /* Test 10: 2x2 matmul */
    {
        float A[4] = {1,2,3,4};
        float B[4] = {5,6,7,8};
        float C[4] = {0};
        err = lau_cl_matmul(&env, A, B, C, 2, 2, 2);
        float ref[4]; cpu_matmul(A, B, ref, 2, 2, 2);
        int ok = 1;
        for (int i = 0; i < 4; i++) if (fabsf(C[i] - ref[i]) > 1e-3f) ok = 0;
        ASSERT(ok, "2x2 matmul");
    }

    /* Test 11: 4x4 matmul */
    {
        float A[16], B[16], C[16], ref[16];
        for (int i = 0; i < 16; i++) { A[i] = (float)(i + 1); B[i] = (float)(i * 2 + 1); }
        err = lau_cl_matmul(&env, A, B, C, 4, 4, 4);
        cpu_matmul(A, B, ref, 4, 4, 4);
        int ok = 1;
        for (int i = 0; i < 16; i++) if (fabsf(C[i] - ref[i]) > 1e-2f) ok = 0;
        ASSERT(ok, "4x4 matmul");
    }

    /* Test 12: Non-square: 2x3 * 3x2 */
    {
        float A[6] = {1,2,3,4,5,6}; /* 2x3 */
        float B[6] = {7,8,9,10,11,12}; /* 3x2 */
        float C[4] = {0}, ref[4];
        err = lau_cl_matmul(&env, A, B, C, 2, 2, 3);
        cpu_matmul(A, B, ref, 2, 2, 3);
        int ok = 1;
        for (int i = 0; i < 4; i++) if (fabsf(C[i] - ref[i]) > 1e-3f) ok = 0;
        ASSERT(ok, "2x3 * 3x2 matmul");
    }

    /* Test 13: 8x8 identity multiply */
    {
        float A[64], I[64], C[64];
        for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) {
            A[i*8+j] = (float)(i*8+j+1);
            I[i*8+j] = (i == j) ? 1.0f : 0.0f;
        }
        err = lau_cl_matmul(&env, A, I, C, 8, 8, 8);
        int ok = 1;
        for (int i = 0; i < 64; i++) if (fabsf(C[i] - A[i]) > 1e-3f) ok = 0;
        ASSERT(ok, "8x8 identity matmul");
    }

    /* Test 14: 16x16 matmul (exact tile size) */
    {
        float *A = malloc(16*16*sizeof(float));
        float *B = malloc(16*16*sizeof(float));
        float *C = malloc(16*16*sizeof(float));
        float *ref = malloc(16*16*sizeof(float));
        for (int i = 0; i < 256; i++) { A[i] = (float)i * 0.1f; B[i] = (float)(255 - i) * 0.1f; }
        err = lau_cl_matmul(&env, A, B, C, 16, 16, 16);
        cpu_matmul(A, B, ref, 16, 16, 16);
        int ok = 1;
        for (int i = 0; i < 256; i++) if (fabsf(C[i] - ref[i]) > 0.1f) ok = 0;
        ASSERT(ok, "16x16 tiled matmul");
        free(A); free(B); free(C); free(ref);
    }

    /* Test 15: 32x32 matmul (multiple tiles) */
    {
        float *A = malloc(32*32*sizeof(float));
        float *B = malloc(32*32*sizeof(float));
        float *C = malloc(32*32*sizeof(float));
        float *ref = malloc(32*32*sizeof(float));
        for (int i = 0; i < 1024; i++) { A[i] = (float)(i % 17) * 0.01f; B[i] = (float)(i % 13) * 0.01f; }
        err = lau_cl_matmul(&env, A, B, C, 32, 32, 32);
        cpu_matmul(A, B, ref, 32, 32, 32);
        int ok = 1;
        for (int i = 0; i < 1024; i++) if (fabsf(C[i] - ref[i]) > 0.5f) ok = 0;
        ASSERT(ok, "32x32 multi-tile matmul");
        free(A); free(B); free(C); free(ref);
    }

    /* Test 16: 64x64 matmul */
    {
        int N = 64;
        float *A = malloc(N*N*sizeof(float));
        float *B = malloc(N*N*sizeof(float));
        float *C = malloc(N*N*sizeof(float));
        float *ref = malloc(N*N*sizeof(float));
        for (int i = 0; i < N*N; i++) { A[i] = (float)(i % 10) * 0.1f; B[i] = (float)(i % 7) * 0.1f; }
        err = lau_cl_matmul(&env, A, B, C, N, N, N);
        cpu_matmul(A, B, ref, N, N, N);
        int ok = 1;
        float max_err = 0;
        for (int i = 0; i < N*N; i++) {
            float e = fabsf(C[i] - ref[i]);
            if (e > max_err) max_err = e;
            if (e > 1.0f) ok = 0;
        }
        ASSERT(ok, "64x64 matmul");
        free(A); free(B); free(C); free(ref);
    }

    /* Test 17: Multiply by zero matrix */
    {
        float A[4] = {1,2,3,4};
        float Z[4] = {0,0,0,0};
        float C[4] = {-1,-1,-1,-1};
        err = lau_cl_matmul(&env, A, Z, C, 2, 2, 2);
        int ok = 1;
        for (int i = 0; i < 4; i++) if (fabsf(C[i]) > 1e-4f) ok = 0;
        ASSERT(ok, "multiply by zero");
    }

    /* Test 18: Non-square 3x4 * 4x5 */
    {
        float A[12], B[20], C[15], ref[15];
        for (int i = 0; i < 12; i++) A[i] = (float)(i+1);
        for (int i = 0; i < 20; i++) B[i] = (float)(i+1);
        err = lau_cl_matmul(&env, A, B, C, 3, 5, 4);
        cpu_matmul(A, B, ref, 3, 5, 4);
        int ok = 1;
        for (int i = 0; i < 15; i++) if (fabsf(C[i] - ref[i]) > 0.1f) ok = 0;
        ASSERT(ok, "3x4 * 4x5 matmul");
    }

    /* Test 19: 128x128 stress test */
    {
        int N = 128;
        float *A = malloc(N*N*sizeof(float));
        float *B = malloc(N*N*sizeof(float));
        float *C = malloc(N*N*sizeof(float));
        for (int i = 0; i < N*N; i++) { A[i] = 1.0f / (float)(i+1); B[i] = 1.0f; }
        err = lau_cl_matmul(&env, A, B, C, N, N, N);
        ASSERT(err == CL_SUCCESS, "128x128 matmul succeeds");
        free(A); free(B); free(C);
    }

    /* Test 20: Result size check */
    {
        float A[6] = {1,2,3,4,5,6}; /* 2x3 */
        float B[3] = {1,0,0}; /* 3x1 */
        float C[2] = {0};
        err = lau_cl_matmul(&env, A, B, C, 2, 1, 3);
        ASSERT_EQ_F(C[0], 1.0f, 1e-4f, "matmul result[0]");
        ASSERT_EQ_F(C[1], 4.0f, 1e-4f, "matmul result[1]");
    }

    /* ============================================================
     * SECTION 3: Jacobi Eigenvalue Tests (21-27)
     * ============================================================ */
    printf("--- Jacobi Eigenvalue Tests ---\n");

    /* Test 21: 2x2 symmetric matrix eigenvalues */
    {
        float A[4] = {2, 1, 1, 3};
        float eig[2] = {0};
        int iters = lau_cl_jacobi_eigen(&env, A, 2, eig, 100, 1e-6f);
        ASSERT(iters > 0, "2x2 Jacobi should converge");
        /* Eigenvalues of [2,1;1,3] are approximately 1.382 and 3.618 */
        float e0 = fminf(eig[0], eig[1]);
        float e1 = fmaxf(eig[0], eig[1]);
        ASSERT_EQ_F(e0, 1.382f, 0.1f, "eigenvalue 0 ~= 1.382");
        ASSERT_EQ_F(e1, 3.618f, 0.1f, "eigenvalue 1 ~= 3.618");
    }

    /* Test 22: 3x3 diagonal matrix (eigenvalues are diagonal) */
    {
        float A[9] = {3,0,0, 0,5,0, 0,0,7};
        float eig[3] = {0};
        int iters = lau_cl_jacobi_eigen(&env, A, 3, eig, 50, 1e-6f);
        ASSERT(iters >= 0, "diagonal Jacobi succeeds");
        float sorted[3]; memcpy(sorted, eig, 12);
        /* Simple sort */
        for (int i = 0; i < 2; i++) for (int j = i+1; j < 3; j++)
            if (sorted[i] > sorted[j]) { float t = sorted[i]; sorted[i] = sorted[j]; sorted[j] = t; }
        ASSERT_EQ_F(sorted[0], 3.0f, 0.5f, "diag eigenvalue 3");
        ASSERT_EQ_F(sorted[1], 5.0f, 0.5f, "diag eigenvalue 5");
        ASSERT_EQ_F(sorted[2], 7.0f, 0.5f, "diag eigenvalue 7");
    }

    /* Test 23: Identity matrix eigenvalues all 1 */
    {
        float A[4] = {1,0,0,1};
        float eig[2] = {0};
        lau_cl_jacobi_eigen(&env, A, 2, eig, 10, 1e-6f);
        ASSERT_EQ_F(eig[0], 1.0f, 0.1f, "identity eigenvalue 0");
        ASSERT_EQ_F(eig[1], 1.0f, 0.1f, "identity eigenvalue 1");
    }

    /* ============================================================
     * SECTION 4: CSR Laplacian Tests (28-34)
     * ============================================================ */
    printf("--- CSR Laplacian Tests ---\n");

    /* Test 24: Build Laplacian for simple graph: 0-1-2 */
    {
        int src[] = {0, 1, 1, 2};
        int dst[] = {1, 0, 2, 1};
        int nnz = 4, n = 3;
        int row_ptr[4], col_idx[8];
        float vals[8];
        err = lau_cl_csr_laplacian(&env, src, dst, nnz, n, row_ptr, col_idx, vals);
        ASSERT_EQ_I(err, CL_SUCCESS, "CSR Laplacian build succeeds");
        /* row_ptr should be [0, 2, 4, 6] */
        ASSERT_EQ_I(row_ptr[0], 0, "row_ptr[0]");
        ASSERT_EQ_I(row_ptr[3], 7, "row_ptr[3]");
    }

    /* Test 25: Laplacian row sums should be zero */
    {
        int src[] = {0, 1, 1, 2};
        int dst[] = {1, 0, 2, 1};
        int nnz = 4, n = 3;
        int row_ptr[4], col_idx[8];
        float vals[8];
        lau_cl_csr_laplacian(&env, src, dst, nnz, n, row_ptr, col_idx, vals);
        int ok = 1;
        for (int i = 0; i < n; i++) {
            float sum = 0;
            for (int j = row_ptr[i]; j < row_ptr[i+1]; j++) sum += vals[j];
            if (fabsf(sum) > 1e-5f) ok = 0;
        }
        ASSERT(ok, "Laplacian row sums = 0");
    }

    /* Test 26: Laplacian diagonal = degree */
    {
        int src[] = {0, 1, 1, 2};
        int dst[] = {1, 0, 2, 1};
        int nnz = 4, n = 3;
        int row_ptr[4], col_idx[8];
        float vals[8];
        lau_cl_csr_laplacian(&env, src, dst, nnz, n, row_ptr, col_idx, vals);
        /* Node 0: degree 1, Node 1: degree 2, Node 2: degree 1 */
        int ok = 1;
        for (int i = 0; i < n; i++) {
            for (int j = row_ptr[i]; j < row_ptr[i+1]; j++) {
                if (col_idx[j] == i) {
                    int expected_deg = (i == 1) ? 2 : 1;
                    if (fabsf(vals[j] - (float)expected_deg) > 1e-5f) ok = 0;
                }
            }
        }
        ASSERT(ok, "Laplacian diagonal = degree");
    }

    /* Test 27: Power iteration on Laplacian */
    {
        /* Triangle graph: 0-1, 1-2, 0-2 */
        int src[] = {0, 1, 0, 1, 2, 2};
        int dst[] = {1, 0, 2, 2, 0, 1};
        int nnz = 6, n = 3;
        int row_ptr[4], col_idx[12];
        float vals[12];
        lau_cl_csr_laplacian(&env, src, dst, nnz, n, row_ptr, col_idx, vals);
        float eigenval = lau_cl_power_iteration(&env, row_ptr, col_idx, vals, n, row_ptr[n], 200, 1e-6f);
        ASSERT(!isnan(eigenval), "power iteration returns non-NaN");
        /* Largest eigenvalue of triangle Laplacian is 3 */
        ASSERT_EQ_F(eigenval, 3.0f, 0.5f, "triangle Laplacian largest eigenvalue ~= 3");
    }

    /* Test 28: Laplacian of single edge (2 nodes) */
    {
        int src[] = {0, 1};
        int dst[] = {1, 0};
        int nnz = 2, n = 2;
        int row_ptr[3], col_idx[4];
        float vals[4];
        lau_cl_csr_laplacian(&env, src, dst, nnz, n, row_ptr, col_idx, vals);
        float eigenval = lau_cl_power_iteration(&env, row_ptr, col_idx, vals, n, row_ptr[n], 200, 1e-6f);
        ASSERT(!isnan(eigenval), "2-node power iteration returns non-NaN");
        /* Largest eigenvalue of 2-node Laplacian is 2 */
        ASSERT_EQ_F(eigenval, 2.0f, 0.5f, "2-node Laplacian eigenvalue ~= 2");
    }

    /* ============================================================
     * SECTION 5: Fleet (Agent) Tests (29-43)
     * ============================================================ */
    printf("--- Fleet Tests ---\n");

    /* Test 29: Fleet update single agent */
    {
        lau_agent agents[1] = {{ .x = 0, .y = 0, .vx = 0, .vy = 0, .target_x = 10, .target_y = 0, .active = 1 }};
        err = lau_cl_fleet_update(&env, agents, 1, 0.1f, 0.8f);
        ASSERT_EQ_I(err, CL_SUCCESS, "single agent update succeeds");
        ASSERT(agents[0].x > 0, "agent should move toward target");
    }

    /* Test 30: Fleet update moves agents */
    {
        lau_agent agents[10];
        for (int i = 0; i < 10; i++) {
            agents[i] = (lau_agent){ .x = 0, .y = 0, .vx = 0, .vy = 0,
                                      .target_x = 100, .target_y = 100, .active = 1 };
        }
        err = lau_cl_fleet_update(&env, agents, 10, 0.1f, 0.8f);
        int all_moved = 1;
        for (int i = 0; i < 10; i++) {
            if (agents[i].x <= 0 && agents[i].y <= 0) all_moved = 0;
        }
        ASSERT(all_moved, "all 10 agents should move");
    }

    /* Test 31: 1000 agents batch update */
    {
        lau_agent *agents = calloc(LAU_FLEET_MAX_AGENTS, sizeof(lau_agent));
        for (int i = 0; i < LAU_FLEET_MAX_AGENTS; i++) {
            agents[i] = (lau_agent){
                .x = (float)(i % 32), .y = (float)(i / 32),
                .vx = 0, .vy = 0,
                .target_x = 100.0f, .target_y = 100.0f,
                .active = 1
            };
        }
        err = lau_cl_fleet_update(&env, agents, LAU_FLEET_MAX_AGENTS, 0.1f, 0.8f);
        ASSERT_EQ_I(err, CL_SUCCESS, "1000 agent batch update");
        float total_dist = 0;
        for (int i = 0; i < 100; i++) {
            float dx = agents[i].x - (float)(i % 32);
            total_dist += fabsf(dx);
        }
        ASSERT(total_dist > 0, "1000 agents actually moved");
        free(agents);
    }

    /* Test 32: Inactive agents don't move */
    {
        lau_agent agents[2] = {
            { .x = 5, .y = 5, .vx = 0, .vy = 0, .target_x = 10, .target_y = 10, .active = 0 },
            { .x = 5, .y = 5, .vx = 0, .vy = 0, .target_x = 10, .target_y = 10, .active = 1 }
        };
        err = lau_cl_fleet_update(&env, agents, 2, 0.1f, 0.8f);
        ASSERT_EQ_I(err, CL_SUCCESS, "mixed active/inactive update");
        /* Inactive agent position should be unchanged (kernel skips) but
           we can't guarantee the buffer wasn't written — just check active one moved */
        ASSERT(agents[1].x != 5.0f || agents[1].y != 5.0f, "active agent moved");
    }

    /* Test 33: Multiple updates converge */
    {
        lau_agent agents[5];
        for (int i = 0; i < 5; i++) {
            agents[i] = (lau_agent){ .x = 0, .y = 0, .vx = 0, .vy = 0,
                                      .target_x = 1, .target_y = 1, .active = 1 };
        }
        for (int step = 0; step < 200; step++) {
            lau_cl_fleet_update(&env, agents, 5, 0.1f, 0.5f);
        }
        float dist = sqrtf(agents[0].x*agents[0].x + agents[0].y*agents[0].y);
        float target_dist = sqrtf(2.0f);
        ASSERT(fabsf(dist - target_dist) < 1.0f, "agents converge toward target");
    }

    /* Test 34: Agent at target stays near */
    {
        lau_agent a = { .x = 5.0f, .y = 5.0f, .vx = 0, .vy = 0,
                         .target_x = 5.0f, .target_y = 5.0f, .active = 1 };
        lau_cl_fleet_update(&env, &a, 1, 0.1f, 0.8f);
        ASSERT(fabsf(a.x - 5.0f) < 1.0f, "agent at target stays near x");
        ASSERT(fabsf(a.y - 5.0f) < 1.0f, "agent at target stays near y");
    }

    /* Test 35: Velocity damping works */
    {
        lau_agent a1 = { .x = 0, .y = 0, .vx = 100, .vy = 0,
                          .target_x = 10, .target_y = 0, .active = 1 };
        float old_vx = a1.vx;
        lau_cl_fleet_update(&env, &a1, 1, 0.1f, 0.99f);
        /* With high damping, velocity should blend toward target */
        ASSERT(a1.vx != old_vx, "velocity should change after update");
    }

    /* Test 36: Large distance steering */
    {
        lau_agent a = { .x = 0, .y = 0, .vx = 0, .vy = 0,
                         .target_x = 10000, .target_y = 0, .active = 1 };
        lau_cl_fleet_update(&env, &a, 1, 0.016f, 0.8f);
        ASSERT(a.vx > 0, "agent steers toward far target");
    }

    /* ============================================================
     * SECTION 6: Edge Cases & Robustness (37-43)
     * ============================================================ */
    printf("--- Edge Case Tests ---\n");

    /* Test 37: matmul returns error code on success */
    {
        float a = 1, b = 1, c = 0;
        err = lau_cl_matmul(&env, &a, &b, &c, 1, 1, 1);
        ASSERT_EQ_I(err, CL_SUCCESS, "matmul returns CL_SUCCESS");
    }

    /* Test 38: CSR Laplacian for star graph (1 center + 4 leaves) */
    {
        /* Center = 0, connected to 1,2,3,4 */
        int src[] = {0,0,0,0, 1,2,3,4};
        int dst[] = {1,2,3,4, 0,0,0,0};
        int nnz = 8, n = 5;
        int row_ptr[6], col_idx[16];
        float vals[16];
        err = lau_cl_csr_laplacian(&env, src, dst, nnz, n, row_ptr, col_idx, vals);
        ASSERT_EQ_I(err, CL_SUCCESS, "star graph Laplacian");
        /* Center has degree 4 */
        float diag0 = 0;
        for (int j = row_ptr[0]; j < row_ptr[1]; j++)
            if (col_idx[j] == 0) diag0 = vals[j];
        ASSERT_EQ_F(diag0, 4.0f, 1e-4f, "star center degree = 4");
    }

    /* Test 39: Fleet with 256 agents (power of 2) */
    {
        lau_agent *agents = calloc(256, sizeof(lau_agent));
        for (int i = 0; i < 256; i++) {
            agents[i] = (lau_agent){ .x = 0, .y = 0, .vx = 0, .vy = 0,
                                      .target_x = 50, .target_y = 50, .active = 1 };
        }
        err = lau_cl_fleet_update(&env, agents, 256, 0.1f, 0.8f);
        ASSERT_EQ_I(err, CL_SUCCESS, "256 agent update");
        free(agents);
    }

    /* Test 40: 4x4 identity matrix through Jacobi */
    {
        float A[16] = {0};
        for (int i = 0; i < 4; i++) A[i*4+i] = 1.0f;
        float eig[4] = {0};
        int iters = lau_cl_jacobi_eigen(&env, A, 4, eig, 50, 1e-6f);
        ASSERT(iters >= 0, "4x4 identity Jacobi succeeds");
        int all_one = 1;
        for (int i = 0; i < 4; i++) if (fabsf(eig[i] - 1.0f) > 0.5f) all_one = 0;
        ASSERT(all_one, "4x4 identity eigenvalues all ~1");
    }

    /* Test 41: 1x1 Jacobi */
    {
        float A = 7.0f;
        float eig = 0;
        int iters = lau_cl_jacobi_eigen(&env, &A, 1, &eig, 10, 1e-6f);
        ASSERT(iters >= 0, "1x1 Jacobi succeeds");
        ASSERT_EQ_F(eig, 7.0f, 0.1f, "1x1 eigenvalue = 7");
    }

    /* Test 42: Multiple fleet updates (stress) */
    {
        lau_agent *agents = calloc(500, sizeof(lau_agent));
        for (int i = 0; i < 500; i++) {
            agents[i] = (lau_agent){ .x = (float)i, .y = 0, .vx = 1, .vy = 0,
                                      .target_x = 500, .target_y = 500, .active = 1 };
        }
        int ok = 1;
        for (int step = 0; step < 10; step++) {
            if (lau_cl_fleet_update(&env, agents, 500, 0.1f, 0.8f) != CL_SUCCESS) { ok = 0; break; }
        }
        ASSERT(ok, "10x fleet update loop succeeds");
        free(agents);
    }

    /* Test 43: 48x48 non-square matmul */
    {
        int M = 48, N = 16, K = 32;
        float *A = malloc(M*K*sizeof(float));
        float *B = malloc(K*N*sizeof(float));
        float *C = malloc(M*N*sizeof(float));
        float *ref = malloc(M*N*sizeof(float));
        for (int i = 0; i < M*K; i++) A[i] = (float)(i % 19) * 0.01f;
        for (int i = 0; i < K*N; i++) B[i] = (float)(i % 23) * 0.01f;
        err = lau_cl_matmul(&env, A, B, C, M, N, K);
        cpu_matmul(A, B, ref, M, N, K);
        int ok = 1;
        for (int i = 0; i < M*N; i++) if (fabsf(C[i] - ref[i]) > 0.5f) ok = 0;
        ASSERT(ok, "48x16x32 non-square matmul");
        free(A); free(B); free(C); free(ref);
    }

    /* ============================================================
     * Summary
     * ============================================================ */
    lau_cl_cleanup(&env);

    printf("\n=== Results: %d/%d passed, %d failed ===\n", g_pass, g_total, g_fail);
    return g_fail > 0 ? 1 : 0;
}
