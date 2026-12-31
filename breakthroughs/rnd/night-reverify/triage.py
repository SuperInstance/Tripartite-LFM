#!/usr/bin/env python3
import os, re, json
from collections import Counter, defaultdict

BASE = "/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify"
data = json.load(open(os.path.join(BASE, "scan-hits.json")))
hits = data["hits"]

print("=== CRATE-LEVEL f64+exact/certif FLAGS ===")
for c, why in data["crate_level_flags"]:
    print(" ", c)

# per-crate distribution of key classes
byc = defaultdict(Counter)
for crate, ver, f, ln, cls, txt in hits:
    byc[crate][cls] += 1

print()
print("=== PER-CRATE (classes of interest) ===")
KEY = ["C1-sum-turbofish", "C2-float-equality", "C5-product", "C1-mod2", "PY-sum", "PY-mod2", "PY-exact-equality", "C4-intwire"]
for crate in sorted(byc):
    row = {k: byc[crate][k] for k in KEY if byc[crate][k]}
    if row:
        print(f"{crate}: {row}")

# refined subsets
def grep_lines(pred, label):
    sel = [h for h in hits if pred(h)]
    print(f"\n=== {label} ({len(sel)}) ===")
    for crate, ver, f, ln, cls, txt in sel:
        print(f"{crate} {f}:{ln} [{cls}] {txt}")
    return sel

# 1. all sum-turbofish
grep_lines(lambda h: h[4] == "C1-sum-turbofish", "C1 sum-turbofish")
# 2. all float-equality
grep_lines(lambda h: h[4] == "C2-float-equality", "C2 float-equality")
# 3. all products
grep_lines(lambda h: h[4] == "C5-product", "C5 products")
# 4. mod2
grep_lines(lambda h: h[4] == "C1-mod2", "C1 mod2")
# 5. explicit .round() as int casts
grep_lines(lambda h: h[4] == "C1-float2int-cast" and re.search(r"\.(round|floor|ceil|trunc)\(\)\s*as\s", h[5]), "C1 explicit float->int round-cast")
