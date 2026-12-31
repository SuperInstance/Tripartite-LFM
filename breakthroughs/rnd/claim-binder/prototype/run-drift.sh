#!/bin/bash
# claim-binder handle: re-derive the REAL engine-drift verdicts from frozen inputs.
# No Blender/Bevy rebuild: the Bevy stream is already sampled into reports/.
set -u
WS=/home/proart/projects/tripartite-lfm
ED="$WS/breakthroughs/rnd/engine-drift"
OUT="$WS/.scratch/claim-binder/repro/drift-reverify"
mkdir -p "$OUT"
cd "$ED"
cargo run --release --quiet -p drift-harness -- verdicts \
  --bvh ../bvh-canon/fixtures/accad_swagger.bvh \
  --bevy-stream reports/bevy-stream-run1.json \
  --calibration reports/convention-calibration.json \
  --glb reports/bridge/clip.glb \
  --band-decl reports/band-declaration.json \
  --out-dir "$OUT" --frames 640 >&2
echo "drift_cargo_exit:$?" >&2
python3 - "$OUT" << 'PYEOF'
import json,sys,os
out=sys.argv[1]
def g(f): return json.load(open(os.path.join(out,f)))
p=g('verdict-primary.json'); u=g('verdict-unbounded.json'); d=g('verdict-design-band.json')
c2=[o for o in p['offsets'] if o['clock']==2][0]
print(f"primary verdict={p['verdict']} claim={p['claim']} band={p['band']} max_abs={p['max_abs_deviation']} clock2_lo={c2['lo']} clock2_hi={c2['hi']} provenance={p['readers'][0]['provenance']}")
print(f"unbounded verdict={u['verdict']}")
print(f"design verdict={d['verdict']}")
PYEOF
