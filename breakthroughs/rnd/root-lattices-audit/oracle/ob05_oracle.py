#!/usr/bin/env python3
"""Independent exact-arithmetic oracle for the ob-05 root-lattices audit.

Uses fractions.Fraction only; it never calls the crate. Independent of the
Rust repro by construction (different language, different lattice model
written from the mathematical definition, not from the crate source).
"""
from fractions import Fraction as F
from itertools import product


def d_n_contains_exact(fracs):
    """Exact membership in D_n = {x in Z^n : sum x even}."""
    for f in fracs:
        if f.denominator != 1:
            return False, "coordinate is not an integer"
    s = sum(int(f) for f in fracs)
    return s % 2 == 0, "exact integer sum = %d (parity %d)" % (s, s % 2)


def a_n_contains_exact(fracs):
    """Exact membership in A_n = {x in Z^(n+1) : sum x = 0}."""
    for f in fracs:
        if f.denominator != 1:
            return False, "coordinate is not an integer"
    s = sum(int(f) for f in fracs)
    return s == 0, "exact integer sum = %d" % s


def e8_contains_exact(fracs):
    """Exact membership in E8 = D8 union (D8 + (1/2,...,1/2))."""
    all_int = all(f.denominator == 1 for f in fracs)
    all_half = all((f - F(1, 2)).denominator == 1 for f in fracs)
    if all_int:
        return d_n_contains_exact(fracs)
    if all_half:
        m = [int(f - F(1, 2)) for f in fracs]
        s = sum(m)
        return s % 2 == 0, "exact half-integer part sum = %d (parity %d)" % (s, s % 2)
    return False, "point is neither all-integer nor all-half-integer"


def nearest_d_n(fracs, window=3):
    """Exact nearest D_n point (integer lattice, even sum) and its distance."""
    n = len(fracs)
    ints = [int(f) for f in fracs]
    best = None
    for delta in product(range(-window, window + 1), repeat=n):
        cand = [ints[i] + delta[i] for i in range(n)]
        if sum(cand) % 2 != 0:
            continue
        d2 = sum(F(cand[i] - fracs[i]) ** 2 for i in range(n))
        if best is None or d2 < best[1]:
            best = (cand, d2)
    return best


def nearest_a_n(fracs, window=3):
    """Exact nearest A_n point (integer, zero sum) and its distance."""
    n = len(fracs)
    ints = [int(f) for f in fracs]
    best = None
    for delta in product(range(-window, window + 1), repeat=n):
        cand = [ints[i] + delta[i] for i in range(n)]
        if sum(cand) != 0:
            continue
        d2 = sum(F(cand[i] - fracs[i]) ** 2 for i in range(n))
        if best is None or d2 < best[1]:
            best = (cand, d2)
    return best


def report(tag, lat, fracs, crate_says):
    if lat == "D":
        ok, why = d_n_contains_exact(fracs)
        near = nearest_d_n(fracs)
    elif lat == "A":
        ok, why = a_n_contains_exact(fracs)
        near = nearest_a_n(fracs)
    else:
        ok, why = e8_contains_exact(fracs)
        near = nearest_d_n(fracs)
    print(tag)
    print("  point (exact)      = %s" % [str(f) for f in fracs])
    print("  crate contains()   = %s" % crate_says)
    print("  exact membership   = %s   [%s]" % (ok, why))
    if near is not None:
        print("  nearest lattice pt = %s   exact distance^2 = %s   distance = %.17g"
              % (near[0], near[1], float(near[1]) ** 0.5))
    if crate_says and not ok:
        verdict = "FALSE ACCEPT (crate says member, exact says not)"
    elif crate_says == ok:
        verdict = "agrees"
    else:
        verdict = "false reject"
    print("  VERDICT            = %s" % verdict)
    print()
    return 1 if (crate_says and not ok) else 0


def main():
    print("ob-05 independent exact oracle (python fractions, outside the crate)")
    print("=" * 74)
    fails = 0

    near = F(1) + F(5, 10 ** 10)
    fails += report(
        "CASE A  documented 1e-9 tolerance band, D(4)",
        "D", [near, F(2), F(3), F(4)], True)

    big = F(2 ** 53)
    fails += report(
        "CASE B  D(2) parity loss at 2^53 (point exactly representable)",
        "D", [big, F(1)], True)

    fails += report(
        "CASE C  A(2) zero-sum cancellation at 2^53",
        "A", [big, F(1), -big], True)

    fails += report(
        "CASE D  E8 inherits the D8 parity loss at 2^53",
        "E", [big, F(1), F(0), F(0), F(0), F(0), F(0), F(0)], True)

    print("=" * 74)
    print("false accepts observed: %d" % fails)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
