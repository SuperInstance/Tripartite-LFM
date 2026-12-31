/* GPU integer replay of the bandit life and the grid life.
 * Pre-registered in PRE-REGISTRATION.md. 100 launches, 1 thread.
 * Each launch recomputes both lives from blank minds. */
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

__global__ void k_lives(LifeState* st, LifeOut* bandit, LifeOut* grid) {
  if (blockIdx.x != 0 || threadIdx.x != 0) return;
  run_bandit_life(st, bandit);
  run_grid_life(st, grid);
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
  if (a->baseline_reward != b->baseline_reward) return 1;
  if (a->trained_reward != b->trained_reward) return 1;
  if (a->concept_referential != b->concept_referential) return 1;
  if (a->total_steps != b->total_steps) return 1;
  if (a->apply_terminal_calls != b->apply_terminal_calls) return 1;
  for (int i = 0; i < EVALS; i++) {
    if (a->eval_blank[i] != b->eval_blank[i]) return 1;
    if (a->eval_trained[i] != b->eval_trained[i]) return 1;
  }
  return 0;
}

static void dump_life(const char* outdir, const char* tag, const LifeOut* out) {
  char path[512];
  snprintf(path, sizeof(path), "%s/gpu_%s_chain.bin", outdir, tag);
  write_bin(path, out->chain, out->chain_len);
  snprintf(path, sizeof(path), "%s/gpu_%s_root.bin", outdir, tag);
  write_bin(path, out->root, 32);
  snprintf(path, sizeof(path), "%s/gpu_%s_id_before.bin", outdir, tag);
  write_bin(path, out->id_before, 32);
  snprintf(path, sizeof(path), "%s/gpu_%s_id_after.bin", outdir, tag);
  write_bin(path, out->id_after, 32);

  printf("world %s\n", tag);
  printf("%s-fault %u\n", tag, out->fault);
  printf("%s-chain-len %u\n", tag, out->chain_len);
  printf("%s-chain-root ", tag);
  hex(out->root, 32);
  printf("\n%s-identity-before ", tag);
  hex(out->id_before, 32);
  printf("\n%s-identity-after ", tag);
  hex(out->id_after, 32);
  printf("\n%s-steps %u\n", tag, out->steps);
  printf("%s-concepts %u\n", tag, out->concepts);
  printf("%s-baseline %lld\n", tag, (long long)out->baseline_reward);
  printf("%s-trained %lld\n", tag, (long long)out->trained_reward);
  printf("%s-concept-referential %u/%u\n", tag, out->concept_referential, out->total_steps);
  printf("%s-apply-terminal %u\n", tag, out->apply_terminal_calls);
  for (int i = 0; i < EVALS; i++)
    printf("%s-eval-blank %d %lld\n", tag, i, (long long)out->eval_blank[i]);
  for (int i = 0; i < EVALS; i++)
    printf("%s-eval-trained %d %lld\n", tag, i, (long long)out->eval_trained[i]);
}

int main(int argc, char** argv) {
  const char* outdir = argc > 1 ? argv[1] : ".";
  int dev = 0;
  CUDA_CHECK(cudaSetDevice(dev));
  cudaDeviceProp prop;
  CUDA_CHECK(cudaGetDeviceProperties(&prop, dev));
  CUDA_CHECK(cudaDeviceSetLimit(cudaLimitStackSize, 256 * 1024));
  printf("# dianoia GPU life v2, device=%s launches=%d\n", prop.name, kLaunches);
  printf("# sizeof LifeState=%zu LifeOut=%zu\n", sizeof(LifeState), sizeof(LifeOut));

  LifeState* d_st = NULL;
  LifeOut* d_bandit = NULL;
  LifeOut* d_grid = NULL;
  CUDA_CHECK(cudaMalloc(&d_st, sizeof(LifeState)));
  CUDA_CHECK(cudaMalloc(&d_bandit, sizeof(LifeOut)));
  CUDA_CHECK(cudaMalloc(&d_grid, sizeof(LifeOut)));

  LifeOut* first_b = (LifeOut*)calloc(1, sizeof(LifeOut));
  LifeOut* first_g = (LifeOut*)calloc(1, sizeof(LifeOut));
  LifeOut* cur_b = (LifeOut*)calloc(1, sizeof(LifeOut));
  LifeOut* cur_g = (LifeOut*)calloc(1, sizeof(LifeOut));
  if (!first_b || !first_g || !cur_b || !cur_g) {
    fprintf(stderr, "alloc failed\n");
    return 4;
  }

  int divergent = 0;
  for (int launch = 0; launch < kLaunches; launch++) {
    k_lives<<<1, 1>>>(d_st, d_bandit, d_grid);
    CUDA_CHECK(cudaGetLastError());
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(cur_b, d_bandit, sizeof(LifeOut), cudaMemcpyDeviceToHost));
    CUDA_CHECK(cudaMemcpy(cur_g, d_grid, sizeof(LifeOut), cudaMemcpyDeviceToHost));
    if (launch == 0) {
      memcpy(first_b, cur_b, sizeof(LifeOut));
      memcpy(first_g, cur_g, sizeof(LifeOut));
    } else if (differs(first_b, cur_b) || differs(first_g, cur_g)) {
      divergent++;
      printf("DIVERGENT launch %d\n", launch);
    }
  }

  dump_life(outdir, "bandit", first_b);
  dump_life(outdir, "grid", first_g);
  printf("divergent %d/%d\n", divergent, kLaunches);
  printf("agreeing %d/%d\n", kLaunches - divergent, kLaunches);

  cudaFree(d_st);
  cudaFree(d_bandit);
  cudaFree(d_grid);
  int rc = (first_b->fault || first_g->fault || divergent) ? 7 : 0;
  free(first_b);
  free(first_g);
  free(cur_b);
  free(cur_g);
  return rc;
}
