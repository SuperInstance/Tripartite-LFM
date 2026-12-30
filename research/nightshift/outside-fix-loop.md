# Outside-builder fix loop — closed-loop beta-testing of the crates.io line

Date: 2026-12-29/30 (AKST/UTC). Working records live under the gitignored
`.research-cache/outside-builders/` (`LOOP.md`, `COVERAGE.md`, `CRITIQUE-ROLLUP.md`,
`TRIAGE-OUTSIDE-2.md`, and each builder's `FINDINGS.md` / `RETEST.md`). This note is the
tracked summary of what the loop found and what the re-tests actually confirmed; the crates
themselves are recorded in [docs/PUBLICATIONS.md](../../docs/PUBLICATIONS.md).

Evidence labels: `[measured]` = observed in the cited retest/run, `[proved]` = code/compile
fact, `[design]` = design judgement, `[unverified]` = not checked here. The tracked design
documents remain a plan, not an implementation (see root README).

## The method (LOOP.md v2)

An outside builder project uses only public surfaces (crates.io / docs.rs / GitHub), searches
and chooses crates itself, and writes a `FINDINGS.md` from real use. The loop then closes:

1. **Build** — the builder ships a working project against published crates and writes findings.
2. **Triage** — reproduce each finding, classify bug / by-design, fix genuine bugs, bump patch
   versions, update CHANGELOGs.
3. **Closed-loop re-test** — in the *same* builder project, bump the dependency to the new
   version, rebuild, re-run its tests and each finding's repro, and record before/after
   (resolved yes/no, new problems).
4. **Coverage check** — update the map of which crates have an outside user and which do not.
5. **Next targets** — pick builders by untested crates, strongest competitor ask, or risk.

Two rules make the loop honest:

- **Never count a finding closed without the re-test.** A fix is a claim until the same builder
  project reruns the original repro against the published artifact and records the result.
- **Builder projects are permanent consumer fixtures.** If a later change regresses a fix, the
  builder's own tests break; running them is cheap. Anti-patterns: do not tell the builder which
  crate to use, do not let it read internal tests/goldens, and do not let one builder grade its
  own fix.

## The six builder projects

| id | project | builder role | what it is | crates exercised | tests (first -> retest) | findings |
|---|---|---|---|---|---:|---:|
| ob-01 | `lean-audit-gate` | formal-methods engineer | CI gate for a Lean 4 repo: claim surface, trust hazards, verdict log | `claim-surface`, `lean-trust-scan`, `verdict-log` | 50 (16 unit + 34 integration) -> 50 | 11 (F1–F11) |
| ob-02 | `lab-verification-ledger` | open-science engineer | reproducibility scorecard: ingest, validate, compare, scorecard | `verdict-log` (+ `serde_json` for the float adapter) | 33 integration | 11 (F1–F11) |
| ob-03 | `field-mesh-sync` | embedded/radio engineer | 3-node lossy mesh sync (LT fountain + lattice store + HLC) over 0/25/50/75 % loss | `csfl-sync`, `deadband-link` | 9 -> 19 | 12 (F1–F12) |
| ob-04 | `sensor-telemetry-gate` | IoT engineer | no_std telemetry dedupe + budget + event ledger | `deadband-link`, `honest-core` | 37 -> 43 | 11 (F1–F11) |
| ob-05 | `exact-geometry-cad` | robotics/CAD/metrology engineer | `partcheck`: exact tolerance checker for CAD/CAM part outlines over ℚ | `eisenstein`, `pythagorean-hodograph`, `rational-rotations`, `exact-int-linalg`, `hnf-lattice`, `root-lattices` | 43 -> 53 | 17 (F1–F17) |
| ob-06 | `causal-uq-lab` | policy/epidemiology analyst | causal bounds / sensitivity / synthetic-control UQ lab | `manski-bounds`, `sensitivity-uq`, `synthetic-tabular`, `partial-identification-lp`, `factor-graph-core` (evaluated and rejected) | 26 -> 30 | 10 (F1–F10) |

| ob-07 | `constraint-solver-bench` | constraint/solver engineer | N-Queens + graph-colouring + roster-scheduling benchmark across the constraint crates | `constraint-theory-core`, `constraint-schedule` (+ `constraint-search`, `gridclaw` evaluated) | 46 -> 46 | 19 (F1–F10, G1–G8, H1) |

## Finding counts and triage

- **Earlier loops (ob-01 to ob-04):** 45 findings reported across the four projects
  (11 + 11 + 12 + 11). Each loop was triaged and retested separately; results per builder are
  below.
- **ob-05 + ob-06:** **27 findings** (`TRIAGE-OUTSIDE-2.md`; ob-05 17, ob-06 10), triaged in
  one pass: **10 fix-now / 11 fix-later / 5 by-design / 1 kill**.
  - fix-now (10): ob-05 F1, F2, F5, F6, F7; ob-06 F1, F3, F4, F8, F9.
  - fix-later (11): ob-05 F3, F4, F8, F9, F11, F13, F15, F17; ob-06 F5, F6, F7.
  - by-design (5): ob-05 F10, F12, F14, F16; ob-06 F2.
  - kill (1): ob-06 F10.
  - Builder severity over all 27: high 1; medium 10; low-medium 2; low 11; nit 2; info 1.
    Fix-now by severity: high 1; medium 8; low 1.

## Fix packages published (patch releases)

| package | version | loop / findings | what shipped |
|---|---|---|---|
| `rational-rotations` | **0.1.1** | ob-05 R1: F1, F2 | checked `about_{x,y,z}_triple` (no debug panic / release wrap on i128 overflow), 2x-angle convention documented (README + rustdoc); no rename, no squaring helper |
| `manski-bounds` | **0.1.2** | ob-06 M1: F1, F3 (F2 documented) | additive `ate_sensitivity_bounded` (raw band intersected with `ate_worst_case`; binary fixture raw [-0.4924, +1.0076] -> bounded [-0.3349, +0.6650]) and `ate_mtr_mts_checked` (`AssumptionCheck` with `is_refuted`); legacy `ate_sensitivity` numerically unchanged; F2 threshold untouched + 2x-support-width doc |
| `pythagorean-hodograph` | **0.2.1** | ob-05 P1: F5, F6 | additive `exact::has_rational_preimage` predicate; README refreshed to 0.2 (offset / exact reconstruction / feedrate present; deg 3/5 verifier limit documented); CHANGELOG created |
| `sensitivity-uq` | **0.1.1** | ob-06 S1: F4, F9 | additive Sobol `diagnostics()` (negative S1, ST < S1, sum S1 > 1), total-order CI; `boots = 100` documented; numbers bit-identical to 0.1.0; README/metadata fixed |
| `synthetic-tabular` | **0.1.1** | ob-06 T1: F8, F9 | additive `Copula::fit_diagnostics` / `fit_strict` + `FitDiagnostics` flagging binary-like columns; attenuation caveat documented; README/metadata fixed |
| `root-lattices` | **0.1.1** | ob-05 L1: F7 | description/rustdoc stop claiming "exact" root lattices (f64 coordinates, 1e-9 tolerance stated); additive `contains_exact` / `contains_exact_half` (integer-half arithmetic, no tolerance) |
| `factor-graph-core` | **0.1.1** | MET bundle (ob-06 F9) | README no longer says "Not yet on crates.io"; `documentation` metadata + CHANGELOG; scope note (pose-graph, not causal graph) |
| `partial-identification-lp` | **0.1.1** | MET bundle (ob-06 F9) | `documentation` metadata + `rust-version = 1.70` (verified floor); CHANGELOG; solver checksum unchanged |
| `eisenstein` | **0.4.2** | MET bundle (+ ob-05 doc fixes) | `documentation` metadata; README images point at published raw URLs; dangling `[workspace]` removed; `snap_from_angle` doc corrected; also documents ob-05 F10/F12 and the E12 axial convention (F11). Behaviour unchanged; 8 pre-existing rustdoc intra-doc links stay unresolved (CHANGELOG) |

Earlier loop patches are in [csfl-sync-release.md](csfl-sync-release.md):
`claim-surface` 0.1.2, `lean-trust-scan` 0.1.2, `verdict-log` 0.1.1 (ob-01);
`csfl-sync` 0.1.1/0.1.2 and `deadband-link` 0.1.1 (ob-03/ob-04). Current crates.io maxima for
all 20 crates are in [docs/PUBLICATIONS.md](../../docs/PUBLICATIONS.md) (verified 2026-12-30).

## Retest outcomes

### ob-01 `lean-audit-gate` — re-tested against published crates
Against `claim-surface` 0.1.2, `lean-trust-scan` 0.1.2, `verdict-log` 0.1.1: **9 resolved
(F1, F2, F3, F4, F5, F6, F8, F9, F11) / 2 by-design-documented (F7, F10) / 0 not resolved /
0 regressions**, 50/50 tests (16 unit + 34 integration), clippy clean, release build ok.
Two additive shifts required expectation updates: a new Warning hazard `partial` (default rules
16 -> 17, hazard map 20 -> 21 keys), and the F3 headline fallback (0 -> theorem count on
non-`Results.*` files). The Challenge golden shifts match the triage exactly: prop_valued
2,309 -> 2,312, strict_prop 1,676, loose_prop 1,688.

### ob-02 `lab-verification-ledger` — findings recorded, no closed-loop retest in the cache
11 findings against `verdict-log` 0.1.0 (33 integration tests, clippy clean). The working cache
has no `RETEST.md` for ob-02, so no finding is counted closed by the re-test rule; `verdict-log`
0.1.1 was retested through ob-01 (F9/F11), not through this project.

### ob-03 `field-mesh-sync` — re-tested against local patched `csfl-sync` 0.1.1
**5 resolved (F2, F3, F4, F5, F7) + F10 manifest half (crates.io effect `[unverified]` at
retest time) / 7 still open (F1, F6, F8, F9, F11, F12) / 0 regressions**, 9 -> 19 tests.
Frames went 56 B -> **37 B (-33.9 % airtime)** and the converged world digest
`0x7abcd1d2f5e6275d` was identical at every loss point. Three new observations: O1 wire
identity is 32-bit while the new helpers are 64-bit; O2 `fountain::droplet_mask` panics on a
wire-supplied block count; O3 compact-header parser migration note. O1–O3 were closed in the
later `csfl-sync` 0.1.2 `DegreePolicy` release; F10's metadata is live per
`docs/PUBLICATIONS.md`.

### ob-04 `sensor-telemetry-gate` — re-tested against local patched `deadband-link` 0.1.1
**7 resolved (F1, F2, F3, F4, F5, F8, F10) / 1 by-design-documented (F6) / 1 not applicable
(F7, against unchanged `honest-core`) / 2 still open by scope (F9, F11) / 0 regressions**,
37 -> 43 tests; all six bug-pinning repros now fail against 0.1.1. Frames grew by the 6-byte
integrity trailer (15 -> 21 B baseline). Two migration costs were absorbed by the builder:
sequence tracking must be link-wide (per-channel guards see phantom gaps) and the host hourly
cap had to be re-tuned (60 -> 240). At retest time the patch was local (`[patch.crates-io]`),
not yet published; `deadband-link` 0.1.1 is now live.

### ob-05 `exact-geometry-cad` — re-tested against published fix crates
Against `rational-rotations` 0.1.1, `pythagorean-hodograph` 0.2.1, `root-lattices` 0.1.1
(`eisenstein` 0.4.1, `hnf-lattice` 0.1.0, `exact-int-linalg` 0.1.1 unchanged at retest time;
`eisenstein` has since moved to 0.4.2 for docs): **3 resolved (F1, F2, F6) / 3 partial
(F5, F7, F17) / 4 by-design (F10, F12, F14, F16) / 7 still open fix-later (F3, F4, F8, F9,
F11, F13, F15) / 0 regressions**. Tests grew **43 -> 53** in debug and release; the CLI's
summary and 284-line verbose output are byte-identical (33 parts, 17 accept, 16 reject, 0
mismatched, 0 errors). F1/F6 are documentation fixes; F2 is the only behaviour change, and its
legacy panic repro passes on 0.1.0 and fails on 0.1.1.
- **O1–O8 observations:** O1 0.1.1 is stricter than 0.1.0 for huge valid triples; O2 the F2
  "release wrap" half was never exploitable into a wrong rotation (exact norm check in
  `Rot3::new` catches it); O3 F5's actual ask (exact offset from control points when the
  scaling cancels) is still unmet — only a predicate landed; O4 `has_rational_preimage` takes
  a slice while reconstruction takes an array; O5 the two exact root-lattice predicates use
  different overflow conventions; O6 length/overflow contracts undocumented; O7 packaging nit
  (`exclude = ["Cargo.toml.orig"]`); O8 positive — the three crates ship their named repro
  suites inside the published tarballs.

### ob-06 `causal-uq-lab` — re-tested against published fix crates
Against `manski-bounds` 0.1.2, `sensitivity-uq` 0.1.1, `synthetic-tabular` 0.1.1
(`partial-identification-lp` 0.1.0 unchanged): **0 fully resolved / 5 partial (F1, F3, F4,
F8, F9) / 1 by-design-documented (F2) / 4 out of scope (F5, F6, F7, F10) / 0 regressions**,
26 -> 30 tests in debug and release; 4 of 5 CLI digests changed because the report prints new
diagnostic lines. Every fix-now fix is **additive/opt-in**: the legacy API keeps its old
behaviour, so a caller who upgrades without migrating still gets the impossible ATE band
(F1), the masked refutation (F3) and the silent binary fit (F8). The builder's repro suite now
pins both the legacy behaviour and the new API.
- **O1–O9 observations:** O1 the fixes are invisible to existing callers; O2 F4 intervals are
  still statistically thin and total-order CIs are ~3x tighter; O3
  `SobolDiagnostics::is_clean()` ignores `total_order_sum_below_one`; O4
  `Copula::fit_diagnostics` puts constant columns in `warnings`, not
  `binary_like_columns`, and an empty matrix reads clean; O5
  `ate_sensitivity_bounded` silently falls back to the worst-case interval when the
  intersection is empty; O6 the builder project is not clippy-clean (pre-existing warnings);
  O7 at retest time F9 was half-done at estate level (`factor-graph-core` 0.1.1,
  `partial-identification-lp` 0.1.1 and `eisenstein` 0.4.2 were not yet published — they are
  live in `docs/PUBLICATIONS.md` now); O8 no minimum-`n` guidance landed; O9 the crate
  changelogs say plainly that the fixes are additive and the published numbers do not change.

### ob-07 constraint-solver-bench (ctc 0.3.1 -> 0.3.2, sched 0.2.0 -> 0.2.1) [measured 2026-12-30]

- 19 findings triaged: fix-now 15 / fix-later 2 (G4, G7 doc caveats) / by-design 1 (G6) /
  kill 1 (H1 gridclaw metadata, out of scope).
- Fix packages published as **constraint-theory-core 0.3.2** (R1+P1+D1) and
  **constraint-schedule 0.2.1** (R2); retest pins were bumped against the real registry and the
  published tarball sha256 matches the gate package (`proved`).
- Pre-migration on the new pins: 36 pass / 10 fail — the 10 reds are the mechanical proof the
  findings bite. Post-migration: **46/46 debug and release**; builder lock shed 6 packages
  (serde_json/thiserror chain removed — the G5 fix landing downstream).
- Statuses: 7 resolved, 8 partial (additive discipline: legacy behavior kept and documented),
  1 by-design, 2 fix-later, 1 out-of-scope.
- Headline benchmark: N-Queens first-solution nodes n=8 4,887->133, n=10 101,360->77,
  n=12 **7,810,798->404** (wall 10,175 ms -> 1.06 ms, ~19,333x fewer nodes). Roster node counts
  identical (patch was search-untouched).
- One honest regression (O1): the F3 fix flipped default `use_lcv` ignored->false, making the
  default colouring path up to +8.2% nodes on rand-36v; a probe showed `use_lcv=true` reproduces
  0.3.1 counts exactly. Migration note recorded in RETEST.md.
- Full record: `outside-builders/constraint-solver-bench/RETEST.md` (working cache).

## Honest notes

- **Additive-only fixes leave the legacy path open.** In ob-06 all five fix-now findings are
  partial for this reason, and in ob-05 F5/F7 are partial for the same reason. A deprecation
  note or a default-path change would have closed them harder; the triage chose not to break
  callers.
- **Builder misreports were flagged in TRIAGE-OUTSIDE-2 §4** (no finding looked fabricated;
  every spot-checked code claim matched the published source). The issues are attribution /
  math-in-suggestion / overstatement:
  1. ob-05 F15 misattribution — the exact control-point constructors take references, not
     arrays by value; the by-value move is real only for `from_preimage`.
  2. ob-05 F1 suggested fix is mathematically wrong — the quaternion `(a/c, 0, 0, b/c)` already
     is the half-angle quaternion for rotation 2φ; squaring it gives 4φ. A rational SO(3)
     rotation matching the Rot2 angle does not exist for arbitrary triples. Documentation fix
     only; the squaring helper was correctly not implemented.
  3. ob-06 F5 "silent trap" overstated — the published docs state the `Observed` mapping; the
     real gaps are the missing `from_counts` and the private flattening.
  4. ob-06 F2 contestable, recommended by-design — the 2x support-width threshold has a
     defensible reading and the README doctest depends on it.
  5. ob-05 F9 wording error — `hnf-lattice`'s README does state row-style; the trap is
     `solve_integer`'s column convention.
  6. ob-05 F7 partially acknowledged — the README already states f64 coordinates; the
     misleading part was the crates.io description.
  - Builder-measured numbers not re-run by triage (ob-05 F17 docs.rs coverage, ob-06 F4
    Sobol violation counts / CI widths, ob-06 F8 attenuation numbers) remain `[unverified]`
    by the triage, though the retests reproduce the mechanisms.
- **Residual open work:** the fix-later findings (11 of the 27 in ob-05/ob-06, plus open items
  from earlier loops, plus ob-07's G4/G7), the O1–O8/O1–O9 observations, ob-07's O1 upstream
  changelog suggestion, and ob-02's missing closed-loop retest.
  No crate was published as part of this tracked record; publication state is in
  `docs/PUBLICATIONS.md`.
