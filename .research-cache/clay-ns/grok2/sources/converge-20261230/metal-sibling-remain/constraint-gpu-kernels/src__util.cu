#include "ct_gpu.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>

/* ---- Timing ---- */
void ct_timer_create(CudaTimer* t) {
    cudaEventCreate(&t->start);
    cudaEventCreate(&t->stop);
}
void ct_timer_start(CudaTimer* t) {
    cudaEventRecord(t->start);
}
float ct_timer_stop(CudaTimer* t) {
    cudaEventRecord(t->stop);
    cudaEventSynchronize(t->stop);
    float ms = 0;
    cudaEventElapsedTime(&ms, t->start, t->stop);
    return ms;
}
void ct_timer_destroy(CudaTimer* t) {
    cudaEventDestroy(t->start);
    cudaEventDestroy(t->stop);
}

/* ---- Memory ---- */
void* ct_gpu_alloc(size_t bytes) {
    void* ptr = nullptr;
    CT_GPU_CHECK(cudaMalloc(&ptr, bytes));
    return ptr;
}
void ct_gpu_free(void* ptr) {
    CT_GPU_CHECK(cudaFree(ptr));
}
void ct_gpu_memcpy_h2d(void* dst, const void* src, size_t bytes) {
    CT_GPU_CHECK(cudaMemcpy(dst, src, bytes, cudaMemcpyHostToDevice));
}
void ct_gpu_memcpy_d2h(void* dst, const void* src, size_t bytes) {
    CT_GPU_CHECK(cudaMemcpy(dst, src, bytes, cudaMemcpyDeviceToHost));
}
