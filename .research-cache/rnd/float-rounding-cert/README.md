# float-rounding-cert

A certificate for one float reduction. It names the spec, pins what the
spec determines, and bounds what the spec leaves free. The stored verdict
is never believed: `verify` re-derives it.

A kernel is certified against a **named spec**, never against the word
"IEEE" alone. The spec names the format, the rounding attribute, the FMA
contract, the reduction schedule, the accumulator, the exceptional-value
policy, and the reference relation.

## The split

**Determined by construction.** The schedule, the format, the rounding
attribute, the FMA contract, and the exceptional-value policy are pinned
in the certificate. Stored bits expand exactly to dyadics. A pinned-order
recompute is the determined part.

**Residual bounded.** Each correctly rounded finite operation sits inside
the mixed rounding model. A reduction tree of depth `d` sits inside
`((1+u)^d − 1) Σ|xᵢ|`. When the schedule is left unpinned, the residual
also carries the measured fraction of orderings that change bits, printed
with its denominator.

```text
determined:  spec fields pinned; pinned-schedule bits; exact dyadic expansion
residual:    rounding bound; enclosure {low, high, scale};
             orderings_differing_from_reference / orderings_tested
```

A bitwise claim is admissible only when the determined part includes the
schedule. FAIL is a certifiable result.

## The discriminating control

The E4 float reduction: 1,048,576 seeded binary32 elements. Two documented
orders of that sum produce different bits. A certifier that PASSes that
pair as bitwise is refused. **The control must discriminate.**

The already-measured slice is O0 versus O1: `c412e99c` versus `c412e998`,
1 / 2, 4 float32 ulps. This crate evaluates the frozen 21-ordering set
and prints

```text
orderings_differing_from_reference / 21
```

Canonical bits are the 8-digit binary32 word. The GPU log's
`00000000c412e99c` and the CPU oracle's `c412e99c` are the same bits.
The ulp unit is the float32 ulp.

## Using it

```rust
use float_rounding_cert::{issue, verify};

let certificate = issue().expect("the E4 record issues");
let report = verify(&certificate);

assert!(report.accepted());
assert!(report.control_discriminates());
println!("{}", report.summary());
```

The summary always prints a rate beside the population it was taken from.

## Honest default

**Claim A** (validity / reproducibility-per-FLOP): a stranger spends work
to re-derive the verdict, re-expand the bits, and re-check the enclosure.
FLOPs are unmeasured in this prototype; the work units printed are
orderings re-derived / 21. Understanding-per-compute is not claimed.

## Composition

Zero third-party dependencies. The crate composes four published organs
by version:

| crate | version | what it contributes |
|---|---|---|
| determinism-cert | 0.1.3 | claim classes, re-derived verdicts, FAIL as a result |
| fidelity-cert | 0.1.2 | exact expansion of stored binary32 bits; digest-bound residual pattern |
| interval-core | 0.1.3 | outward `i128` enclosure in a named scaled domain |
| honest-core | 0.1.2 | SHA-256 record digests and the closed refusal vocabulary |

`fidelity-cert`'s GGUF `certify_block` is not the certificate of a
reduction. The composition reuses exact expansion, digest binding, and
half-ulp slack as a pattern, and carries the enclosure in `interval-core`
at scale `2^{-32}`.

## What is not claimed

- Full IEEE 754-2019 conformance is not established.
- Compiler correctness is not established.
- Hardware correctness is not established.
- One card, one input, until remeasured. The recorded E4 bits are from
  one NVIDIA GeForce RTX 4050 Laptop GPU, sm_89.
- `interval-core` endpoints are integers; the enclosure is in a named
  scaled domain.
- `determinism-cert` 0.1.3 returns E070 on `f32`/`f64` `abs`. This crate
  does not treat that refusal as a PASS.
- Understanding-per-compute is not claimed. The default is claim A.

## Licence

MIT OR Apache-2.0.
