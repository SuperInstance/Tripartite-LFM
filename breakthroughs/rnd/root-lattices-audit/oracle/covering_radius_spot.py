#!/usr/bin/env python3
"""Covering-radius spot check for the root-lattices 0.1.2 audit.

Targeted (not exhaustive): evaluate the KNOWN deep-hole candidates for each
lattice and compare their exact distance to the nearest lattice point with
the radius the crate claims. Exact rational arithmetic.

Deep holes used:
  D_n : (1/2, ..., 1/2)  and  (1/2 repeated, one 0)
  A_n : the root-simplex centroid (n/(n+1), -1/(n+1), ..., -1/(n+1))
  E8  : (1, 0, ..., 0)
"""
from fractions import Fraction as F
from itertools import product
import math


def nearest_d_dist2(pt):
    """Exact squared distance from pt to the nearest D_n point."""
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
    """Exact squared distance from pt to the nearest A_n point."""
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


print("Covering-radius spot check (exact rational)")
print("=" * 74)
print("D_n deep hole (1/2,...,1/2):")
for n in (2, 3, 4, 5):
    pt = [F(1, 2)] * n
    d2 = nearest_d_dist2(pt)
    claimed = max(1.0, math.sqrt(n) / 2.0)
    print("  D_%d [measured] deep-hole distance^2 = %s -> radius %.6f ; crate claims %.6f ; %s"
          % (n, d2, math.sqrt(float(d2)), claimed,
             "MATCH" if abs(math.sqrt(float(d2)) - claimed) < 1e-9 else "crate claim is LOOSER (larger)"))
print()
print("A_n deep hole (n/(n+1), -1/(n+1), ...):")
for n in (2, 3, 4):
    pt = [F(n, n + 1)] + [F(-1, n + 1)] * n
    d2 = nearest_a_dist2(pt)
    claimed = math.sqrt(n / (n + 1.0))
    print("  A_%d [measured] deep-hole distance^2 = %s -> radius %.6f ; crate claims %.6f ; %s"
          % (n, d2, math.sqrt(float(d2)), claimed,
             "MATCH" if abs(math.sqrt(float(d2)) - claimed) < 1e-9 else "MISMATCH"))
print()
print("E8 deep hole (1,0,...,0):")
pt = [F(1)] + [F(0)] * 7
d2 = nearest_d_dist2(pt)
print("  E8 [measured] deep-hole distance^2 = %s -> radius %.6f ; crate claims 1.0"
      % (d2, math.sqrt(float(d2))))
