# Night-reverify — float-decision bug-class sweep across the published fleet

Lane: night-reverify · mode: known-defect-first · date: 2026-12-30 (Alaska)
Known defect reference: root-lattices 0.1.2 — lattice membership/parity decided from
`x.iter().sum::<f64>()` (float running sum feeding integer-exact decisions; silent above 2^53).
Prior audit: `.research-cache/rnd/root-lattices-audit/FINDINGS.md`.

**Scope**: every crate row in `docs/PUBLICATIONS.md` — 56 crates.io max-versions + 2 PyPI
packages, fetched from static.crates.io / pypi.org on 2026-12-30 into
`.research-cache/rnd/night-reverify/crates/` [measured]. No crate tree was edited.
Runnable probe lives only under `.research-cache/rnd/night-reverify/probe/`.

---

## VERDICT

# LOUD ZERO: ZERO UNSOUND-LIKELY siblings of the root-lattices bug class.

No published crate in the fleet decides an integer-exact predicate (membership, parity,
identity, certified equality) from a float running sum, float accumulation, or float-equality
after arithmetic. The bug class is contained to root-lattices 0.1.2, whose 0.1.3 fix is
verified in the published tarball [measured]. This is a publishable negative for the class.

Two BORDERLINE findings are documented below (one with a measured doc-claim violation repro),
neither an integer-exact-decision corruption.

---

## Corpus stats [measured]

| metric | value |
|---|---:|
| packages fetched (56 crates.io + 2 PyPI) | 58 |
| `.rs` files scanned (src/ scope) | 405 |
| `.rs` lines | 125,795 |
| `.py` files scanned | 52 |
| `.py` lines | 6,956 |
| raw regex hits (all classes) | 1,619 |
| crates with zero f64 in src | 8 (cyclotomic-exact, camel, camel-exact, camel-cam-core, camel-codec, camel-guard, interval-core, udg-verifier) |
| crate-level f64+exact/certif-vocab flags | 24 (all resolved below) |
| decision sites manually reviewed with context | ~60 across 30 crates |
| fleet-wide parity decisions found | 1 (root-lattices i128 `exact_int_parity` — the fixed one) |

Hits by class (raw grep counts; every decision-critical subset reviewed individually):

| class | raw hits | reviewed subset | unsound-likely |
|---|---:|---|---:|
| C1 float accumulation / sum feeding decisions | 46 turbofish + 70 plain + 313 accum-loops | all turbofish + plain in decision crates; accum sampled (all integer counters or float stats) | 0 |
| C1 float→int casts | 482 raw | 20 explicit `.round/floor/ceil/trunc() as int` individually reviewed | 0 |
| C1 parity (%2) | 17 | all 17 (16 integer, 1 float-raycast = BORDERLINE) | 0 |
| C2 float equality after arithmetic | 18 | all 18 | 0 |
| C3 f64 into exact/certified-labeled surfaces | 24 crate-level flags | all 24 + 8 zero-f64 crates verified | 0 |
| C4 usize/isize in wire/encoded structs (q32 K3 class) | 555 raw → narrowed | all usize-bearing structs in wire-vocab files + binary-wire crates read | **0 K3 violations** |
| C5 running products feeding comparisons | 5 | all 5 | 0 |
| PY sum( without fsum on decision paths | 53 | all in dev tools/tests; both PyPI packages' decision paths float-free | 0 |
| PY exact-equality (%2, ==0/==1) | 60 | all (returncodes, integer counters, hash-set equality) | 0 |
| math.fsum absence on decision paths | 0 | neither PyPI package has any float sum on a decision path | 0 |

---

## Hit table

Classification: SOUND = float never decides an exact predicate · UNSOUND-LIKELY = a decision
depends on it · BORDERLINE = bounded domain makes it safe (bound shown).

| crate | version | file:line | pattern-class | classification | one-line reason |
|---|---|---|---|---|---|
| root-lattices | 0.1.3 | src/lib.rs:117-134 | C1 known-bug site | SOUND | Fix verified [measured]: A_n zero-sum via `exact_int_sum` (i128), D_n/E8 parity via `exact_int_parity`; fail-closed 2^53 verify guard |
| root-lattices | 0.1.3 | src/lib.rs:244,333,460,520 | C1 sum::<f64> | SOUND | mean-projection for nearest-point candidate generation only; never feeds membership/parity |
| root-lattices | 0.1.3 | src/lib.rs:211 | C1 sum (dist2) | SOUND | squared-distance for the documented 1e-9 tolerance surface + 2^53 fail-closed guard |
| root-lattices | 0.1.3 | src/lib.rs:437 | C1 %2 | SOUND | `mask.count_ones() % 2` — integer |
| splat-lattice | 0.2.1 | src/lib.rs:101 | C1 round() as i64 | SOUND | lossy quantizer code by design ("Quantization is an encode/storage win"); no exact predicate consumes the code |
| splat-lattice | 0.2.1 | src/lib.rs:220 | C1 floor() as u64 | SOUND | lossy origin-frame codec; out-of-extent returns None (no silent clip) |
| splat-lattice | 0.2.1 | src/lib.rs:266-276 | C1 floor() as i64 | SOUND | SnapTrigger cell = update-eligibility heuristic; certificate delta/√2 holds for either adjacent-cell assignment at boundaries |
| splat-lattice | 0.2.1 | src/lib.rs:470,478 | C1 sum::<f64> | SOUND | MSE comparison inside #[cfg(test)] |
| splat-lattice | 0.2.1 | src/lib.rs:119-137,343-348 | C5/C1 mass+error scores | SOUND | docs: "Mass ranking is a heuristic score, not a certificate" |
| phi-lattice | 0.6.3 | src/window.rs:103-120 | C1/C2 float ray-cast parity → window membership | **BORDERLINE** | See finding B1: measured doc-claim violation at boundary; bounded to the window boundary set |
| phi-lattice | 0.6.3 | src/spectrum.rs:345,359 | C2 r==0.0 / g!=0.0 | SOUND | QR-algorithm deflation tests in a numerical eigen-solver; no exactness label on spectrum output |
| phi-lattice | 0.6.3 | src/spectrum.rs:133,196,572-573 | C1 sum::<f64> | SOUND | float statistics (mean ratio, trace checks with 1e-6 relative tolerance) |
| phi-lattice | 0.6.3 | src/exact.rs:340 | C1 %2 | SOUND | integer parity inside the exact Z[phi] module |
| phi-lattice | 0.6.3 | src/layered.rs:72, src/p3.rs:120,550,663,680 | C1 sum | SOUND | i64 integer sums — exact decisions are integer |
| phi-lattice | 0.6.3 | src/substitution.rs:183-189 | C3 exact_frequencies | SOUND | exact PhiInt (Z[phi]) integer counts, no float |
| constraint-theory-core | 0.3.3 | src/golden/turn.rs:93 | C1 dot > 0.999 identity | SOUND | bounded exact domain [measured]: finite set of quarter-value quaternions (0, ±0.5, ±1 components); products/sums are exact f64, so the threshold never straddles |
| constraint-theory-core | 0.3.3 | src/quantizer.rs:415-417 | C1 round() as i64 | SOUND | NaN/infinity early-return fallback only; main path is lossy nearest-ratio snap with exact u128 isqrt integer legs (quantizer.rs:427-440) |
| constraint-theory-core | 0.3.3 | src/lib.rs:312-316 | C1 log2().ceil() as usize | SOUND | advisory grid-resolution parameter from user epsilon; exact powers of two log exactly; not a membership decision |
| constraint-theory-core | 0.3.3 | src/fixed/number.rs:220-229 | C2 rest==0.5 tie | SOUND | documented single conversion door ("After it, everything is exact"); round-half-even tie test is exact f64; fail-closed range guard |
| constraint-theory-core | 0.3.3 | src/quantizer.rs:267,291,352; circle.rs:171 | C2 ==0.0 guards | SOUND | zero/range division guards, not identity decisions |
| constraint-theory-core | 0.3.3 | src/manifold.rs:289,334,412 | C2 ==0.0 | SOUND | zero-vector input-validation guards with explicit typed errors; snap surface explicitly lossy |
| constraint-theory-core | 0.3.3 | quantizer.rs:297, circle.rs:231,319, kdtree.rs:89, manifold.rs:123, cache.rs:125, golden/cell.rs:191, golden/turn.rs:544, golden/number.rs:169 | C1 %2 ×9 | SOUND | all integer (len, i128 tuples, depth, count_ones) |
| constraint-theory-core | 0.3.3 | hidden_dimensions.rs:261,547; quantizer.rs:100,224,240,261,265,452 | C1 sum::<f64> | SOUND | float norms/statistics for quantizer diagnostics |
| pythagorean-hodograph | 0.2.2 | src/rational.rs:1-14,444 | C3 exact surface | SOUND | "certified exactness" scoped to feature `exact` over BigUint Rational (README:61-65); float arc-length inversions certified after the fact by exact rational brackets — honest separation |
| pythagorean-hodograph | 0.2.2 | src/feedrate.rs:731; planar.rs:274,317,321,333 | C2 ==0.0 / !=0.0 | SOUND | division guards + exact-hit shortcuts inside float root-finding/planning surface; exactness claim lives in the Rational feature |
| pythagorean-hodograph | 0.2.2 | rational.rs:444; spatial.rs:484; feedrate.rs:650; planar.rs:242 | C5/C1 | SOUND | integer products/parities (BigUint num *= 10^shift; panels *= 2; k % 2) |
| pythagorean-hodograph | 0.2.2 | compat.rs:146,174 | C5/C1 f32 | SOUND | declared f32 compatibility layer, separate from exact surface |
| ternary-engine-q32 | 0.2.0 | src/wire.rs:1-30 | C4 K3 class | SOUND | explicitly K3-compliant [measured]: "no wire field may ever be usize/isize"; fixed-width LE fields; `const _: () = assert!(size_of::<AirFrameHeader>()…)`-style pinning; usize only in WireError |
| ternary-engine-q32 | 0.2.0 | src/pull.rs:587-596,735-736 | C1 f64→Q32 | SOUND | `#[cfg(test)] mod tests` (pull.rs:587); crate comment pull.rs:593: "f64 appears ONLY in test descriptor construction (the library has no f64)"; public pull pipeline is checked Q32 integer arithmetic |
| ternary-engine-q32 | 0.2.0 | src/pull.rs:74 | C5 c *= 3 | SOUND | integer `const fn neighbor_count` |
| ternary-engine-q32 | 0.2.0 | src/gru.rs:30-41, lin.rs:30-35 | C4 usize dims | SOUND | in-memory compute structs (borrowed weight slices); not wire types |
| csfl-sync | 0.1.3 | src/wire.rs:96-128,130 | C4 | SOUND | AirFrameHeader all fixed-width u8/u16/u32/u64 + compile-time size assert; payload_len/RelayTable.count usize = in-memory bookkeeping; wire = header bytes + payload |
| bare-lattice | 0.2.3 | src/frame.rs:320-328,382-387 | C4 declared: usize | SOUND | decoder state set from wire u8 length byte (`byte as usize`) with MAX_PAYLOAD check — width-stable wire |
| weight-journal | 0.1.2 | src/record.rs:172-194 | C4 | SOUND | canonical Record all fixed-width (u64/u8/[u8;32]/[Region;N]); Journal.len usize in-memory |
| camel-codec | 0.1.1 | src/fit.rs:44,59,224 | C4 | SOUND | fitter output structs (Clone/Debug/PartialEq only); wire type is `Encoded`, not these |
| clipspan | 0.1.1 | src/chain.rs:93-98 | C4 col_start | SOUND | private in-memory FK-chain flattening struct |
| camel-cam-core | 0.1.2 | src/canon.rs:184-257 | C4 | SOUND | parser position state + usize::MAX sentinel; canonical schema encoding is fixed-width |
| factor-graph-core | 0.1.2 | src/lib.rs:103-116 | C4 Certificate.iterations | SOUND | in-memory float-optimizer report; Certificate fields are float convergence metrics honestly labeled |
| fidelity-cert | 0.1.1 | src/cert.rs:81-88 | C4 elements_checked | SOUND | in-memory verification result; certificates are i128 interval bounds |
| udg-verifier | 0.1.1 | src/verify.rs:195-209 | C4 VerdictReport | SOUND | in-memory report; verification itself is exact via cyclotomic-exact (zero f64 in src) |
| sha256 internal state (bvh-canon, honest-core, determinism-harness, manifest-audit-verifier, verdict-weight, weight-journal, plato-room-core, fidelity-cert, lean-export-index) | — | sha256.rs buf_len/buffered | C4 | SOUND | hash-buffer state, never encoded |
| ackermann_function | 0.2.2 | src/lib.rs:332-334 | C1 floor() as u64 | SOUND | A(4,2) digit count: true value 65536·log10(2) has fractional part ≈0.30, f64 error ~2e-12 — floor margin ~0.3 [inferred margin from measured constant] |
| lean-export-index | 0.1.6 | src/capacity.rs:346-375; main.rs:764-765 | C1 float→u64 | SOUND | capacity-planning estimates for reporting; feasibility decision `covered == total_decls` uses exact u64 accumulation (capacity.rs:350,358) |
| spreadsheet-engine | 0.2.1 | src/formula.rs:441 | C1 round() as usize | SOUND | histogram binning with .min(k-1) clamp + 1e-12 range guard; display statistic |
| spreadsheet-engine | 0.2.1 | conservation.rs:100-130 | C1 sums / >0.9 | SOUND | simulation health metric (`is_healthy` = fleet health > 0.9) — design threshold, not exact predicate |
| constraint-schedule | 0.2.2 | constraint.rs:458-459; optimize.rs:186 | C1/C5 | SOUND | mean/variance stats; annealing temperature cooling |
| sensitivity-uq | 0.1.2 | src/lib.rs:289-480 | C1 sum::<f64> ×10 | SOUND | Sobol/Morris mean/variance statistics — the crate's purpose |
| synthetic-tabular | 0.1.2 | src/lib.rs:200-385 | C1 sum::<f64> | SOUND | means/std/Cholesky statistics |
| manski-bounds | 0.1.3 | src/lib.rs | C3 vocab | SOUND | "exactly" hits are prose about interval widths; zero float-equality hits; float interval math is the purpose |
| partial-identification-lp | 0.1.2 | src/lib.rs:234 | C2 !=0.0 pivot | SOUND | standard float Gauss-Jordan/simplex elimination skip; no exactness label; reduced-cost sums are simplex numerics |
| factor-graph-core | 0.1.2 | src/lib.rs:322 | C2 !=0.0 pivot | SOUND | same pattern in float pose-graph optimizer |
| exact-units | 0.1.2 | rational.rs:130-135, unit.rs:117-119, quantity.rs:65-77 | C3 | SOUND | MODEL PATTERN: every f64 surface marked "Approximate… display only… never use for exact equality"; exact path checked i128 |
| continued-fractions | 0.1.1 | src/dyadic.rs:27-97 | C3 | SOUND | safe direction: f64→exact dyadic bit reconstruction (forensics); to_f64 marked "not exact" |
| bvh-canon | 0.1.0 | src/json.rs:5 | C3 | SOUND | zero f64 in code — the single hit is the comment "There is no f64 anywhere in it"; canonical JSON over exact Decimal |
| cyclotomic-exact, camel, camel-exact, camel-cam-core, camel-codec, camel-guard, interval-core, udg-verifier | max | src/ | C3 | SOUND | zero f64 occurrences in src (grep-count 0) [measured] |
| deterministic-transcendental | 0.1.2 | src/lib.rs:4-23,65-133 | C3 | SOUND | f64 is the DECLARED pinned-bit API ("NOT exact transcendentals", "still an approximation", "no correctness claim implied"); exact surface = exact-rational Pythagorean rotation + Q64.64 |
| deterministic-transcendental | 0.1.2 | src/poly.rs:293,304 | C1 %2 | SOUND | integer loop-index parity |
| eisenstein | 0.4.3 | src/lib.rs:66,325,686-701,799-807 | C3 snap feature | **BORDERLINE** | See finding B2: float atan2 argmin over 12 directions; core lattice arithmetic is exact checked i128 |
| eisenstein | 0.4.3 | src/lib.rs:156-181,542 | C1/C3 core | SOUND | Eisenstein integers = checked i128 arithmetic; %2 hit integer |
| claim-surface / lean-trust-scan / lean-export-shard / lean-export-index | max | src/json.rs etc. | C1 accum ×160 | SOUND | all JSON-parser position/depth/byte counters (usize) |
| motion-replay-cert | 0.1.0 | src/json.rs:58 | C1 accum | SOUND | integer length counter |
| rational-rotations | 0.1.2 | src/lib.rs:461 | C1 accum | SOUND | integer step counter in exact crate |
| adoption-gate (PyPI) | 0.1.0 | src/adoption_gate/gate.py:209; tests/* | PY ==0/==1 | SOUND | subprocess returncode checks (integers); only float sum is tests/synth_builder.py:26 (test synthetic data) |
| determinism-cert (PyPI) | 0.1.0 | src/determinism_cert/core.py:83 | PY ==1 | SOUND | bit-identical certificate decides on SHA-256 set equality — exact hash comparison, no float |
| udg-verifier (bundled ref) | 0.1.1 | references/g418-…/verifiers/lattice.py:38-112 | PY sum/%2 | SOUND | all-integer Python (sums of ints, mod 7, bit_count parity); bundled third-party reference artifact |
| bvh-canon / clipspan / pose-band-cert / eisenstein / constraint-theory-core (dev tools) | max | tools/, scripts/, bridge/, experiments/ | PY sums | SOUND | dev-only oracles/bridges: integer coordinate sums, byte totals, display averages; no library decision path |

---

## Findings

### UNSOUND-LIKELY: NONE — the loud zero

The root-lattices 0.1.2 bug class (float running sum → integer-exact membership/parity
decision) has **zero siblings** across 58 published packages, 405 source files, 132,751 lines.
Every float surface in the fleet either (a) never feeds an exact predicate, (b) is fenced
behind an explicitly approximate/display label (exact-units, deterministic-transcendental),
(c) is a lossy-by-design quantizer/planner (splat-lattice, spreadsheet-engine,
constraint-theory-core snap), (d) is test-only or dev-tooling, or (e) sits in a crate with
zero f64 in src (the camel family, cyclotomic-exact, interval-core, udg-verifier).
The C4/K3 class (usize in wire structs) is also clean: every binary-wire crate
(ternary-engine-q32, csfl-sync, bare-lattice, deadband-link, camel-cam-core) uses
fixed-width integer wire fields; ternary-engine-q32's wire.rs documents K3 compliance
explicitly and pins sizes with compile-time asserts [measured].

### B1 — phi-lattice 0.6.3 `PentagonWindow::accepts`: documented "closed window" is measurably OPEN (BORDERLINE)

- Site: src/window.rs:103-120 (float ray-cast, `crossings % 2 == 1`), used for patch
  acceptance at src/window.rs:236.
- Docstring claim [measured]: "Points on the boundary are considered inside (closed window)."
- **Measured violation** (probe `.research-cache/rnd/night-reverify/probe/`, built against the
  published tarball via path-dep; crate tree untouched):
  `accepts(vertex0=(1,0)) = false`, `accepts(edge v0-v1 midpoint) = false`, while
  `accepts(1 ulp inside) = true`. The effective window is open at the boundary: the strict
  `x_cross > x` test plus vertex degeneracy (edges meeting a vertex at exactly the ray's y
  never straddle it) rejects every mathematically-on-boundary point.
- Why BORDERLINE, not UNSOUND-LIKELY: the pentagon window has irrational vertices
  (cos/sin of 2π/5) — there is no integer-exact alternative predicate in-crate, so no
  exact decision is *corrupted*; the failure set is exactly the window boundary (measure-zero
  in the 2-D window); the crate's exact surface (exact.rs PhiInt, layered.rs boundary_test)
  is untouched and is where exactness is claimed. Bound: interior/exterior membership robust
  away from ~1 ulp of the boundary; impact limited to boundary-coincidence internal
  coordinates in patch generation (an acceptance-convention question, "closed" vs "open").
- Repro: `cd .research-cache/rnd/night-reverify/probe && cargo run` (output in
  probe-run-output.txt). Fix sketch (not applied — crates unedited): use the
  half-open edge-straddle convention consistently and count vertex touches once, or document
  the window as open.

### B2 — eisenstein 0.4.3 `snap` feature: float atan2 argmin direction snap (BORDERLINE)

- Site: src/lib.rs:325 (`snap_direction`), 686-701 (`snap_from_angle`/`angular_distance`),
  799-807 (`closest_direction`) — feature-gated (`cfg(feature = "snap")`).
- Bound: 12 discrete directions, ±15° decision margin; flips only within ulp of an exact
  boundary angle, where either neighbor is equally valid; output is always a valid E12.
  Core lattice arithmetic is exact checked i128 (lib.rs:156-181) and never consumes the snap.
- No exactness label attaches to the snap surface. Reason safe as shipped.

### Positive patterns worth keeping (the fleet's anti-bug defenses) [measured]

1. **exact-units**: every f64 API doc-marked "Approximate … display only … never use for
   exact equality" — the fence pattern root-lattices 0.1.2 lacked.
2. **ternary-engine-q32 wire.rs**: explicit K3 contract ("no wire field may ever be
   usize/isize") + compile-time size asserts.
3. **root-lattices 0.1.3**: exact i128 decisions + fail-closed 2^53 guard + disclosed
   band-boundary flip — the fix held up under re-inspection.
4. **continued-fractions dyadic.rs**: float enters only in the safe direction
   (f64 bits → exact dyadic rational), never float → exact decision.
5. **pythagorean-hodograph**: exactness scoped to the `exact` feature over BigUint
   Rational, with float inversions certifiable after the fact by exact brackets.
6. **determinism-cert core.py:83**: the bit-identical certificate decides on SHA-256 set
   equality — exact hashes, not floats.

---

## Method, limitations

- Method: ledger rows → published tarballs → regex corpus scan (classes C1-C5 + PY) →
  per-hit context review of every decision-critical subset (all turbofish sums, all explicit
  round-casts, all parity sites, all float equalities, all products, all wire-struct usize
  fields, all PyPI decision paths) + crate-level triage of the remaining raw hits
  (integer counters / float statistics). Parity-identifier sweep (`parity|is_even|is_odd`)
  over all src trees found exactly one fleet parity decision: root-lattices' fixed i128 path.
- Limitations [inferred]: (1) bare integer casts (`x as usize`) on f64-typed variables inside
  f64-bearing files were triaged at crate level, not read line-by-line (the 462 raw hits
  outside the 20 explicit round-casts); the decision crates among them were read individually.
  (2) tests/examples/ dirs excluded per src/ scope; bundled dev tools reviewed at summary
  level only. (3) Classification of "exact predicate" relies on crate docs/labels + module
  structure, not formal verification.
- Evidence labels: [measured] = observed in fetched tarballs / probe run on 2026-12-30;
  [inferred] = reasoning from measured code.
- Artifacts: this file, scan-hits.json (1,619 raw hits), scan.py/triage.py/c4-narrow.py/
  c4-broad.py (reproducible scan scripts), probe/ (runnable B1 repro), ledger.tsv,
  fetch.sh. No crate tree edited.
