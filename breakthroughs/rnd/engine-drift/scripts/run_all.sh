#!/usr/bin/env bash
# run_all.sh — the P2-A stage 1 pipeline, in the declared order (PROTOCOL.md §6).
# Deterministic and re-runnable: same inputs -> same outputs (the sampler is
# run twice and the two streams must be byte-identical, D1).
#
# Usage: bash scripts/run_all.sh
set -euo pipefail
cd "$(dirname "$0")/.."

BVH="${BVH:-../bvh-canon/fixtures/accad_swagger.bvh}"
FRAMES=640
FRAME_TIME=0.008333
EXPECTED_BVH_SHA=a6d71b2bb754a5dce869dd1e47b2eb370afa135a4ed6a2b2e671603781027cf0

mkdir -p reports/bridge logs

# 0. verify the corpus fixture against bvh-canon's recorded sha256
got=$(sha256sum "$BVH" | awk '{print $1}')
if [ "$got" != "$EXPECTED_BVH_SHA" ]; then
  echo "run_all: ERROR: BVH sha256 mismatch ($got)" >&2
  exit 1
fi
echo "[0/7] fixture sha256 verified"

# 1. build the workspace (bevy sub-crates + gltf + estate, by version)
cargo build --workspace
echo "[1/7] workspace built"

# 2. Blender bridge: BVH -> glTF + characterization (numpy bootstrap: the
#    5.0.1 exporter imports numpy; Blender sanitizes PYTHONPATH, so the
#    scope-local pydeps dir is injected via sys.path)
DEPS="$PWD/.scratch/pydeps"
if ! PYTHONPATH="$DEPS" python3 -c 'import numpy' 2>/dev/null; then
  echo "[2/7] installing numpy into $DEPS (scope-local, pip --target)"
  mkdir -p "$DEPS"
  python3 -m pip install --quiet --target "$DEPS" numpy
fi
blender --background \
  --python-expr "import sys; sys.path.insert(0, '$DEPS')" \
  --python scripts/blender_bridge.py -- "$BVH" reports/bridge
echo "[2/7] bridge exported reports/bridge/clip.glb"

# 3. calibration (BEFORE any verdict; frozen constants)
python3 scripts/calibrate.py "$BVH" reports/bridge reports/convention-calibration.json "$FRAMES"
echo "[3/7] calibration frozen"

# 4. Bevy sampler, twice (D1 determinism)
./target/debug/bevy-sampler --in reports/bridge/clip.glb --out reports/bevy-stream-run1.json --frames "$FRAMES" --frame-time "$FRAME_TIME"
./target/debug/bevy-sampler --in reports/bridge/clip.glb --out reports/bevy-stream-run2.json --frames "$FRAMES" --frame-time "$FRAME_TIME"
ha=$(sha256sum reports/bevy-stream-run1.json | awk '{print $1}')
hb=$(sha256sum reports/bevy-stream-run2.json | awk '{print $1}')
if [ "$ha" != "$hb" ]; then
  echo "run_all: ERROR: D1 determinism violated ($ha != $hb)" >&2
  exit 1
fi
echo "[4/7] sampler ran twice; D1 byte-identical ($ha)"

# 5. measure (no verdict fields)
./target/debug/drift-harness measure \
  --bvh "$BVH" \
  --bevy-stream reports/bevy-stream-run1.json \
  --calibration reports/convention-calibration.json \
  --glb reports/bridge/clip.glb \
  --frames "$FRAMES" \
  --out reports/measurements.json
echo "[5/7] measured"

# 5b. per-window increment fingerprints as a JSON artifact (both readers)
./target/debug/drift-harness fingerprints \
  --bvh "$BVH" \
  --bevy-stream reports/bevy-stream-run1.json \
  --calibration reports/convention-calibration.json \
  --frames "$FRAMES" \
  --out reports/fingerprints.json
echo "[5b/7] fingerprints written"

# 6. declare the band (frozen before verdicts; anti-cycle rule)
./target/debug/drift-harness declare-band \
  --measurements reports/measurements.json \
  --out reports/band-declaration.json
echo "[6/7] band declared"

# 7. verdicts (primary + design-band + unbounded + h-sweeps + wide-sweep + adversarial)
./target/debug/drift-harness verdicts \
  --bvh "$BVH" \
  --bevy-stream reports/bevy-stream-run1.json \
  --calibration reports/convention-calibration.json \
  --glb reports/bridge/clip.glb \
  --band-decl reports/band-declaration.json \
  --frames "$FRAMES" \
  --out-dir reports \
  --stream-run-b reports/bevy-stream-run2.json
echo "[7/7] verdicts written"
echo "run_all: DONE — see reports/summary.json and SPIKE-RESULTS.md"
