/* Host oracle: the same bandit life the GPU kernel runs. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "dianoia_life.h"

static void hex(FILE* f, const uint8_t* b, int n) {
  for (int i = 0; i < n; i++) fprintf(f, "%02x", b[i]);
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

int main(int argc, char** argv) {
  const char* outdir = argc > 1 ? argv[1] : ".";
  LifeState* st = (LifeState*)calloc(1, sizeof(LifeState));
  LifeOut* out = (LifeOut*)calloc(1, sizeof(LifeOut));
  if (!st || !out) {
    fprintf(stderr, "alloc failed\n");
    return 4;
  }
  run_bandit_life(st, out);
  char path[512];
  snprintf(path, sizeof(path), "%s/cpu_chain.bin", outdir);
  write_bin(path, out->chain, out->chain_len);
  snprintf(path, sizeof(path), "%s/cpu_root.bin", outdir);
  write_bin(path, out->root, 32);
  snprintf(path, sizeof(path), "%s/cpu_id_before.bin", outdir);
  write_bin(path, out->id_before, 32);
  snprintf(path, sizeof(path), "%s/cpu_id_after.bin", outdir);
  write_bin(path, out->id_after, 32);

  printf("fault %u\n", out->fault);
  printf("chain-len %u\n", out->chain_len);
  printf("chain-root ");
  hex(stdout, out->root, 32);
  printf("\nidentity-before ");
  hex(stdout, out->id_before, 32);
  printf("\nidentity-after ");
  hex(stdout, out->id_after, 32);
  printf("\nsteps %u\n", out->steps);
  printf("concepts %u\n", out->concepts);
  printf("train-reward %lld\n", (long long)out->train_reward);
  for (int s = 0; s < SESSIONS; s++) {
    printf("session %d reward %lld concepts %u steps %u id ", s, (long long)out->session_reward[s],
           out->session_concepts[s], out->session_steps[s]);
    hex(stdout, out->session_id[s], 32);
    printf(" tr ");
    hex(stdout, out->session_tr[s], 32);
    printf("\n");
  }
  int rc = out->fault ? 6 : 0;
  free(st);
  free(out);
  return rc;
}
