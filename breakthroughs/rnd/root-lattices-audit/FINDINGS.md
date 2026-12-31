# root-lattices 0.1.2 — ob-05 evidence audit

Audit dir: `.research-cache/rnd/root-lattices-audit/`
Subject: `root-lattices` 0.1.2 (crates.io), owner SuperInstance, repo github.com/SuperInstance/root-lattices
Tarball sha256: `4b01250a9c2042d24b05662e93a7ea1999970fb4bfe81700eb60d073d74d6ce2` [measured]
Scope: EVIDENCE STEP ONLY. Nothing published. Crate tree not edited.

## 1. Where f64 enters the certificate path [measured]

Source of record: the extracted published tarball `root-lattices-0.1.2/`
(`src/lib.rs` sha256 `b0a5a05cb1719384dc07f2056509aa500f7f8974fcfeef6958c75def6de7e25d`).

| line | code | role |
|---|---|---|
| `src/lib.rs:116` | `let int = |v: f64| (v - v.round()).abs() < 1e-9;` | per-coordinate integer test (the DOCUMENTED 1e-9 band) |
| `src/lib.rs:117` | `let half = |v: f64| ((v - 0.5) - (v - 0.5).round()).abs() < 1e-9;` | E8 coset coordinate test (same band) |
| `src/lib.rs:119` | `Lattice::A(_) => x.iter().all(|&v| int(v)) && x.iter().sum::<f64>().abs() < 1e-9` | **A_n zero-sum decision via an f64 running sum** |
| `src/lib.rs:121` | `(x.iter().sum::<f64>().round() as i64) % 2 == 0` | **D_n parity decision via an f64 running sum** |
| `src/lib.rs:126` | `((x.iter().sum::<f64>() - 4.0).round() as i64) % 2 == 0` | **E8 coset parity via an f64 running sum** |
| `src/lib.rs:209` | `let parity = y.iter().sum::<f64>().round() as i64;` | **`nearest_d` parity fix via an f64 running sum** |
| `src/lib.rs:230`, `234`, `382`, `442` | `x.iter().sum::<f64>()` | A_n projection/zero-sum correction, A_n dist2 |
| `src/lib.rs:201` | `fn dist2(a: &[f64], b: &[f64]) -> f64` | squared distance, f64 |
| `src/lib.rs:307`, `310`, `316` | `(d2 - self.dist2).abs() > 1e-9`, `d2.sqrt() > self.covering_radius + 1e-9`, `dist2(query, &cand) < d2 - 1e-9` | `verify`'s three tolerance comparisons |

The critical structural finding [measured]: **the lattice-defining decisions
(parity of the coordinate sum, zero-sum of the A_n coordinates) are made on
an f64 running sum, while the SAME decisions are available in exact integer
arithmetic at `src/lib.rs:152` (`contains_exact`) and `src/lib.rs:181`
(`contains_exact_half`)**. The exact path is never used to cross-check the
f64 path.

There is **no** interval, directed-rounding, `nextafter`, or outward-rounding
machinery anywhere in the crate [measured]: `grep -n 'nextafter|next_up|Interval|directed|outward|conservative'`
over `src/lib.rs`, `README.md`, `CONTRACT.md` returns zero hits; the
crate has zero dependencies (`Cargo.toml:52` `[dependencies]` is empty).

## 2. Reproduction of ob-05 ("contains")

Standalone repro (NOT in the crate tree):
- `repro/tests/ob05_reust.rs` (7 tests)
- `repro/tests/ob05_magnitude.rs` (3 tests)
- `repro/tests/ob05_reach.rs` (3 tests)
- `repro/tests/fix_candidate.rs` (4 tests, the FIX proof of concept)
- `repro/tests/fix_compat.rs` (3 tests, FIX compatibility)
- `oracle/ob05_oracle.py` — independent Python `fractions` oracle (different
  language, lattice model written from the mathematical definition, not from
  the crate source)

Run: `cd repro && cargo test --offline -- --nocapture --test-threads=1`
Result: **21 tests, 21 passed, 0 failed** [measured].
Oracle: `python3 oracle/ob05_oracle.py` -> 4 false accepts observed [measured].

### The published crate's own suite also passes [measured]

`crateselftest/` (a COPY of the tarball; the crate tree itself untouched):
4 unit + 4 integration + 3 doc-tests, all pass. So the defect is **not**
caught by the crate's own gates, including `tests/ob05_findings.rs`.

### Transcript (measured, Rust repro + Python oracle agree)

```
CASE A [measured] D(4).contains([1+5e-10, 2, 3, 4]) = true
CASE A [measured] exact rational membership = false
CASE B [measured] D(2).contains([2^53, 1.0]) = true
CASE B [measured] f64 running sum 2^53 + 1 = 9.007199254740992e15
CASE B [measured] exact integer membership = false
CASE B [measured] exact nearest D2 point = [9007199254740992, 0], exact distance^2 = 1
CASE C [measured] A(2).contains([2^53, 1, -2^53]) = true
CASE C [measured] exact integer membership = false
CASE D [measured] E8.contains([2^53, 1, 0...0]) = true
CASE D [measured] exact integer membership = false
CASE E [measured] quantize(D(2), [2^53, 1.0]).point = [9007199254740992.0, 1.0]
CASE E [measured] certificate dist2 = 0
CASE E [measured] certificate.verify(query) = true
CASE E [measured] exact membership of certified point = false
CASE E [measured] true nearest D2 point = [9007199254740992, 0], exact distance^2 = 1
CASE F [measured] contains_exact rejects all three points (exact API is sound)
CASE G [measured] D(20000).contains(20001 coords around 1e12) = true
CASE G [measured] exact integer sum = 20000000000000001 (parity 1)
E8-ORD [measured] E8.contains(8 coords of 1.2e15, one +1) = true
E8-ORD [measured] exact membership = false
M-D4 [measured] D(4).contains([2.3e15, 2.3e15, 2.3e15, 2.3e15+1]) = true
M-D4 [measured] exact integer membership = false
BOUNDARY [measured] smallest m with (m as f64) + 1.0 == (m as f64) = 9007199254740992 (2^53)
BOUNDARY [measured] D(2).contains([2^53-1, 1.0]) = true, exact = true   (below threshold: agree)
CLAIM [measured] D(2).contains([2^53, 1.0]) = true, distance to nearest D2 point = 1
CLAIM [measured] ratio to documented 1e-9 tolerance = 1e9
FIX [measured] all magnitude false accepts rejected by the exact path
COMPAT [measured] all published ob05_findings expectations hold under the candidate (56 cases)
```

Python oracle (independent, exact rationals) [measured]:
```
CASE B  D(2) parity loss at 2^53
  crate contains()   = True
  exact membership   = False   [exact integer sum = 9007199254740993 (parity 1)]
  VERDICT            = FALSE ACCEPT (crate says member, exact says not)
CASE C  A(2) zero-sum cancellation at 2^53
  crate contains()   = True
  exact membership   = False   [exact integer sum = 1]
  VERDICT            = FALSE ACCEPT
CASE D  E8 inherits the D8 parity loss at 2^53
  crate contains()   = True
  exact membership   = False   [exact integer sum = 9007199254740993 (parity 1)]
  VERDICT            = FALSE ACCEPT
false accepts observed: 4
```

## 3. Classification

### Verdict: **(a) genuine unsoundness**, plus (c) wording overclaim on a separate axis.

Three distinct sub-findings, which must not be conflated:

**A1. The documented 1e-9 tolerance band — class (c) wording overclaim, already
disclosed.** `D(4).contains(&[1.0+5e-10, 2,3,4])` is `true` for a point
that is not in D4 exactly (CASE A). The crate **discloses this** in
README.md:43-56, in the `contains` rustdoc (`src/lib.rs:90-110`) and in
the registry description ("f64 coordinates, 1e-9 tolerance"). The published
`tests/ob05_findings.rs` pins it deliberately. This part of ob-05 F7 is
**already remediated**: 0.1.1 fixed the "Exact root lattices" wording and
added `contains_exact`/`contains_exact_half`. [measured]

**A2. The lattice-defining arithmetic is NOT conservative-by-construction —
class (a) genuine unsoundness.** This is the new, stronger finding and the
reason the ledger decision must be "fix", not merely "reword".

The tolerance band is documented, but the parity/zero-sum decisions at
`src/lib.rs:119`, `121`, `126`, `209` are made on an **f64 running
sum**, which is *not* the tolerance band at all. When the running sum crosses
2^53, the sum loses the low bit and the parity bit flips with it. The
consequences are NOT bounded by 1e-9:

- The false accept is **1.0 away from the lattice**, i.e. `1e9` times the
  documented tolerance (CLAIM, measured).
- It **propagates to the certificate path**: `quantize(D(2), [2^53, 1.0])`
  returns `[2^53, 1.0]` — a point that is **not a D2 point at all** — with
  `dist2 = 0`, and `verify()` returns **`true`** (CASE E). The
  certificate asserts "the query is at distance 0 from the lattice" when the
  true distance to the nearest D2 point is **1.0**. A **false CVP
  certificate** is produced by the crate's own quantizer + verifier pair.
- `src/lib.rs:209` (`nearest_d`'s own parity fix) has the same defect, so
  the *nearest-point procedure* — which the README calls "exact" — is not
  exact either at these magnitudes.
- It is reachable at **ordinary f64 magnitudes** by dimension amplification:
  E8 with 8 coordinates of 1.2e15 (E8-ORD), D_4 with 2.3e15 (M-D4), or
  D_20000 with coordinates of 1e12 (CASE G). The trigger is the **running
  sum** crossing 2^53, not any single coordinate being extreme.

Class (b) is **ruled out**: there is no outward rounding, no interval
arithmetic, no `nextafter` handling, and no conservative-by-construction
design anywhere in the crate [measured, zero grep hits]. The 1e-9
comparisons at `src/lib.rs:307`/`310`/`316` are *inward* (they widen the
accept region), which is the unsound direction for a "contains"-style
predicate.

**A3. The claim "the lattice point returned is the true nearest point"
(README.md:11) is falsified at these magnitudes** — `quantize` returns a
point that is not in the lattice and is 1.0 from the true nearest point
(CASE E). [measured] This is a wording overclaim **on top of** the
unsoundness, and it is the sentence that must change under REWORD.

**Bounded below the threshold.** For `|sum| < 2^53` the f64 path and exact
arithmetic agree on every parity case tested (BOUNDARY control, and the
crate's own brute-force test at `src/lib.rs:437`). So the defect is a
**magnitude-threshold** defect, not a systematic parity error. [measured]

### Secondary checks (no findings)

- Covering radii: A_2/A_3/A_4/A_5 deep-hole radii measured exactly and they
  MATCH the crate's claims (`oracle/covering_radius_a_n.py`); D_2/D_3/D_4
  max-scan MATCH; E8 = 1.0 confirmed by the crate's own deep-hole test.
  [measured]
- `contains_exact` / `contains_exact_half` are correct on every case
  tested (CASE F, 56-case grid). [measured]
- `sum_parity` (`src/lib.rs:195`) wraps in i128; since the wrapping
  modulus 2^128 is even, parity is preserved. Correct. [inferred]

## 4. Remediation drafts

### FIX (recommended, 0.1.3 as a behaviour patch; no API break)

Replace the four f64-running-sum lattice decisions with an **exact integer
sum over the already-rounded integer coordinates**, keeping the public API
and the documented 1e-9 coordinate band unchanged.

```rust
// src/lib.rs, new private helper
const EXACT_LIMIT: f64 = 9_007_199_254_740_992.0; // 2^53

/// Exact integer coordinate of `v`, or None when `v` is not within 1e-9 of
/// an integer that is exactly representable in f64.
fn exact_int_coord(v: f64) -> Option<i128> {
    let r = v.round();
    if (v - r).abs() >= 1e-9 { return None; }   // same band as today
    if r.abs() >= EXACT_LIMIT { return None; }  // ambiguous -> reject
    Some(r as i128)
}

/// Exact sum of the integer coordinates, or None when any coordinate is
/// ambiguous or the sum overflows.
fn exact_coord_sum(xs: &[f64]) -> Option<i128> {
    let mut acc: i128 = 0;
    for &v in xs { acc = acc.checked_add(exact_int_coord(v)?)?; }
    Some(acc)
}
```

Then:
- `src/lib.rs:119` (A_n): `exact_coord_sum(x) == Some(0)`
- `src/lib.rs:121` (D_n): `exact_coord_sum(x).map(|s| s.rem_euclid(2) == 0).unwrap_or(false)`
- `src/lib.rs:126` (E8 coset): sum the `m_i` parts of `m + 1/2` in i128 and test parity
- `src/lib.rs:209` (`nearest_d` parity): compute the parity of the rounded
  integer coordinates in i128 instead of via an f64 sum

The **reject-on-ambiguity** fallback is the load-bearing safety property:
an ambiguous input (coordinate at/above 2^53, or sum overflow) must never
produce a "member" answer. This is the same fail-closed posture
`contains_exact` already has (`src/lib.rs:156`: "A sum that overflows i128
is nonzero, so it is not in A_n").

**API impact: NONE.** `contains`, `contains_exact`, `contains_exact_half`,
`quantize`, `verify`, `roots`, `covering_radius` all keep their
signatures and semantics except that `contains`/`verify` stop returning
`true` for the false accepts. Behaviour change is a bug fix in the
sound direction. Semver-compatible as 0.1.3.

**Measured proof of concept** (`repro/tests/fix_candidate.rs`,
`repro/tests/fix_compat.rs`): the candidate path
(a) rejects all measured false accepts, (b) preserves the documented 1e-9
band, (c) agrees with `contains_exact` on 54 integer cases, and (d) keeps
**every expectation pinned by the published crate's own
`tests/ob05_findings.rs`** (56 cases). [measured]

**Known divergence to disclose in the CHANGELOG** [measured]: for A_n, the
candidate decides zero-sum on the **rounded** coordinates, whereas the
published code decides it on the **unrounded** f64 sum. So
`A(1).contains(&[1.0+5e-10, -1.0+5e-10])` changes from `false` (today:
the f64 sum is 1.000000082740371e-9, just over the 1e-9 threshold) to
`true` (the rounded coordinates sum to exactly 0). This is a boundary
case inside the documented band; it must be pinned by a new test and called
out in the changelog, not swept under the rug.

**Alternative FIX considered and rejected** [design]: an interval-core-style
outward-rounding path would need `nextafter`-style directed rounding and
new dependencies (the crate is currently zero-dep), and it would not fix
the parity decision anyway — a half-open interval does not determine
parity. The exact-integer path is smaller, dependency-free, and directly
reuses the arithmetic the crate already ships.

**API impact of the alternative (for the record)** [design]: an
`Interval`-based `contains` would change the return type or add
`contains_interval`, i.e. a breaking change better suited to 0.2.0.

### REWORD (the minimum honest patch; insufficient alone, see A2)

Exact sentences that must change, with honest labels:

**README.md:44-56 (`## Precision`)** — replace:

> Everything in this crate is f64, and the checks around the (exact)
> nearest-point procedure use an absolute tolerance of 1e-9:

with:

> Everything in this crate is f64. The nearest-point procedure is exact
> **for coordinates whose running sum stays below 2^53**; the membership and
> certificate checks use an absolute tolerance of 1e-9 **and** decide parity
> and zero-sum on an f64 running sum.

**README.md:49-56** — replace the unconditional "within 1e-9" promise with:

> `Lattice::contains` treats a coordinate as an integer — or, for the E8
> coset, a half-integer — when it lies within 1e-9 of one. A point up to
> 1e-9 away from the lattice is therefore reported as contained.
> **In addition, above a coordinate-sum magnitude of 2^53 the f64 running
> sum can lose the parity bit, and `contains` can then accept a point that
> is not in the lattice at all (measured: `D(2).contains(&[2^53, 1.0])` is
> `true` although the point is 1.0 away from the nearest D2 point).**

**README.md:11** — replace:

> basis machinery — the lattice point returned is the true nearest point, so
> they can carry certificates.

with:

> basis machinery — the lattice point returned is the true nearest point
> **for coordinate sums below 2^53**, so they can carry certificates
> **within those bounds**.

**README.md (Limitations section)** — add:

> - The parity and zero-sum decisions run on an f64 running sum. Above a
>   coordinate-sum magnitude of 2^53 the sum loses its low bit and the
>   membership and certificate decisions can be wrong. Use
>   `contains_exact`/`contains_exact_half` for an exact decision, and do
>   not rely on `verify` above that magnitude.

**`src/lib.rs:18` (crate rustdoc)** — "The *nearest-point procedure* is
exact" must become "The *nearest-point procedure* is exact for coordinate
sums below 2^53".

**`src/lib.rs:1-3` (crate rustdoc header)** and the **registry
description** — add the 2^53 bound. Note: the registry description is
**immutable per published version**, so changing it requires a new publish
(this is exactly the 0.1.3 publish the ledger decision anticipates).

**Assessment of REWORD alone** [inferred]: REWORD alone would make the
published crate *honest* but would leave a `quantize`/`verify` pair that
emits **false CVP certificates** at the magnitudes measured. Under the house
law ("never let a published README overstate") REWORD is the *minimum*
required; under the defect register's own ob-05 framing ("a certificate that
verifies but shouldn't ... is the most valuable bug report possible", README
"Help improve this crate"), the **FIX is the correct remedy**. Recommend
**FIX + the REWORD sentences**, shipped as 0.1.3.

## 5. Dependency blast radius

| consumer | relation | evidence | breakage risk |
|---|---|---|---|
| **Fleet crates (58 in docs/PUBLICATIONS.md)** | **none depends on root-lattices** | crates.io API per-crate dependency scan, all 58: zero hits [measured] | none |
| crates.io ecosystem-wide reverse-deps | **0** | `https://crates.io/api/v1/crates/root-lattices/reverse_dependencies` -> `{"meta":{"total":0}}` [measured] | none |
| github.com/SuperInstance org, code search | 3 hits, all **prose in .md/.jsonl**, no `Cargo.toml` | `gh api search/code?q=root-lattices+org:SuperInstance` [measured] | none |
| `SuperInstance/flux-tensor-midi` | mentions in `research/NOVEL-THREE-LAWS.md`, `research/PERMUTATION-ORIGAMI.md` — prose only | same search [measured] | none |
| `SuperInstance/SuperInstance` | `parts/PARTS.jsonl` — a parts manifest, prose only | same search [measured] | none |
| **ob-05 builder project `exact-geometry-cad`** (the one real consumer) | `Cargo.toml:22` `root-lattices = "0.1.1"`; `Cargo.lock:96-99` pins 0.1.1 | local read [measured] | **none** — caret `"0.1.1"` accepts 0.1.3; and it uses `contains` only as a **cross-check, never authoritative** (`src/check.rs:542-556`, README.md:109-131) |
| download volume | 6 total / 6 recent on crates.io | crates.io API [measured] | negligible |

**Conclusion on breakage** [measured]: **zero** fleet crates and **zero**
crates.io reverse-dependents. The single in-repo consumer
(`exact-geometry-cad`) pins `"0.1.1"` (caret) so it would pick up 0.1.3
without an edit, and it already treats the crate's f64 path as a
cross-check rather than an oracle — but its
`crate-membership-crosscheck` row would flip from *agree* to *disagree* on
high-magnitude fixtures, which its report already handles (it records
agreement, not asserts it). Expect a **retest row change in that builder's
RETEST.md**, not a code change. [inferred]

**Recommended publish sequence** [design]:
1. Land the FIX + REWORD + new tests in the working copy.
2. Gate: `cargo test`, `cargo test --release`, `cargo clippy --all-targets -- -D warnings`, `cargo fmt --check`, `cargo package`.
3. Publish 0.1.3 via root gating (NOT from this session).
4. Re-run the ob-05 builder retest; record resolved/partial honestly.
