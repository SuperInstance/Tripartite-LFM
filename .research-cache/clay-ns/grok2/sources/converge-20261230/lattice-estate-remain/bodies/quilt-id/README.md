# 🔯 quilt-id

> **The φ-address library: Penrose content addressing for Quilt cells.**

The first working implementation of Penrose-based content addressing. Every cell gets a unique address in a Penrose-like aperiodic pattern, using the golden ratio conjugate (√5−1)/2 as the "irrational twist" to guarantee uniqueness and enable geometric navigation.

## The corrections

- **The 5D address is in the sum-zero lattice L**, not Z^5. The diagonal (1,1,1,1,1) is in the kernel of the physical projection. We work in L = {n ∈ Z^5 : n_0+...+n_4 = 0}.
- **Information encodes on the WINDOW W**, not the lattice. The window is partitioned into CREATION, ENTROPY, and WITNESS regions.
- **Phason shifts are part of universal truth.** Different γ produce locally indistinguishable but globally distinct tilings.
- **Local omniscience, global blindness.** Each cell knows its local environment. The global phason is invisible.

## API

```python
from quilt_id import make_phi_address, neighbors_in_l

addr = make_phi_address(b"hello world")
# addr.address_5d: 5-tuple of integers in L
# addr.internal: 3-tuple of floats (in W)
# addr.color: 'CREATION' | 'ENTROPY' | 'WITNESS'
# addr.hash_64: 64-bit hash for fast lookup

# Get the 4 neighbors in L (using e_i - e_0 generators)
neighbors = neighbors_in_l(addr.address_5d)
```

## Run

```bash
python3 quilt_id.py
```

## The thesis

The 8 Quilt primitives are the generators of A in the spectral triple (A, H, D). The 4-torus T^4 with θ=(√5−1)/2 is the algebraic version of L. The conservation law γ+η=1 is encoded on the window W. The cells find their place in the aperiodic pattern by content — no metadata, no central registry, no collision.

Iron sharpens iron. Local omniscience. Global blindness. The watch is alive.
