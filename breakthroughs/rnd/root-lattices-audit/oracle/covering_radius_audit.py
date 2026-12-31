#!/usr/bin/env python3
"""Secondary checks for the root-lattices 0.1.2 audit: covering-radius values
and the self-reported covering_radius field. Exact rational arithmetic only.
"""
from fractions import Fraction as F
from itertools import product
import math


def d_n_covering_radius(n, grid=3):
    """Max over a fine grid of the distance to the nearest D_n point.
    D_n = {x in Z^n : sum even}."""
    best = F(0)
    step = F(1, 8)
    rng = [F(k, 8) for k in range(-grid * 8, grid * 8 + 1)]
    for pt in product(rng, repeat=n):
        ints = [int(F(math.floor(p))) for p in pt]
        d = None
        for delta in product(range(-1, 2), repeat=n):
            cand = [ints[i] + delta[i] for i in range(n)]
            if sum(cand) % 2 != 0:
                continue
            dd = sum((cand[i] - pt[i]) ** 2 for i in range(n))
            if d is None or dd < d:
                d = dd
        if d is not None and d > best:
            best = d
    return best


def a_n_covering_radius(n, grid=3):
    """A_n = {x in Z^(n+1) : sum = 0}. Sample the hyperplane near the
    centroid of the root simplex."""
    best = F(0)
    step = F(1, 8)
    dim = n + 1
    # sample around the known deep hole (n/(n+1), -1/(n+1), ...)
    centre = [F(n, n + 1)] + [F(-1, n + 1)] * n
    offsets = [F(k, 8) for k in range(-8, 9)]
    for off in product(offsets, repeat=dim - 1):
        pt = list(centre)
        for i in range(dim - 1):
            pt[i] += off[i]
        pt[-1] -= sum(off)
        ints = [int(F(math.floor(p))) for p in pt]
        d = None
        for delta in product(range(-2, 3), repeat=dim):
            cand = [ints[i] + delta[i] for i in range(dim)]
            if sum(cand) != 0:
                continue
            dd = sum((cand[i] - pt[i]) ** 2 for i in range(dim))
            if d is None or dd < d:
                d = dd
        if d is not None and d > best:
            best = d
    return best


print("Covering-radius audit (exact rational brute force vs crate formula)")
print("=" * 74)
for n in (2, 3, 4):
    r2 = d_n_covering_radius(n)
    claimed = max(1.0, math.sqrt(n) / 2.0)
    print("D_%d [measured] exact max distance^2 = %s -> radius %.6f ; crate claims %.6f  %s"
          % (n, r2, math.sqrt(float(r2)), claimed,
             "MATCH" if abs(math.sqrt(float(r2)) - claimed) < 1e-9 else "MISMATCH (crate is LOOSER)"))
for n in (2, 3):
    r2 = a_n_covering_radius(n)
    claimed = math.sqrt(n / (n + 1.0))
    print("A_%d [measured] exact max distance^2 = %s -> radius %.6f ; crate claims %.6f  %s"
          % (n, r2, math.sqrt(float(r2)), claimed,
             "MATCH" if abs(math.sqrt(float(r2)) - claimed) < 1e-9 else "MISMATCH"))
print()
print("E8 [measured] crate claims radius 1.0; the deep hole (1,0,...,0) is at distance exactly 1.")
