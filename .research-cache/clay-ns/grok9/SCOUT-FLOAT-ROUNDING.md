# SCOUT — float-rounding-cert (2026-12-31)

Lane: grok9. Status: **scout only**. No crate was built. No simulation was
run. No TestFloat campaign was executed. E1–E4 were not re-launched. Nothing
was published. Main was not touched.

Labels used throughout:

- **[verified-by-fetch]** — a page, README, JSON API, paper HTML, or crate
  registry record read this session.
- **[measured]** — a count, hash, or bit pattern from a recorded run in this
  repo, cited to its log. This scout did not re-run those kernels.
- **[inferred]** — reasoned from fetched or measured facts.
- **[design]** — proposed, unrun. Pre-registration text.
- **[unverified]** — asserted somewhere, not checked here.
- **[vendor-claim]** — the source's claim about itself. Reading the claim
  does not upgrade it.

Two-number law: every rate prints its denominator. A README adjective is not
a receipt. Jev judgment tools (`jev_verify`, `jev_screen`) were requested by
the session skill and were not present in the tool catalog this session, so
every claim below was checked by fetch, by reading the local log, or left
labeled.

Honest default: **claim A** (validity / reproducibility-per-FLOP). The
certificate's job is to make a rounding and reproducibility claim a stranger
can re-derive. Understanding-per-compute is a different claim and is not the
default for this direction.

---

## 0. The answer this desk can give today

A float kernel is certified against a **named spec**, never against the word
"IEEE" alone. The spec names the format, the rounding attribute, the FMA
contract, the reduction schedule, the accumulator format, and the
exceptional-value policy. Against that spec the exact-substrate split is:

1. **Determined by construction.** The schedule, the format, the rounding
   attribute, the FMA contract, and the exceptional-value policy are pinned
   in the certificate. Stored bits expand exactly to dyadics. A pinned-order
   recompute is the determined part. Integer addition is determined because
   it is associative; E3 already measured that island on this card.
2. **Residual bounded.** Each correctly rounded finite operation sits inside
   a half-ulp (or the mixed `u|z| + η` model). A reduction tree of depth `d`
   sits inside `((1+u)^d − 1) Σ|xᵢ|`. When the schedule is left unpinned,
   the residual also carries a measured fraction of orderings that change
   bits, printed with its denominator.

The crate that would carry this is **`float-rounding-cert`**. It composes
`determinism-cert` 0.1.3 (claim class + re-derived verdict + FAIL as a
result), `fidelity-cert` 0.1.2 (digest-bound per-element residual enclosure,
half-ulp slack, exact expansion of stored bits), and `interval-core` 0.1.3
(outward enclosure in a named scaled integer domain). FloatLib and realfp
are optional second witnesses. They are not runtime dependencies.

The discriminating control is already on disk: E4's float reduction on the
RTX 4050. Two documented orders of the same 1,048,576-element sum produce
`c412e99c` and `c412e998`. A certifier that PASSes that pair as bitwise is
refused. The current E4 denominator is **2 orderings**. The pre-registered
simulation in §8 expands that denominator and prints
`orderings_differing_from_reference / orderings_tested`.

This is a scout. The crate, the vectors, and the multi-ordering campaign
are unbuilt and unrun. `[design]`

---

## 1. The use, reverse-actualized

Project 3 of `MATH-FRONTIER-REVERSE-ACTUALIZATION.md` names the use:
mixed-precision LLM and scientific kernels where rounding must be certified
and reproducible across devices. The math it asks for is FloatLib's
vocabulary — rounding contracts, guard-and-sticky invariants, error bounds,
exactness conditions — split the way the exact-substrate thesis splits every
other organ: determined part by construction, residual bounded. The
simulation it asks for is TestFloat-style conformance vectors plus our E4
order-sensitive reduction as the discriminating control, with the fraction
of orderings that change bits printed beside its denominator. The crate it
asks for composes `determinism-cert` 0.1.3 + `fidelity-cert` +
`interval-core`. The honest default is claim A. `[verified-by-fetch]` of
that note, project 3, lines 125–136.

`MATH-FRONTIER-DEEP-DIVE.md` places the same move on the frontier map:
realfp (V2) states the kernel-versus-native trust split; FloatLib (candidate
3) is the verified FP library; P5 (`enclosure-export`) is the sibling
project that would submit our enclosures to a kernel we do not own. This
scout is project 3, not P5. `[verified-by-fetch]`

`NEXT-PHASE-PLAN.md` already split the exact-substrate thesis into claim A
(validity-per-FLOP, high prior) and claim B (understanding-per-FLOP, low
prior), with honest default A. `[verified-by-fetch]`

The estate already owns three organs that each certify a slice of this use,
and none of them certifies a general float kernel:

| organ | what it certifies today | what it leaves open |
|---|---|---|
| `determinism-cert` 0.1.3 | recorded outputs agree under `bitwise` / `ulp` / `abs`; verifier re-derives the verdict | it does not name a rounding spec, a reduction schedule, or a residual enclosure |
| `fidelity-cert` 0.1.2 | per-element error enclosure of one GGUF quant block | it is a block decoder certificate; a GEMM or a reduction is outside its API |
| `interval-core` 0.1.3 | outward `i128` enclosure, no FP in the crate | integer endpoints cannot enclose a float residual without a named scale |

`[verified-by-fetch]` of the three crates.io READMEs and APIs, 2026-12-31.

---

## 2. How to certify a float kernel against a spec

### 2.1 The spec is a named object

A certificate that says "this kernel is IEEE" is refused. The spec object
carries at least these fields, each of which can fail independently:

| field | why it is in the spec | source of the requirement |
|---|---|---|
| format descriptor | binary16 / binary32 / binary64 / bfloat16 / E4M3 / …; encoding convention (IEEE, finiteMaxNaN, FNUZ, finite) | FloatLib §3.2: formats differ in exceptional encodings `[verified-by-fetch]` arXiv HTML |
| rounding attribute | nearest-even, nearest-away, toward ±∞, toward zero | FloatLib Theorem 1 is stated for nearest-even; directed attributes double the unit roundoff `[verified-by-fetch]` Reduction.Tree docs |
| FMA contract | fused `R(ab+c)` versus separate `R(R(ab)+c)` | FloatLib §3.4: the FMA theorem is the single-rounding semantics `[verified-by-fetch]` |
| reduction schedule | the `ReductionTree`, or `sumInOrder` / `sumAlong` with accumulator format and order as arguments | FloatLib README: IEEE 754-2019 permits reductions with different association orders and wider accumulators `[verified-by-fetch]` |
| exceptional-value policy | signed zeros, NaN payloads, infinities, flags | FloatLib §3.1: real-valued equality loses signed zeros and NaN encodings `[verified-by-fetch]` |
| reference relation | bit identity, or NaN-equivalence, or a named ulp/abs bound | FloatLib TestFloat comparison used "reference NaN equivalence" `[verified-by-fetch]` paper §8.4 |
| device and launch protocol | which card, how many launches, hex width of printed bits | E4 logs; `check_determinism.py` hex-width artifact, §5.4 |

A kernel run is then a pair `(spec, observations)`. The verifier re-derives
the verdict from the observations. The stored verdict is checked, never
trusted — that is already `determinism-cert`'s V020 rule.
`[verified-by-fetch]` crates.io README of 0.1.3.

### 2.2 Determined by construction

The determined part is everything a pinned spec makes unique.

- **Pinned schedule.** FloatLib's `ReductionTree` records a nonempty
  reduction without choosing an arithmetic implementation. `(a+b)+(c+d)` and
  `((a+b)+c)+d` are two trees over the same four leaves, and in floating
  point they can round differently. Integer sums do not see the parentheses
  (`eval_eq_of_leaves_eq`); rounded floating-point addition does.
  `[verified-by-fetch]` https://lean-dojo.github.io/TorchLean/docs/FloatLib/Numerics/Reduction/Tree.html
- **Pinned per-op rounding.** Under nearest-even, FloatLib Theorem 1:
  `|R_{F,ne}(z) − z| ≤ ½ ulp_F(z)`. For `|z| ≥ 2^{1−b}` the relative error
  is at most `2^{−p}`. The relative bound does not hold in general in the
  subnormal range. `[verified-by-fetch]` paper §3.2.
- **Exact expansion of stored bits.** A binary16 or binary32 word is a
  dyadic rational. `fidelity-cert` already expands the stored binary16 scale
  exactly and does no rounding between the stored bits and the bound.
  `[verified-by-fetch]` fidelity-cert 0.1.2 README. `dyadic-exact` 0.1.0 is
  the estate crate for exact dyadic recomputation of FP16/BF16/FP8/NVFP4
  math `[verified-by-fetch]` crates.io API; it is a sibling witness, not one
  of the three named composition organs.
- **Guard and sticky jamming.** FloatLib Theorem 9: for `j+2 ≤ s`,
  `E_{s−j}(J_j(x)) = E_s(x)`. The hypothesis cannot be weakened to
  `j+1 ≤ s`: for `x=5, j=1, s=2`, `J_1(5)=3` and `E_1(3)=2 ≠ 1 = E_2(5)`.
  `[verified-by-fetch]` paper §6 / Theorem 9. This is a determined rounding
  invariant of a correctly implemented align-and-round path. It is a
  property of the spec implementation, and a certificate of a GPU kernel
  still has to measure the kernel.
- **Integer island.** E3 on this card: int32 reduction `ffdb763b`, INT8 MMA
  `8d131e91d99d03b7`, 0 divergent of 100 launches on each arm, GPU equal to
  the CPU oracle. `[measured]` `breakthroughs/rnd/gpu-mma-roofline/logs/`
  and `GPU-ROOFLINE-DETERMINISM-VERDICT.md`. Integer addition is the
  determined substrate; the float control exists to show the residual.

Determined-by-construction for a float kernel therefore means: the
certificate pins the spec, the verifier recomputes the pinned schedule in
the named format and rounding attribute (or checks a bit-identical replay
of that pinned run), and any observation that required an unpinned choice
is moved to the residual.

### 2.3 Residual bounded

The residual is everything the spec leaves free, plus the rounding error
the spec itself admits.

- **Local residual.** Mixed model, FloatLib eq. (5):
  `|R_F(z) − z| ≤ u|z| + η` with `u = 2^{−p}` and `η = x_min^sub / 2`.
  `[verified-by-fetch]` paper §3.5.
- **Reduction residual.** For a tree of depth `d`,
  `|Ŝ − Σ xᵢ| ≤ ((1+u)^d − 1) Σ |xᵢ|`. Sequential accumulation has
  `d = n−1`; a balanced reduction has `d = ⌈log₂ n⌉`. The sharper
  nearest-even sequential bound is `(n−1) u Σ |xᵢ|` (Rump); the dot-product
  bound is `n u Σ |xᵢ yᵢ|` under the stated normal-product hypothesis.
  `[verified-by-fetch]` paper §3.5 and FloatLib README.
- **Schedule residual, measured.** When the spec does **not** pin the
  schedule, two finite schedules over the same inputs can differ by at most
  the sum of their error budgets
  (`abs_toReal_eval_sub_eval_le`). That is a bound, and E4 shows the bits
  can still differ inside it. The measured fraction of orderings that
  change bits is the residual's empirical companion, printed with its
  denominator. `[verified-by-fetch]` Reduction.Tree docs; `[measured]` E4.
- **Enclosure residual.** `interval-core` returns a superset of the true
  image. `fidelity-cert` places that enclosure in a scaled integer domain
  whose unit is `2^{−32}` of the block scale, and widens by half a ulp per
  decoder arithmetic step. The same pattern is the residual carrier for a
  float kernel: name the scale, enclose outward, refuse a bound that
  admits every ordering. `[verified-by-fetch]` both READMEs.

The split, stated as the certificate must print it:

```
determined:  spec fields pinned; pinned-schedule bits; exact dyadic expansion
residual:    rounding bound (half-ulp / mixed / depth-d); enclosure width;
             orderings_differing_from_reference / orderings_tested
```

A bitwise claim is admissible only when the determined part includes the
schedule. A bounded-agreement claim is the honest class when the schedule
is free or the comparison is against a real reference. FAIL is a
certifiable result.

---

## 3. FloatLib deep dive (arXiv 2609.19352)

### 3.1 What the paper is

George, Adkisson, Anandkumar. *FloatLib: Verified Floating-Point Arithmetic
and Numerical Computation in Lean.* arXiv:2609.19352, cs.LO / cs.PL.
Submitted 2026-09-16. Latest version v2, 2026-12-04.
`[verified-by-fetch]` https://arxiv.org/abs/2609.19352 and the v2 HTML
https://arxiv.org/html/2609.19352v2

The abstract states a Lean 4 framework for IEEE binary and decimal, posits,
P3109, and low-precision / block-scaled formats; parameterized rounding,
exactness, and error theorems; certified implementations proved equivalent
to a common reference specification; tactics `float_decide`, `interval`,
and `roundoff`. It reports tests of the reference arithmetic on **over 100
million** cases. `[verified-by-fetch]` abstract. The reverse-actualization
note's "more than 102 million" is a rounding of that abstract phrase; the
paper's Table 9 prints the counted figure **127,741,704**. This scout uses
the counted figure.

Repo: https://github.com/lean-dojo/FloatLib
Docs: https://lean-dojo.github.io/FloatLib/
Trust: https://raw.githubusercontent.com/lean-dojo/FloatLib/main/TRUST.md
`[verified-by-fetch]` GitHub page this session reported 0 stars / 0 forks.
Star count is a metadata snapshot, not a quality measure.

### 3.2 The contract that matters for a certificate

For a format `F`, a certified implementation `B_F` of an operation with
reference specification `S_F` satisfies `∀ a, B_F(a) = S_F(a)`, and
equality includes encoded results and, where applicable, status flags.
`[verified-by-fetch]` paper §1, equation (1). Public operation, kernel
implementation, and reference specification are related by
`A_F^o(a) = S_F^o(a) = K_F^o(a)`. `[verified-by-fetch]` paper §4.

The paper is explicit about the limit of that contract: "Refinement
establishes equality to the formal reference semantics; the latter are
reviewed against the standards and tested against independent
implementations, not proved fully conformant to the standards."
`[verified-by-fetch]` paper §3.1. Limitations: "Full IEEE 754-2019
conformance is not established"; "The refinement contract does not
establish compiler or hardware correctness." `[verified-by-fetch]` paper
§8 / Limitations.

That is the same honesty a `float-rounding-cert` README has to print.
A Lean refinement of FloatLib's own software model is a theorem about
FloatLib. A GPU kernel on sm_89 is a measurement.

### 3.3 Rounding, error, reductions

Covered in §2. Additional facts used by the crate spec:

- FMA is single rounding: `R_F(ab+c)`, not `R_F(R_F(ab)+c)`.
  `[verified-by-fetch]` paper §3.4.
- Sterbenz: finite positive IEEE operands with `y/2 ≤ x ≤ 2y` subtract
  exactly, including subnormal differences. `[verified-by-fetch]` paper §3.4.
- Exact widening is characterized by `FloatFormat.Extends` (bfloat16 →
  binary32, E4M3 → binary16). `[verified-by-fetch]` paper §3.4.
- `Model.sum` accumulates without error and rounds only once. The
  `ReductionTree` API is the repeatedly rounded path. A certificate that
  cites an exact-accumulator bound for a kernel that rounded at every add
  is refused. `[verified-by-fetch]`
  https://lean-dojo.github.io/TorchLean/docs/FloatLib/Floats/Formats/BinaryInterchange/Reduction/Tree.html
- IEEE 754-2019 §9.4 lets a reduction associate in any order and evaluate
  in any wider format. `Model.reduceAlong acc out term schedule` adds along
  the schedule in accumulator format `acc` and converts to `out`.
  `sumAlong`, `sumAbsAlong`, `sumSquareAlong`, and `dotAlong` are
  `reduceAlong` at those term maps. `sumInOrder` is the left-to-right
  loop. `[verified-by-fetch]` FloatLib `THEOREMS.md`
  https://raw.githubusercontent.com/lean-dojo/FloatLib/main/FloatLib/Floats/THEOREMS.md
  and the GitHub README.

### 3.4 TestFloat campaign (vendor-claim, counted)

Paper §8.4 and Table 9: **127,741,704** Berkeley TestFloat level-1 vectors,
**210** campaigns, **0** mismatches, on result and flags under the
reference NaN equivalence. Campaigns cover binary16, binary32, binary64,
binary128, and conversions involving bfloat16. Breakdown:

| operations | campaigns | vectors | mismatches |
|---|---:|---:|---:|
| arithmetic, comparisons, rest | 148 | 5,045,232 | 0 |
| conversions between formats | 42 | 31,512 | 0 |
| fused multiply-add | 20 | 122,664,960 | 0 |
| all | 210 | 127,741,704 | 0 |

`[verified-by-fetch]` of the paper table. `[vendor-claim]` for the
execution: this scout did not re-run TestFloat, SoftFloat, or FloatLib.

Berkeley TestFloat itself: "tests designed to check the fundamental
soundness of a floating-point implementation"; "not especially good at
testing difficult rounding cases for divisions and square roots"; compares
against SoftFloat; current release 3e (2018 January).
`[verified-by-fetch]` https://www.jhauser.us/arithmetic/TestFloat.html

So a TestFloat-style arm in our simulation is a per-op rounding check
against a named spec. It is the wrong instrument for E4's question, which
is whether two legal schedules of the same sum produce the same bits.

### 3.5 Trust surface

`TRUST.md`: library theorems are checked by Lean's kernel; axioms are
`propext`, `Classical.choice`, `Quot.sound`. Compiled execution trusts the
compiler. `Configured.NativeFPU.Unchecked` is host binary32/binary64 and
carries no refinement theorem. `native_decide` appears at 47 test sites;
library proofs use none. Comparisons with MPFR, SoftFloat, TestFloat, and
timings "can show a disagreement; they prove nothing."
`[verified-by-fetch]` TRUST.md.

Kernel figure from the paper: `float_decide` checks a binary64 dot product
of 1,000 pairs in 0.157 s, against 0.730 s for Flocq under `vm_compute`.
`[verified-by-fetch]` paper §8. `[vendor-claim]` for the timing.

### 3.6 What FloatLib gives this crate, and what it does not

Gives: the spec vocabulary, the reduction-tree residual, the per-op
rounding theorems, and a counted TestFloat campaign a stranger can try to
replay.

Does not give: a certificate of our CUDA kernel, a measurement of E4, a
claim that sm_89 rounded correctly, or a runtime we should link. The
optional second-witness path is: emit a closed statement about a pinned
software recompute, and let a stranger check it in FloatLib. That path is
P5-shaped and stays optional.

---

## 4. realfp deep dive (schlafly1/realfp, PyPI 0.3.2)

### 4.1 Identity and release

PyPI JSON, fetched this session: version **0.3.2**, uploaded
**2026-12-31T02:20:23.623027Z**, 31 files, not yanked. Summary: "Python
front end for realfp: untrusted certificate search in Python, proved
checking in Lean 4." Author: Roger Schlafly. License: Apache-2.0.
`[verified-by-fetch]` https://pypi.org/pypi/realfp/json and
https://pypi.org/project/realfp/

The PyPI HTML description and the package's own long description still
contain the stale sentence "until then PyPI still has 0.3.1". The JSON
`info.version` and the Version History table both show 0.3.2 live. This
scout trusts the JSON version field and the upload timestamp.
`[verified-by-fetch]`

GitHub: https://github.com/schlafly1/realfp — 0 stars / 0 forks on this
fetch. `[verified-by-fetch]`

### 4.2 Architecture: untrusted search, proved check

README: tactics are checked by the Lean kernel and depend only on
`propext`, `Classical.choice`, `Quot.sound`. Hardware directed rounding
(IEEE 754 binary64). `(precision := 128)` switches to 128-bit dyadic
arithmetic, still kernel-checked. Core package `realfp_core` has no
Mathlib dependency. `[verified-by-fetch]`
https://raw.githubusercontent.com/schlafly1/realfp/main/README.md

SOUNDNESS.md states the split in the form this crate should copy:

1. **Search (untrusted).** Compiled code looks for a certificate. A bug
   here can only make the tactic fail.
2. **Check (trusted).** A Boolean checker, proved sound, is run on the
   certificate. Default close is `decide +kernel`.

`[verified-by-fetch]`
https://raw.githubusercontent.com/schlafly1/realfp/main/docs/SOUNDNESS.md

Python side: `Result.proved` is true only if Lean exited 0, the
declarations compiled, and `#print axioms` shows only the three standard
axioms (plus the `native_decide` axiom if native mode was used; then
`Result.trust == "native"`). `[verified-by-fetch]` PyPI description.

### 4.3 Trust tiers — the claim-class template

TRUST_MODELS.md names seven grid tiers: `kernel`, `lean`, `iv`, `iv-tape`,
`c`, `iv-gpu`, `gpu`. The theorem statement never depends on the tier. A
lower tier trusts less and is usually slower. `#print axioms` cannot tell
`lean`, `iv`, `iv-tape`, and `c` apart, because all four close with
`native_decide`. `[verified-by-fetch]`
https://raw.githubusercontent.com/schlafly1/realfp/main/docs/TRUST_MODELS.md

LIMITATIONS.md: large-matrix `Interval64.Lin`, matrix exponential, sparse
CSR, all `…Gpu` variants, and non-kernel `interval_grid` tiers close only
with `native_decide` and trust the Lean compiler and the C (or GPU)
kernels. `[verified-by-fetch]`
https://raw.githubusercontent.com/schlafly1/realfp/main/docs/LIMITATIONS.md

0.3.2 soundness fix (CHANGELOG, 2026-12-30): packed tapes of `iv-tape` /
`iv-gpu` now carry a proof that they belong to the atoms being proved.
Before the fix, "with the tapes of `x ≤ 5` one could prove `x ≤ 0` on
`[1, 2]`, and so `False`." `[verified-by-fetch]`
https://raw.githubusercontent.com/schlafly1/realfp/main/CHANGELOG.md

That incident is the reason a `float-rounding-cert` observation tape must
be bound to the spec it claims to witness. A digest of unbound bytes is
not a certificate.

### 4.4 Comparison with FloatLib

COMPARISONS.md: FloatLib is "a Lean 4 library of software IEEE-754 models
with proved rounding, status flags, and kernel-checked tools"; its
directed interval arithmetic uses software floats; "It has no hardware
directed rounding." realfp uses hardware directed rounding (AVX-512
embedded rounding on x86_64, RN plus an exact error term on arm64). "A
completed head-to-head timing of Interval64 against FloatLib's software
intervals was not found in the notes on disk, so no such speed ratio is
reported here." `[verified-by-fetch]`
https://raw.githubusercontent.com/schlafly1/realfp/main/docs/COMPARISONS.md
`[vendor-claim]` for the timings that page does report (those are against
LeanCert, on named machines, not re-run here).

### 4.5 What realfp gives this crate, and what it does not

Gives: the claim-class template (kernel versus native; search untrusted,
check proved); the rule that a tape must belong to the atoms; an optional
external checker for a real-valued enclosure our `interval-core` asserts.

Does not give: a rounding certificate of a GPU float kernel; a TestFloat
campaign; a measurement of E4. realfp proves facts about `ℝ` with interval
arithmetic. FloatLib proves facts about encoded floating-point words.
`float-rounding-cert` needs both questions kept separate: "did this kernel
round as the spec says?" and "does this enclosure contain the real
residual?"

---

## 5. Our organs and the E4 control

### 5.1 determinism-cert 0.1.3 (Rust) and 0.1.0 (Python)

crates.io API, fetched this session: default version **0.1.3**, published
2026-12-31T07:59:34Z, MSRV **1.75**, checksum
`a0e3a3fd22fff6e8af75fa423fdc148dfb9615d90e1a6daedbb0a0640585978c`,
repository https://github.com/SuperInstance/determinism-cert.
`[verified-by-fetch]` https://crates.io/api/v1/crates/determinism-cert

Two packages share the name. PyPI `determinism-cert` is **0.1.0**, claim
classes `bit-identical` / `bounded-agreement`, predicate
`https://superinstance.dev/attestation/determinism/v1`.
`[verified-by-fetch]` https://pypi.org/pypi/determinism-cert/json
The Rust crate is the 0.1.3 organ named by project 3. Its claim classes
are `bitwise` / `ulp` / `abs`. FAIL verdicts are certifiable results.
`[verified-by-fetch]`
https://raw.githubusercontent.com/SuperInstance/determinism-cert/main/rust/README.md
and https://crates.io/api/v1/crates/determinism-cert/0.1.3/readme

Limits that bind the composition:

- No Ed25519. Envelopes issue unsigned. `[verified-by-fetch]` README.
- E030 refuses floats in claim-verdict data. Values travel as hex bit
  patterns or decimal strings. `[verified-by-fetch]` README.
- `abs` re-derivation is exact for `f16` and integer dtypes; `f32`/`f64`
  abs claims return **E070**. `bitwise` and `ulp` are exact for all dtypes.
  `[verified-by-fetch]` README.
- The GitHub root README is still the Python README; the Rust README is
  `rust/README.md`. `[verified-by-fetch]` of both URLs this session
  (root fetch was done in the prior slice of this scout; rust README
  re-fetched).

`float-rounding-cert` therefore records float observations as bit patterns
(`values_b64` or hex), uses `bitwise` for a pinned-schedule claim, uses
`ulp` for a bounded claim, and routes any `f32`/`f64` `abs` re-derivation
through a path that does not ask Rust 0.1.3 to do what it returns E070
for. The Python sibling can re-derive `abs`; that is a second witness,
not a silent substitution.

### 5.2 fidelity-cert 0.1.2

crates.io: **0.1.2**, published 2026-12-31T11:08:42Z, MSRV 1.70, checksum
`42835a9212af296ef8d61beb5545d286b91eccc87997fe772c54ac42b2d651e0`.
Depends on `interval-core`. `[verified-by-fetch]`
https://crates.io/api/v1/crates/fidelity-cert

README claim: 0 escapes over 100,000 blocks (3,200,000 elements). Format-
step claim: **FAIL**, 14,231 / 100,000 at ratio `> 1.00`, beside 0 /
100,000 at the unchanged `> 1.01` code gate; max ratio 1.004464525. The
1.01 gate was not moved. `[verified-by-fetch]`
https://crates.io/api/v1/crates/fidelity-cert/0.1.2/readme
`[vendor-claim]` / crate self-report: this scout did not re-run the
100,000-block campaign. Nightshift rule: crate RESULTS counts remain crate
self-reports unless a crate was re-run.

Bound path facts the composition reuses:

- no floating-point arithmetic in the bound path;
- stored binary16 scale expanded exactly;
- decoder rounding bounded by half a ulp per arithmetic step;
- enclosure in a scaled integer domain, unit `2^{−32}` of the block scale;
- slack assumes a correctly-rounded decoder;
- binary32 subnormals below `2^{−126}` need denominator `2^{149}` and are
  rejected with `CertError::Overflow`.

`[verified-by-fetch]` README.

The GGUF API (`certify_block`, `QuantKind`, 32-element blocks) is the
wrong front door for a GEMM or a reduction. The composition reuses the
*pattern* (digest-bound bytes, exact expansion, half-ulp slack, scaled
`interval-core` enclosure, verify by re-derivation) and does not call
`fidelity-cert` as if it certified a float kernel.

### 5.3 interval-core 0.1.3

crates.io: **0.1.3**, published 2026-12-31T11:14:54Z, MSRV 1.70, checksum
`29946b37b9ac23f646563efc2433748b46439841233b3e97f6dff8d81d02e4eb`.
`[verified-by-fetch]` https://crates.io/api/v1/crates/interval-core

README: checked `i128` endpoints, outward rounding, enclosure and
determinism, no floating point, `no_std`, `forbid(unsafe_code)`. "Endpoints
are integers. … if you need exact reals or sub-unit resolution, this crate
is the wrong tool." Live validation print: conformance 0 / 1,949
containment-checked (2,634 recorded, 21 skipped); property 0 / 14,277
containment-checked beside 5,352 / 99,277 not containment-checked.
`[verified-by-fetch]`
https://crates.io/api/v1/crates/interval-core/0.1.3/readme
Crate self-report; not re-run here.

A float residual is finer than 1.0. The composition therefore names a
scale (the fidelity-cert precedent is `2^{−32}` of a block scale; a
binary32 reduction residual needs a scale that can represent the local
ulp) and refuses an unscaled enclosure.

### 5.4 E4 float control — the discriminating measurement

Device: NVIDIA GeForce RTX 4050 Laptop GPU, sm_89. Logs under
`breakthroughs/rnd/gpu-mma-roofline/logs/`. This scout read the logs and
the sources; it did not re-launch. `[measured]` in those logs.

Input: `kReduceN = 1 << 20` = 1,048,576 float32 elements, seed shared with
`cpu_oracle.c`. Fixed order: thread `tid` sums `tid, tid+256, …`; warp XOR
butterfly; thread 0 adds 8 warp totals. Chunked order: thread `tid` owns a
contiguous chunk. `[measured]` `determinism_float.cu`, `roofline_common.h`,
`cpu_oracle.c`.

| metric | recorded value | denominator / note |
|---|---|---|
| D1 launch-divergent, fixed order | 0 | of 100 launches |
| D1 MMA k16 / k8-split | 0 / 0 | of 100 launches each |
| fixed-order bits | `c412e99c` | GPU printed `00000000c412e99c` |
| chunked-order bits | `c412e998` | GPU printed `00000000c412e998` |
| D2 order bits differ | 1 | of 1 pairwise comparison of 2 orderings |
| D2 ULP as printed | 2.14748e+09 | see below |
| D2 ULP on the float32 grid | **4** | bit delta `c412e99c − c412e998` = 4; re-derived this session |
| D3 relerr vs double | fixed 9.0935e−07, chunked 4.93898e−07 | reference −587.64961210498586 |
| D4 MMA k16 vs k8 bits differ | 0 | of 1 pairwise comparison of 2 granularities |
| D4 max abs err vs double | 2.04781e+10 | equals `E4_D4_MMA_REF_SCALE`; lossy |
| control | FIRES | order-sensitive AND lossy |

`[measured]` `logs/E4.txt`, `logs/oracle.txt`, `logs/verdicts.txt`.

Three instrument facts the certificate must carry:

1. **Hex width.** `determinism_float.cu` prints bits with `print_u64`, so
   the GPU log holds `00000000c412e99c`. The CPU oracle prints `c412e99c`.
   `check_determinism.py` compares the strings and FAILs "float reduction
   reproducible against CPU under the SAME order". The bits match after
   the leading zeros are stripped. `GPU-DEEP-SCOUT.md` and
   `integer-island-cert` already recorded that FAIL as a hex-width
   artifact. `[measured]` logs; `[verified-by-fetch]` of those notes.
   A certifier that treats the string FAIL as a device disagreement is
   refused. A certifier that ignores a real bit disagreement because some
   other FAIL was an artifact is also refused. Canonical form is the
   8-digit binary32 word.
2. **ULP unit.** `ulp_distance` in `determinism_float.cu` casts the
   float32 results to `double` and divides by the *double* ulp. At
   magnitude ≈ 587.65 the float32 ulp is `2^{−14} = 6.103515625e−05` and
   the float64 ulp is `2^{−43}`. Four float32 ulps equal `2^{31}` float64
   ulps, which is the printed `2.14748e+09`. `[measured]` re-derived this
   session from the two bit patterns. `integer-island-cert` 0.1.0 records
   the honest unit: "The two orders differ by 4 float32 units in the last
   place." `[verified-by-fetch]`
   https://raw.githubusercontent.com/SuperInstance/integer-island-cert/main/README.md
   The certificate prints the unit beside the number.
3. **Denominator of the order metric.** E4 compares **two** reduction
   orderings and **two** MMA granularities. The requested fraction
   `orderings changing bits / orderings tested` is currently
   **1 / 2** on the reduction arm (chunked differs from the pinned fixed
   order) and **0 / 2** on the MMA arm. Those denominators are too small
   for the metric project 3 asked for. §8 expands them.

CPU oracle, same seeds, same orders: `ORACLE_FLOAT_FIXED=c412e99c`,
`ORACLE_FLOAT_CHUNKED=c412e998`, `ORACLE_FLOAT_ORDER_BITS_DIFFER=1`.
`[measured]` `logs/oracle.txt`. Same-order GPU bits match the oracle.
The control fires because the two orders differ and the results are lossy
against the double reference.

`integer-island-cert` 0.1.0 packages the same measurement: float control
class `bounded-agreement`, "1 divergent of 101 launches; 2 distinct
result(s) of 103 records", control fires true. crates.io 0.1.0, published
2026-12-31T11:55:46Z. `[verified-by-fetch]` crates.io API and README.
The 103 records are 100 fixed-order launches + 1 chunked observation +
CPU fixed + CPU chunked, as the crate describes its collapse of launch
determinism and GPU-versus-oracle into one distinct-digest count.
`[inferred]` from the README summary line and the E4 launch counts.

D4 did not show MMA order sensitivity on this 16×8×16 tile (0 / 2
granularities). The island justification on this card rests on the
reduction arm. A later campaign that finds MMA order sensitivity records
it; this scout does not invent it.

### 5.5 What is already certified, and the gap

Certified today, on one card, for named kernels:

- integer reduction and INT8 MMA: bit-identical, 0 / 100, GPU = CPU;
- float reduction: launch-stable at 0 / 100 on the fixed order, and
  order-sensitive at 1 / 2 tested reduction orderings, 4 float32 ulps
  apart, lossy against the double reference.

Uncertified today: a general float kernel's rounding against a named spec;
a TestFloat-style per-op campaign on our kernels; a multi-ordering
fraction with a denominator larger than 2; a residual enclosure of a
reduction or a GEMM in `interval-core`'s scaled domain.

---

## 6. Crate spec — `float-rounding-cert`

`[design]`. Unbuilt. Composes published organs. Scout only.

### 6.1 Identity

- Name: `float-rounding-cert`
- Role: certify a float kernel's rounding and reproducibility against a
  named spec, with the exact-substrate split printed on the certificate.
- Composes: `determinism-cert` 0.1.3, `fidelity-cert` 0.1.2,
  `interval-core` 0.1.3.
- Optional witnesses, never runtime deps: FloatLib, realfp, `dyadic-exact`
  0.1.0, `integer-island-cert` 0.1.0, the Python `determinism-cert` 0.1.0
  sibling.
- MSRV: 1.75, inherited from `determinism-cert` 0.1.3. `fidelity-cert` and
  `interval-core` are 1.70; the composition cannot honestly declare 1.70.
- `forbid(unsafe_code)`. No third-party crates beyond the three named
  organs and what those organs already pull (`fidelity-cert` →
  `interval-core`).
- Publish: root only, after the gate battery. This scout publishes
  nothing.

### 6.2 Certificate fields

```
schema:            float-rounding-cert/1
spec:              format, rounding, fma, schedule, accumulator,
                   exceptional_policy, reference_relation
artefact:          kernel name, source digest, binary digest, device
determined:        pinned_schedule_bits, dyadic_expansion_digest,
                   launch_divergent / launches
residual:          rounding_bound, enclosure {low, high, scale},
                   orderings_differing_from_reference / orderings_tested,
                   distinct_bit_patterns / observations
claim_class:       bitwise | ulp | bounded-agreement | FAIL
control:           E4-shaped unpinned-order arm; must be present
verdict:           re-derived; stored verdict checked
non_claims:        list, §6.6
```

Observations travel as canonical bit patterns. Hex width is fixed at the
format width (8 digits for binary32). Floats are refused in claim-verdict
data, matching E030.

### 6.3 How the three organs compose

**`determinism-cert` 0.1.3** issues the claim-classed envelope.

- Pinned-schedule replay, same bits across launches and against the
  reference recompute → `bitwise`.
- Unpinned schedule, or a comparison against a real reference → `ulp` or
  bounded-agreement, with the observed bound recorded.
- E4 unpinned-order pair → FAIL of `bitwise`, which is a certifiable
  result. The float control must fail the stronger claim, the same rule
  `integer-island-cert` already uses.
- Verifier re-derives. V020. Tamper fails.

**`fidelity-cert` 0.1.2** contributes the residual-enclosure pattern, not
the GGUF front door.

- Bind the observation bytes by SHA-256.
- Expand stored words exactly to dyadics.
- Allow half-ulp slack per named rounding step, and only under the
  correctly-rounded hypothesis, printed as a hypothesis.
- Keep the format-step FAIL (14,231 / 100,000) in the estate record; this
  crate does not reopen that gate.

**`interval-core` 0.1.3** carries the enclosure.

- Named scale, chosen so the local ulp of the working format is an
  integer number of scale units.
- Outward rounding. Overflow / underflow / empty are typed results.
- A bound whose width admits every ordering of the E4 control is vacuous
  and is refused.

### 6.4 Verifier algorithm (design)

1. Parse the spec. Refuse a missing field.
2. Canonicalize observation bits to the format width.
3. Re-derive the `determinism-cert` verdict from the observations.
4. If the claim is `bitwise`, require a pinned schedule in the spec and
   require every observation of that schedule to match.
5. Recompute the residual enclosure from the spec and the input digest;
   refuse a stored enclosure that disagrees.
6. Require the control arm. If the control PASSes `bitwise` on an
   unpinned E4-shaped reduction, refuse the certificate (vacuous).
7. Print every rate with its denominator. Refuse a rate that lacks one.

Search (running the kernel, generating vectors) is untrusted. Check
(re-deriving the verdict, re-expanding bits, re-computing the enclosure)
is the trusted path. That is realfp's split, applied to our organs.

### 6.5 Claim classes this crate may emit

| class | admissible when | E4 unpinned reduction |
|---|---|---|
| `bitwise` | spec pins the schedule; observations match | FAIL, certifiable |
| `ulp` | spec names an ulp bound and a unit (float32 ulp, not float64 ulp) | admissible if the bound covers 4 float32 ulps on this input |
| `bounded-agreement` | residual enclosure contains every observed result | admissible if the enclosure is non-vacuous |
| refused | missing spec field, hex-width compare, unscaled enclosure, vacuous control, IEEE-full-conformance wording | — |

### 6.6 Non-claims the README must print

- Full IEEE 754-2019 conformance is not established. FloatLib says the
  same of its own model.
- Compiler and hardware correctness are not established. TRUST.md says
  the same of FloatLib's compiled path. realfp's native tiers say the
  same of `native_decide`.
- One card, one driver, one input, until remeasured. E4 is RTX 4050
  sm_89.
- `interval-core` endpoints are integers; the enclosure is in a named
  scaled domain.
- `determinism-cert` 0.1.3 returns E070 on `f32`/`f64` `abs`.
- `fidelity-cert` certifies GGUF blocks; this crate does not reuse that
  API as a GEMM certifier. The format-step claim remains FAIL at
  14,231 / 100,000.
- Understanding-per-compute is not claimed. Default is claim A.
- TestFloat agreement, if later measured, is a test. It proves nothing
  about schedules the vectors do not name. FloatLib TRUST.md: comparisons
  "can show a disagreement; they prove nothing."
- Cross-device reproducibility is a per-device measurement, re-run on
  each named device.

### 6.7 Optional second witnesses

- **FloatLib.** A stranger checks a closed statement about the software
  recompute of the pinned schedule (`sumInOrder` / `sumAlong` /
  `ReductionTree`). Kernel check, standard axioms. Does not attest the
  GPU.
- **realfp.** A stranger checks that a real residual lies in the stated
  enclosure. Kernel tier when the tree is small enough; native tier
  labeled as native. Does not attest per-op rounding of the GPU kernel.
- **`dyadic-exact`.** Exact recompute of low-precision dots, as a disjoint
  software witness.
- **Python `determinism-cert`.** `abs` re-derivation the Rust crate
  refuses with E070.

Disagreement between two witnesses is a published result. The crate stops
until the disagreement is explained. That is P5's kill, reused here as a
witness rule.

---

## 7. Claim A — validity / reproducibility-per-FLOP

The exact-substrate thesis, as refined in `NEXT-PHASE-PLAN.md`, defaults
to claim A: the win is a checkable validity or reproducibility statement
per FLOP spent, with high prior. Claim B, understanding-per-compute, has
low prior and is not the default. `[verified-by-fetch]`

For this direction, claim A means:

- A stranger spends FLOPs to re-derive the verdict, re-expand the bits,
  and re-check the enclosure.
- The numerator is the number of spec clauses whose re-derived verdict
  matches the stored verdict, plus the control arm behaving as the
  discriminating control requires.
- The denominator is the FLOPs (or, until FLOPs are instrumented, the
  named work units: vectors checked, orderings evaluated, launches
  replayed) spent on that re-derivation.
- A kernel that is fast and uncertified scores nothing on this metric.
- A certificate that PASSes without a re-derivation scores nothing.

No FLOP count is reported in this scout. Inventing one would violate the
rule that unmeasured quantities stay unmeasured. The simulation in §8
records work units with denominators; a later builder may add a FLOP
instrument and must then print FLOPs beside the validity count.

Claim B would ask whether certifying the rounding frees capacity for a
harder residual. That question is out of scope until claim A has a
measured certificate. `[design]`

---

## 8. Pre-registered simulation

`[design]`. Unrun. Kills freeze before any vector is generated or any
kernel is launched. A negative is a deliverable. No kill is re-tuned
after measuring. Instrument failure (bridge down, hex-width mismatch,
wrong ULP unit) is recorded as instrument failure and is not a result.

Scratch: `TMPDIR=/home/proart/tmp`. GPU lock and bridge gate as in
`GPU-ROOFLINE` / house GPU notes, if a later builder runs the device
arms. This scout does not run them.

### 8.1 Arms

**Arm T — TestFloat-style per-op vectors.**
Named spec: binary32, round-to-nearest-even, separate mul and add (FMA
off) unless the vector names FMA. Operations: add, sub, mul, div, sqrt,
and fma as its own campaign. Vectors: a frozen, digest-named subset in
the TestFloat style (specials, subnormals, rounding boundaries, plus a
seeded random fill). SoftFloat or an independent correctly-rounded
reference supplies expected bits and flags. This scout does not download
or run TestFloat; the builder pins the generator digest before the run.

Print:

- `agreements / vectors_tested`
- `disagreements / vectors_tested`
- `refused / vectors_scheduled`
- `skipped / vectors_scheduled`

A disagreement is a result. The campaign does not drop it.

**Arm R — pinned-schedule reproducibility.**
The E4 fixed-order reduction, 100 launches, same seed, same 1,048,576
elements. Canonical 8-digit bits. Print `divergent / 100` and
`gpu_matches_cpu_same_order` as a boolean beside the two bit patterns.

**Arm O — order-sensitivity, the discriminating control.**
Frozen ordering set, denominator declared now:

| id | schedule | role |
|---|---|---|
| O0 | E4 fixed strided order | reference |
| O1 | E4 chunked contiguous order | the already-measured pair |
| O2 | sequential left-to-right, one thread | depth `n−1` |
| O3 | reverse sequential | different leaf order |
| O4 | pairwise balanced tree | depth `⌈log₂ n⌉` |
| O5–O20 | 16 permutations, SplitMix64 seeds `0xF10A7000 + k` for `k = 0..15`, Fisher–Yates | sampled orders |

`orderings_tested = 21`. Reference = O0. Print:

- `orderings_differing_from_reference / 21`
- `distinct_bit_patterns / 21`
- for each ordering, the canonical bits and the float32-ulp distance
  from O0
- D3-style relerr against the double reference, per ordering
- `refused / 21`, `skipped / 21`

The already-measured slice of this arm is O0 versus O1: bits differ,
distance 4 float32 ulps, 1 / 2 on the two-ordering set E4 actually ran.
`[measured]` E4. The other 19 orderings are unmeasured.

**Arm M — MMA granularity, recorded beside, not substituted.**
E4 D4: k16 versus k8-split, 0 / 2 granularities differed on this tile.
`[measured]`. The simulation re-records D4 and does not treat a 0 / 2
MMA result as a substitute for Arm O.

**Arm C — vacuity control.**
A candidate certifier is given the O0/O1 pair and asked for `bitwise`.
The expected verdict is FAIL. A PASS refuses the certifier.

**Arm I — integer island, companion.**
E3-shaped integer reduction, 100 launches. Expected: 0 / 100 divergent,
bits `ffdb763b`. This arm shows the determined substrate still holds
under the same launch protocol. It is a companion, not a float result.

### 8.2 Kills (frozen)

- **K-T1.** Arm T records any disagreement and the certificate still
  claims per-op `bitwise` agreement with the named spec. Kill fires.
- **K-T2.** Arm T prints a rate without its denominator. Kill fires.
- **K-O1.** Arm C: the certifier PASSes `bitwise` on the unpinned O0/O1
  pair. Kill fires. The certifier is vacuous.
- **K-O2.** Arm O reports `orderings_differing_from_reference` without
  `/ 21`, or changes the ordering set after seeing bits. Kill fires.
- **K-O3.** Arm O uses float64 ulps as if they were float32 ulps, or
  prints `2.14748e9` without naming the unit. Kill fires.
- **K-O4.** The residual enclosure is widened until it admits every
  ordering in Arm O, and the certificate still claims a bound. Kill
  fires. Vacuous enclosure.
- **K-R1.** Arm R compares hex strings of different widths and treats
  the mismatch as a device disagreement, or ignores a real bit
  disagreement. Kill fires.
- **K-S1.** The certificate wording claims full IEEE 754-2019
  conformance, or compiler correctness, or hardware correctness. Kill
  fires.
- **K-S2.** An `f32` `abs` claim is re-derived by `determinism-cert`
  0.1.3 and the E070 refusal is treated as a PASS. Kill fires.
- **K-S3.** `interval-core` is asked to enclose a float residual with
  no named scale. Kill fires.
- **K-S4.** `fidelity-cert`'s GGUF `certify_block` is cited as the
  certificate of a reduction or a GEMM. Kill fires.
- **K-A1.** The write-up reports claim B (understanding) as the result
  of this simulation. Kill fires. Default remains claim A.

Honest negatives that are **not** kills:

- Arm O finds `orderings_differing_from_reference = 0 / 21` on some
  other input. Record it. E4's control is input-dependent; RUNBOOK
  already says a non-fire is an honest negative for that dataset.
- Arm T finds disagreements. Record them with the denominator. That is
  the campaign working.
- Arm M stays at 0 / 2. Record it.

### 8.3 What the simulation is for

Arm T asks whether each named operation rounded as the spec says.
Arm O asks whether the spec pinned the schedule, using E4 as the
discriminating control. Arm C asks whether the certifier can fail.
Together they are the pre-registered test of claim A: after the run, a
stranger can re-derive every printed verdict from the retained
observations, and every rate still carries its denominator.

Until that run exists, the only measured float-rounding facts this
estate owns are the E4 numbers in §5.4.

---

## 9. Rank, cost, and what would falsify the direction

Project 3 is ranked third in the reverse-actualization note, behind
claim-sufficiency-cert and proof-verification-receipt. This scout does
not re-rank the list. `[verified-by-fetch]` of that note.

Cost, qualitative, unmeasured: Arm T is CPU. Arm R and Arm O need the
GPU bridge and the house lock if they re-launch E4-shaped kernels; the
CPU oracle can evaluate all 21 orderings without the device, and a
device replay is a separate arm. FloatLib and realfp witnesses need a
Lean toolchain the estate already tracks as churning (deep-dive §5.4
item 7). `[inferred]`

The direction is falsified as a *crate worth building* if K-O1 cannot
be made to fire on a deliberately vacuous certifier (the control is
broken), or if the three organs cannot carry the spec fields without
reimplementing FloatLib. It is falsified as a *claim about this card*
only by a new measurement. This scout makes neither falsification: it
builds nothing and launches nothing.

---

## 10. What this scout did not verify

- FloatLib's 127,741,704 TestFloat vectors. Counted in the paper table;
  not re-run. `[vendor-claim]`
- FloatLib kernel timings, MPFR comparisons, Flocq speedups.
- realfp's LeanCert timings, 8-point Coulomb builds, four-body builds.
- Any realfp or FloatLib proof. No `lake build` was run.
- `determinism-cert`, `fidelity-cert`, `interval-core` test suites. Not
  re-run. README numbers are crate self-reports.
- E1–E4. Not re-launched. Numbers cited from logs dated 2026-12-31.
- The 21-ordering campaign. Designed, unrun.
- Cross-card or cross-driver reproducibility.
- Jev verification of this note. Tools absent from the catalog.
- GitHub star counts beyond the 0 / 0 snapshots on the two frontier
  repos at fetch time.

---

## 11. Sources

FloatLib

- https://arxiv.org/abs/2609.19352
- https://arxiv.org/html/2609.19352v2
- https://github.com/lean-dojo/FloatLib
- https://raw.githubusercontent.com/lean-dojo/FloatLib/main/README.md
- https://raw.githubusercontent.com/lean-dojo/FloatLib/main/TRUST.md
- https://raw.githubusercontent.com/lean-dojo/FloatLib/main/FloatLib/Floats/THEOREMS.md
- https://lean-dojo.github.io/FloatLib/
- https://lean-dojo.github.io/TorchLean/docs/FloatLib/Numerics/Reduction/Tree.html
- https://lean-dojo.github.io/TorchLean/docs/FloatLib/Floats/Formats/BinaryInterchange/Reduction/Tree.html
- https://lean-dojo.github.io/TorchLean/docs/TorchLean/Verify/Floats/IEEE754/Reductions.html

realfp

- https://pypi.org/project/realfp/
- https://pypi.org/pypi/realfp/json
- https://github.com/schlafly1/realfp
- https://raw.githubusercontent.com/schlafly1/realfp/main/README.md
- https://raw.githubusercontent.com/schlafly1/realfp/main/CHANGELOG.md
- https://raw.githubusercontent.com/schlafly1/realfp/main/docs/SOUNDNESS.md
- https://raw.githubusercontent.com/schlafly1/realfp/main/docs/TRUST_MODELS.md
- https://raw.githubusercontent.com/schlafly1/realfp/main/docs/LIMITATIONS.md
- https://raw.githubusercontent.com/schlafly1/realfp/main/docs/COMPARISONS.md

TestFloat

- https://www.jhauser.us/arithmetic/TestFloat.html

Our organs

- https://crates.io/api/v1/crates/determinism-cert
- https://crates.io/api/v1/crates/determinism-cert/0.1.3/readme
- https://raw.githubusercontent.com/SuperInstance/determinism-cert/main/rust/README.md
- https://pypi.org/pypi/determinism-cert/json
- https://crates.io/api/v1/crates/fidelity-cert
- https://crates.io/api/v1/crates/fidelity-cert/0.1.2/readme
- https://crates.io/api/v1/crates/interval-core
- https://crates.io/api/v1/crates/interval-core/0.1.3/readme
- https://crates.io/api/v1/crates/integer-island-cert
- https://raw.githubusercontent.com/SuperInstance/integer-island-cert/main/README.md
- https://crates.io/api/v1/crates/dyadic-exact

Our notes and logs

- `research/nightshift/MATH-FRONTIER-REVERSE-ACTUALIZATION.md` (project 3)
- `research/nightshift/MATH-FRONTIER-DEEP-DIVE.md` (V2 realfp, candidate 3 FloatLib, P5)
- `research/nightshift/NEXT-PHASE-PLAN.md` (claim A / claim B)
- `research/nightshift/THE-EXACT-SUBSTRATE-THESIS.md`
- `research/nightshift/GPU-ROOFLINE-DETERMINISM-VERDICT.md`
- `research/nightshift/GPU-DEEP-SCOUT.md`
- `research/nightshift/methods-and-process.md`
- `breakthroughs/rnd/gpu-mma-roofline/logs/E4.txt`
- `breakthroughs/rnd/gpu-mma-roofline/logs/oracle.txt`
- `breakthroughs/rnd/gpu-mma-roofline/logs/verdicts.txt`
- `breakthroughs/rnd/gpu-mma-roofline/determinism_float.cu`
- `breakthroughs/rnd/gpu-mma-roofline/cpu_oracle.c`
- `breakthroughs/rnd/gpu-mma-roofline/check_determinism.py`
- `breakthroughs/rnd/gpu-mma-roofline/RUNBOOK.md`
- `breakthroughs/rnd/gpu-mma-roofline/RESULTS.md`
