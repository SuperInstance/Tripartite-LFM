/* Host oracle: the same bandit and grid lives the GPU kernel runs. */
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

static void dump_life(const char* outdir, const char* tag, const LifeOut* out) {
  char path[512];
  snprintf(path, sizeof(path), "%s/cpu_%s_chain.bin", outdir, tag);
  write_bin(path, out->chain, out->chain_len);
  snprintf(path, sizeof(path), "%s/cpu_%s_root.bin", outdir, tag);
  write_bin(path, out->root, 32);
  snprintf(path, sizeof(path), "%s/cpu_%s_id_before.bin", outdir, tag);
  write_bin(path, out->id_before, 32);
  snprintf(path, sizeof(path), "%s/cpu_%s_id_after.bin", outdir, tag);
  write_bin(path, out->id_after, 32);

  printf("world %s\n", tag);
  printf("%s-fault %u\n", tag, out->fault);
  printf("%s-chain-len %u\n", tag, out->chain_len);
  printf("%s-chain-root ", tag);
  hex(stdout, out->root, 32);
  printf("\n%s-identity-before ", tag);
  hex(stdout, out->id_before, 32);
  printf("\n%s-identity-after ", tag);
  hex(stdout, out->id_after, 32);
  printf("\n%s-steps %u\n", tag, out->steps);
  printf("%s-concepts %u\n", tag, out->concepts);
  printf("%s-train-reward %lld\n", tag, (long long)out->train_reward);
  printf("%s-baseline %lld\n", tag, (long long)out->baseline_reward);
  printf("%s-trained %lld\n", tag, (long long)out->trained_reward);
  printf("%s-concept-referential %u/%u\n", tag, out->concept_referential, out->total_steps);
  printf("%s-apply-terminal %u\n", tag, out->apply_terminal_calls);
  for (int i = 0; i < EVALS; i++)
    printf("%s-eval-blank %d %lld\n", tag, i, (long long)out->eval_blank[i]);
  for (int i = 0; i < EVALS; i++)
    printf("%s-eval-trained %d %lld\n", tag, i, (long long)out->eval_trained[i]);
  for (int s = 0; s < SESSIONS; s++) {
    printf("%s-session %d reward %lld concepts %u steps %u\n", tag, s,
           (long long)out->session_reward[s], out->session_concepts[s], out->session_steps[s]);
  }
}

int main(int argc, char** argv) {
  const char* outdir = argc > 1 ? argv[1] : ".";
  LifeState* st = (LifeState*)calloc(1, sizeof(LifeState));
  LifeOut* bandit = (LifeOut*)calloc(1, sizeof(LifeOut));
  LifeOut* grid = (LifeOut*)calloc(1, sizeof(LifeOut));
  if (!st || !bandit || !grid) {
    fprintf(stderr, "alloc failed\n");
    return 4;
  }
  printf("# sizeof LifeState=%zu LifeOut=%zu\n", sizeof(LifeState), sizeof(LifeOut));
  run_bandit_life(st, bandit);
  dump_life(outdir, "bandit", bandit);
  run_grid_life(st, grid);
  dump_life(outdir, "grid", grid);
  int rc = (bandit->fault || grid->fault) ? 6 : 0;
  free(st);
  free(bandit);
  free(grid);
  return rc;
}
