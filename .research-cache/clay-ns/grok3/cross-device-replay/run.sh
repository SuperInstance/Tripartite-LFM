#!/usr/bin/env bash
# Cross-device replay. Bridge gate first. Pre-registration already hashed.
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
echo "== build cpu oracle"
gcc -O2 -std=c11 -o "$BUILD/cpu_oracle" "$DIR/cpu_oracle.c" > "$LOG/cpu-build.log" 2>&1 || {
  echo "CPU BUILD FAILED"; cat "$LOG/cpu-build.log"; exit 4;
}
echo "== build gpu replay"
"$NVCC" -arch=sm_89 -O2 -o "$BUILD/life_arith" "$DIR/life_arith.cu" > "$LOG/gpu-build.log" 2>&1 || {
  echo "GPU BUILD FAILED"; cat "$LOG/gpu-build.log"; exit 4;
}

echo "== rust oracle / anchor"
"$DIR/rust-oracle/target/release/life-arith-oracle" "$OUT" | tee "$LOG/rust-oracle.txt"
sha256sum "$OUT/life-chain.bin" | tee "$LOG/chain-sha.txt"
RECORDED=6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48
GOT=$(sha256sum "$OUT/life-chain.bin" | awk '{print $1}')
ROOT=$(awk '/^chain-root /{print $2}' "$OUT/anchor.txt")
if [ "$ROOT" != "a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e" ] || [ "$GOT" != "$RECORDED" ]; then
  echo "K-ANCHOR FIRES root=$ROOT sha=$GOT"
  exit 5
fi
echo "K-ANCHOR holds"

echo "== cpu oracle"
"$BUILD/cpu_oracle" "$OUT" | tee "$LOG/cpu-oracle.txt"

echo "== gpu replay under lock"
flock "$LOCK" -c "timeout 300 $BUILD/life_arith $OUT" | tee "$LOG/gpu.txt"

echo "== compare"
python3 "$DIR/compare.py" "$OUT" | tee "$LOG/compare.txt"
