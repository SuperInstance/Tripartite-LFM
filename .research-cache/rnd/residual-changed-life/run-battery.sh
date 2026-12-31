#!/usr/bin/env bash
# Run one process of the frozen changed-life battery.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
RUN="${1:?run-a or run-b}"
BIN="${2:?path to residual-changed-life binary}"
OUT="$ROOT/evidence/$RUN"
mkdir -p "$OUT"

run_one() {
  local world="$1"
  local seed="$2"
  local policy="$3"
  local dir="$OUT/${world}-${seed}/${policy}"
  mkdir -p "$dir"
  "$BIN" "$world" "$seed" "$policy" "$dir"
}

for seed in 1 2 3 4 5 6 7 8; do
  for policy in P R T; do
    run_one bandit "$seed" "$policy"
  done
done
for seed in 1 2 3 4; do
  for policy in P R T; do
    run_one sequence "$seed" "$policy"
  done
done
for seed in 1 2 3 4; do
  for policy in P R T; do
    run_one near-tag "$seed" "$policy"
  done
done
