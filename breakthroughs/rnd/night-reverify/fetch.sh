#!/bin/bash
set -u
BASE=/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify
cd "$BASE/crates" || exit 1
cat > "$BASE/ledger.tsv" <<'EOF'
pose-band-cert 0.1.0
bvh-canon 0.1.0
ternary-engine-q32 0.2.0
plato-room-core 0.1.0
clipspan 0.1.1
cyclotomic-exact 0.1.1
phi-lattice 0.6.3
splat-lattice 0.2.1
udg-verifier 0.1.1
honest-core 0.1.2
chess-core 0.1.0
matrix-sim 0.1.1
motion-replay-cert 0.1.0
csfl-sync 0.1.3
deadband-link 0.1.4
claim-surface 0.1.6
lexer-conformance-corpus 0.1.0
lean-trust-scan 0.1.6
verdict-log 0.1.4
lean-export-index 0.1.6
lean-export-shard 0.1.3
rational-rotations 0.1.2
manski-bounds 0.1.3
pythagorean-hodograph 0.2.2
sensitivity-uq 0.1.2
synthetic-tabular 0.1.2
root-lattices 0.1.3
factor-graph-core 0.1.2
partial-identification-lp 0.1.2
eisenstein 0.4.3
aabb-collision 0.2.1
account-model 0.2.2
ackermann_function 0.2.2
spreadsheet-engine 0.2.1
bare-lattice 0.2.3
constraint-schedule 0.2.2
deterministic-transcendental 0.1.2
constraint-theory-core 0.3.3
camel-exact 0.1.2
camel-guard 0.1.0
camel-codec 0.1.1
camel-cam-core 0.1.2
weight-journal 0.1.2
camel 0.1.3
continued-fractions 0.1.1
manifest-audit-verifier 0.1.1
weight-audit-kit 0.1.0
weight-lattice 0.1.1
determinism-harness 0.1.1
tensor-region-merge 0.1.1
verdict-weight 0.1.1
fidelity-cert 0.1.1
interval-core 0.1.2
exact-units 0.1.2
plato-demo 0.1.1
packaging-hygiene-lint 0.1.3
EOF
ok=0; fail=0
while read -r name ver; do
  dir="${name}-${ver}"
  if [ -d "$dir" ]; then ok=$((ok+1)); continue; fi
  url="https://static.crates.io/crates/${name}/${name}-${ver}.crate"
  if curl -sfL --retry 2 --max-time 60 "$url" -o "/tmp/${dir}.crate"; then
    if tar xzf "/tmp/${dir}.crate" -C . 2>/dev/null; then
      rm -f "/tmp/${dir}.crate"; ok=$((ok+1))
    else
      echo "EXTRACT-FAIL $name $ver"; fail=$((fail+1))
    fi
  else
    echo "DOWNLOAD-FAIL $name $ver"; fail=$((fail+1))
  fi
done < "$BASE/ledger.tsv"
echo "extracted=$ok failed=$fail"
ls -d */ | wc -l
