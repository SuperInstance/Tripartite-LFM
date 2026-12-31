import json
d = json.load(open('/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/scan-hits.json'))
for h in d['hits']:
    if h[4] == 'C1-accum-loop' and h[0] in ('claim-surface-0.1.6','lean-trust-scan-0.1.6','lean-export-index-0.1.6','lean-export-shard-0.1.3'):
        print(f"{h[0]} {h[2]}:{h[3]} {h[5][:110]}")
