#ifndef LAU_CL_LAPLACIAN_H
#define LAU_CL_LAPLACIAN_H

#include "lau_cl_platform.h"

/* Build CSR Laplacian from an adjacency list (COO input).
   row_ptr: length (n+1), col_idx/vals: length nnz.
   Returns CL_SUCCESS or error. */
cl_int lau_cl_csr_laplacian(lau_cl_env *env,
                             const int *src, const int *dst, int nnz, int n,
                             int *row_ptr, int *col_idx, float *vals);

/* Power iteration for dominant eigenvalue of a CSR matrix.
   Returns eigenvalue estimate, or NaN on error. */
float lau_cl_power_iteration(lau_cl_env *env,
                              const int *row_ptr, const int *col_idx, const float *vals,
                              int n, int nnz,
                              int max_iters, float tol);

#endif /* LAU_CL_LAPLACIAN_H */
