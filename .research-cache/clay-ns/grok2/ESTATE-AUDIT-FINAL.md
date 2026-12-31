# ESTATE-AUDIT-FINAL — certificate-family verdict and live-version table

Access date: 2026-12-30 local / 2026-12-31 UTC. Lane: grok2. One-lens evidence, not a Clay verdict.

This is the converge synthesis. `ESTATE-AUDIT.md` (256 lines), `ESTATE-AUDIT-FOLD.md`, and `ESTATE-AUDIT-FOLD-r2.md` stay on disk unchanged. No clone. No `cargo test` rerun. No README applied to a SuperInstance repo. Tests were not re-run. RESULTS numbers stay crate self-reports.

`[measured]` means a landed file re-read for this write. `[verified-by-fetch]` means a landed live fetch already saved under grok2. This write made no new HTTP fetch.

## Verdict

The estate has a real certificate stack: integer interval enclosure, typed refusal vocabulary, anytime-valid e-processes, graph λ₂ receipts, Markov mixing refusals, motion and GGUF certificates, and Lean triage tools.

None of the audited crates certifies a Navier–Stokes residual, a 3D Leray projection, or a continuum regularity statement. Graph certificates speak about Laplacians of graphs. Motion and GGUF certificates speak about pose edits, BVH chains, and quantized weights. The fluid and PDE trees that were read implement 1D or 2D schemes. No fetched body implements 3D incompressible Navier–Stokes.

Later remainder notes that landed after `ESTATE-AUDIT.md` keep the same sentence. `ESTATE-AUDIT-FOLD-r2.md` folded 59 later notes and found no continuum NS residual certificate. `METAL-LATTICE-AUDIT.md` records NS-consumable: no, for the 14 named metal and lattice repos. `ESTATE-UNREAD-FAMILY-r3.md` opened 618 bodies on the 100-name CUDA-search remainder and recorded `navier` 0, `stokes` 0, `leray` 0, `incompressible` 0. `LATTICE-ESTATE-REMAIN-AUDIT.md` records that none of the fetched remain bodies is a continuum Navier–Stokes residual certificate.

## Thin-certificate audit, folded

The thin-certificate walk covered `e-process`, `lau-tensor-analysis`, `lau-stochastic-processes`, `statement-fidelity`, `no-exec-assert`, and `interval-core`. It started at 2026-12-30 16:08 AKST and then looped live reconfirm turns. The six first reports and the six `-r2` reports were already on disk. This converge stopped that loop. The `-r2` reports are the folded result.

Last complete live reconfirm saved before this write: `sources/audit/src/_live-reconfirm-this-turn-95/summary.json`, started `2026-12-31T06:36:31Z`, finished `2026-12-31T06:37:17Z`. All six lookups HTTP 200. README bodies matched the saved copies. [measured]

| Repo | HEAD | Manifest | Actions | Honesty | What the `-r2` report says the code is |
|---|---|---|---|---|---|
| `e-process` | `0701aa46dd73` | Cargo `0.1.4` | workflows 0, runs 0 | B | std betting e-process library; README theory largely matches; load-bearing test pins overstate the tests |
| `interval-core` | `d6754bec47e3` | Cargo `0.1.2` | workflows 1, runs 2 | B | checked `i128` intervals, outward rounding, `no_std`; README still says 0.1.0 and “no floating point anywhere” while tests use `f64` |
| `statement-fidelity` | `6eebeab95f3a` | pyproject `0.2.0` | workflows 0, runs 0 | B | heuristic Python probe; never a pass; `COULD-NOT-LOOK` advertised and never emitted |
| `no-exec-assert` | `df6fc1f515ed` | Cargo `0.1.1` | workflows 1, runs 1 | B | heuristic Lean scanner; README safety sentence matches; docs still say zero-dependency after a test-only crate |
| `lau-stochastic-processes` | `590d94067af3` | Cargo `0.1.1` | workflows 1, runs 4 | B | `f64` process sampler; `is_martingale` is an approximate single-path test |
| `lau-tensor-analysis` | `67f44b5383f4` | Cargo `0.1.0` | workflows 1, runs 3 | C | `f64` pointwise tensor sketch; singular metric panics at `src/metric.rs:34`; no finite-difference engine |

Sources: `e-process-r2.md:306-314`, `interval-core-r2.md:219-227`, `statement-fidelity-r2.md:7-9`, `no-exec-assert-r2.md:7-9`, `lau-stochastic-processes-r2.md:322-328`, `lau-tensor-analysis-r2.md:306-312`. [measured]

None of these six is an NS residual certificate. `e-process` can monitor a numeric residual after one exists. `interval-core` is an enclosure kernel after integer scaling. `statement-fidelity` and `no-exec-assert` triage Lean text. The two `lau-*` crates are `f64` math sketches.

## Live-version table

Versions below are the latest landed live reads. Older cache copies that still print a previous version are named in the drift column and are not the live row.

| Repo | GitHub | crates.io | Source of the live row | NS-consumable today |
|---|---|---|---|---|
| `interval-core` | 0.1.2 | 0.1.2 | turn-95 Cargo; `ESTATE-AUDIT.md` | enclosure kernel after integer scaling |
| `honest-core` | 0.1.2 | 0.1.2 | `ESTATE-AUDIT-FOLD.md` live re-fetch 05:08Z; `docs/PUBLICATIONS.md:36` | claim wrapper |
| `exact-units` | 0.1.2 | 0.1.2 | `ESTATE-AUDIT.md` | viscosity/pressure bookkeeping |
| `continued-fractions` | 0.1.1 | 0.1.1 | `ESTATE-AUDIT.md` | CFL / float audit |
| `deterministic-transcendental` | 0.1.2 | 0.1.2 | `ESTATE-AUDIT.md` | deterministic replay phases |
| `e-process` | 0.1.4 | 0.1.4 | turn-95 Cargo `version = "0.1.4"`; HEAD `0701aa46dd73` | peek-safe residual monitor after a numeric residual exists |
| `e-fixed` | 0.1.1 | 0.1.1 | `ESTATE-AUDIT.md` | MCU evidence gate |
| `spectral-gap` | 0.1.2 | 0.1.2 | `ESTATE-AUDIT.md` | mesh-graph diagnostic |
| `spectral-gap-cert` | 0.1.3 | 0.1.3 | `ESTATE-AUDIT.md` | small-graph expansion receipt |
| `certified-spectral-gap` | 0.1.1 | 0.1.1 | `ESTATE-AUDIT.md` | small dense receipt |
| `mixing-certificates` | 0.1.1 | 0.1.1 | `ESTATE-AUDIT.md` | mixing bound or refusal |
| `root-lattices` | 0.1.3 | 0.1.3 | `METAL-LATTICE-AUDIT.md` live table | quantization, not NS |
| `pose-band-cert` | 0.1.0 | 0.1.0 | `ESTATE-AUDIT.md` | certificate-stack sibling |
| `clipspan` | 0.1.1 | 0.1.1 | `ESTATE-AUDIT.md` | interval-trig sibling |
| `fidelity-cert` | 0.1.1 | 0.1.1 | `ESTATE-AUDIT.md`; `docs/PUBLICATIONS.md:78` | enclosure pattern |
| `fleet-cert` | 0.1.0 | 0.1.0 | `ESTATE-AUDIT.md` | GGUF file CLI |
| `determinism-cert` | 0.1.2 | 0.1.2 | `ESTATE-AUDIT.md` | CPU/GPU replay receipt |
| `lean-trust-scan` | 0.1.6 | 0.1.6 | `ESTATE-AUDIT.md` | triage of Lean artifacts |
| `claim-surface` | 0.1.6 | 0.1.6 | `ESTATE-AUDIT.md`; `docs/PUBLICATIONS.md:42` | claim extractor |
| `statement-fidelity` | Python 0.2.0 | not a crates.io row in the thin audit | turn-95 pyproject | statement audit |
| `verdict-log` | 0.1.4 | 0.1.4 | `ESTATE-AUDIT.md` | audit ledger |
| `no-exec-assert` | 0.1.1 | earlier estate note recorded crates.io 404 | turn-95 Cargo | Lean scan sibling |
| `lean-export-index` | 0.1.5 | 0.1.6 | `ESTATE-AUDIT-FOLD.md` | NDJSON index |
| `deadband-link` | 0.1.3 | 0.1.4 | `ESTATE-AUDIT-FOLD.md`; `docs/PUBLICATIONS.md:41` lists 0.1.4 | telemetry gate |
| `phi-lattice` | 0.6.4 | 0.6.4 | `METAL-LATTICE-AUDIT.md`; `docs/PUBLICATIONS.md:33` | host quasicrystal math |
| `weight-journal` | 0.1.2 | 0.1.2 | `ESTATE-AUDIT.md`; `docs/PUBLICATIONS.md:69` | tamper journal |
| `udg-verifier` | RESULTS header still v0.1.0 | 0.1.1 | `docs/PUBLICATIONS.md:35` | unit-distance verifier |
| `motion-replay-cert` | 0.1.0 | 0.1.0 | `docs/PUBLICATIONS.md:39` | replay-agreement contract |

### Version drifts smoothed in this synthesis

- `e-process`: `ESTATE-AUDIT.md` lines 20, 58, and 95 still print GitHub Cargo 0.1.3 beside crates.io 0.1.4. The later fold, the fold-check, and turn-95 all record GitHub `version = "0.1.4"`. This table uses 0.1.4. The older 0.1.3 print stays in the unchanged `ESTATE-AUDIT.md`.
- `honest-core`: an older `sources/repos/honest-core/Cargo.toml` still prints 0.1.1. Live GitHub and crates.io are 0.1.2.
- `root-lattices`: an older spectral cache still prints 0.1.2. The metal-lattice live table prints 0.1.3.
- `phi-lattice`: older caches print 0.6.3. Live GitHub and crates.io are 0.6.4. The README draft at `readme-fixes/phi-lattice.md` still describes 0.6.3 and the older ray-casting window. That draft should not be applied until it is rewritten against 0.6.4.
- `deadband-link`: GitHub 0.1.3 beside crates.io 0.1.4. Local sync `Cargo.toml` remains 0.1.0.
- `lean-export-index`: GitHub HEAD 0.1.5 beside crates.io 0.1.6.

## What the certificate crates actually prove

`interval-core` rounds every operation outward. Endpoints are integers. Results finer than 1.0 are quantized by design.

`certified-spectral-gap` encloses some eigenvalue in `[θ−r, θ+r]`. Identification of that eigenvalue as λ₂ is a separate documented step. A wide gap interval containing 0 yields `cannot certify`.

`spectral-gap-cert` refuses exact Cheeger when `n > 24`.

`mixing-certificates` `certify` returns `CannotCertify` on a periodic chain.

`root-lattices` membership checks use a `1e-9` tolerance. Tolerance-free membership is `contains_exact`.

`determinism-cert` `abs` re-derivation returns `E070` for `f32`/`f64`.

`pose-band-cert` certifies a declared per-channel band on a quantised motion stream. It does not certify pose-space physics.

`si-spectral-gap` Cheeger sentence is README line 17: `**Cheeger's inequality**: λ₂/2 ≤ h(G) ≤ √(2λ₂)`. Line 16 is blank. The earlier spectral-extra cite of README line 16 is the blank line. [measured `sources/converge-20261230/spectral-extra/src/si-spectral-gap/README.md:16-17`]

## Cite lines smoothed in this synthesis

These are the line numbers re-read for this write. Earlier notes that cite the neighboring line stay on disk unchanged.

| Claim | Landed line | Earlier neighboring cite |
|---|---|---|
| `si-spectral-gap` Cheeger sentence | README line 17; line 16 blank | line 16 |
| conservation thesis Budget → Profile → Detect → Report | `CONSERVATION_THESIS_V2.md:21`; lines 16-20 carry the setup | line 44 is the heading `## Part 2: The Architecture of Enough` |
| GeoFlood `@version: 1.4` | `CMakeLists.txt:5`; line 4 is `@date: 2022-10-16` | line 4 |
| `lau-symplectic-agent` module list | `src/lib.rs:17` is `pub mod poisson;`; lines 18-20 declare `contact`, `generating`, `reduction` | `:17-19` |
| inverse-pull regime totals | `REGIME-TABLE.md:804`; line 802 is the plastic i64 sentence; line 803 is blank | annex cite 802 |
| current `docs/PUBLICATIONS.md` | 200 lines. `udg-verifier` line 35; `deadband-link` line 41; `weight-journal` line 69; `fidelity-cert` line 78; `interval-core` line 79; `phi-lattice` line 33 | the 194-line cites 33 / 39 / 67 / 76 / 77 |

Unread-family raw HTTP 404 print of 54 is the HEAD+main+master retry-attempt count. Canonical raw 404 bodies in that check are 18. This synthesis does not treat 54 as a repo-404 census.

## Honesty grades that change the estate reading

From the thin `-r2` reports: five B and one C (`lau-tensor-analysis`).

From `METAL-LATTICE-AUDIT.md`: `gpu-symplectic-integrator` C, because the README names `launch_batch_verlet_step` and the header exports `launch_batch_integrate`, and batch Yoshida falls back to Verlet. `lattice-hamiltonian` C, because `MetropolisSampler::new` ignores temperature and sets 1.0. `phi-lattice` B at 0.6.4.

C-grade README drafts already on this branch are drafts only. They were not applied to the SuperInstance repos.

## Gaps

- Tests were not re-run.
- crates.io was not re-queried in this write. crates.io cells come from the landed estate, fold, and metal-lattice notes.
- 91 remain-186 Lean fork trees are a grok3 gap, not an estate-crate gap.
- The thin-certificate auditor looped past the point where the six `-r2` reports already existed. This file folds those reports and the turn-95 reconfirm. It does not start another reconfirm.
- `ESTATE-AUDIT.md` remains the earlier 256-line file, including the stale e-process GitHub 0.1.3 print.

## Seams

1. An NS residual certificate still needs a numeric residual first. `interval-core` plus `honest-core` can wrap that residual after integer scaling. No estate crate supplies the residual.
2. The `phi-lattice` README draft on this branch is stale against live 0.6.4 and should stay unapplied.
