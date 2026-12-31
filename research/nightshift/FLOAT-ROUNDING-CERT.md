# BUILD — float-rounding-cert (2026-12-31)

Lane: grok9. Status: **bounded prototype**. Nothing was published. Main
was not touched. The GPU E4 kernel was not re-launched: the house GPU
lock was held by other lanes.

Honest default: **claim A** (validity / reproducibility-per-FLOP).
Claim B is not the result.

## What was built

`.research-cache/rnd/float-rounding-cert/` — crate `float-rounding-cert`
0.1.0, `publish = false`, `#![forbid(unsafe_code)]`, MSRV 1.75 inherited
from `determinism-cert` 0.1.3.

Composes, by version, with zero third-party crates:

- `determinism-cert` 0.1.3
- `fidelity-cert` 0.1.2
- `interval-core` 0.1.3
- `honest-core` 0.1.2

`issue()` regenerates the E4 input from the seed and evaluates the frozen
21-ordering set. `verify()` re-derives every verdict. The stored verdict
is checked, never trusted.

Exact-substrate split, as printed:

```
determined:  spec fields pinned; pinned-schedule bits; exact dyadic expansion
residual:    rounding bound; enclosure {low, high, scale};
             orderings_differing_from_reference / orderings_tested
```

## Pre-registration

PREREG.md sha256 `55881abcb1916cdf4866f622dc91e46a8475ca07dd8d65da92d646efffdf0ed3`,
frozen before O2–O20 bits were observed. Kill text not re-tuned.

The control must discriminate. On this input it did: O0 `c412e99c` versus
O1 `c412e998`, 4 float32 ulps.

## Measured fraction

[measured] CPU campaign, seed `0x5EED0000C0FFEE01`, n = 1,048,576,
input digest `a96c05b9a39bbed3`:

- `orderings_differing_from_reference / orderings_tested` = **8 / 21**
- `distinct_bit_patterns / orderings_tested` = **6 / 21**
- already-measured E4 slice remains 1 / 2 on O0 versus O1

Pinned schedule: bitwise. Unpinned O0/O1 bitwise: FAIL, certifiable.
Genuine certificate verified.

## Gates

- `cargo test`: 16 / 16
- clippy `-D warnings`: clean
- fmt: clean
- MSRV 1.75: 16 / 16

## Not claimed

Full IEEE 754-2019 conformance, compiler correctness, hardware
correctness, cross-device reproducibility, TestFloat agreement, and
understanding-per-compute. FLOPs unmeasured; claim A work units are
orderings re-derived 21 / 21.

GPU replay of E4 this session: CouldNotLook, lock held. CPU bits match
the recorded GPU pair.
