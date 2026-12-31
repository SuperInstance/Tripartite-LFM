# SuperInstance Ternary Wavelet

Multi-scale **ternary Haar wavelet decomposition** for balanced-ternary signal processing. Decomposes {-1, 0, +1} signals across power-of-3 scales using ternary majority voting as the coarse projection, with exact conservation-law guarantees and compact "bottle" serialization.

## Why It Matters

Classical wavelet theory operates on real-valued or binary signals. Ternary computation — where every value is in {-1, 0, +1} — has no standard multi-resolution analysis. This crate provides one: a Haar-like scheme where the scaling function is **ternary majority vote** and the wavelet function is the residual detail. At each level, three trits collapse into one coarse trit plus three detail residuals, and the sum is exactly conserved.

This matters because ternary signal streams arise naturally in sign-based neural networks, ternary agent fleets, and balanced-ternary sensor pipelines. Without multi-scale analysis, every comparison is flat — you cannot ask "are these two streams similar at coarse scale but different in fine detail?" The ternary wavelet answers that.

## How It Works

### Decomposition

Given a signal of length *N*, pad to the next power of 3: *3^d*. At each level, group trits into triples and compute:

$$\gamma_i = \text{majority}(t_{3i}, t_{3i+1}, t_{3i+2})$$
$$\delta_{3i+j} = t_{3i+j} - \gamma_i, \quad j \in \{0,1,2\}$$

The coarse signal $\vec{\gamma}$ becomes input to the next level. The detail $\vec{\delta}$ captures local deviations (range $[-2, 2]$).

### Conservation Law

At every level, the total charge is exactly preserved:

$$3 \sum_i \gamma_i + \sum_j \delta_j = \sum_k t_k$$

The `conservation_audit` function verifies this invariant and returns a `ConservationProof` with per-level checksums.

### Fidelity-Controlled Reconstruction

Reconstruction walks from coarsest to finest. A `Fidelity { p, q }` parameter controls which detail bands survive:

- `Fidelity::full(n)` — all detail retained → perfect reconstruction
- `Fidelity { p: 1, q: 3 }` — keep only coarsest detail → lossy, preserves only global structure

This enables progressive signal comparison: `compare_at_scale(wa, wb, level)` returns the ternary sign of the difference at a chosen scale.

### Complexity

| Operation | Time | Space |
|-----------|------|-------|
| `decompose` | O(N) | O(N) |
| `recompose` | O(N) | O(N) |
| `conservation_audit` | O(N) | O(1) extra |
| `compare_at_scale` | O(N/3^L) | O(1) |
| `to_bottle` / `from_bottle` | O(N) | O(N) |

### Bottle Serialization

Trits are packed at 2 bits/trit (4 trits per byte). Detail values (range $[-2,2]$) are stored as single bytes with a +2 bias offset. Lengths use LEB128 varint encoding. The format is self-describing and forward-compatible.

## Quick Start

```rust
use superinstance_ternary_wavelet::{decompose, recompose, conservation_audit, Fidelity};

let signal: Vec<i8> = vec![1, -1, 0, 0, 1, -1, -1, 0, 1, 1, 1, 1, -1, -1, 0, 0, 0, 1,
                           1, 0, -1, -1, 1, 0, 0, -1, -1];

let wavelet = decompose(&signal, 0); // 0 = auto-depth → 3 levels for N=27
assert!(conservation_audit(&wavelet).is_ok());

let reconstructed = recompose(&wavelet, Fidelity::full(3));
assert_eq!(reconstructed, signal);

let lossy = recompose(&wavelet, Fidelity { p: 1, q: 3 }); // coarse only
```

## API

| Function | Description |
|----------|-------------|
| `decompose(&[i8], depth) → TernaryWavelet` | Full multi-scale decomposition |
| `recompose(&TernaryWavelet, Fidelity) → Vec<i8>` | Fidelity-controlled reconstruction |
| `conservation_audit(&TernaryWavelet) → Result<ConservationProof, Violation>` | Verify γ+δ invariant |
| `compare_at_scale(&a, &b, level) → Result<Trit, CompareError>` | Ternary comparison at scale L |
| `to_bottle(&TernaryWavelet) → Vec<u8>` | Compact binary serialization |
| `from_bottle(&[u8]) → Result<TernaryWavelet, BottleError>` | Deserialize bottle format |

**Core types:** `Trit` (enum: Neg/Zero/Pos), `WaveletLevel` (coarse + detail + conservation), `TernaryWavelet` (levels + residual), `Fidelity` (p/q retention control).

## Architecture Notes

The wavelet implements the **γ + η = C conservation link** central to the ternary ecosystem:

- **γ (gamma)**: the coarse majority-vote signal — structural skeleton
- **η (eta)**: the detail residuals — local perturbation information
- **C**: the conservation constant — total charge, invariant across all levels

At each level: $3\gamma + \eta = C$, where $C = \sum t_i$ is the input sum. This is not an approximation — it is exact integer arithmetic. The conservation proof chains across levels: the coarse output of level $L$ becomes the input to level $L+1$, and each transition preserves the invariant.

## References

- Haar, A. (1910). *Zur Theorie der orthogonalen Funktionensysteme*. Mathematische Annalen.
- Mallat, S. (1989). *A Theory for Multiresolution Signal Decomposition*. IEEE TPAMI.
- Brusentsov, N.P. (1958). *Ternary Computers*. Moscow State University — the Setun system.
- Knuth, D. (1981). *The Art of Computer Programming, Vol. 2* — balanced ternary notation (§4.1).

## License: MIT
