#!/usr/bin/env python3
"""band-journal spike - shared exact-arithmetic helpers (stdlib only).

Pre-registered value discipline (fixed before any measurement):
  * all dimension values are exact Fractions; no float ever enters a
    decision path (band tests, deltas, digests).
  * canonical serialization: sorted "key<TAB>decimal" lines, one per
    dimension, trailing newline; digest = SHA-256 of those bytes.
"""
import hashlib
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60

def frac_to_dec(fr: Fraction) -> str:
    """Exact terminating-decimal string. Raises if non-terminating
    (cannot happen for values derived from decimal literals / their sums)."""
    d = fr.denominator
    t = d
    while t % 2 == 0:
        t //= 2
    while t % 5 == 0:
        t //= 5
    if t != 1:
        raise ValueError(f"non-terminating fraction: {fr}")
    return str(Decimal(fr.numerator) / Decimal(fr.denominator))

def state_bytes(state: dict) -> bytes:
    """Canonical naive snapshot bytes for one revision state."""
    if not state:
        return b""
    lines = [f"{k}\t{frac_to_dec(v)}" for k, v in sorted(state.items())]
    return ("\n".join(lines) + "\n").encode()

def state_digest(state: dict) -> str:
    return hashlib.sha256(state_bytes(state)).hexdigest()
