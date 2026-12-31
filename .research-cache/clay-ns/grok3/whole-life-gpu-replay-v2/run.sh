#!/usr/bin/env bash
# Whole-life GPU replay v2. Pre-registration already hashed. GPU under flock.
set -u
DIR="$(cd "$(dirname "$0")" && pwd)"
OUT="$DIR/oracle"
BUILD="$DIR/build"
LOG="$DIR/logs"
NVCC="${NVCC:-/usr/local/cuda/bin/nvcc}"
LOCK="${GPU_LOCK:-/home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock}"
mkdir -p "$OUT" "$BUILD" "$LOG"
export TMPDIR=/home/proart/tmp
export CARGO_NET_OFFLINE=true
unset CARGO_TARGET_DIR

# Refuse to run if the frozen pre-registration hash moved.
WANT=e44faff13494a92889422c30261722e4cbc1efe8a73df964fdf60c78f8f8a177
GOT=$(sha256sum "$DIR/PRE-REGISTRATION.md" | awk '{print $1}')
if [ "$GOT" != "$WANT" ]; then
  echo "PRE-REGISTRATION HASH MOVED got=$GOT want=$WANT"
  exit 2
fi
echo "pre-registration $GOT"

BRIDGE=$(python3 - <<'PY'
import ctypes
lib = ctypes.CDLL("libcuda.so.1")
rc = lib.cuInit(0)
n = ctypes.c_int()
lib.cuDeviceGetCount(ctypes.byref(n))
print("cuInit", rc, "devices", n.value)
PY
)
echo "$BRIDGE" | tee "$LOG/bridge.txt"
case "$BRIDGE" in
  "cuInit 0 devices "[1-9]*) ;;
  *) echo "BRIDGE DOWN"; exit 3 ;;
esac

echo "== build rust oracle"
(cd "$DIR/rust-oracle" && cargo build --offline --release) > "$LOG/rust-build.log" 2>&1 || {
  echo "RUST BUILD FAILED"; tail -40 "$LOG/rust-build.log"; exit 4;
}
echo "== cpu crate anchor"
"$DIR/rust-oracle/target/release/dianoia-life-oracle-v2" "$OUT" > "$LOG/cpu-oracle.txt"
BANDIT_ROOT=$(awk '/^bandit-chain-root /{print $2}' "$LOG/cpu-oracle.txt")
GRID_ROOT=$(awk '/^grid-chain-root /{print $2}' "$LOG/cpu-oracle.txt")
BANDIT_SHA=$(sha256sum "$OUT/rust_bandit_chain.bin" | awk '{print $1}')
GRID_SHA=$(sha256sum "$OUT/rust_grid_chain.bin" | awk '{print $1}')
BANDIT_LEN=$(wc -c < "$OUT/rust_bandit_chain.bin")
GRID_LEN=$(wc -c < "$OUT/rust_grid_chain.bin")
BANDIT_BASE=$(awk '/^bandit-baseline /{print $2}' "$LOG/cpu-oracle.txt")
BANDIT_TRAINED=$(awk '/^bandit-trained /{print $2}' "$LOG/cpu-oracle.txt")
BANDIT_REF=$(awk '/^bandit-concept-referential /{print $2}' "$LOG/cpu-oracle.txt")
GRID_BASE=$(awk '/^grid-baseline /{print $2}' "$LOG/cpu-oracle.txt")
GRID_TRAINED=$(awk '/^grid-trained /{print $2}' "$LOG/cpu-oracle.txt")
GRID_REF=$(awk '/^grid-concept-referential /{print $2}' "$LOG/cpu-oracle.txt")
if [ "$BANDIT_ROOT" != "a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e" ] \
  || [ "$BANDIT_SHA" != "6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48" ] \
  || [ "$BANDIT_LEN" -ne 2445 ] \
  || [ "$BANDIT_BASE" != "-142" ] || [ "$BANDIT_TRAINED" != "230" ] \
  || [ "$BANDIT_REF" != "1240/1280" ] \
  || [ "$GRID_ROOT" != "e6eb34103b89dc9f4fb7b5360f33462fcc8a4eb58a385c24a76d6bdbff321e9b" ] \
  || [ "$GRID_SHA" != "7e02ddca366ad2e7ba01e4f891ed1d7bb75e991dd610ba34cf06d81b88bb15bb" ] \
  || [ "$GRID_LEN" -ne 2445 ] \
  || [ "$GRID_BASE" != "-55" ] || [ "$GRID_TRAINED" != "254" ] \
  || [ "$GRID_REF" != "74/153" ]; then
  echo "K-ANCHOR FIRES"
  echo "bandit root=$BANDIT_ROOT sha=$BANDIT_SHA len=$BANDIT_LEN base=$BANDIT_BASE trained=$BANDIT_TRAINED ref=$BANDIT_REF"
  echo "grid root=$GRID_ROOT sha=$GRID_SHA len=$GRID_LEN base=$GRID_BASE trained=$GRID_TRAINED ref=$GRID_REF"
  exit 5
fi
echo "K-ANCHOR holds"

echo "== build cpu oracle"
gcc -O2 -std=c11 -o "$BUILD/cpu_life" "$DIR/cpu_life.c" > "$LOG/cpu-build.log" 2>&1 || {
  echo "CPU BUILD FAILED"; cat "$LOG/cpu-build.log"; exit 4;
}
"$BUILD/cpu_life" "$OUT" > "$LOG/cpu-c.txt"
if ! cmp -s "$OUT/cpu_bandit_chain.bin" "$OUT/rust_bandit_chain.bin" \
  || ! cmp -s "$OUT/cpu_grid_chain.bin" "$OUT/rust_grid_chain.bin"; then
  echo "INSTRUMENT FAILURE C host disagrees with crate; GPU not launched"
  exit 8
fi
echo "C host matches crate chains"

echo "== rebuild gpu kernel"
"$NVCC" -arch=sm_89 -O2 -I "$DIR" -o "$BUILD/gpu_life" "$DIR/gpu_life.cu" > "$LOG/gpu-build.log" 2>&1 || {
  echo "GPU BUILD FAILED"; cat "$LOG/gpu-build.log"; exit 4;
}

echo "== gpu lives under lock"
flock "$LOCK" -c "timeout 900 $BUILD/gpu_life $OUT" | tee "$LOG/gpu.txt"
GPU_RC=${PIPESTATUS[0]}
echo "gpu-exit $GPU_RC" | tee -a "$LOG/gpu.txt"
if [ "$GPU_RC" -ne 0 ]; then
  echo "GPU RUN FAILED rc=$GPU_RC"
  exit 7
fi

echo "== compare"
python3 "$DIR/compare.py" "$OUT" | tee "$LOG/compare.txt"
