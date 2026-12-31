#include "lau_cl_matrix.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

/* ---- OpenCL kernel source ---- */
static const char *matrix_kernels =
"__kernel void matmul_tiled(\n"
"    __global const float *A,\n"
"    __global const float *B,\n"
"    __global float *C,\n"
"    const int M, const int N, const int K)\n"
"{\n"
"    int row = get_global_id(0);\n"
"    int col = get_global_id(1);\n"
"    if (row >= M || col >= N) return;\n"
"\n"
"    float sum = 0.0f;\n"
"    for (int k = 0; k < K; k++)\n"
"        sum += A[row * K + k] * B[k * N + col];\n"
"    C[row * N + col] = sum;\n"
"}\n"
"\n"
/* Jacobi eigenvalue kernel: one sweep of the Jacobi rotation method.
   Each work-item handles a pair (p,q) and applies rotation if off-diag is large.
   This is a simplified version for small matrices. */
"__kernel void jacobi_sweep(\n"
"    __global float *S,       /* symmetric matrix, NxN */\n"
"    __global float *eigen,   /* diagonal = eigenvalues */\n"
"    const int N, const float tol)\n"
"{\n"
"    int idx = get_global_id(0);\n"
"    /* Each work-item handles one off-diagonal element (p,q) where p < q */\n"
"    /* We linearize the upper triangle */\n"
"    int total = N * (N - 1) / 2;\n"
"    if (idx >= total) return;\n"
"\n"
"    /* Find (p,q) from linear index */\n"
"    int p = 0, q = 1, count = 0;\n"
"    for (int i = 0; i < N; i++) {\n"
"        for (int j = i + 1; j < N; j++) {\n"
"            if (count == idx) { p = i; q = j; i = N; break; }\n"
"            count++;\n"
"        }\n"
"    }\n"
"\n"
"    float spq = S[p * N + q];\n"
"    if (fabs(spq) < tol) return;\n"
"\n"
"    float spp = S[p * N + p];\n"
"    float sqq = S[q * N + q];\n"
"\n"
"    float theta = (sqq - spp) / (2.0f * spq);\n"
"    float t;\n"
"    if (fabs(theta) > 1e-12f)\n"
"        t = (theta >= 0.0f ? 1.0f : -1.0f) / (fabs(theta) + sqrt(1.0f + theta * theta));\n"
"    else\n"
"        t = 1.0f;\n"
"\n"
"    float c = 1.0f / sqrt(1.0f + t * t);\n"
"    float s = t * c;\n"
"\n"
"    /* Apply rotation to rows/cols p and q */\n"
"    float new_pp = c*c*spp - 2.0f*s*c*spq + s*s*sqq;\n"
"    float new_qq = s*s*spp + 2.0f*s*c*spq + c*c*sqq;\n"
"\n"
"    S[p * N + p] = new_pp;\n"
"    S[q * N + q] = new_qq;\n"
"    S[p * N + q] = 0.0f;\n"
"    S[q * N + p] = 0.0f;\n"
"\n"
"    for (int r = 0; r < N; r++) {\n"
"        if (r == p || r == q) continue;\n"
"        float srp = S[r * N + p];\n"
"        float srq = S[r * N + q];\n"
"        S[r * N + p] = c * srp - s * srq;\n"
"        S[p * N + r] = c * srp - s * srq;\n"
"        S[r * N + q] = s * srp + c * srq;\n"
"        S[q * N + r] = s * srp + c * srq;\n"
"    }\n"
"}\n"
"\n"
"__kernel void extract_diagonal(\n"
"    __global const float *S,\n"
"    __global float *diag,\n"
"    const int N)\n"
"{\n"
"    int i = get_global_id(0);\n"
"    if (i < N) diag[i] = S[i * N + i];\n"
"}\n"
;

cl_int lau_cl_matmul(lau_cl_env *env,
                     const float *A, const float *B, float *C,
                     int M, int N, int K) {
    cl_int err;
    cl_program prog = lau_cl_build_program(env, matrix_kernels, NULL, &err);
    if (!prog) return err;

    cl_kernel kernel = clCreateKernel(prog, "matmul_tiled", &err);
    if (err != CL_SUCCESS) { clReleaseProgram(prog); return err; }

    size_t bytesA = (size_t)M * K * sizeof(float);
    size_t bytesB = (size_t)K * N * sizeof(float);
    size_t bytesC = (size_t)M * N * sizeof(float);

    cl_mem bufA = clCreateBuffer(env->context, CL_MEM_READ_ONLY | CL_MEM_COPY_HOST_PTR, bytesA, (void*)A, &err);
    cl_mem bufB = clCreateBuffer(env->context, CL_MEM_READ_ONLY | CL_MEM_COPY_HOST_PTR, bytesB, (void*)B, &err);
    cl_mem bufC = clCreateBuffer(env->context, CL_MEM_WRITE_ONLY, bytesC, NULL, &err);

    int iM = M, iN = N, iK = K;
    clSetKernelArg(kernel, 0, sizeof(cl_mem), &bufA);
    clSetKernelArg(kernel, 1, sizeof(cl_mem), &bufB);
    clSetKernelArg(kernel, 2, sizeof(cl_mem), &bufC);
    clSetKernelArg(kernel, 3, sizeof(int), &iM);
    clSetKernelArg(kernel, 4, sizeof(int), &iN);
    clSetKernelArg(kernel, 5, sizeof(int), &iK);

    size_t global[2] = {((M + 15) / 16) * 16, ((N + 15) / 16) * 16};
    /* Let runtime choose local size for compatibility */
    err = clEnqueueNDRangeKernel(env->queue, kernel, 2, NULL, global, NULL, 0, NULL, NULL);
    if (err == CL_SUCCESS) {
        clEnqueueReadBuffer(env->queue, bufC, CL_TRUE, 0, bytesC, C, 0, NULL, NULL);
        clFinish(env->queue);
    }

    clReleaseMemObject(bufA);
    clReleaseMemObject(bufB);
    clReleaseMemObject(bufC);
    clReleaseKernel(kernel);
    clReleaseProgram(prog);
    return err;
}

int lau_cl_jacobi_eigen(lau_cl_env *env,
                         const float *A, int N,
                         float *eigenvalues,
                         int max_iters, float tol) {
    cl_int err;
    cl_program prog = lau_cl_build_program(env, matrix_kernels, NULL, &err);
    if (!prog) return -err;

    cl_kernel sweep = clCreateKernel(prog, "jacobi_sweep", &err);
    cl_kernel extract = clCreateKernel(prog, "extract_diagonal", &err);
    if (err != CL_SUCCESS) { clReleaseProgram(prog); return -err; }

    size_t bytes = (size_t)N * N * sizeof(float);
    cl_mem bufS = clCreateBuffer(env->context, CL_MEM_READ_WRITE | CL_MEM_COPY_HOST_PTR, bytes, (void*)A, &err);
    cl_mem bufE = clCreateBuffer(env->context, CL_MEM_WRITE_ONLY, N * sizeof(float), NULL, &err);

    int total_pairs = N * (N - 1) / 2;
    size_t global_sweep = ((total_pairs + 63) / 64) * 64;
    size_t global_extract = ((N + 63) / 64) * 64;

    int iter;
    for (iter = 0; iter < max_iters; iter++) {
        int iN = N;
        float ftol = tol;
        clSetKernelArg(sweep, 0, sizeof(cl_mem), &bufS);
        clSetKernelArg(sweep, 1, sizeof(cl_mem), &bufE);
        clSetKernelArg(sweep, 2, sizeof(int), &iN);
        clSetKernelArg(sweep, 3, sizeof(float), &ftol);

        err = clEnqueueNDRangeKernel(env->queue, sweep, 1, NULL, &global_sweep, NULL, 0, NULL, NULL);
        if (err != CL_SUCCESS) break;
    }
    clFinish(env->queue);

    /* Extract diagonal */
    if (err == CL_SUCCESS) {
        int iN = N;
        clSetKernelArg(extract, 0, sizeof(cl_mem), &bufS);
        clSetKernelArg(extract, 1, sizeof(cl_mem), &bufE);
        clSetKernelArg(extract, 2, sizeof(int), &iN);
        clEnqueueNDRangeKernel(env->queue, extract, 1, NULL, &global_extract, NULL, 0, NULL, NULL);
        clEnqueueReadBuffer(env->queue, bufE, CL_TRUE, 0, N * sizeof(float), eigenvalues, 0, NULL, NULL);
        clFinish(env->queue);
    }

    clReleaseMemObject(bufS);
    clReleaseMemObject(bufE);
    clReleaseKernel(sweep);
    clReleaseKernel(extract);
    clReleaseProgram(prog);
    return err == CL_SUCCESS ? iter : -err;
}
