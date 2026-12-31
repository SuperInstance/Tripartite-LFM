#include <cstdint>
// Integer accumulation (exact, deterministic) vs float accumulation (rounds).
__global__ void int_accum(const int32_t* x, int32_t* out, int n){
  int32_t s=0; for(int i=0;i<n;i++) s+=x[i]; *out=s;
}
__global__ void float_accum(const float* x, float* out, int n){
  float s=0.f; for(int i=0;i<n;i++) s+=x[i]; *out=s;
}
__global__ void triad(const float* a, const float* b, float* c, float s, int n){
  int i=blockIdx.x*blockDim.x+threadIdx.x; if(i<n) c[i]=a[i]+s*b[i];
}
