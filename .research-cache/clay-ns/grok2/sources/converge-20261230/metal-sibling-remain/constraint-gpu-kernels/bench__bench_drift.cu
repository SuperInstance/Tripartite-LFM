#include "ct_gpu.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>

int main() {
    printf("=== Drift Simulation Benchmarks (RTX 4050) ===\n\n");

    int iters[] = {1000, 10000, 100000, 1000000, 10000000};
    int niters = 5;

    for (int i = 0; i < niters; i++) {
        int n = iters[i];

        /* FP32 drift */
        {
            float* d_drift = nullptr;
            DriftResult* d_res = (DriftResult*)ct_gpu_alloc(sizeof(DriftResult));
            CT_GPU_CHECK(cudaMemset(d_res, 0, sizeof(DriftResult)));

            /* Warmup */
            ct_drift_fp32(d_drift, d_res, n, 1e-6f);
            CT_GPU_CHECK(cudaDeviceSynchronize());

            CudaTimer t; ct_timer_create(&t);
            ct_timer_start(&t);
            ct_drift_fp32(d_drift, d_res, n, 1e-6f);
            float ms = ct_timer_stop(&t);
            ct_timer_destroy(&t);

            DriftResult h_res;
            ct_gpu_memcpy_d2h(&h_res, d_res, sizeof(DriftResult));

            printf("  FP32  %10d iters: %8.3f ms  max_drift=%.2e  first_viol=%d\n",
                   n, ms, h_res.max_drift, h_res.first_violation);
            ct_gpu_free(d_res);
        }

        /* FP64 drift */
        {
            double* d_drift = nullptr;
            DriftResult* d_res = (DriftResult*)ct_gpu_alloc(sizeof(DriftResult));
            CT_GPU_CHECK(cudaMemset(d_res, 0, sizeof(DriftResult)));

            ct_drift_fp64(d_drift, d_res, n, 1e-12);
            CT_GPU_CHECK(cudaDeviceSynchronize());

            CudaTimer t; ct_timer_create(&t);
            ct_timer_start(&t);
            ct_drift_fp64(d_drift, d_res, n, 1e-12);
            float ms = ct_timer_stop(&t);
            ct_timer_destroy(&t);

            DriftResult h_res;
            ct_gpu_memcpy_d2h(&h_res, d_res, sizeof(DriftResult));

            printf("  FP64  %10d iters: %8.3f ms  max_drift=%.2e  first_viol=%d\n",
                   n, ms, h_res.max_drift, h_res.first_violation);
            ct_gpu_free(d_res);
        }

        printf("\n");
    }

    return 0;
}
