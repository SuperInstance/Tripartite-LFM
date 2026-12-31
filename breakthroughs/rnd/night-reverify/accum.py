import json
from collections import Counter, defaultdict
d = json.load(open('/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/scan-hits.json'))
c = defaultdict(Counter)
for h in d['hits']:
    if h[4] == 'C1-accum-loop':
        c[h[0]][h[4]] += 1
for k, v in sorted(c.items()):
    print(k, v['C1-accum-loop'])
