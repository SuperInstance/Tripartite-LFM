#!/usr/bin/env bash
# compile_offline.sh -- offline compile verification for the gpu-mma-roofline lane.
#
# Runs with NO GPU present: nvcc -arch=sm_89 -cubin and the final link need
# only the toolkit, not a device. This is the [measured] half of the work
# while the WSL2<->Windows GPU bridge is down.
#
# Usage: bash compile_offline.sh
set -u

DIR="$(cd "$(dirname "$0")" && pwd)"
NVCC="${NVCC:-/usr/local/cuda/bin/nvcc}"
CC="${CC:-gcc}"
BUILD="$DIR/build"
mkdir -p "$BUILD"
fail=0

echo "== nvcc: $("$NVCC" --version | tail -1)"
echo "== cc:   $("$CC" --version | head -1)"

for k in roofline_int roofline_float determinism_int determinism_float; do
  if "$NVCC" -arch=sm_89 -cubin -o "$BUILD/$k.sm89.cubin" -I"$DIR" "$DIR/$k.cu" \
      > "$BUILD/$k.compile.log" 2>&1; then
    echo "COMPILE OK   $k.cu -> build/$k.sm89.cubin ($(stat -c%s "$BUILD/$k.sm89.cubin") bytes)"
  else
    echo "COMPILE FAIL $k.cu"
    sed -n '1,20p' "$BUILD/$k.compile.log"
    fail=1
    continue
  fi
  if "$NVCC" -arch=sm_89 -ptx -o "$BUILD/$k.ptx" -I"$DIR" "$DIR/$k.cu" \
      > "$BUILD/$k.ptx.log" 2>&1; then
    mma=$(grep -o 'mma\.sync[a-z0-9._]*' "$BUILD/$k.ptx" | sort | uniq -c | tr '\n' ';')
    echo "PTX OK       $k  mma instructions: ${mma:-none}"
  else
    echo "PTX FAIL     $k"
    sed -n '1,20p' "$BUILD/$k.ptx.log"
    fail=1
  fi

  if "$NVCC" -arch=sm_89 -o "$BUILD/$k" -I"$DIR" "$DIR/$k.cu" > "$BUILD/$k.link.log" 2>&1; then
    echo "LINK OK      $k -> build/$k"
  else
    echo "LINK FAIL    $k"
    sed -n '1,20p' "$BUILD/$k.link.log"
    fail=1
  fi
done

if "$CC" -O2 -std=c11 -Wall -o "$BUILD/cpu_oracle" "$DIR/cpu_oracle.c" -lm \
    > "$BUILD/oracle.compile.log" 2>&1; then
  echo "COMPILE OK   cpu_oracle.c -> build/cpu_oracle"
else
  echo "COMPILE FAIL cpu_oracle.c"
  sed -n '1,20p' "$BUILD/oracle.compile.log"
  fail=1
fi

for p in analyze.py check_determinism.py; do
  if python3 -c "import ast,sys; ast.parse(open(sys.argv[1]).read())" "$DIR/$p"; then
    echo "PARSE OK     $p"
  else
    echo "PARSE FAIL   $p"
    fail=1
  fi
done

if [ "$fail" -eq 0 ]; then
  echo "ALL OFFLINE COMPILE CHECKS PASSED (no device required)"
else
  echo "OFFLINE COMPILE CHECKS FAILED"
fi
exit "$fail"
