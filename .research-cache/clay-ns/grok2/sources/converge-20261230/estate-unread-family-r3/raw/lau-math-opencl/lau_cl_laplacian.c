#include "lau_cl_laplacian.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

/* ---- OpenCL kernel source ---- */
static const char *laplacian_kernels =
/* CSR sparse matrix-vector multiply: y = A * x */
"__kernel void spmv_csr(\n"
"    __global const int *row_ptr,\n"
"    __global const int *col_idx,\n"
"    __global const float *vals,\n"
"    __global const float *x,\n"
"    __global float *y,\n"
"    const int n)\n"
"{\n"
"    int i = get_global_id(0);\n"
"    if (i >= n) return;\n"
"    float sum = 0.0f;\n"
"    for (int j = row_ptr[i]; j < row_ptr[i + 1]; j++) {\n"
"        sum += vals[j] * x[col_idx[j]];\n"
"    }\n"
"    y[i] = sum;\n"
"}\n"
"\n"
/* Normalize a vector, return its norm (computed on CPU for simplicity) */
"__kernel void vec_scale(\n"
"    __global float *x,\n"
"    const float scale,\n"
"    const int n)\n"
"{\n"
"    int i = get_global_id(0);\n"
"    if (i < n) x[i] *= scale;\n"
"}\n"
"\n"
/* Compute squared norm of x[n] */
"__kernel void vec_dot(\n"
"    __global const float *a,\n"
"    __global const float *b,\n"
"    __global float *partial,\n"
"    const int n)\n"
"{\n"
"    int i = get_global_id(0);\n"
"    __local float tmp[256];\n"
"    tmp[get_local_id(0)] = (i < n) ? a[i] * b[i] : 0.0f;\n"
"    barrier(CLK_LOCAL_MEM_FENCE);\n"
"    for (int s = get_local_size(0) / 2; s > 0; s >>= 1) {\n"
"        if (get_local_id(0) < s) tmp[get_local_id(0)] += tmp[get_local_id(0) + s];\n"
"        barrier(CLK_LOCAL_MEM_FENCE);\n"
"    }\n"
"    if (get_local_id(0) == 0) partial[get_group_id(0)] = tmp[0];\n"
"}\n"
;

/* Build CSR Laplacian on CPU (graph structure is small, done once) */
cl_int lau_cl_csr_laplacian(lau_cl_env *env,
                             const int *src, const int *dst, int nnz, int n,
                             int *row_ptr, int *col_idx, float *vals) {
    (void)env; /* CPU-side construction */

    /* Count degrees */
    memset(row_ptr, 0, (n + 1) * sizeof(int));
    for (int i = 0; i < nnz; i++) {
        row_ptr[src[i] + 1]++;
    }
    /* Prefix sum */
    for (int i = 1; i <= n; i++) row_ptr[i] += row_ptr[i - 1];

    /* Fill CSR: L = D - A */
    int *pos = malloc(n * sizeof(int));

    /* Rebuild with diagonal included */
    int *deg = calloc(n, sizeof(int));
    for (int i = 0; i < nnz; i++) {
        deg[src[i]]++;
    }
    /* row_ptr for L: each node has deg[i] off-diag (-1) + 1 diagonal */
    memset(row_ptr, 0, (n + 1) * sizeof(int));
    for (int i = 0; i < n; i++) {
        row_ptr[i + 1] = deg[i] + 1; /* off-diag neighbors + diagonal */
    }
    for (int i = 1; i <= n; i++) row_ptr[i] += row_ptr[i - 1];

    memset(pos, 0, n * sizeof(int));

    /* Place diagonal entries (degree) */
    for (int i = 0; i < n; i++) {
        int idx = row_ptr[i] + pos[i];
        col_idx[idx] = i;
        vals[idx] = (float)deg[i];
        pos[i]++;
    }
    /* Place off-diagonal entries (-1) */
    for (int i = 0; i < nnz; i++) {
        int idx = row_ptr[src[i]] + pos[src[i]];
        col_idx[idx] = dst[i];
        vals[idx] = -1.0f;
        pos[src[i]]++;
    }

    free(pos);
    free(deg);
    return CL_SUCCESS;
}

float lau_cl_power_iteration(lau_cl_env *env,
                              const int *row_ptr, const int *col_idx, const float *vals,
                              int n, int nnz,
                              int max_iters, float tol) {
    cl_int err;
    cl_program prog = lau_cl_build_program(env, laplacian_kernels, NULL, &err);
    if (!prog) return NAN;

    cl_kernel spmv = clCreateKernel(prog, "spmv_csr", &err);
    cl_kernel vscale = clCreateKernel(prog, "vec_scale", &err);
    cl_kernel vdot = clCreateKernel(prog, "vec_dot", &err);

    if (err != CL_SUCCESS) { clReleaseProgram(prog); return NAN; }

    /* Allocate GPU buffers */
    cl_mem g_row = clCreateBuffer(env->context, CL_MEM_READ_ONLY | CL_MEM_COPY_HOST_PTR,
                                   (n + 1) * sizeof(int), (void*)row_ptr, &err);
    cl_mem g_col = clCreateBuffer(env->context, CL_MEM_READ_ONLY | CL_MEM_COPY_HOST_PTR,
                                   nnz * sizeof(int), (void*)col_idx, &err);
    cl_mem g_val = clCreateBuffer(env->context, CL_MEM_READ_ONLY | CL_MEM_COPY_HOST_PTR,
                                   nnz * sizeof(float), (void*)vals, &err);

    float *x = malloc(n * sizeof(float));
    float *y = malloc(n * sizeof(float));
    /* Use a non-uniform initial vector to avoid converging to the 0-eigenvector */
    srand(42);
    float xnorm = 0;
    for (int i = 0; i < n; i++) {
        x[i] = (float)(rand() % 1000) / 1000.0f + 0.1f;
        xnorm += x[i] * x[i];
    }
    xnorm = sqrtf(xnorm);
    for (int i = 0; i < n; i++) x[i] /= xnorm;

    cl_mem g_x = clCreateBuffer(env->context, CL_MEM_READ_WRITE | CL_MEM_COPY_HOST_PTR,
                                 n * sizeof(float), x, &err);
    cl_mem g_y = clCreateBuffer(env->context, CL_MEM_READ_WRITE,
                                 n * sizeof(float), NULL, &err);

    int workgroups = 4;
    cl_mem g_partial = clCreateBuffer(env->context, CL_MEM_READ_WRITE,
                                       workgroups * sizeof(float), NULL, &err);
    float *partial = malloc(workgroups * sizeof(float));

    size_t global = ((n + 63) / 64) * 64;
    size_t local_sz = 64;
    size_t dot_global = workgroups * local_sz;

    float eigenvalue = 0.0f;
    int in = n;

    for (int iter = 0; iter < max_iters; iter++) {
        /* y = L * x */
        clSetKernelArg(spmv, 0, sizeof(cl_mem), &g_row);
        clSetKernelArg(spmv, 1, sizeof(cl_mem), &g_col);
        clSetKernelArg(spmv, 2, sizeof(cl_mem), &g_val);
        clSetKernelArg(spmv, 3, sizeof(cl_mem), &g_x);
        clSetKernelArg(spmv, 4, sizeof(cl_mem), &g_y);
        clSetKernelArg(spmv, 5, sizeof(int), &in);
        clEnqueueNDRangeKernel(env->queue, spmv, 1, NULL, &global, &local_sz, 0, NULL, NULL);

        /* Compute y^T * x for Rayleigh quotient */
        clSetKernelArg(vdot, 0, sizeof(cl_mem), &g_y);
        clSetKernelArg(vdot, 1, sizeof(cl_mem), &g_x);
        clSetKernelArg(vdot, 2, sizeof(cl_mem), &g_partial);
        clSetKernelArg(vdot, 3, sizeof(int), &in);
        clEnqueueNDRangeKernel(env->queue, vdot, 1, NULL, &dot_global, &local_sz, 0, NULL, NULL);

        clEnqueueReadBuffer(env->queue, g_partial, CL_TRUE, 0, workgroups * sizeof(float), partial, 0, NULL, NULL);

        float dot_yx = 0;
        for (int i = 0; i < workgroups; i++) dot_yx += partial[i];

        /* Compute y^T * y */
        clSetKernelArg(vdot, 0, sizeof(cl_mem), &g_y);
        clSetKernelArg(vdot, 1, sizeof(cl_mem), &g_y);
        clSetKernelArg(vdot, 2, sizeof(cl_mem), &g_partial);
        clSetKernelArg(vdot, 3, sizeof(int), &in);
        clEnqueueNDRangeKernel(env->queue, vdot, 1, NULL, &dot_global, &local_sz, 0, NULL, NULL);

        clEnqueueReadBuffer(env->queue, g_partial, CL_TRUE, 0, workgroups * sizeof(float), partial, 0, NULL, NULL);

        float dot_yy = 0;
        for (int i = 0; i < workgroups; i++) dot_yy += partial[i];

        float norm_y = sqrtf(dot_yy > 0 ? dot_yy : 1e-12f);
        float new_eigen = dot_yx; /* Rayleigh quotient approximation */

        /* x = y / ||y|| */
        float scale = 1.0f / norm_y;
        clSetKernelArg(vscale, 0, sizeof(cl_mem), &g_y);
        clSetKernelArg(vscale, 1, sizeof(float), &scale);
        clSetKernelArg(vscale, 2, sizeof(int), &in);
        clEnqueueNDRangeKernel(env->queue, vscale, 1, NULL, &global, &local_sz, 0, NULL, NULL);
        clFinish(env->queue);

        /* Swap x and y buffers */
        cl_mem tmp = g_x; g_x = g_y; g_y = tmp;

        if (iter > 0 && fabsf(new_eigen - eigenvalue) < tol) {
            eigenvalue = new_eigen;
            break;
        }
        eigenvalue = new_eigen;
    }

    clFinish(env->queue);
    free(x); free(y); free(partial);
    clReleaseMemObject(g_row);
    clReleaseMemObject(g_col);
    clReleaseMemObject(g_val);
    clReleaseMemObject(g_x);
    clReleaseMemObject(g_y);
    clReleaseMemObject(g_partial);
    clReleaseKernel(spmv);
    clReleaseKernel(vscale);
    clReleaseKernel(vdot);
    clReleaseProgram(prog);

    return eigenvalue;
}
