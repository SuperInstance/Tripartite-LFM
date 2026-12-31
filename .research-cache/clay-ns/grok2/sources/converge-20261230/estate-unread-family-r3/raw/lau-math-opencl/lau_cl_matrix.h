#ifndef LAU_CL_MATRIX_H
#define LAU_CL_MATRIX_H

#include "lau_cl_platform.h"

/* Matrix multiply using tiled 16x16 kernel */
cl_int lau_cl_matmul(lau_cl_env *env,
                     const float *A, const float *B, float *C,
                     int M, int N, int K);

/* Jacobi eigenvalue iteration (symmetric matrix).
   A is NxN symmetric, outputs eigenvalues in `eigenvalues` (length N).
   Returns number of iterations or negative error. */
int lau_cl_jacobi_eigen(lau_cl_env *env,
                         const float *A, int N,
                         float *eigenvalues,
                         int max_iters, float tol);

#endif /* LAU_CL_MATRIX_H */
