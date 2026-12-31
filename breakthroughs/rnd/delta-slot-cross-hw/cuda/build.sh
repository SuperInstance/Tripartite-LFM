#!/usr/bin/env bash
# Build the CUDA half of spike P0.3 (delta-slot-cross-hw).
#
# Toolchain: the CUDA toolkit is installed at /usr/local/cuda on this box but
# its bin/ directory is NOT on PATH -- that is why the earlier z3-sm89 note
# recorded "no nvcc". Override with NVCC=/path/to/nvcc if it moves.
set -euo pipefail
cd "$(dirname "$0")"

NVCC="${NVCC:-/usr/local/cuda/bin/nvcc}"
ARCH="${ARCH:-sm_89}"

if [ ! -x "$NVCC" ]; then
  echo "nvcc not found at $NVCC (set NVCC=...)" >&2
  exit 1
fi

# SASS for sm_89 (this box's RTX 4050, Ada Lovelace) plus the PTX image so the
# module can be re-JITted by a future driver.
"$NVCC" -arch="$ARCH" -O2 \
  -gencode arch=compute_89,code=sm_89 \
  -gencode arch=compute_89,code=compute_89 \
  -o gpu_receipts delta_gpu.cu

echo "built cuda/gpu_receipts for $ARCH with $NVCC"
