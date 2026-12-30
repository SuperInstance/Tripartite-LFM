# csfl-sync / deadband-link release arc + outside-fix batch

Date: 2026-12-29/30 (AKST/UTC). Working records live under `.research-cache/` (gitignored
working area on this machine). This note records what is live on crates.io and what was
measured, so the published state can be audited from the tracked repo alone.

## Published to crates.io (verified live via crates.io API)

| crate | version | status | notes |
|---|---|---|---|
| `csfl-sync` | **0.1.2** | live (max_version 0.1.2) | `DegreePolicy` (Heuristic default / Uniform opt-in, d>=1 clamp), O1-O3 closed, adversarial degree-1 test made policy-aware; `PROTOCOL_VERSION` stays 2, wire layout unchanged; Cargo.lock v3, rust-version 1.73 |
| `csfl-sync` | 0.1.1 | live | wire-breaking 0.1.0 -> 0.1.1 (`PROTOCOL_VERSION` 1 -> 2): compact 37 B frame header, `object_hash`, `droplet_mask`, `complete_verified`, metadata |
| `csfl-sync` | 0.1.0 | live | first publish |
| `deadband-link` | 0.1.1 | live | integrity trailer (CRC-16/CCITT-FALSE), reconnect preserving deadband, transmit-order seq in packer, `set_channel`/`reset_channel`; frame 15 -> 21 B; rust-version 1.70 |
| `rational-rotations` | **0.1.1** | live | fix-now R1 from the ob-05 outside-builder triage: checked `about_{x,y,z}_triple` (no debug panic / release wrap on i128 overflow), 2x-angle convention documented (README + rustdoc); no rename, no squaring helper |
| `manski-bounds` | **0.1.2** | live | fix-now M1 from the ob-06 outside-builder triage: additive `ate_sensitivity_bounded` (raw band intersected with `ate_worst_case`; binary fixture raw [-0.4924, +1.0076] -> bounded [-0.3349, +0.6650]) and additive `ate_mtr_mts_checked` (`AssumptionCheck` with `is_refuted`); legacy `ate_sensitivity` unchanged numerically and documented unclamped; `Estimate` not extended (non-exhaustive hazard); F2 threshold untouched + 2x-support-width doc |
| `sensitivity-uq` | **0.1.1** | live | fix-now S1: additive Sobol `diagnostics()` (negative S1, ST < S1, sum S1 > 1), CI extended to total_order, boots=100 documented; numbers bit-identical to 0.1.0 (proving_checksum 18446742923209465855); F9 README + documentation metadata. 15 tests |
| `synthetic-tabular` | **0.1.1** | live | fix-now T1: additive `Copula::fit_diagnostics` / `fit_strict` + `FitDiagnostics` flags binary-like columns (exactly two distinct values) and documents the attenuation caveat (latent rho=0.8 -> binary 0.588 -> synthetic 0.402 measured in-crate); 3+ level discrete gap documented; F9 README + documentation metadata. 11 tests |
| `pythagorean-hodograph` | **0.2.1** | live | fix-now P1: additive preimage predicate fixing the `rational_speed()` vs `NoPreimage` gap (h0 must be an exact square in Q(i); the half-scaled cubic has rational speed but no rational preimage; its offset is proven rational in test); README updated to 0.2 (offset/from_control_points_exact/feedrate present; deg 3/5 exact-verifier limit documented); CHANGELOG created |
| `root-lattices` | **0.1.1** | live | fix-now L1: description/rustdoc stop claiming "exact" root lattices (f64 coordinates, 1e-9 tolerance stated); additive `contains_exact`/`contains_exact_half` integer-half arithmetic (no tolerance); ob05 repro tests; demo output matches README table |
| `factor-graph-core` | **0.1.1** | live (docs link set) | MET bundle: README no longer says "Not yet on crates.io", `documentation` metadata, CHANGELOG |
| `partial-identification-lp` | **0.1.1** | live (docs link set) | MET bundle: `documentation` metadata + `rust-version = 1.70` (verified floor), CHANGELOG; proves `proving_ground` checksum unchanged |
| `eisenstein` | **0.4.2** | live (docs link set) | MET bundle: `documentation` metadata, README images point at published raw URLs, dangling `[workspace]` removed, `snap_from_angle` doc corrected; behaviour unchanged (ob-05 F10/F12 by-design, F11 fix-later) |
| `aabb-collision` | **0.2.0** | live (docs link set) | crate-improve: real sweep-and-prune (was O(n^2) loop mislabeled), `Error` + `try_new`/`try_from_center`, `normalized`/`is_valid`, full `AABB3` parity, `find_collisions_naive`/`find_collisions_distinct_ids`, README + 36 doctests + CHANGELOG + RESULTS.md + `examples/{demo,sweep_bench}.rs`, 11 integration tests; sweep == naive on 7 seeded scenes; 4.01x/8.79x/13.35x speedup at N=500/2000/8000 |
| `account-model` | **0.2.0** | live (docs link set) | crate-improve: checked arithmetic + typed `Error` enum, gas charged (`value + gas_used`, burned), transfer `Log` emission, `to: None` contract creation (derived address, `created`, credit, log), checked `mint`/`burn`/`total_supply`, `with_storage_root`; README + 25 doctests + CHANGELOG + RESULTS.md + `examples/demo.rs`; 3 unit + 12 integration tests; breaking changes documented |
| `ackermann_function` | **0.2.0** | live (docs link set) | crate-improve: FIXED the published binary hang on A(1,1) (sentinel+memo loop) -> new lib (ackermann, closed_form for m<=3, ackermann_iterative, digit_count: A(4,2)=19729 digits); main completes all 13 rows incl. A(4,1)=65533; README + 7 doctests + CHANGELOG + RESULTS.md + examples/{table,timing}.rs; 2 unit + 9 integration tests |
| `spreadsheet-engine` | **0.2.0** | live (docs link set) | crate-improve: removed unused `tokio`/`uuid`/`serde_json` (cargo tree 49→17 lines, lock 74→10 packages), fixed all warnings (clippy `-D warnings` clean), Div-by-zero/empty Max-Min errors, deterministic `Evolve`, `eval_order` sorted + missing refs ignored, `Grid::insert` auto-registers inputs, `Engine::tick` persists mutations + routes A2A, MIDI lowest CellId; README + 17 doctests (was 1) + CHANGELOG + RESULTS.md + `examples/demo.rs`; 102 unit tests (was 67); tick timing 35.772 ms median for 1024 cells × 100 ticks |

## csfl-sync 0.1.2 — what changed (all additive)

- **`fountain::DegreePolicy`** (public enum, `Default = Heuristic`): `Heuristic` is the 0.1.1
  inline algorithm extracted verbatim (same SplitMix64 seed, same three-branch draw);
  `Uniform` = `d ~ Binomial(k, 1/2)` by k fair bits from the same RNG, clamped to `d >= 1`
  (`uniform_degree`), then the shared partial Fisher-Yates `subset_mask`.
  Invariants `degree == popcount(mask)`, `mask != 0`, `1 <= degree <= k` tested over
  k in {1..8,16,32,63,64} x many seeds.
  In-crate reproduction of the P2 pilot (K=64, 200 seeds): heuristic mean **90.885** /
  succ@K **0.000**; uniform mean **65.620** / succ@K **0.295** (-27.8 %) [measured].
- **New additive API:** `droplet_mask_with_policy(...) -> Option<(u8,u64)>`,
  `FountainEncoder::with_policy`, `FountainEncoder::policy`,
  `FountainDecoder::complete_verified_hash32`, `math::object_hash32`. Existing
  `droplet_mask` signature kept (degrades to `(0,0)` for `num_blocks > 64` instead of panicking).
- **Adversarial test policy-aware:** `Heuristic` still asserts degree-1 and degree>=3 occur;
  `Uniform` asserts only the `d>=1` clamp invariant.
- **O1** (identity width): `object_hash32(d) == object_hash(d) as u32` matches the wire's
  `object_hash: u32`; truncation hazard documented; `complete_verified_hash32` accepts the
  wire-width identity and rejects polluted decodes.
- **O2** (header validation): `total_blocks > 64` rejected in `from_bytes` and
  `from_compact_bytes`; `AirFrameHeader::new` asserts the bound; no panic on malformed frames.
- **O3** (docs): `AirFrameHeader::from_bytes` rustdoc + doctest states compact-flagged headers
  return `None`; use `from_compact_bytes` / `AirFrame::from_bytes`.
- **Gates (run by root after the subagent returned):** `cargo test` 79 tests (34 unit +
  18 adversarial + 5 ob03 + 22 doctests), `--release` same, `clippy --all-targets -D warnings`
  clean, `fmt --check` clean, `cargo check --lib --no-default-features` clean,
  `cargo package` 20 files / 273.4 KiB.

## Outside-builder loop state (closed-loop beta-testing)

Protocol: an outside builder project (public surfaces only: crates.io / docs.rs / GitHub)
-> triage -> fix -> republish -> the same builder project retests the published version.

- ob-03 field-mesh-sync -> csfl-sync 0.1.0 findings F2/F3/F4/F5/F7/F10 -> ncs-02 fixes ->
  0.1.1 -> retest (ncs-03): 5 resolved + F10 pending publish, 0 regressions; observations
  O1-O3 -> 0.1.2 (this release).
- ob-04 sensor-telemetry-gate -> deadband-link 0.1.0 findings -> ndb-02 fixes -> 0.1.1 ->
  retest (ndb-03): 7/11 resolved.
- ob-05 exact-geometry-cad + ob-06 causal-uq-lab -> 27 findings triaged
  (`TRIAGE-OUTSIDE-2.md`): 10 fix-now, 11 fix-later, 5 by-design, 1 kill. Fix-now packages:
  R1 rational-rotations 0.1.1, M1 manski-bounds 0.1.2, P1 pythagorean-hodograph 0.2.1, S1
  sensitivity-uq 0.1.1, T1 synthetic-tabular 0.1.1, L1 root-lattices 0.1.1, MET metadata bundle
  (factor-graph-core 0.1.1, partial-identification-lp 0.1.1, eisenstein 0.4.2) — all live per
  `docs/PUBLICATIONS.md`. Closed-loop retest results: [outside-fix-loop.md](outside-fix-loop.md).

## Research lanes alongside (not published)

- Gaussian peeling vs GE (experiment): GE beats peeling at K=64 (mean 90.885 vs 101.93
  droplets; fixed budget 80: 21 % vs 1 %); degree distribution is the lever -> P2 pilot
  ADOPT (uniform rows), which is what `DegreePolicy::Uniform` now exposes.
- Synergy scout P3 pilot (base-3 trit packing): roundtrip 10^6 vectors 0 mismatches,
  243 exhaustive codes distinct, 13/255 byte values invalid and rejected, 19.92-19.99 %
  size saving vs 2-bit, 0.925x the 2-bit matvec time (bit-identical); verdict ADOPT-LATER
  (on-target decode cost unverified; no consumer yet).
- Aperiodic kernel: claim-status consolidated — 19 claims (C1–C19): 1 proved, 3
  partly-proved, 1 conditionally-true, 9 refuted, 5 unverified (see `CLAIM-STATUS.md`);
  E4b (core^4 enumeration)
  reproduced the companion counts exactly (1,659 distinct / 391 re-encodable / 1,268 not /
  762 quarter-odd; decomposition 762 + 506 + 391 = 1,659) with two wording clarifications
  recorded in `CORRECTIONS.md`.
- Lattice-phase: upstream spec mapping (14 confirmed / 6 divergent / 5 invented; bond lifetime
  is invented, upstream bonds are one-shot) and ideation (5 ranked boundaries; scoped ADOPT:
  csfl-sync `VerifiedObject<N>`; 10 decorative ideas rejected). The subsequent MVP (`phase-core`
  + `phase-gate`, 27 tests pass) is an honest negative: the phase/gate machinery does not beat
  plain newtypes on what it demonstrates (59-line plain-newtype baseline vs 385 code-ish lines), so
  the recommendation stays plain sealed newtypes at boundaries rather than a `phase-*` family
  (`ll-02`, `.research-cache/lattice-phase/mvp/RESULTS.md`).
