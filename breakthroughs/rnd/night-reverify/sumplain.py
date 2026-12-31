import json
d = json.load(open('/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/scan-hits.json'))
reviewed = {'root-lattices','phi-lattice','motion-replay-cert','rational-rotations','pythagorean-hodograph','ternary-engine-q32'}
for h in d['hits']:
    if h[4] == 'C1-sum-plain' and not any(w in h[0] for w in reviewed):
        print(f"{h[0]} {h[2]}:{h[3]} {h[5][:120]}")
