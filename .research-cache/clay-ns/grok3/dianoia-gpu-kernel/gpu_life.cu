/* GPU integer replay of the first-life bandit mind.
 * Pre-registered in PRE-REGISTRATION.md. 100 launches, 1 thread.
 * Kill: any launch differs from launch 1, or launch 1 differs from the CPU oracle. */
#include <cuda_runtime.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "dianoia_life.h"

#define CUDA_CHECK(call)                                                                      \
  do {                                                                                        \
    cudaError_t e_ = (call);                                                                  \
    if (e_ != cudaSuccess) {                                                                  \
      fprintf(stderr, "CUDA_ERROR %s at %s:%d\n", cudaGetErrorString(e_), __FILE__, __LINE__); \
      exit(2);                                                                                \
    }                                                                                         \
  } while (0)

static const int kLaunches = 100;

__global__ void k_life(LifeState* st, LifeOut* out) {
  if (blockIdx.x != 0 || threadIdx.x != 0) return;
  run_bandit_life(st, out);
}

static void hex(const uint8_t* b, int n) {
  for (int i = 0; i < n; i++) printf("%02x", b[i]);
}

static void write_bin(const char* path, const uint8_t* b, uint32_t n) {
  FILE* f = fopen(path, "wb");
  if (!f) {
    perror(path);
    exit(4);
  }
  fwrite(b, 1, n, f);
  fclose(f);
}

static int differs(const LifeOut* a, const LifeOut* b) {
  if (a->chain_len != b->chain_len) return 1;
  if (memcmp(a->root, b->root, 32) != 0) return 1;
  if (memcmp(a->chain, b->chain, a->chain_len) != 0) return 1;
  if (memcmp(a->id_before, b->id_before, 32) != 0) return 1;
  if (memcmp(a->id_after, b->id_after, 32) != 0) return 1;
  return 0;
}

int main(int argc, char** argv) {
  const char* outdir = argc > 1 ? argv[1] : ".";
  int dev = 0;
  CUDA_CHECK(cudaSetDevice(dev));
  cudaDeviceProp prop;
  CUDA_CHECK(cudaGetDeviceProperties(&prop, dev));
  CUDA_CHECK(cudaDeviceSetLimit(cudaLimitStackSize, 128 * 1024));
  printf("# dianoia GPU life, device=%s launches=%d\n", prop.name, kLaunches);
  printf("# sizeof LifeState=%zu LifeOut=%zu\n", sizeof(LifeState), sizeof(LifeOut));

  LifeState* d_st = NULL;
  LifeOut* d_out = NULL;
  CUDA_CHECK(cudaMalloc(&d_st, sizeof(LifeState)));
  CUDA_CHECK(cudaMalloc(&d_out, sizeof(LifeOut)));

  LifeOut* first = (LifeOut*)calloc(1, sizeof(LifeOut));
  LifeOut* cur = (LifeOut*)calloc(1, sizeof(LifeOut));
  if (!first || !cur) {
    fprintf(stderr, "alloc failed\n");
    return 4;
  }

  int divergent = 0;
  for (int launch = 0; launch < kLaunches; launch++) {
    k_life<<<1, 1>>>(d_st, d_out);
    CUDA_CHECK(cudaGetLastError());
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(cur, d_out, sizeof(LifeOut), cudaMemcpyDeviceToHost));
    if (launch == 0) {
      memcpy(first, cur, sizeof(LifeOut));
    } else if (differs(first, cur)) {
      divergent++;
      printf("DIVERGENT launch %d\n", launch);
    }
  }

  char path[512];
  snprintf(path, sizeof(path), "%s/gpu_chain.bin", outdir);
  write_bin(path, first->chain, first->chain_len);
  snprintf(path, sizeof(path), "%s/gpu_root.bin", outdir);
  write_bin(path, first->root, 32);
  snprintf(path, sizeof(path), "%s/gpu_id_before.bin", outdir);
  write_bin(path, first->id_before, 32);
  snprintf(path, sizeof(path), "%s/gpu_id_after.bin", outdir);
  write_bin(path, first->id_after, 32);

  printf("fault %u\n", first->fault);
  printf("chain-len %u\n", first->chain_len);
  printf("chain-root ");
  hex(first->root, 32);
  printf("\nidentity-before ");
  hex(first->id_before, 32);
  printf("\nidentity-after ");
  hex(first->id_after, 32);
  printf("\nsteps %u\n", first->steps);
  printf("concepts %u\n", first->concepts);
  printf("train-reward %lld\n", (long long)first->train_reward);
  printf("divergent %d/%d\n", divergent, kLaunches);
  printf("agreeing %d/%d\n", kLaunches - divergent, kLaunches);

  cudaFree(d_st);
  cudaFree(d_out);
  free(first);
  free(cur);
  return (first->fault || divergent) ? 7 : 0;
}
