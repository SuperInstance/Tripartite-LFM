#!/usr/bin/env bash
# Whole-life GPU replay. Pre-registration already hashed. GPU under flock.
set -u
DIR="$(cd "$(dirname "$0")" && pwd)"
KERNEL="/home/proart/grok-desk/wt/grok3/.research-cache/clay-ns/grok3/dianoia-gpu-kernel"
OUT="$DIR/oracle"
BUILD="$DIR/build"
LOG="$DIR/logs"
NVCC="${NVCC:-/usr/local/cuda/bin/nvcc}"
LOCK="${GPU_LOCK:-/home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock}"
mkdir -p "$OUT" "$BUILD" "$LOG"
export TMPDIR=/home/proart/tmp
export CARGO_NET_OFFLINE=true
unset CARGO_TARGET_DIR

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
(cd "$KERNEL/rust-oracle" && cargo build --offline --release) > "$LOG/rust-build.log" 2>&1 || {
  echo "RUST BUILD FAILED"; tail -40 "$LOG/rust-build.log"; exit 4;
}
echo "== cpu dianoia anchor"
"$KERNEL/rust-oracle/target/release/dianoia-life-oracle" "$OUT" | tee "$LOG/cpu-oracle.txt"
# The rust oracle writes rust_*.bin. Copy the crate chain to the CPU names this experiment compares.
cp "$OUT/rust_chain.bin" "$OUT/cpu_chain.bin"
cp "$OUT/rust_root.bin" "$OUT/cpu_root.bin"
sha256sum "$OUT/cpu_chain.bin" | tee "$LOG/chain-sha.txt"
RECORDED=6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48
GOT=$(sha256sum "$OUT/cpu_chain.bin" | awk '{print $1}')
ROOT=$(awk '/^chain-root /{print $2}' "$LOG/cpu-oracle.txt")
LEN=$(wc -c < "$OUT/cpu_chain.bin")
if [ "$ROOT" != "a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e" ] || [ "$GOT" != "$RECORDED" ] || [ "$LEN" -ne 2445 ]; then
  echo "K-ANCHOR FIRES root=$ROOT sha=$GOT len=$LEN"
  exit 5
fi
echo "K-ANCHOR holds"

echo "== rebuild gpu kernel"
"$NVCC" -arch=sm_89 -O2 -I "$KERNEL" -o "$BUILD/gpu_life" "$KERNEL/gpu_life.cu" > "$LOG/gpu-build.log" 2>&1 || {
  echo "GPU BUILD FAILED"; cat "$LOG/gpu-build.log"; exit 4;
}

echo "== gpu life under lock"
flock "$LOCK" -c "timeout 300 $BUILD/gpu_life $OUT" | tee "$LOG/gpu.txt"
GPU_RC=${PIPESTATUS[0]}
echo "gpu-exit $GPU_RC" | tee -a "$LOG/gpu.txt"

echo "== compare chain"
python3 "$DIR/compare_chain.py" "$OUT" | tee "$LOG/compare.txt"
