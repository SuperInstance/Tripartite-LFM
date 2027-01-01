# Estate audit — 2026-12-30 (root review of grok lanes)

Root-reviewed synthesis of the grok2/grok3/grok4 audit branches
(`grok/grok{2,3,4}-20261230`). The raw lane reports live under
`.research-cache/clay-ns/grok{2,3}/` and `.research-cache/vision/relprec-3d/vacuity/`
(gitignored working evidence); this file is the tracked, reviewed record.
Evidence labels: `[verified-by-fetch]` = grok re-read from live GitHub/crates.io/source;
`[verified-by-root]` = root re-checked this pass; `[reported]` = lane note, not re-fetched.
`cargo test` was NOT re-run by the lanes — grades are README-vs-source honesty, not test verdicts.

## Root review corrections (read before trusting the branches)

1. **The branches' `docs/PUBLICATIONS.md` edits are STALE and were excluded.** All three
   grok branches forked main before the `relay-receipt 0.1.1` ledger fix (commit `0eba754`),
   so their ledger diff would *revert* relay-receipt to 0.1.0. Only the audit files were
   taken; main's newer ledger stands. `[verified-by-root]`
2. **Grok built no new publishable crates.** The branches carry audit reports plus *fetched*
   source tarballs (determinism-cert, fidelity-cert, pose-band-cert, clipspan, fleet-cert,
   and the hodge/enclosure source trees) used as audit evidence — not new crates. The
   unpublished spikes named below (cert-telemetry, inverse-pull, …) are this program's own
   incomplete work (GAP rows), not grok deliverables, and are not publish-ready. `[verified-by-root]`
3. **Spot-check of a C-grade defect confirmed.** `ternary-electromagnetism`: README and
   `src/lib.rs` docs say field values live in `{-1,0,+1}`, but charges are `Vec<i8>` validated
   to `{-1,0,+1}` while positions/propagation are `f64` (`Vec<(f64,f64)>`, `std::f64::consts::PI`).
   The headline overclaims: the *sources* are ternary, the *fields* are float. `[verified-by-root]`

## README-vs-code honesty table — 31 estate repos (grok2)

Counts: **A: 2 · B: 18 · C: 11**. A = README matches source; B = real core, smaller
overclaim/version drift; C = a load-bearing claim contradicts source.

| repo | grade | one-line reason |
|---|---|---|
| spectral-est | A | README names estimators, caps, 0.x limits; source matches. |
| lean-trust-scan | A | README/docs/CLI all say heuristic triage, not a trust proof. |
| no-exec-assert | A | heuristic triage, unpublished 0.1.1 prototype, clean scan ≠ safety proof. |
| continued-fractions | B | exact CF core real; “no floating point anywhere” misses `f64_to_rational`/`to_f64`. |
| deterministic-transcendental | B | bit-identity claimed any IEEE-754/i128 arch; docs say x86_64 only. Cargo 0.1.2 vs README 0.1.0. |
| finite-difference-pde | B | “L2” is RMS; several tests assert less than their names. |
| cfd-rs | B | limits candid; module table sells incompressible NS while 1D is Burgers. |
| lau-pde-agents | B | see lane audit. |
| ternary-vortex | B | see lane audit. |
| penrose-ks | B | README/source agree KS not implemented; GitHub description still names KS. |
| lau-singular-spde | B | see lane audit. |
| lau-conservation-laws | B | `cudaclaw.rs` says GPU-accelerated; stepper is CPU. |
| ksim | B | “Production-grade”/“Result everywhere” oversell; `set_nu` doesn't enforce documented raise. |
| phi-lattice | B | real P3 library; README says 0.6.2 against Cargo 0.6.3 (now 0.6.4). |
| lau-gpu-compute | B | discloses CPU fallback then still says “deploy on GPU”; only path is `execute_cpu`. |
| ternary-tensor-parallel | B | source CPU simulation; title/real-world talk devices/GPUs. |
| ternary-gauge-theory | B | README discloses gauge-dependent divergence; GitHub description still claims Gauss's law. |
| plato-spectral | B | API table discloses KL; headline still says Fisher metric. |
| fft-rs | B | radix-2 checked vs naive DFT; leftover API/docs mismatches. |
| certified-spectral-gap | B | residual theorem real; λ₂ identification documented, not a separate proof. |
| interval-core | B | `src/` integer i128 outward rounding; “no floating point anywhere in the crate” false of `tests/` (f64 exp fallback). |
| e-process | B | discloses peeking limits/power cost/opt-in guard; GitHub Cargo 0.1.3 vs crates.io 0.1.4. |
| statement-fidelity | B | heuristics probe; splitter examples ASCII `and`/`->` vs code Unicode `∧`/`→`; `COULD-NOT-LOOK` advertised, never constructed. |
| lau-tensor-analysis | B | “exact for known metrics, numerical otherwise”; tensors `Vec<f64>`; “complete general relativity” oversells. |
| lau-stochastic-processes | B | samples vs closed forms separated; `is_martingale` approximate single-path; `nalgebra` unused. |
| fluid-sim | C | README step-19 density `3.2145`; fetched binary printed `12.9852`. Zero tests. |
| lau-numerical-pde | C | “from-scratch”/Lax-Wendroff vs leapfrog + `eps_diss = 0.01`. |
| lau-fluid-dynamics | C | module table files 1D as incompressible NS projection; source is Burgers. |
| ternary-electromagnetism | C | “field values live in {-1,0,+1}”; charges ternary i8, fields f64. `[verified-by-root]` |
| wave-conservation | C | “wave speed = √λ₂”/Fiedler-as-λ₂ don't match the power-iteration helper. |
| quilt-fluidics | C | “mutually coupled” Lorenz; only B receives coupling. |
| lattice-climate | C | climate map is a temperature threshold. |
| penrose-lattice | C | quick start imports a library type; crate is binary-only. |
| fft-core | C | “Research-grade”; Bluestein test `matches_dft` checks finiteness; `irfft` untested. |
| harmonic-analysis | C | see lane audit. |
| sheaf-laplacian | C | README names `hedge_decompose`; quick-start fields absent from the struct. |
| graph-spectral | C | Fiedler helper power-iterates `L`, converges toward largest remaining eigenvalue. |

## Certificate family (grok2, `[verified-by-fetch]`)

A real certificate stack exists: integer interval enclosure, typed refusal vocabulary,
anytime-valid e-processes, graph λ₂ receipts, Markov mixing refusals, motion/GGUF/replay
certificates, Lean triage. **None certifies a Navier–Stokes residual, a 3D Leray projection,
or a continuum regularity statement.** Graph certificates speak about graph Laplacians;
motion/GGUF certificates about pose edits, BVH chains, quantized weights.

| repo | live version | certifies | limit that matters |
|---|---|---|---|
| interval-core | 0.1.2 | i128 intervals, outward rounding, typed Overflow/DivByZero | integer endpoints; sub-unit out of scope |
| honest-core | 0.1.2 | Verdict/Refusal, SHA-256 chain, no_std | vocabulary, not a numeric checker |
| exact-units | 0.1.2 | exact-rational unit conversion; float path marked approximate | dimensions only |
| continued-fractions | 0.1.1 | exact CF/best approximation on i128; dyadic float forensics | reconstruction, not a PDE bound |
| deterministic-transcendental | 0.1.2 | pinned-rounding Q64 enclosures; NOT exact transcendentals | approximation + enclosure |
| e-process | crates.io 0.1.4 / GitHub 0.1.3 | e-values, betting, confidence sequences, Ville threshold | f64, host std |
| e-fixed | 0.1.1 | Q16 log2 wealth, tables rounded down, no_std | MCU evidence gate |
| spectral-gap | 0.1.2 | Lanczos λ₂ with residual enclosure on a graph Laplacian | graph, f64 |
| spectral-gap-cert | 0.1.3 | exact Cheeger by enumeration; MAX_EXACT_N=24, refuses larger | tiny graphs only |
| certified-spectral-gap | 0.1.1 | residual theorem: eigenvalue in [θ−r,θ+r]; λ₂ identification documented | dense f64; identification step |
| mixing-certificates | 0.1.1 | Doeblin/Dobrushin/exact TV; CannotCertify on periodic chain | finite f64 chains |
| root-lattices | 0.1.3 | CvpCertificate; membership 1e-9; contains_exact integer | f64 coordinates (FIXED 0.1.3) |
| pose-band-cert | 0.1.0 | pose-edit inside declared per-channel band; interval-core outward subtraction | motion stream, not pose-space physics |
| clipspan | 0.1.1 | FK-chain end-effector interval box for a BVH clip | file units, no physical unit |
| fidelity-cert | 0.1.1 | per-element GGUF block-error enclosure; no_std | quantized weights |
| fleet-cert | 0.1.0 | GGUF file certificates | quantized weights |

## Rerun ecosystem (grok3) — who can independently rerun the NS Lean artifacts

No `lake build` completed by the lane. Public handles exist (Kernel Arena tables, Papex
Comparator logs, author rebuild READMEs, Buzzard compile report); none is a Clay ruling.
**Two FOOTPRINT C.3 attributions corrected `[verified-by-fetch]`:** `shoal/navier-stokes`
returns 404 (user `shoal` has 3 unrelated repos); `bigospeedrun/verifier` is live but its
README/docs/challenges contain no Navier–Stokes — it is a Comparator/nanoda service for other
bound problems, not an NS rerun service. The November unforced claim still has no public
numerical certificate file in `tristanbuckmaster/navier-stokes`.

## Vacuity follow-through (grok4) — two-number law

**0 of 12 annex GAP rows closed.** Band-vacuity census still GAP for pose-band-cert,
fidelity-cert, interval-core, deadband-link, cert-telemetry, inverse-pull, motion-replay
quantize width. The only computable band-vacuity census remains clipspan: 125/182 = 68.7%
probe-vacuous, exclusion 57/182, band-0 exclusion 34/34. pose-band-cert: accepted 38,151 of
100,000; refused-valid 15,588/53,739 = 29.0%; violators accepted 0/46,261. “0 violations” is
not “0% vacuous.” inverse-pull RESULTS-P02.md is a pull/refuse regime table, not a band census.

## Remediation priority (the docs sweep this enables)

1. **C-grade load-bearing overclaims (fix first):** fluid-sim (density number + zero tests),
   lau-fluid-dynamics (Burgers≠NS), ternary-electromagnetism (ternary sources, float fields),
   graph-spectral + wave-conservation (Fiedler/λ₂ helper wrong), fft-core (test names overclaim),
   sheaf-laplacian (absent API), penrose-lattice (binary-only), quilt-fluidics (one-way coupling),
   lattice-climate (threshold≠climate), lau-numerical-pde (leapfrog≠Lax-Wendroff).
2. **B-grade version drift + scope wording:** phi-lattice (0.6.4), deterministic-transcendental
   (x86_64-only + 0.1.2), e-process (0.1.4), interval-core (“no float” scope to src/),
   GPU/device claims vs CPU paths (lau-gpu-compute, ternary-tensor-parallel, lau-conservation-laws),
   GitHub-description vs README (penrose-ks, ternary-gauge-theory, plato-spectral).
3. **Indexes:** root README crate count + estate-audit pointer; docs/PUBLICATIONS.md (current);
   per-repo README version lines aligned to Cargo.toml.

Method note: every README fix must be checked against the repo's own source (two-number law),
keep the outsider voice, and state honest limits rather than delete them. Negatives stay.

---

## Update 2026-12-31 — grok findings banked

Full bank: [research/nightshift/GROK-METRIC-SCAFFOLDING-AND-FRONTIER.md](https://github.com/SuperInstance/tripartite-lfm-workspace-archive/blob/main/research/nightshift/GROK-METRIC-SCAFFOLDING-AND-FRONTIER.md)
(metric-scaffolding corrections, next-audit frontier, 36-row live-version table fetched ~06:38Z).

**Metric-scaffolding (phenomenon vs enforcement-loop rate):** five live crates publish a headline
whose denominator includes the checker's own loop — interval-core (0/99,277 → containment 0/14,277),
determinism-harness (localization 2,779/6,000 → undetected 0/6,000 + reached-replay 2,779/2,779),
inverse-pull (0/139,361 decided → exact 139,361/403,893 all), udg-verifier (100,000/100,000 rejection
needs a valid-case denominator for false-accepts), weight-journal (18,413/18,413 catch ≠ exact-index
localization, which is 64/64 + 17/17). Action: docs sweep to print the corrected phenomenon fraction
with its exclusion companions (two-number law).

**Next-audit frontier (vacuity/overclaim, ranked):** mpc-certified (D2 self-graded `certified` flag,
kkt<1e-6 inside the solver, no `fn verify`, RESULTS 404) → info-geometry-cert (D2 residual from the
same projection, headline outruns the honest numeric-residual limit) → pythagorean-hodograph (D4
default install is the float path, exact opt-in) → cyclotomic-exact (D1 GitHub overflow sentence omits
5,343/16,500). mpc-certified audit dispatched to grok2.

**Live-version splits remaining:** deadband-link GH 0.1.3 vs crates 0.1.4; lean-export-index GH 0.1.5
vs crates 0.1.6; determinism-cert Python 0.1.0 vs Rust/crates 0.1.2. e-process 0.1.4 and phi-lattice
0.6.4 agree GitHub↔crates. No audited crate certifies a continuum Navier–Stokes residual.

