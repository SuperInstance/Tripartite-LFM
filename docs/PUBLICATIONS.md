# Publications — crates.io ledger

Crates published to crates.io from this research line, verified against the crates.io API on
2026-12-30 UTC. This file is a record of what is live; the tracked design documents remain a
plan, not an implementation (see root README). Evidence labels: [measured] = checked on
crates.io on the date above.

## Summary

| crate | max version | versions | docs link | what it is |
|---|---:|---:|---|---|
| `pose-band-cert` | **0.1.0** | 0.1.0 | yes | tolerance-band certificates for pose edits (motion L2): exact-rational bands + outward-rounding deviation hulls, adversarial kill gate 0 accepted of 46,261 violators, real-corpus MIDI wire-annex measurements; no_std+alloc |
| `bvh-canon` | **0.1.0** | 0.1.0 | yes | strict Biovision Hierarchy parser with byte-canonical form + SHA-256 digest (motion L1): exact i128-decimal channels, published conformance corpus w/ license evidence + independent Python oracle |
| `ternary-engine-q32` | **0.2.0** | 0.1.0, 0.2.0 | yes | zero-dep no_std Q32.32 fixed-point inference core mirroring Cortex-M33 semantics (UNO Q lane; published under the free crates.io name to avoid the existing ternary-engine GitHub crate collision; lib name stays ternary_engine) |
| `plato-room-core` | **0.1.0** | 0.1.0 | yes | PLATO room event-log core: hash-chained entries, tile views, chess integration via chess-core 0.1 |
| `clipspan` | **0.1.1** | 0.1.0, 0.1.1 | yes | FK-chain interval propagation for BVH clips (motion L5): exact rational rotation composition + interval trig with outward rounding; containment certified against 50-digit mpmath ground truth over 7,200 frames; caught a real diagonal-sign bug in development |
| `forget-cert` | **0.1.0** | 0.1.0 | yes | verifiable erasure (constitutional-stack forgetting/rights organ, GDPR Art17): logical vs cryptographic deletion receipts a regulator verifies, 4 verdicts (ErasedLogical/ErasedCryptographic/NotErased/Forged), 7 forgery controls rejected, modes never cross-verify; composes weight-journal+honest-core by version; 36 tests MSRV 1.70; honest threat-model (chain-bound erasure, not disk/backup; stage-1 toy crypto disclosed) |
| `receipt-ledger` | **0.1.0** | 0.1.0 | yes | provable human-readable audit ledger (constitutional-stack temporality organ): hash-chained receipts composing honest-core 0.1.2 Chain/Verifier + weight-journal 0.1.2 Hlc by version, first-bad-record localization (4336/4336 bit-flips exact), replay determinism, RCPT1 canonical encoding, plain-language audit lines; 29 tests MSRV 1.70, zero third-party deps |
| `ramsey-cert` | **0.1.0** | 0.1.0 | yes | dependency-free Ramsey witness-graph re-verifier (R(5,5) family): canonical edge-list/2-coloring parser, deterministic branch-and-bound K-free search with full tree journal, FNV-1a128 fingerprint; Exoo 1989 K42 (5,5)-witness independently re-verified (428+433 edges, both colors K5-free), 861/861 Lean cross-check; 39 tests MSRV 1.70 |
| `cyclotomic-exact` | **0.1.1** | 0.1.0, 0.1.1 | yes | exact Q(zeta_n) arithmetic (Hadwiger-Nelson substrate): ring/quotient ops, conjugation, norm-to-Q, Mobius-built Phi_n (30 sympy goldens), no-transcendence unit-distance decision; 115,500 property cases |
| `phi-lattice` | **0.6.4** | 0.1.0-0.6.4 | - | A4 quasicrystal Z[phi] cut-and-project tensor algebra (PRE-EXISTING, backfilled 2026-12-30 after blind-lens cross-check found it live but unlisted) |
| `splat-lattice` | **0.2.1** | 0.1.0-0.2.1 | - | splat-weave paper mechanisms crate (conservation pruning, snap-triggering, t-minus scoring; PRE-EXISTING, backfilled same sweep) |
| `udg-verifier` | **0.1.1** | 0.1.0, 0.1.1 | yes | drift-free unit-distance graph verifier (Hadwiger-Nelson family artifact 2): byte-exact G418 record-graph reproduction via cyclotomic-exact, 100,000/100,000 mutation rejection with exact difference certificates, MAV2-pinned reports |
| `honest-core` | **0.1.2** | 0.1.0-0.1.2 | yes | shared studs for honest building blocks: per-clock stamps, typed certificates, closed refusal vocabulary, domain-separated SHA-256 record chain (PRE-EXISTING crate; 0.1.2 additive measurement locus published 2026-12-30 from the 0.2 RFC lane after a 9-point gate battery: strictly additive API 74->77, consumer goldens byte-identical) |
| `chess-core` | **0.1.0** | 0.1.0 | yes | chess position/rule core (PLATO chess line): strict move gen, SAN, FEN; behavior-preserving clippy-1.101 rewrites at publish |
| `matrix-sim` | **0.1.1** | 0.1.0, 0.1.1 | yes | monochrome-matrix simulation renderer (E5 line): deterministic frame model, consumed by spasim-matrix |
| `motion-replay-cert` | **0.1.0** | 0.1.0 | yes | animation replay-agreement contracts (motion program L3): declared Q motion-program type + digest, outward-rounding float-to-Q adapter, admissible clock-offset-set reports built on tick-tape/honest-core/actor-clocks; no_std+alloc |
| `csfl-sync` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | yes | CRDT-style lattice sync + LT fountain coding for radio links (zero-dep, no_std core, `PROTOCOL_VERSION` 2) |
| `deadband-link` | **0.1.4** | 0.1.0-0.1.4 | yes | sensor/telemetry gating link with integrity trailer (CRC-16/CCITT-FALSE), reconnect, transmit-order seq; `forbid(unsafe_code)` |
| `claim-surface` | **0.1.6** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4, 0.1.5, 0.1.6 | | yes | Lean 4 claim-surface extractor (declarations, clauses, resolution; 122 tests; 0.1.6 adds corpus conformance tests — dev-dep only, runtime deps still zero) |
| `lexer-conformance-corpus` | **0.1.0** | 0.1.0 | yes | zero-dependency Lean 4 golden token corpus (10 snippets) + token-diff conformance harness |
| `lean-trust-scan` | **0.1.6** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4, 0.1.5, 0.1.6 | yes | Lean hazard scanner (sorry / axiom / option / env-mutation); 0.1.6 adds corpus conformance tests (dev-dep only, runtime deps still zero) |
| `verdict-log` | **0.1.4** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4 | | yes | verdict + coverage log tools (schema `verdict-log/run/v1`) |
| `lean-export-index` | **0.1.6** | 0.1.0-0.1.6 | | yes | index/shard planner over Lean export prefixes; 0.1.5: clippy 1.101 `needless_range_loop` rewrite, behavior-preserving |
| `lean-export-shard` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | | yes | shard partitioner for lean-export-index |
| `rational-rotations` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | exact rational rotations from Pythagorean triples; checked overflow (fix-now R1) |
| `manski-bounds` | **0.1.3** | 0.1.1, 0.1.2, 0.1.3 | yes | Manski partial-identification bounds; additive `ate_sensitivity_bounded` / `ate_mtr_mts_checked` (fix-now M1) |
| `pythagorean-hodograph` | **0.2.2** | 0.1.0, 0.2.0, 0.2.1, 0.2.2 | yes | Pythagorean-hodograph curves with certified exactness; preimage predicate docs (fix-now P1) |
| `sensitivity-uq` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | Sobol/Morris sensitivity + uncertainty; `diagnostics()` + CI (fix-now S1) |
| `synthetic-tabular` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | Gaussian-copula synthetic tabular data; binary-column diagnostics (fix-now T1) |
| `root-lattices` | **0.1.3** | 0.1.0-0.1.3 | yes | root lattice A_n/D_n/E8 quantization; honest f64 tolerance, additive exact membership (fix-now L1) |
| `factor-graph-core` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | 2-D pose-graph optimisation; README/metadata fixed (MET) |
| `partial-identification-lp` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | partial identification LP; docs + rust-version (MET) |
| `eisenstein` | **0.4.3** | 0.4.2, 0.4.3 | yes | Eisenstein integers / A2 lattice; docs/metadata fixes (MET) |
| `aabb-collision` | **0.2.1** | 0.1.0, 0.2.0, 0.2.1 | yes | 2D/3D AABB collision with real sweep-and-prune, validation API, docs + proof-of-work examples |
| `account-model` | **0.2.2** | 0.1.0, 0.2.0, 0.2.1, 0.2.2 | | yes | illustrative account-based world state: checked arithmetic, gas, logs, contract creation, snapshots |
| `ackermann_function` | **0.2.2** | 0.1.0, 0.2.0, 0.2.1, 0.2.2 | | yes | Ackermann function: fixed the 0.1.0 binary hang, library API with closed forms and overflow-aware values |
| `spreadsheet-engine` | **0.2.1** | 0.1.0, 0.2.0, 0.2.1 | yes | living AI spreadsheet engine; deps cleaned, warnings fixed, docs + proof-of-work examples |
| `bare-lattice` | **0.2.3** | 0.1.0, 0.2.0, 0.2.1, 0.2.2, 0.2.3 | | yes | 0.2.3: clippy 1.101 `needless_range_loop` rewrite, behavior-preserving; no_std zero-heap CRDT join cells, wire v2: delta/join_changed, const-generic `Table<N>` router, Min/PN/Quota/G/HLC/Snapshot cells, streaming decoder + rich `DecodeError`, golden conformance vectors (independently CRC-verified), 896 bit-flips 0 corrupt accepts; 57 tests + 2 doctests, MSRV 1.79 verified, thumbv8m `ldaex/stlex` asm evidence |
| `constraint-schedule` | **0.2.2** | 0.2.0, 0.2.1, 0.2.2 | yes (0.2.1) | ob-07 fix-now R2: additive `check_complete_schedule`, `check_assignment_at`, deterministic `optimize_seeded`, `find_overlaps`; deps 4->2 runtime (thiserror removed, serde_json dev-only) |
| `deterministic-transcendental` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | | yes | interval-bounded pinned-rounding Q64.64 sin/cos/exp/ln/pow + exact Pythagorean rotation; 0 deps, no_std, forbid(unsafe); 24 tests; 12,000 oracle checks 0 violations; NOT exact transcendentals |
| `constraint-theory-core` | **0.3.3** | 0.3.1, 0.3.2, 0.3.3 | yes (0.3.3) | ob-07 fix-now R1+P1+D1: F1 real `queen_diag` diagonal check, F2 pairwise Binary diagonal table (n=12 7,810,798 -> 404 nodes, 9,070 -> 0.95 ms), F3 flags honoured, additive `_n`/`try_*` APIs, F9 backtracks, F10 partial-map fix, docs/metadata |
| `camel-exact` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | | yes | checked exact i128 rational arithmetic + 2D geometric predicates (orient, segment intersect, point-in-polygon, simple-polygon); no float, no_std, zero deps, forbid(unsafe); MSRV 1.70 verified; Camel D1 kernel |
| `camel-guard` | **0.1.0** | 0.1.0 | yes | single-word exact guard snapshots + seqlock (tag16/tag64): exhaustive 252-interleaving proof 0 torn accepts vs 2/6 torn for naive two-word, 2M-publish stress 0 torn, T-minus trigger table 0-lost over 10,287 rows + 100/100 fixture conversion; no_std zero deps, 5 cross-targets, MSRV 1.70 |
| `camel-codec` | **0.1.1** | 0.1.0, 0.1.1 | yes | camel/path-codec@0 tolerance-labelled macro codec (exact line/arc/pt, deterministic expansion, exact deviation): arc families 100% point-exact at 7.0-7.5k tokens, honest negative on 40x median threshold (19.1x, distribution NOT re-tuned), i128 arc-run bounds documented; MSRV 1.70; 0.1.1: clippy 1.101 `needless_range_loop` rewrite, behavior-preserving |
| `camel-cam-core` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | | | yes | camel/cam-pair@0 schema: strict parser, canonical encoding, pure-Rust SHA-256, exact 2.5D CAM pair verifier (Accepted/Certificate or 15 violation codes), camel-verify CLI; 43.5 us median verify; 0.1.2: convex fast-path soundness fix for non-simple stock (caught by 50k-pair differential fuzz vs independent Python oracle, 5/5 repros flipped, 0-disagreement re-sweep) |
| `weight-journal` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | append-only hash-chained live weight-edit journal: 18,413/18,413 single-byte tamper catch with exact-index localization, deterministic actor-lane merge (200x comm/assoc/idem 0 violations) with reported conflicts, canonical digests, verdict-log/run/v1 adapter; no_std, zero deps, MSRV 1.70, thumbv6m+v7em builds; clean-room (AGPL inspiration only); 0.1.2: clippy 1.101 `needless_range_loop` rewrite, behavior-preserving |
| `camel` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | | | yes | umbrella grab: exact CAM pair verification whole-crate — i128 rational kernel + 2D predicates + camel/cam-pair@0 schema/verifier + SHA-256 certificates + camel-verify CLI; 223 fixtures 0 false accepts, MSRV 1.70, zero deps, forbid(unsafe) |
| `continued-fractions` | **0.1.1** | 0.1.0, 0.1.1 | yes | exact CF over i128: canonical expansions, convergents/semiconvergents, first-kind best approx (129,600-case exhaustive brute cross-check, 0 violations) + second-kind convergent bound kept separately after the spec subtlety was caught, Stern-Brocot, dyadic float forensics; no_std, zero deps, MSRV 1.70, thumbv7em |
| `manifest-audit-verifier` | **0.1.1** | 0.1.0, 0.1.1 | yes | MAV1/MAV2 reproducibility-manifest verifier: hash-chained artifact claims, exact-record tamper diffs, offline crates.io-snapshot version checks, 17 malformed vectors rejected; 0.1.1 adds MAV2: tree digest over a directory (no_std-computable fold over sorted path+digest pairs), freeform consumer field on `requires` edges, `conforms-to`/`mirrors` relation edges, MAV-REPORT-2 (MAV1 output byte-identical); 89 tests debug/release/1.70, zero deps |
| `weight-audit-kit` | **0.1.0** | 0.1.0 | yes | THE composition crate: fixture Q4_0 edits -> two weight-journal lanes -> tensor-region-merge (conflicts reported) -> fidelity-cert certificates -> verdict-log/run/v1 -> MAV2 manifest w/ tree digest verified in-process; byte-identical reruns, tamper exits 1 naming tree node; zero third-party deps (exact pins), MSRV 1.70, live-gguf feature consumes gguf-mmap 0.1.2 |
| `weight-lattice` | **0.1.1** | 0.1.0, 0.1.1 | yes | weight-state observation merge: field-wise join cells (Or/MaxWord/LWW/GCounter/HlcWord) over tensor digests+actor lanes; ACI+delta laws 0 violations (5,000x5 rounds), I1-I3 invariants, 10 goldens + 12 decode rejects; no_std, zero deps, MSRV 1.70 |
| `determinism-harness` | **0.1.1** | 0.1.0, 0.1.1 | yes | replay proofs: canonical WDTH/v1 event logs, per-step fingerprints, first-divergence Drift reports; 180,000 replays 0 drift, 30,000/30,000 payload mutations localized at exact step, goldens cross-toolchain stable (1.70.0/stable); no_std, zero deps, MSRV 1.70 |
| `tensor-region-merge` | **0.1.1** | 0.1.0, 0.1.1 | yes | 3-way concurrent weight-region merge with deterministic reported conflict sets: commutativity/associativity/idempotence/permutation 0 violations over 10^4 fixed-seed scenarios, 18 pinned goldens, revert-cancel via exact base-span match; no_std, zero deps, MSRV 1.70 |
| `verdict-weight` | **0.1.1** | 0.1.0, 0.1.1 | yes | weight-edit run records in verdict-log/run/v1 shape: required-key contract transcribed with source-line provenance, deterministic zero-dep JSON writer, 10 goldens digest-stable across 1.70/1.85/1.99/nightly; no_std, forbid(unsafe), MSRV 1.70 |
| `fidelity-cert` | **0.1.1** | 0.1.0, 0.1.1 | yes | per-element interval certificates for GGUF quant blocks (Q4_0/Q4_1/Q5_0/Q5_1/Q8_0): 100k blocks / 3.2M elements 0 enclosure violations vs independent exact-rational harness, bound/true median 1.000002, 0 blocks over one format step; no_std, forbid(unsafe), MSRV 1.70, thumbv6m+v7em; first consumer of interval-core |
| `interval-core` | **0.1.2** | 0.1.1, 0.1.2 | yes | no_std zero-dep interval arithmetic with checked i128 wide-int endpoints and directed rounding: 2,634 conformance ops vs exact-rational reference 0 containment violations, 5,000 property rounds, MSRV 1.70 verified, thumbv7em build; integer quantization limits documented |
| `exact-units` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | | yes | exact rational unit conversion + dimensional checks: 147-unit catalog (146 exact-by-definition, psi flagged conventional), 1752-pair roundtrip 0 violations, typed overflow, thumbv7em build; no_std, zero deps, MSRV 1.79 |
| `plato-demo` | **0.1.1** | 0.1.0, 0.1.1 | yes | PLATO HN demo binary: 59 seed tiles -> 2,500+ tiles -> 4-specialist DCS fleet -> trust routing -> belief tiers -> ghost afterlife; the `SuperInstance/plato-demo` HEAD is a *different* demo (claim drift, see staging/pub-E1-report.md) |

All 37 crates in this table were verified live via `https://crates.io/api/v1/crates/<name>` on 2026-12-30 [measured] (the four pub-CI2 republishes were re-verified against the same API the same day).

## Honest notes [measured]

- **Metadata wave 1 (pub-E1) [measured 2026-12-30].** A metadata-only patch bump (keywords + categories from the crates.io keyword audit, `homepage` pointed at `https://crates.io/crates/<crate>` where it was missing or pointed at GitHub) republished 15 crates: constraint-schedule 0.2.2, sensitivity-uq 0.1.2, claim-surface 0.1.5, weight-journal 0.1.1, verdict-weight 0.1.1, synthetic-tabular 0.1.2, spreadsheet-engine 0.2.1, rational-rotations 0.1.2, csfl-sync 0.1.3, eisenstein 0.4.3, aabb-collision 0.2.1, camel 0.1.3, camel-exact 0.1.2, bare-lattice 0.2.2, plato-demo 0.1.1. crates.io metadata is immutable per published version, so every keyword change needs a new publish; the other 22 audited crates were republished in wave 2 (pub-E2, see below).
- **Metadata wave 2 (pub-E2) [measured 2026-12-30].** A metadata-only patch bump (keywords + categories from the crates.io keyword audit, `homepage` pointed at `https://crates.io/crates/<crate>`) republished the remaining 22 audited crates: account-model 0.2.2, ackermann_function 0.2.2, constraint-theory-core 0.3.3, continued-fractions 0.1.1, deadband-link 0.1.3, determinism-harness 0.1.1, deterministic-transcendental 0.1.2, exact-units 0.1.2, factor-graph-core 0.1.2, fidelity-cert 0.1.1, interval-core 0.1.2, lean-export-index 0.1.4, lean-export-shard 0.1.3, lean-trust-scan 0.1.5, manski-bounds 0.1.3, packaging-hygiene-lint 0.1.3, partial-identification-lp 0.1.2, pythagorean-hodograph 0.2.2, root-lattices 0.1.2, tensor-region-merge 0.1.1, verdict-log 0.1.4, weight-lattice 0.1.1. All 22 now carry the audit keywords and categories and every `homepage` is the crates.io crate page; no crate changed code, API or behaviour. Only the crates verified `no_std` **and** no-alloc got the `no-std::no-alloc` sub-category (deadband-link, continued-fractions, deterministic-transcendental, interval-core, exact-units, fidelity-cert); std-only crates got no `no-std` category. `constraint-theory-core` 0.3.3 additionally closes the pub-A12b flag - its registry description, keywords and `homepage` now match the repo manifest.
- **Documentation metadata is now on every published crate [measured 2026-12-30].** A
  metadata-only patch bump (no code change) added `documentation = "https://docs.rs/<crate>"` to the
  six crates that had `documentation: null` (deadband-link 0.1.2, claim-surface 0.1.3,
  lean-trust-scan 0.1.3, verdict-log 0.1.2, lean-export-index 0.1.2, lean-export-shard 0.1.1).
- **Clippy 1.101 drift fix (pub-CI2) [measured 2026-12-30].** Four crates were republished with iterator-idiomatic, behavior-preserving rewrites of the six `clippy::needless_range_loop` sites that clippy 1.101.0 flags: `lean-export-index` 0.1.4 -> **0.1.5** (src/scan.rs:1285, src/store.rs:388), `camel-codec` 0.1.0 -> **0.1.1** (src/fit.rs:564), `weight-journal` 0.1.1 -> **0.1.2** (src/record.rs:295), `bare-lattice` 0.2.2 -> **0.2.3** (src/cell.rs:916, src/cell.rs:1212). No behaviour change: the published tarballs differ from their predecessors only in the rewritten source lines, the manifest/CHANGELOG and the version field of `Cargo.lock` - no test, fixture or golden file changed, and weight-journal's pinned fixture digest (`8bc9e6b8e64e4e30ecb74a55dc860e66788850524c72796d48c061ea6e04c8ef`) and bare-lattice's golden vectors still pass. The CI toolchain was **not** pinned: each repo's workflow keeps `dtolnay/rust-toolchain@stable` so future drift is still detected.
- **spreadsheet-engine was not republished (pub-CI2 judgment call) [measured 2026-12-30].** Its rustfmt drift was fixed repo-side by a fmt-only commit ("fmt: rustfmt drift fixes (no behavior change)", examples/advanced.rs, examples/basic.rs, examples/tutorial.rs). Those three example files are repo-local work that was never in the published tarball - the published 0.2.1 content (`src/`, `examples/bench_tick.rs`, `examples/demo.rs`, README/RESULTS/CHANGELOG) is byte-identical to the repo - so a 0.2.2 publish would duplicate the registry content without changing it and was skipped.
- **Version-breaking changes are documented in each crate's CHANGELOG** (e.g. `csfl-sync` 0.1.1
  is wire-breaking: `PROTOCOL_VERSION` 1 -> 2; `account-model` 0.2.0 changed the error type and
  charges gas; `ackermann_function` 0.2.0 fixed a hanging binary).
- The crates named in the *outside-fix* batch were published by this line as patch releases
  inside a closed-loop outside-builder loop (fix -> publish -> the same builder project re-tests
  the published version; see [research/nightshift/outside-fix-loop.md](../research/nightshift/outside-fix-loop.md)).
  Additive fixes leave the legacy APIs unchanged, so retest verdicts there are often *partial*,
  not fully resolved.
- `eisenstein` 0.4.2: README images point at published raw URLs; the pre-existing 8 unresolved
  rustdoc intra-doc links are unchanged and noted in the crate CHANGELOG.

| `packaging-hygiene-lint` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | | | yes | static packaging-hygiene lint for crates.io-bound crates (README staleness, metadata fields, shipped `target/`, repository ownership); zero-dep, std-only, `forbid(unsafe_code)`; 14 unit + 9 integration tests; MSRV 1.70 verified |

**Corpus integration [measured 2026-12-30].** `lexer-conformance-corpus` 0.1.0 was published to crates.io (repo: SuperInstance/lexer-conformance-corpus) — the first crate here that exists to serve other published crates, making the golden Lean 4 token corpus and its token-diff harness a registry dependency. `lean-trust-scan` 0.1.6 — the first to take a (dev-only) registry dependency — adds `tests/corpus_tests.rs` running the shipped lexer over the corpus's ten snippets: 9/10 match, and the one deviation (`3.5` lexed as `3`, `.`, `5` — no fractional-number support in the scanner) is pinned by the test rather than normalized away. Runtime dependencies remain zero. GitHub Actions CI (test + clippy + fmt) added; first run passed.

**Corpus integration, second pass [measured 2026-12-30].** `claim-surface` **0.1.6** is live, following the same pattern as `lean-trust-scan` 0.1.6: `tests/corpus_tests.rs` runs the shipped lexer over the corpus crate's ten golden snippets (10/10 match, **no** deviation pinned — unlike `lean-trust-scan`, which pins `3.5` → `3`, `.`, `5`), `lexer-conformance-corpus ^0.1.0` is a **dev** dependency only (runtime dependencies remain zero), and GitHub Actions CI (test + clippy + fmt) was added to `SuperInstance/claim-surface` — first run 52785623305, success. `no-exec-assert` **0.1.1** (working copy; **not published** — deliberately absent from the table above) carries the same corpus integration (10/10, no pinned deviation) plus CI in `SuperInstance/no-exec-assert` — first run 52789737898, success; it stays off crates.io because the crate's own `RESULTS.md` §6 recommends folding it into `lean-trust-scan` and retiring the standalone crate, and that fold has already landed (`Outcome`, `assert_no_pattern`, `guarantee_json`, `SCHEMA_GUANTEE`), so a ~70–80% overlapping second crate was not forced onto the registry. Full analysis: `.research-cache/staging/corpus-integration-both.md`.

**CI coverage [measured 2026-12-30, updated by pub-CI2].** GitHub Actions CI (`cargo test --all-targets`, `cargo clippy --all-targets -- -D warnings`, `cargo fmt --check`) runs on every push and pull request in `SuperInstance/claim-surface` (first run 52785623305, success) and `SuperInstance/no-exec-assert` (first run 52789737898, success). **41 of the 42 surveyed repos now carry a CI workflow** (23 added by the CI rollout + 18 pre-existing bespoke workflows); first-run green counts: 19 of the 23 newly added workflows were green on their first run, and the other 4 (`lean-export-index`, `camel-codec`, `weight-journal`, `bare-lattice`) failed only in the clippy step on clippy 1.101's `needless_range_loop` lint - fixed in pub-CI2 by iterator rewrites with **no toolchain pinning**, so CI drift-detection stays live. Of the 18 pre-existing workflows, 17 were green; `spreadsheet-engine` failed only at `cargo fmt -- --check` (pre-existing rustfmt drift) and is green after a fmt-only commit. Repos still without a workflow are pending dependency/buildability work, not lint debt: `csfl-sync` (fmt/clippy debt in another agent's in-flight 4-member workspace - ahead-work, flagged only), `plato-chess-room` and `tiny-chess-agent` (path dependencies on the unpublished `chess-core` / `ternary-engine` / `plato-room-core`), and `spasim-matrix` (path dependencies on the unpublished `matrix-sim` / `spasim-rust`). The corpus remains a smoke/regression suite over ten golden snippets, not a cross-lexer conformance gate.

## Python publications (PyPI) [measured 2026-12-30]

Two Python packages from this line are published on **PyPI** — the Python
index, not crates.io. They are runtime siblings of the crates ledger above,
kept in their own section so the crate table stays a crates.io ledger:

| package | version | project page | what it is |
|---|---|---|---|
| `adoption-gate` | **0.1.0** | https://pypi.org/project/adoption-gate/ | adoption gate for model-proposed changes: PARAMS surface authority (VARIANT/PLACEMENT/SMITH), hashed INVARIANT blocks, clamp-recording resolve, deterministic mint checks; 21 tests; stdlib-only; no leaked file handles |
| `determinism-cert` | **0.1.0** | https://pypi.org/project/determinism-cert/ | claim-classed cross-device consistency certificates (`bit-identical` / `bounded-agreement`) as an in-toto predicate plus a re-deriving verifier; 16 tests; stdlib-only; packaged fixtures |

**Verified live [measured 2026-12-30].** `https://pypi.org/pypi/<name>/json`
resolves for both at version 0.1.0 (wheel + sdist on each), and a fresh venv
(`pip install adoption-gate determinism-cert` from the **default index**)
installed both and ran the published test suites against the *installed*
wheels: **21/21** and **16/16**, clean under
`python -W error::ResourceWarning -m pytest`. Both console scripts
(`adoption-gate`, `determinism-cert`) work from the installed copy, and the
published trees are mirrored blob-for-blob in `SuperInstance/adoption-gate`
and `SuperInstance/determinism-cert`. Full record:
`.research-cache/staging/PACKAGING-STATUS.md` (internal, gitignored).

## Sources of record

- Release narrative: `research/nightshift/csfl-sync-release.md`, `research/nightshift/outside-fix-loop.md`, `research/nightshift/gln-crates-release.md`.
- Working records (gitignored): `.research-cache/csfl-sync/`, `.research-cache/gln-crates/`,
  `.research-cache/outside-fixes/OFIX-STATUS.md`, `.research-cache/outside-builders/`.
- Publication queue/status tasks: `.research-cache/plans/tasks.json`.

## Reconciliation note (2026-12-30)

[measured] Full API sweep: every row above verified against crates.io API and pypi.org JSON API on
2026-12-30 UTC — 43 Rust crates live, 2 Python packages live, 0 ledger-vs-registry version
mismatches. Earlier verbal counts of "52 crates" in session notes were wrong; 45 artifacts total is
the authoritative number.

Finding [measured 2026-12-30]: crates.io accepted a 230-char description (motion-replay-cert 0.1.0) - the <=200 constraint that bit keyword work applies to KEYWORDS (<=5 items, <=20 chars each), not descriptions.

Agent substrate update [measured 2026-12-30]: grok Build CLI now runs as a PERSISTENT tmux session (tmux -s grok, workspace /home/proart/grok-desk) in addition to one-shot --prompt-file runs; first steering round-trip verified (PROBE-OK).

## Count correction (2026-12-30, later sweep)

After chess-core/matrix-sim/motion-replay-cert/bvh-canon/pose-band-cert/clipspan/ternary-engine-q32/plato-room-core
the ledger stands at **51 crates.io + 2 PyPI = 53 verified artifacts** [measured, full API sweep, 0
mismatches]. Mid-session verbal counts of 46/49 were stale.

Backfill note [measured 2026-12-30]: phi-lattice (0.6.3, created 2026-12-24) and splat-lattice (0.2.1, created 2026-12-27) are published-by-SuperInstance but escaped earlier ledger sweeps - surfaced by the relprec lens B crates.io cross-check. Fleet now 53 crates.io + 2 PyPI = 55 artifacts.

Night sweep (2026-12-30, latest) [measured]: honest-core 0.1.2 published (9-item gate battery, zero blocking defects; CHANGELOG scrubbed of internal refs pre-publish; repo snapshot d78a130 from published tarball). Fleet on this line: **54 crates.io + 2 PyPI = 56**, unchanged count otherwise; honest-core was already live as 0.1.1 and is now LEDGERED. Account-wide scale finding: the crates.io owner SuperInstance (user id 398500) carries ~800 crates total, only ~57 from this research line; a sibling-agent mass wave created 282 crates 2026-12-26..30 (dianoia family 0.2.0, band-agent-rs, band-midi-rs, deadband-sync 0.3.0, anytime-valid 0.1.1, proof-carrying-* trio, lll-certified, mpc-certified, mixing-certificates, ~160 lau-*/flux-*/conservation-*). See .research-cache/surveys/FOOTPRINT-2026-12-30.md.

clipspan 0.1.1 [measured 2026-12-30, this line]: additive per-cell stamp (exercised/decorative/unknown) carried as exact {num,den} u64 counts in a SEPARATE stamp document; to_json byte-identical, 12 suites green on stable/release/1.70, clippy/fmt clean, stamped golden pinned d9d9e006. Closes VACUITY-ANNEX band-redesign proposal #1 (decorative rung stamping) on the surface side: consumers can now mark cells the campaign showed to exclude nothing.

root-lattices 0.1.3 [measured 2026-12-30, this line]: the queued fix-or-reword lane escalated to a FIX after the audit found undisclosed class-(a) unsoundness (f64 running-sum membership decisions accepted points 1.0 from the lattice and quantize certified them with dist2=0); now exact i128 decisions + fail-closed 2^53 verify guard + disclosed A(1) band-boundary flip; 19 tests green on stable/release/1.70, clippy/fmt clean, zero reverse-dependents (blast radius measured), ob-05 builder uses caret dep - retest owed.

Sweep close (2026-12-30, latest) [measured]: five publishes - ternary-engine-q32 0.2.0 (additive wire/ring/pull + K2 FNV negative controls vs independent u128 definition; 0.1.0 files byte-identical; thumbv8m compile leg green) and the four two-number-law README remediations from the DOC-SWEEP audit (cyclotomic-exact 0.1.1 with the measured 5,343/16,500 overflow denominator, lean-export-index 0.1.6 teaser-vs-table fix, deadband-link 0.1.4, matrix-sim 0.1.1 - all companion numbers traced to the crates' own test output, no src changes, voice-gated). Roster now 55 rows / 57 unique names across file sections + 2 PyPI.

ramsey-cert 0.1.0 [measured 2026-12-30, this line]: the Ramsey math-family artifact published. Gate battery 8/8 PASS (name free, fixture sha256 == upstream SHA256SUMS, fingerprint re-derived 3 ways incl independent Python FNV, LICENSE files added, no-std false-keyword rejected). Witness is 42 vertices (K42), NOT 43 - briefing corrected; FAMILIES.md updated. No new Ramsey number claimed (FAMILIES kill: brute force won't move the upper bound). Repo SuperInstance/ramsey-cert from published tarball, CI seeded.

phi-lattice 0.6.4 [measured 2026-12-30, this line]: night-reverify B1 finding resolved by FIX not reword - the pentagon window's 'open' behavior was a direction-dependent half-open ARTIFACT (6/10 boundary samples accepted, ULP-flipping), inconsistent with the crate's own sibling closed implementation (layered.rs:133). accepts now a closed half-plane test (tol 1e-12*max(1,r)), 6 boundary regression tests, 144 tests green stable/release/1.70, 4M+grid+1.18M A4 points 0 interior disagreements vs 0.6.3. Also clears 0.6.3's pre-existing red CI gates (first green since 0.6.2). Root gate independently re-ran stable(144)/clippy/fmt/package before publish.

receipt-ledger 0.1.0 [measured 2026-12-30, this line]: the foundational audit primitive of the verifiable-agent-infrastructure wave (SEED-REVIEWS + CONSTITUTIONAL-STACK). Gate: 29/29 stable+1.70, 4336/4336 single-bit tamper flips localized to exact record, forged verdict rejected, replay byte-identical. Composes honest-core+weight-journal by version (no chain duplication); verdict-log deferred (MSRV 1.85>1.70) via map-without-depending precedent. Hygiene note: tarball shipped license field only, LICENSE files added in repo; include them in the crate at 0.1.1.

forget-cert 0.1.0 [measured 2026-12-30, this line]: the first encoded RIGHT in the constitutional stack - verifiable forgetting. Gate: 36/36 stable+1.70, all 7 negative controls rejected (forged erasure on live/recoverable targets never verifies as erased), logical/crypto modes distinguished, chain tamper localized. Honest limit disclosed: proves erasure within chain-bound state the store owns, NOT real disk/backup/replica erasure; stage-1 crypto is toy XOR (master-seed holder can re-derive). Stage 2: real AEAD+KMS, replica propagation, receipt-ledger integration.
