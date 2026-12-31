#!/usr/bin/env bash
# Dianoia GPU life replay. Bridge gate first. Pre-registration already hashed.
# Host oracles must agree before any GPU number is taken.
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
echo "== rust oracle / anchor"
"$DIR/rust-oracle/target/release/dianoia-life-oracle" "$OUT" | tee "$LOG/rust-oracle.txt"
sha256sum "$OUT/rust_chain.bin" | tee "$LOG/chain-sha.txt"
RECORDED=6fe4c339a01d6495c1845796acb85f8f2f607b7741c966b7791fafeaeb33ef48
GOT=$(sha256sum "$OUT/rust_chain.bin" | awk '{print $1}')
ROOT=$(awk '/^chain-root /{print $2}' "$LOG/rust-oracle.txt")
if [ "$ROOT" != "a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e" ] || [ "$GOT" != "$RECORDED" ]; then
  echo "K-ANCHOR FIRES root=$ROOT sha=$GOT"
  exit 5
fi
echo "K-ANCHOR holds"

echo "== build cpu oracle"
gcc -O2 -std=c11 -o "$BUILD/cpu_life" "$DIR/cpu_life.c" > "$LOG/cpu-build.log" 2>&1 || {
  echo "CPU BUILD FAILED"; cat "$LOG/cpu-build.log"; exit 4;
}
echo "== cpu oracle"
"$BUILD/cpu_life" "$OUT" | tee "$LOG/cpu-oracle.txt"

python3 - "$OUT" <<'PY' | tee "$LOG/host-compare.txt"
import sys
from pathlib import Path
out = Path(sys.argv[1])
pairs = [
    ("chain", "rust_chain.bin", "cpu_chain.bin"),
    ("root", "rust_root.bin", "cpu_root.bin"),
    ("id-before", "rust_id_before.bin", "cpu_id_before.bin"),
    ("id-after", "rust_id_after.bin", "cpu_id_after.bin"),
]
ok = 0
for label, a, b in pairs:
    aa, bb = (out/a).read_bytes(), (out/b).read_bytes()
    same = aa == bb
    ok += int(same)
    print(f"rust-vs-cpu {label} {'EQUAL' if same else 'DIFF'} {sum(x==y for x,y in zip(aa,bb))}/{max(len(aa),len(bb))}")
print(f"host-oracle agreement {ok}/{len(pairs)}")
sys.exit(0 if ok == len(pairs) else 8)
PY
HOST=$?
if [ "$HOST" -ne 0 ]; then
  echo "INSTRUMENT FAILURE host oracles disagree; GPU not launched"
  exit 8
fi

echo "== build gpu kernel"
"$NVCC" -arch=sm_89 -O2 -o "$BUILD/gpu_life" "$DIR/gpu_life.cu" > "$LOG/gpu-build.log" 2>&1 || {
  echo "GPU BUILD FAILED"; cat "$LOG/gpu-build.log"; exit 4;
}

echo "== gpu life under lock"
flock "$LOCK" -c "timeout 300 $BUILD/gpu_life $OUT" | tee "$LOG/gpu.txt"

echo "== compare"
python3 "$DIR/compare.py" "$OUT" | tee "$LOG/compare.txt"
