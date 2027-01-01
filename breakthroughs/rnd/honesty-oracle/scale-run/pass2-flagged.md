# Pass 2 GitHub markdown

flagged 35/92; clean 54/92; unknown 3/92

## Flagged

### pose-band-cert 0.1.1 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: Tolerance-band certificates for motion and pose edits. An edit to a declared
- citation: `README.md:4: quantised motion stream is **certified to stay inside a declared per-channel`

### ternary-engine-q32 0.3.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: Descriptors cross targets as bytes, never as memory. `wire::AlgebraSpec`
- citation: `README.md:207: - **[design]** sigmoid/tanh are piecewise-linear approximations (max abs error ~1.2%`

### clipspan 0.1.2 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: The claim is *certified containment inside a declared band*. It is not
- citation: `README.md:10: The claim is *certified containment inside a declared band*. It is not`

### continuity-cert 0.1.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: - `Identity` / `IdentityId` — a persistent identity: a public-key-like
- citation: `README.md:105: `Severed(NoEvidence)` -> `Refuse(UncertifiedClaim)`;`

### origin-receipt 0.1.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: - **Honest** — its logical timestamp is strictly later than the origin it
- citation: `README.md:44: `Refuse(UncertifiedClaim)`.`

### polis-tick0 0.1.2 — lint D1
lint: Vacuous; diseases: D1
- lint diseases: D1

### memory-lattice 0.2.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: A tombstone can bind a `forget-cert` erasure receipt. Binding stores the
- citation: `README.md:126: canonical receipt bytes. Certified erasure is a separate verdict:`

### splat-lattice 0.2.1 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: **Pruning by conservation budget.** A splat's claim on the image is its
- citation: `README.md:23: G(ℤ²) = 1/12 ≈ 0.083333 — 3.77% lower MSE (0.167 dB) at *identical density*,`

### udg-verifier 0.1.2 — T4
lint: Clean
- T4: mutation paragraph prints 100,000/100,000 rejected and 0 false accepts with no valid-case denominator on that paragraph
- citation: `README.md:120: panics on the first false accept. Measured: 100,000/100,000 rejected,`

### motion-replay-cert 0.1.1 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: | situation | verdict |
- citation: `README.md:138: | the programs differ and no bound was declared | `REFUSE-UNCERTIFIED-CLAIM` |`

### lean-export-index 0.1.6 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: # Reproduce con-ron's 69.0% accepted boundary as a calibrated arena-capacity prediction
- citation: `README.md:61: # Reproduce con-ron's 69.0% accepted boundary as a calibrated arena-capacity prediction`

### lean-export-shard 0.1.3 — G2
lint: Clean
- G2: README prints a success rate; companion skipped=18 is absent from the README
- citation: `README.md:59: **1,598,150 of 2,314,919 declarations = 69.0%** and declined at`

### rational-rotations 0.1.2 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: ## Theory in one paragraph
- citation: `README.md:56: but not all angles — that is the honest price of exactness. In 3-D,`

### pythagorean-hodograph 0.2.2 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: Pythagorean-hodograph curves with **certified exactness**: planar and
- citation: `README.md:3: Pythagorean-hodograph curves with **certified exactness**: planar and`

### root-lattices 0.1.3 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: ## What goes with this
- citation: `README.md:66: see `lll-certified` for reduction; generic CVP is NP-hard and this crate`

### factor-graph-core 0.1.2 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: - Full SLAM (landmarks, data association, 3-D, IMU preintegration):
- citation: `README.md:69: poses-only by design; `mpc-certified` covers box-QP control,`

### deterministic-transcendental 0.1.2 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: **Every transcendental here is an *approximation*.** The crate guarantees *determinism*
- citation: `README.md:27: *exactness*. Nothing here proves or reproduces any theorem, and no simulation that uses it`

### camel-guard 0.1.1 — lint D1
lint: Vacuous; diseases: D1
- lint diseases: D1

### camel-cam-core 0.1.4 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: - The crate verifies pairs. It does not generate toolpaths, and it does not import G-code or CL.
- citation: `README.md:79: - Not certified: tool radius, arcs and helices, 3D / B-rep / NURBS, robot IK, dynamics, material removal, controller post-processing.`

### weight-journal 0.1.2 — T5
lint: Clean
- T5: README attaches exact-record-index detection to 18,413/18,413; companion ledger puts exact-index on 64/64 and 17/17; the 18,413 row is decode/verify rejection
- citation: `README.md:4: encoding is detected by verification at the exact record index — measured: 18,413 of`

### weight-audit-kit 0.2.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: The weightloom fleet started as a set of leaves: small crates that each
- citation: `README.md:20: region can become a certified block, that a certified block can become a`

### determinism-harness 0.1.1 — T2,G2
lint: Clean
- T2: README cites whole-log mutation reliability; companion ledger splits localized 2,779 / decode-rejected 3,192 / machine-refused 29; README omits those companions
- G2: README prints a success rate; companion refused=10000 is absent from the README
- citation: `README.md:9: mis-localized and 0 undetected faults across 6,000 whole-log mutations.`
- citation: `README.md:5: anywhere in that log is caught and blamed on the exact step that owns it —`

### verdict-weight 0.1.1 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: A live weight edit is only worth keeping if you can answer, months later,
- citation: `README.md:15: edit can be certified. `verdict-weight` joins them: it takes the summary of`

### fidelity-cert 0.1.2 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: | Module | What it does |
- citation: `README.md:3: **Claim (falsifiable):** the certified interval for a quantized block`

### interval-core 0.1.4 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: **Checked `i128` interval arithmetic with outward rounding — enclosure and
- citation: `README.md:4: determinism, not exactness.** 0-dependency, `#![no_std]`,`

### exact-units 0.1.2 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: **Only `ExactByDefinition` catalog entries are exact.** One entry (`psi`) ships as
- citation: `README.md:26: `Quantity::convert_to_f64`) are approximate by construction. Exactness claims apply to`

### polis-tick1 0.1.0 — lint D1
lint: Vacuous; diseases: D1
- lint diseases: D1

### mpc-certified 0.1.1 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: # mpc-certified — receding-horizon control with a checkable solve
- citation: `README.md:1: # mpc-certified — receding-horizon control with a checkable solve`

### dna-snap 0.1.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: | | exactness |
- citation: `README.md:85: | | exactness |`

### niche-lineage 0.1.0 — lint D1
lint: Vacuous; diseases: D1
- lint diseases: D1

### dianoia 0.3.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: All are deterministic functions of their seeds. See `RESULTS.md` for the
- citation: `README.md:81: +33 (optimal +32), the sequence mind from 12.5% chance to ~44% accuracy`

### proof-verification-receipt 0.1.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: - The crate packages a receipt over the implemented stages above.
- citation: `README.md:72: `UncertifiedClaim`.`

### float-rounding-cert 0.2.0 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: A kernel is certified against a **named spec**, never against the word
- citation: `README.md:14: A kernel is certified against a **named spec**, never against the word`

### packaging-hygiene-lint 0.1.3 — lint D1
lint: Vacuous; diseases: D1
- lint diseases: D1

### e-process 0.1.4 — G1
lint: Clean
- G1: paragraph publishes a rate with no denominator: The fix shipped in 0.1.3 is a **bet cap** for outside e-values:
- citation: `README.md:20: 2.00 dex at `ε = 0.01`, an in-distribution cost of 0.82% of final`

## Unknown

- witness-receipt: GitHub README HTTP 0
- relay-receipt: GitHub README HTTP 0
- adoption-gate: crates.io API HTTP 404

