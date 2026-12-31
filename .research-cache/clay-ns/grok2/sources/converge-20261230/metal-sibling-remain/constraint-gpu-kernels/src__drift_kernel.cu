#include "ct_gpu.h"
#include <cmath>

/* ---- Cumulative drift simulation ----
   Start with value = 1.0, apply n_iters of:
     value = value * factor + offset
   Track drift from exact computation.
*/

__global__ void drift_simulate_fp32_kernel(float* __restrict__ drift_arr,
                                            DriftResult* __restrict__ result,
                                            int n_iters, float tolerance,
                                            float factor, float offset) {
    float val = 1.0f;
    /* Exact computation in double for comparison */
    double exact = 1.0;
    double dfactor = (double)factor;
    double doffset = (double)offset;

    int first_viol = -1;
    float max_drift = 0.0f;
    int sig_death = -1;

    for (int i = 0; i < n_iters; i++) {
        val = val * factor + offset;
        exact = exact * dfactor + doffset;

        float d = fabsf(val - (float)exact);
        if (d > max_drift) max_drift = d;
        if (first_viol < 0 && d > tolerance) first_viol = i;
        if (sig_death < 0 && (isnan(val) || isinf(val))) sig_death = i;
        if (drift_arr) drift_arr[i] = d;
    }

    result->first_violation = first_viol;
    result->max_drift = max_drift;
    result->signal_death = sig_death;
}

__global__ void drift_simulate_fp64_kernel(double* __restrict__ drift_arr,
                                            DriftResult* __restrict__ result,
                                            int n_iters, double tolerance,
                                            double factor, double offset) {
    double val = 1.0;
    /* Use long double-like reference: same as fp64 for comparison,
       but we track accumulated error pattern */
    double ref = 1.0;

    int first_viol = -1;
    float max_drift = 0.0f;
    int sig_death = -1;

    /* FP64 self-consistency check: multiply-accumulate drift */
    double val2 = 1.0;  /* Kahan compensated */
    double compensation = 0.0;

    for (int i = 0; i < n_iters; i++) {
        val = val * factor + offset;

        /* Kahan compensated version for reference */
        double y = offset - compensation;
        double t = ref * factor + y;
        compensation = (t - ref * factor) - y;
        ref = t;

        double d = fabs(val - ref);
        if (d > max_drift) max_drift = (float)d;
        if (first_viol < 0 && d > tolerance) first_viol = i;
        if (sig_death < 0 && (std::isnan(val) || std::isinf(val))) sig_death = i;
        if (drift_arr) drift_arr[i] = d;
    }

    result->first_violation = first_viol;
    result->max_drift = max_drift;
    result->signal_death = sig_death;
}

/* ---- Batch drift: compare FP32 vs FP64 simultaneously ---- */
__global__ void drift_batch_compare_kernel(float* __restrict__ fp32_drift,
                                            int* __restrict__ first_viol32,
                                            float factor, float offset,
                                            int n_iters, float tolerance) {
    float val32 = 1.0f;
    double val64 = 1.0;

    int fv = -1;
    for (int i = 0; i < n_iters; i++) {
        val32 = val32 * factor + offset;
        val64 = val64 * (double)factor + (double)offset;
        float d = fabsf(val32 - (float)val64);
        if (fp32_drift) fp32_drift[i] = d;
        if (fv < 0 && d > tolerance) fv = i;
    }
    if (first_viol32) *first_viol32 = fv;
}

static const int BLOCK = 256;

void ct_drift_fp32(float* d_drift, DriftResult* d_result,
                   int n_iters, float tolerance) {
    drift_simulate_fp32_kernel<<<1, 1>>>(d_drift, d_result, n_iters, tolerance,
                                          1.00001f, 0.001f);
}

void ct_drift_fp64(double* d_drift, DriftResult* d_result,
                   int n_iters, double tolerance) {
    drift_simulate_fp64_kernel<<<1, 1>>>(d_drift, d_result, n_iters, tolerance,
                                          1.00001, 0.001);
}
