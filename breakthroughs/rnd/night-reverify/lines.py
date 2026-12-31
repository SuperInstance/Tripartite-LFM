import json
d = json.load(open('/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/scan-hits.json'))
want = ['root-lattices', 'motion-replay-cert', 'rational-rotations', 'pythagorean-hodograph', 'phi-lattice', 'ternary-engine-q32']
for h in d['hits']:
    if h[4] in ('C1-accum-loop', 'C1-sum-plain') and any(w in h[0] for w in want):
        print(f"{h[0]} {h[2]}:{h[3]} [{h[4]}] {h[5][:130]}")
print('---PY---')
for h in d['hits']:
    if h[4].startswith('PY') and h[0] in ('adoption-gate-0.1.0', 'determinism-cert-0.1.0'):
        print(f"{h[0]} {h[2]}:{h[3]} [{h[4]}] {h[5][:130]}")
