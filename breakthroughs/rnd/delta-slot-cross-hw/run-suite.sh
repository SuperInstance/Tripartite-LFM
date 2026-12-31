#!/usr/bin/env bash
# Drive the whole spike-P0.3 measurement and record the evidence.
#
# Discipline (inherited from z3-sm89): every GPU run holds an exclusive flock
# on scratch/.gpu.lock, so no co-tenant process can perturb the clock state
# while the determinism-runtime test is sampling. nvidia-smi clocks are
# sampled BEFORE and AFTER the run.
set -euo pipefail
cd "$(dirname "$0")"

mkdir -p logs scratch
LOCK=scratch/.gpu.lock
touch "$LOCK"

CLOCKS_CMD="nvidia-smi --query-gpu=name,driver_version,pstate,clocks.sm,clocks.mem,temperature.gpu,power.draw,utilization.gpu --format=csv"

echo "=== GPU identity ==="
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv | tee logs/gpu-identity.log
/usr/local/cuda/bin/nvcc --version | tail -2 | tee logs/nvcc-version.log

echo "=== clocks BEFORE ==="
$CLOCKS_CMD | tee logs/clocks-before.log

echo "=== build ==="
( cd cuda && ./build.sh ) 2>&1 | tee logs/cuda-build.log
cargo build --release --offline 2>&1 | tail -2 | tee logs/cargo-build.log

echo "=== suite (flock held) ==="
flock "$LOCK" ./target/release/gpu_harness cuda/gpu_receipts scratch 2>&1 | tee logs/suite.txt

echo "=== clocks AFTER ==="
$CLOCKS_CMD | tee logs/clocks-after.log

echo "=== K-bound assert (must refuse above the certified bound) ==="
python3 - <<'PY' > scratch/jobs-overflow.bin
import struct, sys
# one job with K above the wmma bound (16777215)
jobs = [(0xDE03, 20000000, 0)]
sys.stdout.buffer.write(struct.pack('<IIII', 0x48534344, 2, len(jobs), 0))
for s,k,t in jobs:
    sys.stdout.buffer.write(struct.pack('<IIII', s,k,t,0))
PY
set +e
flock "$LOCK" ./cuda/gpu_receipts 2 scratch/jobs-overflow.bin scratch/out-overflow.bin > logs/kbound-assert.log 2>&1
rc=$?
set -e
echo "exit code: $rc" | tee -a logs/kbound-assert.log
cat logs/kbound-assert.log
