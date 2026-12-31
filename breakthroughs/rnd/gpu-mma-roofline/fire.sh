#!/usr/bin/env bash
# fire.sh -- one-shot fire script for the gpu-mma-roofline lane (E1..E4).
#
# Gate order (pre-registered):
#   1. BRIDGE CHECK: cuInit must return 0 AND cuDeviceGetCount must be > 0.
#      If not, this script prints BRIDGE DOWN and exits 3 WITHOUT touching
#      the device. Recovery is host side: wsl --shutdown, then reopen.
#   2. BUILD: nvcc -arch=sm_89 for all four programs plus the CPU oracle.
#   3. CLOCKS: nvidia-smi before and after.
#   4. RUN: E1, E2, E3, E4 under an exclusive flock on the GPU lock.
#   5. VERDICT: analyze.py (E1/E2) and check_determinism.py (E3/E4).
#
# Usage: bash fire.sh
set -u

DIR="$(cd "$(dirname "$0")" && pwd)"
LOGS="$DIR/logs"
BUILD="$DIR/build"
NVCC="${NVCC:-/usr/local/cuda/bin/nvcc}"
NVIDIA_SMI="${NVIDIA_SMI:-/usr/lib/wsl/lib/nvidia-smi}"
GPU_LOCK="${GPU_LOCK:-/home/proart/projects/tripartite-lfm/.research-cache/z3-sm89/.gpu.lock}"
RUN_TIMEOUT="${RUN_TIMEOUT:-900}"
mkdir -p "$LOGS" "$BUILD"

# ---------------------------------------------------------------- 1. gate
BRIDGE=$(python3 - <<'PY'
import ctypes
try:
    lib = ctypes.CDLL("libcuda.so.1")
except OSError as exc:
    print("BRIDGE DOWN (libcuda.so.1 unavailable: %s)" % exc)
    raise SystemExit(0)
rc = lib.cuInit(0)
n = ctypes.c_int()
lib.cuDeviceGetCount(ctypes.byref(n))
if rc != 0 or n.value < 1:
    print("BRIDGE DOWN (cuInit=%d devices=%d)" % (rc, n.value))
else:
    print("BRIDGE UP (cuInit=0 devices=%d)" % n.value)
PY
)
echo "$BRIDGE"
case "$BRIDGE" in
  "BRIDGE UP"*) ;;
  *)
    echo ""
    echo "================================================================"
    echo "BRIDGE DOWN -- nothing was run. No device number was taken."
    echo "Recovery is HOST SIDE: in Windows PowerShell run"
    echo "    wsl --shutdown"
    echo "then reopen this WSL distribution and re-run: bash fire.sh"
    echo "================================================================"
    exit 3
    ;;
esac

# --------------------------------------------------------------- 2. build
bash "$DIR/compile_offline.sh" || { echo "BUILD FAILED"; exit 4; }

# -------------------------------------------------------------- 3. clocks
if [ -x "$NVIDIA_SMI" ]; then
  "$NVIDIA_SMI" --query-gpu=name,clocks.sm,clocks.mem,temperature.gpu,power.draw,utilization.gpu \
      --format=csv > "$LOGS/clocks-before.log" 2>&1 || true
else
  echo "nvidia-smi not found at $NVIDIA_SMI" > "$LOGS/clocks-before.log"
fi

# ----------------------------------------------------------------- 4. run
LOCKDIR="$(dirname "$GPU_LOCK")"
mkdir -p "$LOCKDIR" 2>/dev/null || true
touch "$GPU_LOCK" 2>/dev/null || true

run_locked() {
  local label="$1"; shift
  echo "-- running $label"
  if command -v flock > /dev/null 2>&1; then
    timeout "$RUN_TIMEOUT" flock "$GPU_LOCK" -c "$*"
  else
    timeout "$RUN_TIMEOUT" bash -c "$*"
  fi
}

run_locked E1 "$BUILD/roofline_int | tee $LOGS/E1.csv"
run_locked E2 "$BUILD/roofline_float | tee $LOGS/E2.csv"
run_locked E3 "$BUILD/determinism_int | tee $LOGS/E3.txt"
run_locked E4 "$BUILD/determinism_float | tee $LOGS/E4.txt"
"$BUILD/cpu_oracle" > "$LOGS/oracle.txt" 2>&1 || true

if [ -x "$NVIDIA_SMI" ]; then
  "$NVIDIA_SMI" --query-gpu=name,clocks.sm,clocks.mem,temperature.gpu,power.draw,utilization.gpu \
      --format=csv > "$LOGS/clocks-after.log" 2>&1 || true
fi

# -------------------------------------------------------------- 5. verdict
{
  echo "=== analyze.py (E1/E2) ==="
  python3 "$DIR/analyze.py" --e1 "$LOGS/E1.csv" --e2 "$LOGS/E2.csv"
  echo ""
  echo "=== check_determinism.py (E3/E4) ==="
  python3 "$DIR/check_determinism.py" --e3 "$LOGS/E3.txt" --e4 "$LOGS/E4.txt" \
      --oracle "$LOGS/oracle.txt"
} | tee "$LOGS/verdicts.txt"

echo ""
echo "Logs in $LOGS. Verdicts in $LOGS/verdicts.txt."
