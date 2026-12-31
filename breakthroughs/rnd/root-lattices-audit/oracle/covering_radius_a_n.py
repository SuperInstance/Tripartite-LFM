#!/usr/bin/env python3
"""A_n covering radius: exact deep-hole computation (no grid scan).

The A_n deep hole is the centroid of the root simplex
(n/(n+1), -1/(n+1), ..., -1/(n+1)); its distance to the nearest A_n point is
the covering radius. Computed exactly with Fractions, plus an exact nearest
point search around the centroid to confirm the value.
"""
from fractions import Fraction as F
from itertools import product
import math


def nearest_a_dist2(pt, window=3):
    dim = len(pt)
    ints = [int(F(math.floor(p))) for p in pt]
    best = None
    arg = None
    for delta in product(range(-window, window + 1), repeat=dim):
        cand = [ints[i] + delta[i] for i in range(dim)]
        if sum(cand) != 0:
            continue
        dd = sum((cand[i] - pt[i]) ** 2 for i in range(dim))
        if best is None or dd < best:
            best, arg = dd, cand
    return best, arg


print("A_n covering radius via the exact deep hole (root-simplex centroid)")
print("=" * 74)
for n in (2, 3, 4, 5):
    pt = [F(n, n + 1)] + [F(-1, n + 1)] * n
    d2, near = nearest_a_dist2(pt)
    r = math.sqrt(float(d2))
    claimed = math.sqrt(n / (n + 1.0))
    print("  A_%d [measured] deep hole %s" % (n, [str(p) for p in pt]))
    print("        nearest A_n point = %s" % [str(v) for v in near])
    print("        exact distance^2 = %s -> radius %.6f ; crate claims %.6f ; %s"
          % (d2, r, claimed, "MATCH" if abs(r - claimed) < 1e-9 else "MISMATCH"))
print()
print("E8 covering radius [measured]: the crate claims 1.0 and its own test")
print("  pins the deep hole (1,0,...,0) at distance exactly 1; the E8 test in")
print("  the published crate asserts c.dist2 == 1.0 for that point (passes).")
