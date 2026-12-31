#!/usr/bin/env python3
"""Covering-radius MAX-scan (small dimensions only), exact rationals.

Correct method: MAX over a fine grid of the distance to the nearest lattice
point. Step 1/4 over [-2,2]^dim. The 8-dimensional case is skipped (too slow);
E8's covering radius is checked separately by the crate's own test.
"""
from fractions import Fraction as F
from itertools import product
import math

axis = [F(k, 4) for k in range(-8, 9)]


def nearest_d_dist2(pt):
    n = len(pt)
    ints = [int(F(math.floor(p))) for p in pt]
    best = None
    for delta in product((-1, 0, 1), repeat=n):
        cand = [ints[i] + delta[i] for i in range(n)]
        if sum(cand) % 2 != 0:
            continue
        dd = sum((cand[i] - pt[i]) ** 2 for i in range(n))
        if best is None or dd < best:
            best = dd
    return best


def nearest_a_dist2(pt):
    dim = len(pt)
    ints = [int(F(math.floor(p))) for p in pt]
    best = None
    for delta in product((-2, -1, 0, 1, 2), repeat=dim):
        cand = [ints[i] + delta[i] for i in range(dim)]
        if sum(cand) != 0:
            continue
        dd = sum((cand[i] - pt[i]) ** 2 for i in range(dim))
        if best is None or dd < best:
            best = dd
    return best


print("Covering-radius MAX-scan (exact rational, step 1/4, box [-2,2]^dim)")
print("=" * 74)
for n in (2, 3, 4):
    worst = F(0)
    arg = None
    for pt in product(axis, repeat=n):
        d2 = nearest_d_dist2(pt)
        if d2 is not None and d2 > worst:
            worst, arg = d2, pt
    claimed = max(1.0, math.sqrt(n) / 2.0)
    r = math.sqrt(float(worst))
    print("  D_%d [measured] max distance^2 = %s -> radius %.6f at %s ; crate claims %.6f ; %s"
          % (n, worst, r, arg, claimed,
             "MATCH" if abs(r - claimed) < 1e-9 else
             ("crate claim LOOSER (larger = safe)" if r < claimed else "crate claim TIGHTER (UNSAFE)")))
print()
for n in (2, 3):
    worst = F(0)
    arg = None
    for pt in product(axis, repeat=n + 1):
        d2 = nearest_a_dist2(pt)
        if d2 is not None and d2 > worst:
            worst, arg = d2, pt
    claimed = math.sqrt(n / (n + 1.0))
    r = math.sqrt(float(worst))
    print("  A_%d [measured] max distance^2 = %s -> radius %.6f at %s ; crate claims %.6f ; %s"
          % (n, worst, r, arg, claimed,
             "MATCH" if abs(r - claimed) < 1e-9 else "MISMATCH"))
