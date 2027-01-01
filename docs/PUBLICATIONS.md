# Publications — crates.io ledger

Crates published to crates.io from this research line, verified against the crates.io API on
2027-01-01 UTC. This file is a record of what is live; the tracked design documents remain a
plan, not an implementation (see root README). Evidence labels: [measured] = checked on
crates.io on the date above.

## Summary

| crate | max version | versions | docs link | what it is |
|---|---:|---:|---|---|
| `pose-band-cert` | **0.1.1** | 0.1.0, 0.1.1 | yes | tolerance-band certificates for pose edits (motion L2): exact-rational bands + outward-rounding deviation hulls, adversarial kill gate 0 accepted of 46,261 violators, real-corpus MIDI wire-annex measurements; no_std+alloc |
| `bvh-canon` | **0.1.1** | 0.1.0, 0.1.1 | yes | strict Biovision Hierarchy parser with byte-canonical form + SHA-256 digest (motion L1): exact i128-decimal channels, published conformance corpus w/ license evidence + independent Python oracle |
| `ternary-engine-q32` | **0.3.0** | 0.1.0, 0.2.0, 0.3.0 | yes | zero-dep no_std Q32.32 fixed-point inference core mirroring Cortex-M33 semantics (UNO Q lane; published under the free crates.io name to avoid the existing ternary-engine GitHub crate collision; lib name stays ternary_engine) |
| `plato-room-core` | **0.1.1** | 0.1.0, 0.1.1 | yes | PLATO room event-log core: hash-chained entries, tile views, chess integration via chess-core 0.1 |
| `clipspan` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | FK-chain interval propagation for BVH clips (motion L5): exact rational rotation composition + interval trig with outward rounding; containment certified against 50-digit mpmath ground truth over 7,200 frames; caught a real diagonal-sign bug in development |
| `forget-cert` | **0.2.1** | 0.1.0, 0.2.0, 0.2.1 | yes | verifiable erasure (constitutional-stack forgetting/rights organ, GDPR Art17): logical vs cryptographic deletion receipts a regulator verifies, 4 verdicts (ErasedLogical/ErasedCryptographic/NotErased/Forged), 7 forgery controls rejected, modes never cross-verify; composes weight-journal+honest-core by version; 36 tests MSRV 1.70; honest threat-model (chain-bound erasure, not disk/backup; stage-1 toy crypto disclosed) |
| `continuity-cert` | **0.2.0** | 0.1.0, 0.2.0 | yes | provable identity continuity (constitutional-stack lineage organ, Ship of Theseus): three-valued Continues/Drifts/Severed, change-without-evidence verifies Severed even against a perfect successor chain, consent never launders forgery; Identity = pubkey-like id + lineage root (never a URL); composes receipt-ledger+honest-core; 32 tests MSRV 1.70 |
| `origin-receipt` | **0.1.0** | 0.1.0 | yes | anti-confabulation receipts (constitutional-stack answerability organ): four cognition kinds in fixed causal order (origin/ownership/justification/surprise) on a receipt-ledger hash chain; lateness oracle Honest/Confabulated/NoOrigin (a justification is Honest only if strictly later than its origin AND post-hoc marked); storage permissive verdicts strict; backdating made detectable via NonMonotonicTimestamp (the detectable half of the capability partition); 29 tests MSRV 1.70 |
| `witness-receipt` | **0.1.1** | 0.1.0, 0.1.1 | yes | the recognition organ (an act is not complete until received): Witnessed/Unwitnessed/ForgedWitness keyed-commitment receptions bound to the act's chain head, Mirror dispositions Accept/Resist/Internalize (never overwrite); witness receipt is the witness's avowal (no seal/erase surface), verify_social binds identity+digest not payload so sealing ends causal activity not interpretability; Unwitnessed->CouldNotLook; 36 tests MSRV 1.70 |
| `relay-receipt` | **0.2.2** | 0.1.0, 0.1.1, 0.2.0, 0.2.1, 0.2.2 | yes | provenance chains for relayed statements (the telephone game as ontology): Relayed/ViewFromNowhere/BrokenChain, drift recorded not hidden (per-hop perspective filters + per-edge trust), content-based fact digests so faithful verbatim relays measure content_changed==false; a shared fact with no provenance is ViewFromNowhere never Relayed (kill); composes honest-core+receipt-ledger; 26 tests MSRV 1.70 |
| `policy-chain` | **0.2.1** | 0.1.0, 0.2.0, 0.2.1 | yes | sequence-aware governance (constitutional-stack jurisdiction/answerability organ): rules over action SEQUENCES, Clear/Open/Breach three-valued (Open = prefix landed, refuse-closed, the third value single-action gates never need); governance decision beside action receipts (evidence never destroyed), dissent preserved on-chain (contest is permission to disagree, not power over the record); kill fires — a violating sequence is caught though every step is Admit under constraint-gate; composes receipt-ledger+constraint-gate+honest-core; 65 tests MSRV 1.70 |
| `budget-meter` | **0.2.0** | 0.1.0, 0.2.0 | yes | receipt-backed metering + hierarchical budget (constitutional-stack stake organ): orchestrator->crew->worker ceilings, a dispatch draws down every scope (tightest headroom binds the refusal), Admitted/Degraded/Refused three-valued (Refused default); over-budget dispatch refused with a receipt naming the overspend, nothing drawn; conservation line-items==scope-counters==escrow buckets (integer, no float); composes receipt-ledger+honest-core+escrow-budget 0.1.1; 57 tests MSRV 1.70 |
| `polis-tick0` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | deterministic tick-0 simulation of an accountable-emergence polis (world-state is a fold over a hash-chained journal): the constitution's first empirical test — P1 law-sedimentation HOLDS, P2 trust RATE-asymmetry FAILS (0.349x vs 2x bar, structural across 8 seeds, not re-tuned, tripwire-guarded), P3 redemption HOLDS (14 replay-verified paths); pre-registration frozen before measurement; composes honest-core+receipt-ledger; 57 tests MSRV 1.70 |
| `polyglot-conformance` | **0.1.1** | 0.1.0, 0.1.1 | yes | substrate-independent identity (constitutional-stack addressability organ, wave-1 complete): canonical PCON1 byte-exact state encoding + domain-separated SHA-256 state hash + 7-vector conformance corpus (with state descriptions) any TS/C/WASM leg must reproduce byte-for-byte; integer-only identity path, no hidden Unicode normalisation, strict reader; kill fires (1075 leaf + 5208 byte mutants, 0 survivors); composes honest-core; 53 tests MSRV 1.70; 0.1.1: contract-defect fix — refusal vectors + strict-reader substrate notes + 16 MiB state ceiling, 57 tests |
| `constraint-vacuity-lint` | **0.1.0** | 0.1.0 | yes | a lint for vacuous prohibitions (the dialectic's freeze-lint-simulate made a crate): detects+names the five diseases (D1 no constructible failure mode, D2 right derived from its own subject, D3 undefined predicate under NAF, D4 demands a right be used, D5 forbids what the type already forbids); distinguishes declared-unreachable defence-in-depth from silent vacuity; Clean/Vacuous/Undecidable -> Accept/Refuse(Infeasible)/Inconclusive; kill = the lint is itself non-vacuous (each disease fixture flagged); composes honest-core+constraint-gate+polyglot-conformance; 30 tests MSRV 1.70 |
| `receipt-explorer` | **0.2.0** | 0.1.0, 0.2.0 | yes | forensic time-travel debugger over receipt chains (constitutional-stack recognition/inspection organ): reconstruct state at any tick by folding the journal, diff two runs to the FIRST differing receipt exactly (index + named field, 14 fields), confirmed by a disjoint second mechanism (determinism-harness fold); kill fires (planted divergence at k localized to k); composes receipt-ledger+honest-core+determinism-harness 0.1.1; 59 tests MSRV 1.70 |
| `memory-lattice` | **0.2.0** | 0.1.0, 0.2.0 | yes | offline-first CRDT agent memory (constitutional-stack persistence organ): cell-by-cell join composing weight-lattice + tensor-region-merge by version, one receipt-ledger receipt per merge, ACI convergence all 6 merge orders, 15840 bit-flips 0 missed, anti-vacuity negative controls; 57 tests MSRV 1.70 |
| `constraint-gate` | **0.2.0** | 0.1.0, 0.2.0 | yes | hard-constraint admission (constitutional-stack boundary/refusal organ): three-valued admit/refuse/abstain-refuse-closed (never silent pass), structural refusal naming the exact violated rule, receipt-ledger receipt per decision; batch-cap sequence violation caught; composes honest-core+receipt-ledger by version; 26 tests MSRV 1.70 |
| `receipt-ledger` | **0.2.3** | 0.1.0, 0.2.0, 0.2.2, 0.2.3 | yes | provable human-readable audit ledger (constitutional-stack temporality organ): hash-chained receipts composing honest-core 0.1.2 Chain/Verifier + weight-journal 0.1.2 Hlc by version, first-bad-record localization (4336/4336 bit-flips exact), replay determinism, RCPT1 canonical encoding, plain-language audit lines; 29 tests MSRV 1.70, zero third-party deps |
| `ramsey-cert` | **0.1.0** | 0.1.0 | yes | dependency-free Ramsey witness-graph re-verifier (R(5,5) family): canonical edge-list/2-coloring parser, deterministic branch-and-bound K-free search with full tree journal, FNV-1a128 fingerprint; Exoo 1989 K42 (5,5)-witness independently re-verified (428+433 edges, both colors K5-free), 861/861 Lean cross-check; 39 tests MSRV 1.70 |
| `cyclotomic-exact` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | exact Q(zeta_n) arithmetic (Hadwiger-Nelson substrate): ring/quotient ops, conjugation, norm-to-Q, Mobius-built Phi_n (30 sympy goldens), no-transcendence unit-distance decision; 115,500 property cases |
| `phi-lattice` | **0.6.5** | 0.1.0, 0.2.0, 0.2.1, 0.2.2, 0.3.0, 0.4.0, 0.5.0, 0.5.1, 0.5.2, 0.6.0, 0.6.1, 0.6.2, 0.6.3, 0.6.4, 0.6.5 | - | A4 quasicrystal Z[phi] cut-and-project tensor algebra (PRE-EXISTING, backfilled 2026-12-30 after blind-lens cross-check found it live but unlisted) |
| `splat-lattice` | **0.2.2** | 0.2.1, 0.2.2 | - | splat-weave paper mechanisms crate (conservation pruning, snap-triggering, t-minus scoring; PRE-EXISTING, backfilled same sweep) |
| `udg-verifier` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | drift-free unit-distance graph verifier (Hadwiger-Nelson family artifact 2): byte-exact G418 record-graph reproduction via cyclotomic-exact, 100,000/100,000 mutation rejection with exact difference certificates, MAV2-pinned reports |
| `honest-core` | **0.1.5** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4, 0.1.5 | yes | shared studs for honest building blocks: per-clock stamps, typed certificates, closed refusal vocabulary, domain-separated SHA-256 record chain (PRE-EXISTING crate; 0.1.2 additive measurement locus published 2026-12-30 from the 0.2 RFC lane after a 9-point gate battery: strictly additive API 74->77, consumer goldens byte-identical) |
| `chess-core` | **0.1.0** | 0.1.0 | yes | chess position/rule core (PLATO chess line): strict move gen, SAN, FEN; behavior-preserving clippy-1.101 rewrites at publish |
| `matrix-sim` | **0.1.1** | 0.1.0, 0.1.1 | yes | monochrome-matrix simulation renderer (E5 line): deterministic frame model, consumed by spasim-matrix |
| `motion-replay-cert` | **0.1.1** | 0.1.0, 0.1.1 | yes | animation replay-agreement contracts (motion program L3): declared Q motion-program type + digest, outward-rounding float-to-Q adapter, admissible clock-offset-set reports built on tick-tape/honest-core/actor-clocks; no_std+alloc |
| `csfl-sync` | **0.3.1** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.2.0, 0.3.0, 0.3.1 | yes | CRDT-style lattice sync + LT fountain coding for radio links (zero-dep, no_std core, `PROTOCOL_VERSION` 2); 0.2.0/0.3.0 published by sibling work [measured via API 2026-12-31] |
| `deadband-link` | **0.1.5** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4, 0.1.5 | yes | sensor/telemetry gating link with integrity trailer (CRC-16/CCITT-FALSE), reconnect, transmit-order seq; `forbid(unsafe_code)` |
| `claim-surface` | **0.1.6** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4, 0.1.5, 0.1.6 | | yes | Lean 4 claim-surface extractor (declarations, clauses, resolution; 122 tests; 0.1.6 adds corpus conformance tests — dev-dep only, runtime deps still zero) |
| `lexer-conformance-corpus` | **0.1.0** | 0.1.0 | yes | zero-dependency Lean 4 golden token corpus (10 snippets) + token-diff conformance harness |
| `lean-trust-scan` | **0.1.7** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4, 0.1.5, 0.1.6, 0.1.7 | yes | Lean hazard scanner (sorry / axiom / option / env-mutation); 0.1.6 adds corpus conformance tests (dev-dep only, runtime deps still zero) |
| `verdict-log` | **0.1.5** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4, 0.1.5 | | yes | verdict + coverage log tools (schema `verdict-log/run/v1`) |
| `lean-export-index` | **0.1.6** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4, 0.1.5, 0.1.6 | | yes | index/shard planner over Lean export prefixes; 0.1.5: clippy 1.101 `needless_range_loop` rewrite, behavior-preserving |
| `lean-export-shard` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | | yes | shard partitioner for lean-export-index |
| `rational-rotations` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | yes | exact rational rotations from Pythagorean triples; checked overflow (fix-now R1) |
| `manski-bounds` | **0.1.4** | 0.1.1, 0.1.2, 0.1.3, 0.1.4 | yes | Manski partial-identification bounds; additive `ate_sensitivity_bounded` / `ate_mtr_mts_checked` (fix-now M1) |
| `pythagorean-hodograph` | **0.2.3** | 0.1.0, 0.2.0, 0.2.1, 0.2.2, 0.2.3 | yes | Pythagorean-hodograph curves with certified exactness; preimage predicate docs (fix-now P1) |
| `sensitivity-uq` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | yes | Sobol/Morris sensitivity + uncertainty; `diagnostics()` + CI (fix-now S1) |
| `synthetic-tabular` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | yes | Gaussian-copula synthetic tabular data; binary-column diagnostics (fix-now T1) |
| `root-lattices` | **0.1.4** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4 | yes | root lattice A_n/D_n/E8 quantization; honest f64 tolerance, additive exact membership (fix-now L1) |
| `factor-graph-core` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | yes | 2-D pose-graph optimisation; README/metadata fixed (MET) |
| `partial-identification-lp` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | yes | partial identification LP; docs + rust-version (MET) |
| `eisenstein` | **0.4.4** | 0.1.0, 0.1.1, 0.2.0, 0.3.0, 0.3.1, 0.4.0, 0.4.1, 0.4.2, 0.4.3, 0.4.4 | yes | Eisenstein integers / A2 lattice; docs/metadata fixes (MET) |
| `aabb-collision` | **0.2.2** | 0.1.0, 0.2.0, 0.2.1, 0.2.2 | yes | 2D/3D AABB collision with real sweep-and-prune, validation API, docs + proof-of-work examples |
| `account-model` | **0.2.3** | 0.1.0, 0.2.0, 0.2.1, 0.2.2, 0.2.3 | | yes | illustrative account-based world state: checked arithmetic, gas, logs, contract creation, snapshots |
| `ackermann_function` | **0.2.3** | 0.1.0, 0.2.0, 0.2.1, 0.2.2, 0.2.3 | | yes | Ackermann function: fixed the 0.1.0 binary hang, library API with closed forms and overflow-aware values |
| `spreadsheet-engine` | **0.2.2** | 0.1.0, 0.2.0, 0.2.1, 0.2.2 | yes | living AI spreadsheet engine; deps cleaned, warnings fixed, docs + proof-of-work examples |
| `bare-lattice` | **0.3.0** | 0.1.0, 0.2.0, 0.2.1, 0.2.2, 0.2.3, 0.3.0 | | yes | 0.2.3: clippy 1.101 `needless_range_loop` rewrite, behavior-preserving; no_std zero-heap CRDT join cells, wire v2: delta/join_changed, const-generic `Table<N>` router, Min/PN/Quota/G/HLC/Snapshot cells, streaming decoder + rich `DecodeError`, golden conformance vectors (independently CRC-verified), 896 bit-flips 0 corrupt accepts; 57 tests + 2 doctests, MSRV 1.79 verified, thumbv8m `ldaex/stlex` asm evidence |
| `constraint-schedule` | **0.2.3** | 0.1.0, 0.2.0, 0.2.1, 0.2.2, 0.2.3 | yes (0.2.1) | ob-07 fix-now R2: additive `check_complete_schedule`, `check_assignment_at`, deterministic `optimize_seeded`, `find_overlaps`; deps 4->2 runtime (thiserror removed, serde_json dev-only) |
| `deterministic-transcendental` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | | yes | interval-bounded pinned-rounding Q64.64 sin/cos/exp/ln/pow + exact Pythagorean rotation; 0 deps, no_std, forbid(unsafe); 24 tests; 12,000 oracle checks 0 violations; NOT exact transcendentals |
| `constraint-theory-core` | **0.3.4** | 0.1.0, 0.1.1, 0.2.0, 0.3.0, 0.3.1, 0.3.2, 0.3.3, 0.3.4, 1.0.0, 1.0.1, 2.0.0, 2.1.0, 2.2.0, 2.2.1 | yes (0.3.3) | ob-07 fix-now R1+P1+D1: F1 real `queen_diag` diagonal check, F2 pairwise Binary diagonal table (n=12 7,810,798 -> 404 nodes, 9,070 -> 0.95 ms), F3 flags honoured, additive `_n`/`try_*` APIs, F9 backtracks, F10 partial-map fix, docs/metadata; 1.0.0-2.2.1 exist but are YANKED [measured] |
| `camel-exact` | **0.3.0** | 0.1.0, 0.1.1, 0.1.2, 0.2.0, 0.3.0 | | yes | checked exact i128 rational arithmetic + 2D geometric predicates (orient, segment intersect, point-in-polygon, simple-polygon); no float, no_std, zero deps, forbid(unsafe); MSRV 1.70 verified; Camel D1 kernel |
| `camel-guard` | **0.1.1** | 0.1.0, 0.1.1 | yes | single-word exact guard snapshots + seqlock (tag16/tag64): exhaustive 252-interleaving proof 0 torn accepts vs 2/6 torn for naive two-word, 2M-publish stress 0 torn, T-minus trigger table 0-lost over 10,287 rows + 100/100 fixture conversion; no_std zero deps, 5 cross-targets, MSRV 1.70 |
| `camel-codec` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | yes | camel/path-codec@0 tolerance-labelled macro codec (exact line/arc/pt, deterministic expansion, exact deviation): arc families 100% point-exact at 7.0-7.5k tokens, honest negative on 40x median threshold (19.1x, distribution NOT re-tuned), i128 arc-run bounds documented; MSRV 1.70; 0.1.1: clippy 1.101 `needless_range_loop` rewrite, behavior-preserving |
| `camel-cam-core` | **0.1.4** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4 | | | yes | camel/cam-pair@0 schema: strict parser, canonical encoding, pure-Rust SHA-256, exact 2.5D CAM pair verifier (Accepted/Certificate or 15 violation codes), camel-verify CLI; 43.5 us median verify; 0.1.2: convex fast-path soundness fix for non-simple stock (caught by 50k-pair differential fuzz vs independent Python oracle, 5/5 repros flipped, 0-disagreement re-sweep) |
| `weight-journal` | **0.2.0** | 0.1.0, 0.1.1, 0.1.2, 0.2.0 | yes | append-only hash-chained live weight-edit journal: 18,413/18,413 single-byte tamper catch with exact-index localization, deterministic actor-lane merge (200x comm/assoc/idem 0 violations) with reported conflicts, canonical digests, verdict-log/run/v1 adapter; no_std, zero deps, MSRV 1.70, thumbv6m+v7em builds; clean-room (AGPL inspiration only); 0.1.2: clippy 1.101 `needless_range_loop` rewrite, behavior-preserving |
| `camel` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | | | yes | umbrella grab: exact CAM pair verification whole-crate — i128 rational kernel + 2D predicates + camel/cam-pair@0 schema/verifier + SHA-256 certificates + camel-verify CLI; 223 fixtures 0 false accepts, MSRV 1.70, zero deps, forbid(unsafe) |
| `continued-fractions` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | exact CF over i128: canonical expansions, convergents/semiconvergents, first-kind best approx (129,600-case exhaustive brute cross-check, 0 violations) + second-kind convergent bound kept separately after the spec subtlety was caught, Stern-Brocot, dyadic float forensics; no_std, zero deps, MSRV 1.70, thumbv7em |
| `manifest-audit-verifier` | **0.1.1** | 0.1.0, 0.1.1 | yes | MAV1/MAV2 reproducibility-manifest verifier: hash-chained artifact claims, exact-record tamper diffs, offline crates.io-snapshot version checks, 17 malformed vectors rejected; 0.1.1 adds MAV2: tree digest over a directory (no_std-computable fold over sorted path+digest pairs), freeform consumer field on `requires` edges, `conforms-to`/`mirrors` relation edges, MAV-REPORT-2 (MAV1 output byte-identical); 89 tests debug/release/1.70, zero deps |
| `weight-audit-kit` | **0.2.0** | 0.1.0, 0.2.0 | yes | THE composition crate: fixture Q4_0 edits -> two weight-journal lanes -> tensor-region-merge (conflicts reported) -> fidelity-cert certificates -> verdict-log/run/v1 -> MAV2 manifest w/ tree digest verified in-process; byte-identical reruns, tamper exits 1 naming tree node; zero third-party deps (exact pins), MSRV 1.70, live-gguf feature consumes gguf-mmap 0.1.2 |
| `weight-lattice` | **0.1.1** | 0.1.0, 0.1.1 | yes | weight-state observation merge: field-wise join cells (Or/MaxWord/LWW/GCounter/HlcWord) over tensor digests+actor lanes; ACI+delta laws 0 violations (5,000x5 rounds), I1-I3 invariants, 10 goldens + 12 decode rejects; no_std, zero deps, MSRV 1.70 |
| `determinism-harness` | **0.1.1** | 0.1.0, 0.1.1 | yes | replay proofs: canonical WDTH/v1 event logs, per-step fingerprints, first-divergence Drift reports; 180,000 replays 0 drift, 30,000/30,000 payload mutations localized at exact step, goldens cross-toolchain stable (1.70.0/stable); no_std, zero deps, MSRV 1.70 |
| `tensor-region-merge` | **0.1.1** | 0.1.0, 0.1.1 | yes | 3-way concurrent weight-region merge with deterministic reported conflict sets: commutativity/associativity/idempotence/permutation 0 violations over 10^4 fixed-seed scenarios, 18 pinned goldens, revert-cancel via exact base-span match; no_std, zero deps, MSRV 1.70 |
| `verdict-weight` | **0.1.1** | 0.1.0, 0.1.1 | yes | weight-edit run records in verdict-log/run/v1 shape: required-key contract transcribed with source-line provenance, deterministic zero-dep JSON writer, 10 goldens digest-stable across 1.70/1.85/1.99/nightly; no_std, forbid(unsafe), MSRV 1.70 |
| `fidelity-cert` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | per-element interval certificates for GGUF quant blocks (Q4_0/Q4_1/Q5_0/Q5_1/Q8_0): 100k blocks / 3.2M elements 0 enclosure violations vs independent exact-rational harness, bound/true median 1.000002, 0 blocks over one format step; no_std, forbid(unsafe), MSRV 1.70, thumbv6m+v7em; first consumer of interval-core; 0.1.2 G4 honesty fix: format-step (>1.00) escapes 14,231/100,000 blocks (code gate >1.01: 0/100,000) — the '0 blocks over one format step' claim above is corrected, assertion gate unchanged |
| `interval-core` | **0.1.4** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4 | yes | no_std zero-dep interval arithmetic with checked i128 wide-int endpoints and directed rounding: 2,634 conformance ops vs exact-rational reference 0 containment violations, 5,000 property rounds, MSRV 1.70 verified, thumbv7em build; integer quantization limits documented; 0.1.3 README honesty fix: containment denominators are the ops actually compared vs the exact-rational reference — conformance 0/1,949, property 0/14,277 (no code/test change) |
| `exact-units` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | | yes | exact rational unit conversion + dimensional checks: 147-unit catalog (146 exact-by-definition, psi flagged conventional), 1752-pair roundtrip 0 violations, typed overflow, thumbv7em build; no_std, zero deps, MSRV 1.79 |
| `plato-demo` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | PLATO HN demo binary: 59 seed tiles -> 2,500+ tiles -> 4-specialist DCS fleet -> trust routing -> belief tiers -> ghost afterlife; the `SuperInstance/plato-demo` HEAD is a *different* demo (claim drift, see staging/pub-E1-report.md) |
| `polis-tick1` | **0.1.0** | 0.1.0 | yes | law-sedimentation organ (tick-1: a later shortage counts as conflict even under law; every adopted rule kept on a stack): P1-S HOLDS — 43 disputes / 42 under law / 43 co-signed adoptions / 4 distinct quotas / 43 load-bearing layers, 0/8 robustness-seed failures (kill frozen §0, never re-tuned); honest limit: 43 layers ≠ 43 distinct laws (mostly re-ratification, sedimentation depth 4), 5/6 agents ended excluded; composes honest-core+receipt-ledger; 26 tests MSRV 1.70 |
| `mpc-certified` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | certified MPC solve with independently checkable certificates (D2 fix): verify() recomputes gradient-mapping residual + box violation OUTSIDE the solve, refuses ResidualMismatch/ForgedCertified/FlagMismatch (0.1.0 certified flag was self-graded; a forged Certificate was accepted); kill fires (forged-kkt-flag + zero-inputs-certified controls rejected); honest limit: verify proves neither the power-iteration Lipschitz upper bound nor step-refusal of uncertified solves; 11 tests MSRV 1.70 |
| `first-life` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | one verifiable life of a developing integer mind (reproducible-civilization flagship): dianoia mind in a bandit niche (seed 1, 20 sessions), every session a receipt on a hash chain (20 receipts, 2445 bytes); identity a0d182b1→41a07f86, reward −142→230, 19 concepts from 0, 1240/1280 steps concept-referential; VoiceRecognized vs frozen control 0 concepts, K1–K4 HOLD, byte-exact cross-process replay; honest limit: cross-hardware replay rests on the integer island [inferred]; 0.1.1 docs-additive (ARCHITECTURE/VERIFY/MILESTONE); 8 tests MSRV 1.77 |
| `integer-island-cert` | **0.1.1** | 0.1.0, 0.1.1 | yes | device determinism certificate for one GPU (RTX 4050 sm_89): integer path bit-identical (INT8 MMA == CPU oracle, 100 launches 0 divergence), float control bounded-agreement FAILING (order-sensitive + lossy); re-derives both claim classes from per-launch observations instead of trusting the stored verdict; honest limit: anti-forgery is the pinned measurement + seed re-derivation, not the SHA-256 alone; composes determinism-cert+honest-core; 27 tests MSRV 1.75 |
| `dna-snap` | **0.1.0** | 0.1.0 | yes | exact-substrate DNA artifact: rotamer-basin integer snap with exact deviation bound + pinned-rotation helix (21 bp, byte-exact debug/release); basins cover only 1231/10000 torsion samples (12.31%), snap catchment AI 425/1000, BI 282/1000, BII 293/1000, ties 0/1000; 36° classified NOT exact; K1–K4 hold; honest limits: x86_64-pinned helix, 0/1000 membership a sample not proof, no measured basin half-width dispersion; composes interval-core+deterministic-transcendental+honest-core; 20 tests MSRV 1.86 |
| `life-replay-cert` | **0.1.1** | 0.1.0, 0.1.1 | yes | whole-life cross-device certificate: re-derives the first-life bandit chain on CPU and certifies the GPU's (RTX 4050) 100 launches reproduced it byte-exact — 20/20 receipts GPU-certified, 0/100 divergent launches, claim class bit-identical; frozen eval (−142 blank / 230 trained) + 1240/1280 concept-referential tally stay CPU-only (eval over-claim REFUSED); honest limits: one card, one sequential integer kernel, no throughput claim, not a second-physical-machine replay; 18 tests MSRV 1.77 |
| `recognition-cert` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | claim-classed recognition certificate (VoiceRecognized/GenericPreference/InsufficientEvidence): re-derives the verdict by re-running first_life::recognize(bandit); frozen control must stay at 0 concepts vs developing mind 19 (control fires); N6 cross-model voice scoped OUT, over-claim refused; honest limit: within-architecture only, N6 unverified (recognition instrument battery v2 NOT-ACCEPTED — position bias persists); 24 tests MSRV 1.77 |
| `niche-lineage` | **0.1.0** | 0.1.0 | yes | rooms v2 N3/N4 spine: niche as receipt-chain context, recognition density a fold over recognition receipts, sedimentation gated on a pre-registered threshold (5 distinct seeds in 3 niches; sha256 850953ea… frozen before first test, not re-tuned); kill did not fire — K-LOW 1 seed → BelowThreshold no adapter, K-HIGH 5/5 seeds 3 niches → sedimented 1 adapter; controls C-TAP (5 Tap favorites → distinct_seeds 0, tap_excluded 5), C-CRON (100 ticks no adapter), C-CRON-GATE (Cron trigger → SedimentRefused); composes receipt-ledger+origin-receipt+relay-receipt+policy-chain+budget-meter by version; zero third-party deps, forbid(unsafe), MSRV 1.70; root gate 14/14 stable+1.70; bounded prototype |
| `spasim-gpu` | **0.1.1** | 0.1.0, 0.1.1 | yes | digest-defined simulation: frozen spasim-gpu-spec/v1 + zero-dep CPU reference + golden-KAT harness (10/10 bit-exact; CUDA sm_110a existence proof); dyadic universe — N≤4096 entities, 2D torus, i64 fixed-point @2^16, four pinned phases/tick, splitmix64 seeding + xorshift64* streams, no floats in the update loop; a disagreeing kernel is a DIFFERENT universe (divergence digest recorded); ground floor of a GPU-kernel competition arena (gate → rank) |
| `determinism-cert` | **0.2.0** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4, 0.2.0 | yes | zero-dep Rust issuer/verifier for cert-envelope v2 determinism certificates (in-toto Statement v1 + DSSE): claim-classed cross-device consistency with re-derived verdicts — the stored verdict is checked, never trusted; MSRV 1.75; the Rust organ composed by integer-island-cert / claim-sufficiency-cert / float-rounding-cert / life-replay-cert / recognition-cert (the PyPI section's determinism-cert is the Python sibling of the same name — a different package on a different registry, both live) |
| `dianoia` | **0.3.1** | 0.2.0, 0.3.0, 0.3.1 | yes | plug-and-play deterministic developing mind: one library + one command showing a mind developing understanding, with the component crates underneath for tighter builds; the mind organ first-life 0.1.1 composes (0.2.0) |
| `escrow-budget` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | fault-tolerant budget conservation for distributed multi-agent delegation: exclusive quantized escrow credits, pre-dispatch reservation, quarantine of uncertain effects, six machine-checked invariants; composed by budget-meter 0.1.0 |
| `actor-clocks` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | yes | per-actor sourced time windows (per-clock offsets known only within a range) + sourced ordering constraints, solved exactly as one integer simple temporal network; reports exactly which offsets stay consistent; deterministic radical-inverse sampling (same k gives the same sample anywhere); no_std+alloc |
| `dyadic-exact` | **0.2.0** | 0.1.0, 0.2.0 | yes | zero-dep exact dyadic-rational arithmetic (integer fixed-point over powers of two) for bit-exact low-precision NN math: FP16/BF16/FP8-E4M3/E5M2/NVFP4-E2M1/E2M3/E3M2 conversions, exact dots + NVFP4 GEMM recompute with sha256 digests, correctly-rounded downcasts; the fleet's cross-device exactness witness |
| `gguf-mmap` | **0.3.1** | 0.1.0, 0.1.1, 0.1.2, 0.2.0, 0.2.1, 0.3.0, 0.3.1 | yes | zero-dep GGUF reader + validated repack writer, witnessed in-place tensor patcher with undo journal, /proc/pid/mem live-edit locator for running llama.cpp processes; ledger record only — HANDOFF-THOR lists it as another agent's do-not-touch |
| `spasim` | **0.5.1** | 0.5.0, 0.5.1 | yes | SPASIM (1974 PLATO/TUTOR) reverse-engineered into a dependency-free, agent-native Rust training ground; repository field points at github.com/SuperInstance/spasim (the source now has a public home of its own; the 1974 original's listing is kept as historical provenance in HISTORY.md) |
| `tick-tape` | **0.1.3** | 0.1.0, 0.1.1, 0.1.2, 0.1.3 | yes | fixed-step simulation clock kept apart from rendering: integer microsecond accumulator runs every owed tick, render-only alpha, hashed checkpoints, rewind by snapshot + input tape, checkpoint-log comparison proves two runs identical; works the same for recorded sensor input; no_std+alloc |
| `claim-sufficiency-cert` | **0.2.0** | 0.1.0, 0.2.0 | yes | per-claim sufficiency (recomputable from retained evidence) + coverage (records cover the committed manifest) certificate; verify re-derives every verdict, stored verdict checked never trusted; PASS/INVALID/INCONCLUSIVE per claim, PASS qualified verified_only_within_committed_manifest; 11 fault shapes + 8 benign controls + ablation, pre-registered kills hold (sha d3a9d657…); composes receipt-ledger 0.1.0 + honest-core 0.1.2 + determinism-cert 0.1.3; MSRV 1.75; gate 30/30 stable+1.75 |
| `proof-verification-receipt` | **0.1.1** | 0.1.0, 0.1.1 | yes | bounded MOCK-corpus Lean proof receipt — hazard-scan, ingested axiom-audit, MAV2 pins, byte-exact mock-export rebuild a stranger re-walks; 15 pre-registered kills fire (K-SORRY names sorryAx, K-AXIOM names cheat_ax, K-TOOLCHAIN refuses non-pin, K-TAMPER names first bad record); live Lean CouldNotLook, export is mock PVR-EXPORT1; composes receipt-ledger =0.1.0 + honest-core =0.1.2 + manifest-audit-verifier =0.1.1 + lean-trust-scan =0.1.6; MSRV 1.70; gate 20/20 stable+1.70 |
| `float-rounding-cert` | **0.2.1** | 0.1.0, 0.2.0, 0.2.1 | yes | one-float-reduction certificate against a NAMED spec (never 'IEEE' alone): determined-by-construction (pinned schedule/format/rounding/FMA) vs residual-bounded ((1+u)^d−1)Σ|xᵢ| enclosure in a named scaled integer domain; E4 order-sensitive control MUST discriminate (1,048,576 seeded binary32, two documented orders differ; 8/21 orderings campaign); claim A honest default; GPU E4 replay CouldNotLook, TestFloat Arm T unrun, FLOPs unmeasured; composes determinism-cert 0.1.3 + fidelity-cert 0.1.2 + interval-core 0.1.3 + honest-core 0.1.2; MSRV 1.75; gate 24/24 stable+1.75 |

| `speedplan-cert` | **0.1.0** | 0.1.0 | yes | Independent re-deriver of S-curve speed-plan speed, acceleration and jerk limits: exact rationals, a house schema, and a stored verdict that is re-derived, never trusted |
| `p3109-format-cert` | **0.1.0** | 0.1.0 | yes | Named-format receipt for IEEE P3109 draft arithmetic formats (bitwidth K, precision P, signedness, domain, saturation vs overflow, conversion to a named IEEE format); a draft-format receipt, not a compliance stamp |
| `training-order-cert` | **0.1.1** | 0.1.0, 0.1.1 | yes | Pre-registered training-example-order commitments with per-step batch receipts; catches post-hoc fabricated provenance through the origin-receipt lateness oracle; certifies the commitment, not the statistical test |
| `certain-memory-cert` | **0.1.0** | 0.1.0 | yes | Certificate over a memory-lattice store: a query returns a value only when every preferred repair under a declared partial priority agrees, otherwise NotDetermined with the disagreeing version digests on the receipt chain |
| `spectro-core` | **0.1.1** | 0.1.0, 0.1.1 | yes | Tier-0 lexical spectrograph: echo-masked accord, exact-value mismatch, and honest verdicts for N free-text answers; no_std + alloc, forbid(unsafe_code); registry repository field points at this repo (SuperInstance/Tripartite-LFM) |
| `certisum` | **0.2.1** | 0.1.0, 0.2.0, 0.2.1 | yes | CPU-reference certificate for an exact MX block reduction: MXFP4, MXFP6 and MXFP8 sums with a sha256 digest; native exactness is claimed only against the named CPU reference when the exact bound holds |
| `proof-statement-cert` | **0.1.0** | 0.1.0 | yes | Classifies an inference-proof statement by claim kind and refuses to collapse a statistical score, a tamper check, or attester evidence into a stronger verdict (briefed as `proof-statement`; that name is still free on crates.io) |
| `mx-block-exact` | **0.1.0** | 0.1.0 | yes | MX block exactness certificate: decode OCP MX v1.1 blocks into dyadic-exact values, apply the CertiSum T-bar bound, and recompute the outputs the bound does not certify (briefed as `mx-block`; that name is still free) |
| `megatheorem-receipt` | **0.1.0** | 0.1.0 | yes | Axiom-partition receipt for one formal-papers work directory: Lean core three, declared PaperLib megatheorem, and undeclared extra (briefed as `megatheorem`; that name is still free) |
| `erasure-class-cert` | **0.1.1** | 0.1.0, 0.1.1 | yes | Certificate that refuses to collapse chain-bound deletion, output suppression, and elimination of a data point's model influence into one verdict (briefed as `erasure-class`; that name is still free) |
| `folding-claim-a` | **0.1.0** | 0.1.0 | yes | Pre-registered spike for claim A of the exact-substrate thesis: does snapping torsions onto the dna-snap rotamer-basin codebook remove a class of geometric constraint violation at no validity cost |
| `drift-harness` | **0.1.1** | 0.1.0, 0.1.1 | yes | Reference leg and verdict machinery for the engine-drift study: BVH reading through bvh-canon, declared mapping, Q16 quantization, and motion-replay-cert agreement reports |
| `honesty-oracle` | **0.1.0** | 0.1.0 | yes | Two-number honesty oracle: lints published crate claims with constraint-vacuity-lint and flags rates that hide their denominator |
| `camel-3d` | **0.1.1** | 0.1.0, 0.1.1 | yes | Staged 3D orientation predicate for integer points: an f64 filter with a certified error bound, an exact i128 expansion, and a typed overflow report; no dependencies, no unsafe code |
| `fiat-shamir-binding-lint` | **0.1.0** | 0.1.0 | yes | no_std transcript-binding hygiene lint for Fiat-Shamir transcripts: re-derives the domain-separated hash chain and refuses a transcript where a public claim is not bound before the challenges that depend on it |
| `quorum-cert` | **0.1.0** | 0.1.0 | yes | no_std re-derivable verifier for BFT quorum and commitment certificates: exact 2f+1 threshold, no equivocation, view/round monotonicity, value binding, predecessor chaining; stage-1 keyed commitments, not real signatures |
| `scitt-lineage-receipt` | **0.1.0** | 0.1.0 | yes | Re-derives a weight-journal lineage verdict and an RFC 9942 inclusion receipt from a DSSE statement; a valid signature is not a lineage pass |
| `origami-deviation-cert` | **0.1.0** | 0.1.0 | yes | Strict canonical parser and exact outward-rounded deviation certificate for lattice DNA-origami blueprints |
| `audio-render-cert` | **0.1.1** | 0.1.0, 0.1.1 | yes | CPU-reference deterministic audio render certificate: named fixture to PCM, sha256 digest, 7-bit MIDI battery across 128 regimes, 16-bit exhaustive scaling |
| `gcode-diff` | **0.1.1** | 0.1.0, 0.1.1 | yes | Re-derivable exact diff of a named G-code subset: canonical rational moves, digest-stable added/removed/changed records, malformed lines refused by line number |
| `hermes-gap-matrix` | **0.1.0** | 0.1.0 | yes | Typed gap matrix (P01-P03 -> Hermes sensors) with executable audit checks: drift, fleet-budget, kurtosis, Reynolds and normalization-stability detectors, pre-registered kills, honest implemented-vs-design partition |
| `missing-heartbeat` | **0.1.0** | 0.1.0 | yes | Conformance-led Missing Heartbeat slice: a simulated sensor room goes quiet; watchman, expert and greenhorn distinguish sleep, network loss, stale state and sensor failure under explicit authority, replay and revocable receipts |
| `attempt-complete` | **0.1.0** | 0.1.0 | yes | Zero-dep attempt-completeness packer: emits a pack manifest only if the post-prereg log range contains every attempt, fail and abort; refuses chain breaks (10), ordering-law violations (20) and dropped-attempt gaps (21) |
| `bitplane-ternary` | **0.1.2** | 0.1.0, 0.1.1, 0.1.2 | yes | Dual-bitplane SWAR ternary kernels (pos/neg u64 planes) that are bit-identical to ternary-engine-q32 0.2.0, with the 0.1.0 parity kept as a regression fixture; no_std + alloc, forbid(unsafe_code), zero runtime deps |
| `cert-telemetry` | **0.1.0** | 0.1.0 | yes | Spike: do honest-core certificate rows survive deadband-link's deadband coalescing without losing the rare first-divergence row |
| `fabric-mcp-core` | **0.1.0** | 0.1.0 | yes | Temporal event-driven core for fabric-mcp: FabricClock, ring-buffer EventBus with EventFilter queries, CommitmentEngine promise state machine, AgentRegistry heartbeats; std-only, zero deps |
| `hermes-invariant-audit` | **0.1.0** | 0.1.0 | yes | Executable audits of the P56-60 verification checklist: closed-form invariants as tests plus an F-1..F-9 code-smell scanner, with pass-fail reports and denominators |
| `scp-handoff` | **0.1.0** | 0.1.0 | yes | SCP v1.0 handover artifact generator and validator: handoff.md, contract.json, trace_log.txt and context_snapshot against the Four Pillars |
| `tapscript-resonance` | **0.1.0** | 0.1.0 | yes | Strict parser for tapscript resonance/entropy/cadence tags: named errors, canonical re-encoding, and fixture conformance |
| `dianoia-core` | **0.3.1** | 0.1.0, 0.2.0, 0.3.0, 0.3.1 | yes | The domain-blind mind itself: anonymous observation bits, integer evidence counters, discovered conjunction concepts, a deterministic grid-argmax policy, a closed reason grammar and PLATO-room commitments; no_std + alloc, one dependency, forbid(unsafe_code) |
| `dianoia-worlds` | **0.3.1** | 0.1.0, 0.2.0, 0.3.0, 0.3.1 | yes | The example worlds the mind can be pointed at: a shaped 4x4 grid, a dense bandit, an order-2 Markov sequence that needs conjunction concepts, self-play tic-tac-toe, and real chess via chess-core |
| `dianoia-host` | **0.3.1** | 0.1.0, 0.2.0, 0.3.0, 0.3.1 | yes | The dianoia host binaries: run one session, write JSONL datasets of a developing mind, report the census of what a mind file understands, and measure the learning curve and the decision budget |

| `zk-field-exact` | **0.1.0** | 0.1.0 | yes | Exact modular arithmetic for the four small prime fields modern STARK/sumcheck provers use (Mersenne31, BabyBear, KoalaBear, Goldilocks): canonical little-endian encoding, checked boundaries, Montgomery form where the pinned Plonky3 reference uses it, and a retained 9876-operation conformance corpus pinned by a MAV2 manifest; field correctness is NOT proof soundness |
| `mst-sync-cert` | **0.1.0** | 0.1.0 | yes | Zero-dep `no_std` verifier for AT Protocol Merkle Search Tree authenticated sync: re-derive the MST root from a key/value record set, verify inclusion and exclusion proofs against a committed root (the path is derived from the key, never trusted), certify that a sync delta applied to a baseline yields the claimed root, and expose the same set as an order-independent MAV2 tree digest; reproduces the official atproto MST Interop golden vectors byte-exact and carries stage-1 hash links, NOT signatures |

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
| `determinism-cert` | **0.2.0** | 0.1.0, 0.1.1, 0.1.2, 0.1.3, 0.1.4, 0.2.0 | claim-classed cross-device consistency certificates (`bit-identical` / `bounded-agreement`) as an in-toto predicate plus a re-deriving verifier; 16 tests; stdlib-only; packaged fixtures |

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

constraint-gate 0.1.0 [measured 2026-12-30, this line]: the membrane/refusal organ - constraint as identity, an action that cannot be admitted is constitutionally different from one told not to. Three-valued verdict (Admit->Accept, Refuse->Infeasible with rule_id, Abstain->Inconclusive never ACCEPT); 8-entry kill corpus (4 violating + 4 uncertain) all refused with exact rule; sequence batch-cap 210>200 caught. constraint-theory-core mapped-not-depended (MSRV 1.75>1.70).

memory-lattice 0.1.0 [measured 2026-12-30, this line]: the persistence/plasticity organ - offline-first CRDT agent memory, no cloud account. ACI convergence (5 seeds x 3 devices x 12 edits, all 6 merge orders), merge receipted + tamper-localized (15840 flips 0 missed), replay byte-identical. Anti-vacuity: keep_self/take_theirs fail commutativity under the passing harness (detector cannot go vacuous). bare-lattice mapped-not-depended (MSRV 1.79>1.70), join role on weight-lattice 0.1.1.

continuity-cert 0.1.0 [measured 2026-12-30, this line]: the lineage/mortality-succession organ. Kill holds: no-evidence change -> Severed(NoEvidence) for all 4 change kinds; 6 forged controls Severed; no Drifts/Severed ever acceptance. Honest limit: stage-1 consent/witness presence not signatures; PredecessorRecord trust root anchored out-of-band. Stage 2: real signatures, transitive multi-hop lineage, retirement->forget-cert wiring.

origin-receipt 0.1.0 [measured 2026-12-30, this line]: the anti-confabulation organ - "did you do it because you believed it, or believe it because you did it?" Four receipt kinds in fixed causal order, chain-bound via receipt-ledger (not reimplemented). Lateness oracle: only (later, marked, linked) verifies Honest->Accept; ts<=origin even marked -> Confabulated(PRE-RATIONAL-TIMESTAMP); unmarked -> Confabulated(MISSING-POST-HOC); no origin -> NoOrigin->Refuse(UncertifiedClaim). 9-case kill matrix holds (kill NOT triggered). Seed fold (accountable-emergence dialectic): the DETECTABLE half of the capability partition - backdating (caller-supplied HLC) cannot be prevented inside a library but is named by InvariantFault::NonMonotonicTimestamp with a firing test; token partition deferred to stage-2 actor boundary (DISCOVERY.md). Residual risk named: a fully-consistent backdating rewrite is receipt-ledger's anchor problem, not this crate's. Gate: 29/29 stable+1.70 (lock byte-identical), clippy/fmt clean. Repo SuperInstance/origin-receipt from published tarball, CI seeded.

witness-receipt 0.1.0 [measured 2026-12-30, this line]: the recognition organ - an act is not complete until another agent receives it. Three organs: WITNESS (keyed-commitment reception bound to the act's self-biography chain head), SocialBiography (verify_social: Witnessed/Unwitnessed/ForgedWitness), MIRROR (the actor disposes of the witness judgment as a proposal Accept/Resist/Internalize, never an overwrite). Seed fold (05-linter §2/§4 rights conflict): a witness receipt is the witness's AVOWAL - no seal/erase/retract surface exists over one; the actor may only contest via mirror dispositions; verify_social binds act identity + judgment digest, never act payload, so tampering/sealing the fact record fails verify_self at the exact index while the social verdict stays Witnessed (tested) - sealing ends causal activity, not interpretability. Unwitnessed->CouldNotLook keeps the three-valued discipline. Kill NOT triggered (5 forged controls ForgedWitness, 4 negative controls Unwitnessed). Honest limit: keyed-commitment attestation proves key-possession + chain-bound reception, not identity/perception/post-compromise security; self-witnessing not structurally prevented (disclosed). Gate: 36/36 stable+1.70 (lock byte-identical), clippy/fmt clean. Repo SuperInstance/witness-receipt from tarball, CI seeded.

relay-receipt 0.1.0 [measured 2026-12-30, this line]: the telephone game as first-class primitive - agents don't share state, they relay; the drift is INFORMATIVE (says what each teller cared about). OriginFact + RelayReceipt (relayer, incoming/outgoing fact digests, PerspectiveFilter, edge trust, predecessor_ref) + RelayChain (provenance path + per-hop filters + per-edge trust; divergence records drift, never hides it). verify_relayed: Relayed only with a full unbroken chain; a shared fact with no provenance -> ViewFromNowhere never Relayed (the kill, holds even when the asserted digest equals a real chain's fact head); 7 fault shapes -> BrokenChain. Design: fact digests content-based at every stage (faithful verbatim relay measures content_changed==false); predecessor_ref (record binding) and incoming (statement binding) are separate checks - a forger must fake both. Chain bound on honest-core domain-separated SHA-256 (domain relay-receipt/v1), not reinvented. Gate: 26/26 stable+1.70 (identical goldens both toolchains, lock byte-identical), clippy/fmt clean. Stage 2: anchored replay, persistence/decode, agent signatures, witness cross-checking of filters. Repo SuperInstance/relay-receipt from tarball, CI seeded. 0.1.1 [measured]: clippy-1.101 drift fix (unnecessary_lazy_evaluations at fact_head: map_or_else(|| Copy digest)->map_or(Copy digest), behavior-preserving; local 0.1.99 missed it, re-gated +1.101.0 clean, 26/26 stable+1.70 lock byte-identical) clears the red CI gate.

policy-chain 0.1.0 [measured 2026-12-31, this line]: the jurisdiction/answerability organ — governance is liability, not permission; the violations that matter are properties of SEQUENCES of actions, not single actions (read patient record THEN dispatch externally; neither half individually forbidden). SequenceVerdict Clear->Accept / Open->Inconclusive (prefix landed, refuse-closed, never an acceptance) / Breach->Refuse(Infeasible) with a Cert naming the rule. The answer is written as a governance decision BESIDE the action receipts (evidence never destroyed); a contest is a governance dissent bound to the decision's position + chain head — the decision stands, the overruled position stays readable on-chain and in rendering, and an outstanding contest blocks certify. Pre-registered kill FIRES: PHI-EXFIL both steps Admit under constraint-gate, completed chain Breach{rule_id PHI-EXFIL, witness [0,1]}, Refuse(Infeasible), certify Err(Breach), 2 records retained. Clean sequence Clear. Gate: 65/65 stable+1.70 (lock byte-identical sha256 32da3bb7…), clippy 0.1.99 + 1.101 clean, fmt clean. Honest limits: no contest-resolution mechanism (contested chain never certifies this stage); negative/relational patterns not expressible; no payload decoder (stage 2; integrity checks instead); 2 declared-unreachable faults labeled. Recovered from the Alibaba billing failure (re-dispatched on MiniMax to finish from the frozen kill + DISCOVERY). Repo SuperInstance/policy-chain from published tarball, CI seeded + topics (created after the GitHub secondary rate-limit cooled).

budget-meter 0.1.0 [measured 2026-12-31, this line]: the stake/answerability organ — a budget is a claim about who may spend what, and a claim nobody can check is a mood. Every spend is a line item with a hash-chained receipt; over-budget dispatch refused with a receipt naming the overspend, never quietly admitted/dropped. Hierarchy orchestrator->crew->worker: a grant breaking the ceiling is refused at the grant; a dispatch draws down EVERY scope, tightest headroom binds. Admitted(+1)/Degraded(0, largest fitting charge, receipt binds reduction)/Refused(-1, nothing drawn, default). Pre-registered kill FIRES: over-budget -> Refused{overspend 100}, meter-refusal receipt Refuse(Refusal::Budget) with overspend in cert bound, nothing drawn (control number 500->200 refinement disclosed in RESULTS §1, kill statement frozen). Conservation: line items == scope counters == escrow-budget buckets, integer, no float in decision paths. Composes receipt-ledger+honest-core+escrow-budget 0.1.1 by version. Gate: 57/57 stable+1.70 (lock byte-identical f5366af1…), clippy 0.1.99+1.101 clean, fmt clean. DISCOVERY (real findings): escrow envelopes vs hierarchical ceilings are different models (one law ties them, stacking double-counts); a grant is a limit not a reservation so ancestor checks are vacuous unless ancestors spend; escrow delegation-cycle collides with hierarchy root (fixed internal pool agent); honest-core has no partially-admitted verdict (Degraded->Refusal::Budget; family needs it next minor); receipt format has no dynamic-string slot (scope in actor, overspend in cert bound). Repo SuperInstance/budget-meter from tarball, CI+topics.

polis-tick0 0.1.0 [measured 2026-12-31, this line]: the accountable-emergence constitution's FIRST EMPIRICAL TEST — the critique's 'real remaining item' (stop amending, run tick 0). Deterministic receipted agent society, world-state IS a fold over a hash-chained journal, integer-only decisions, fixed seed, weak-emergence framing. Three pre-registered predictions frozen in RESULTS §0 before numbers looked at: P1 law sediments from conflict over the commons HOLDS (dispute j18 -> co-signed quota 2 j21/j22 -> 38 later draws REFUSE-BUDGET -> final fold rule==Some(2)); P2 trust RATE-asymmetry FAILS (845 build vs 295 break = 0.349x, bar 2x, killed by P2c; magnitude asymmetry holds mean down 3.08 vs up 1.0; structural across 8 seeds 0.30-0.35; NOT re-tuned; tripwire assert!(!m.c) forces re-opening if P2c ever holds); P3 exclusion finds redemption HOLDS (16 exclusions, 14 reinstatements, 14 constructible paths each >=24 repair units, replay-verified). Controls C1-C4 pass (C1 equal rates collapse asymmetry 4.0/4.0). Real measuring-instrument bug found+fixed: single-slot redemption extractor clobbered overlapping exclusions (2->14 paths; sim itself correct), disclosed RESULTS §3.6/DISCOVERY §3.4. Gate: 57/57 stable+1.70 (lock byte-identical dfe66881…), clippy 0.1.99+1.101 clean, fmt clean. Recovered from Alibaba billing death via MiniMax finish. The negative (P2) is a deliverable; ideator decides narrow-to-magnitude vs revise-micro-rules. See research/nightshift/TICK0-EMPIRICAL-VERDICT.md. Repo SuperInstance/polis-tick0 from tarball, CI+topics. 0.1.1 [measured]: two stale doc comments corrected (kinds.rs witness-break -7 -> -4, confirmed vs TRUST_BREAK=4 + measured mean down-step 3.08; sim.rs top_two_tenders doc rewritten to the empirically exact selection rule — verified over 1999 real call sites + all 46656 exhaustive count vectors, the brief's 'first non-leader' phrasing was only 86% accurate). Behavior unchanged, 57 tests, P2 tripwire armed (still FAILS 0.349x as pre-registered), clippy 1.101 clean, lock byte-identical fd7fdc73…. Repo 1abd406, CI green. 0.1.2 [measured]: closed the stale-proposal co-signature hole (verified on unfixed 0.1.1: a stale re-adoption at tick 50 folded cleanly against the never-cleared proposal token); fix consumes the proposal on adoption (one statement), stale re-adoption now AdoptWithoutProposal, fresh co-signed pair still amends (positive control). 59 tests (57->59), no golden moved (audit-only change), P2 tripwire armed (still FAILS 0.349x), clippy 1.101 clean, lock byte-identical. Repo 8db9672, CI green.

polyglot-conformance 0.1.0 [measured 2026-12-31, this line]: the addressability organ — 'are these two programs running the same agent?' Behaviour cannot tell you; only a byte-exact identity computed the same way everywhere can. Canonical PCON1 encoding (fixed field order, fixed-width i64, lengths written, collections ordered by their own bytes) + domain-separated SHA-256 state hash via honest-core + 7-vector conformance corpus WITH state descriptions (tests the writer, not just the reader). Integer-only identity (non-integer JSON literal refused not rounded); printable-ASCII-only (no half-implemented Unicode normalisation); strict reader accepts only canonical bytes. Pre-registered kill FIRES: 1075 leaf mutants + 5208 single-bit byte mutations 0 survivors; representation-independent states hash identically; round-trip + two-run determinism; context fields excluded from identity (N1), float refused (N2). One kill pair withdrawn during testing ({a,a} vs {a} not semantically distinct) replaced with list counterpart, rule stated in contract. Gate: 53/53 stable+1.70 (lock byte-identical ed7de313…), clippy 0.1.99+1.101 clean, fmt clean. DISCOVERY: to forbid a float honestly the crate had to ACCEPT one (type-system-only constraint forbids nothing — vacuity disease; widening API to admit what you forbid makes it non-vacuous); real guarantee is named reader strictness not an adjective. No cross-language parity claimed (TS/C/WASM stage 2); GPU integer-determinism tie well-posed but unmeasured. receipt-ledger deliberately not composed (hashes a chain not a state). Repo SuperInstance/polyglot-conformance from tarball, CI+topics.

polyglot-conformance 0.1.1 [measured 2026-12-31, this line]: contract-defect fix release (frozen kill unchanged). Three defects from the cross-substrate ideation (a8192ee) closed: (1) refusal vectors added to corpus + tests/refusals.rs — refusal/duplicate-field, refusal/duplicate-json-key, refusal/duplicate-map-key pin the strict reader; (2) contract §5.1 'Notes for specific substrates' — a plain JSON.parse is NOT a conforming reader (i64::MAX 9223372036854775807 is not a safe double → 9223372036854776000; JSON.parse silently drops duplicate keys; 1.0 collapses to 1 so the float refusal cannot fire); a conforming JS leg uses a strict source-preserving reader (BigInt(literal), refuse ./e/E/+5/007/-0, track keys and refuse a repeated key before the object is built); (3) MAX_STATE_BYTES = 16 MiB ceiling, DecodeError::StateTooLarge. Gate: 57/57 stable+1.70 (lock byte-identical 68080f69…), clippy 1.99.1+1.101 clean, fmt clean. PUBLISH DEFECT found+fixed: the MSRV build used CARGO_TARGET_DIR=target-msrv/ which cargo does NOT auto-exclude (only the literal target/) → 414-file/133.7MiB package → crates.io 413 Payload Too Large (10MiB cap); fixed with exclude=[target-msrv/,target/] → 29-file/232KiB package. General lesson: any custom CARGO_TARGET_DIR must be listed in [package] exclude. Repo SuperInstance/polyglot-conformance updated to 0.1.1 from tarball (d1a6679), CI+topics.

mpc-certified 0.1.1 [measured 2026-12-31, this line]: D2 fix — the certified flag was self-graded (kkt<1e-6 && violation<=1e-12 written inside solve_warm, no independent check; a forged Certificate{kkt:1.0,certified:true} was accepted). Added independent pub fn verify(problem, solution) that recomputes the gradient-mapping residual + box violation OUTSIDE the solve via problem.recompute(x0, u) and refuses ResidualMismatch / ForgedCertified (certified=true but recomputed misses the bar) / FlagMismatch. Pre-registered kill fires: verify_rejects_forged_kkt_flag + verify_rejects_zero_inputs_marked_certified. README 'certified is checkable' now genuinely checkable; stale 'not yet on crates.io' status corrected; honest limit stated (verify does not prove the power-iteration Lipschitz upper bound and does not make step refuse an uncertified solve). Dual license added (was MIT-only with no license files). Gate: 11/11 stable+1.70 (lock byte-identical 80619237…), clippy 1.99.1+1.101 clean, fmt clean. Found via the grok2 frontier audit (MPCCERT-AUDIT). Repo SuperInstance/mpc-certified updated to 0.1.1 from tarball (41dd0bf), CI+topics.

fidelity-cert 0.1.2 [measured 2026-12-31, this line]: G4 adjudication fix (grok3). The 0.1.1 MVP harness counted over_step at ratio >1.01 but RESULTS labelled it 'exceeded the format step' (>1.00). Corrected: the harness now prints BOTH counts with the block denominator — format step (>1.00) = 14,231/100,000, code gate (>1.01) = 0/100,000, all 14,231 in (1.00,1.01], max 1.004464525. The >1.01 assertion gate is UNCHANGED (no re-tune); the broader format-step claim is honestly recorded as FAILING (14,231 escapes, not 0). The second landed stdout (20,000 over, max 127.061607361) marked UNREPRODUCED by the landed harness. Gate: 40/40 stable+1.70 (lock c3282aa0…), clippy 1.99.1+1.101 clean, fmt clean. Negative is a deliverable. Repo SuperInstance/fidelity-cert updated to 0.1.2 from tarball (6acaab1), CI+topics.

interval-core 0.1.3 [measured 2026-12-31, this line]: README honesty fix (metric-scaffolding case 1, no code/test change). The containment phenomenon denominator is the ops actually compared against an exact-rational reference image, not the harness op count: conformance 0/1,949 (2,634 recorded, 21 skipped = 16 exp reference bounds + 5 typed Overflow/Underflow), property 0/14,277 containment-checked (99,277 recorded, 5,352 not containment-checked = 4,417 typed Overflow/Underflow + 935 reference-image overflow). The 370 typed-error matches are the suite confirming its own error paths, not containment. Verified against source via instrumented scratch copies (containment_checked incremented only in check()). Gate: 3/3 stable+1.70 (lock byte-identical 250365fc…), clippy 1.99.1+1.101 clean, fmt clean. Queued deeper defects (not fixed here): RESULTS §0 bottom line repeats the old claim; the exp-bounds claim outruns reality (ref_exp_bounds returns None for every value — sum.add(tail) overflows i128 — so exp containment rests on the f64-margin path); PUBLICATIONS:79 repeats the conformance overclaim. Repo SuperInstance/interval-core updated to 0.1.3 from tarball.

first-life 0.1.0 [measured 2026-12-31, this line]: the first-life milestone of the reproducible-civilization flagship — one verifiable life of a developing integer mind. A blank dianoia mind planted in a niche (bandit, seed 1, 20 sessions) develops: identity a0d182b1→41a07f86, reward -142→230, 19 concepts from 0, 1240/1280 steps concept-referential. Every session is a receipt on a receipt-ledger hash chain (root a07e1d71…, 20 receipts, 2445 bytes, sha 6fe4c339…). Recognition classed VoiceRecognized (reconstituted across two plantings + concept-referential voice + frozen control 0 concepts), not a bare 'recognized'. Byte-exact replay across two independent processes (cmp IDENTICAL); re-fold reproduces the chain; a flipped payload bit fails replay_checked. Pre-registered K1–K4 all HOLD. Composes dianoia 0.2.0 + receipt-ledger 0.1.0 + honest-core 0.1.2. MSRV 1.77 (inherited from dianoia; the 1.70 law is for zero-dep leaves). Gate: 8/8 stable+1.77 (lock byte-identical d0b8bbfd…), clippy 1.99.1+1.101 clean, fmt clean. Honest limit: cross-process replay measured; cross-hardware rests on the integer island [inferred]. Companion M4 bridge (DIANOIA-ROOMS-BRIDGE.md): concept-table Jaccard overlap 0.404/0.725 across seeds, DEV 41/39/30 concepts vs FROZEN 0, the frozen-LLM position bias does not reproduce; n=16 cannot carry a verdict (pre-registered, not re-run). Repo SuperInstance/first-life from tarball, CI+topics.

integer-island-cert 0.1.0 [measured 2026-12-31, this line]: a device determinism certificate for one GPU — names the device, states the claim class its integer path earned (bit-identical) and its float control earned (bounded-agreement FAILING: order-sensitive + lossy), and RE-DERIVES both from per-launch observations instead of trusting the stored verdict. Packages the GPU E3/E4 result (RTX 4050 sm_89: INT8 MMA==CPU oracle 8d131e91, reduction ffdb763b, 100 launches 0 divergence; float order-sensitive ULP 2^31 spacing, float32-grid distance 4). One device record per launch observation collapses launch-determinism + GPU-vs-oracle into a single distinct-digest count; the float control failure is a first-class event. Composes determinism-cert 0.1.3 + honest-core 0.1.2 (no duplication of their JSON model/claim classes/re-derivation). MSRV 1.75 (inherited from determinism-cert; source compiles on 1.70 with --ignore-rust-version, documented). Gate: 27/27 stable, 1.77 lock byte-identical f90eb142…, clippy 1.101 clean, fmt clean. Anti-forgery is the pinned measurement + seed re-derivation, not the SHA-256 alone (a re-sealing forger defeats the hash; README says so). Repo SuperInstance/integer-island-cert from tarball, CI+topics.

dna-snap 0.1.0 [measured 2026-12-31, this line]: the exact-substrate artifact (grok2 Bet A) — DNA rotamer-basin snap + pinned-rotation helix. Millidegree scale (design choice); BI/BII/AI Svozil 2008 centroids; integer snap to nearest basin with an exact deviation bound (the snap is a decision separate from interval-core enclosure); interval-core basin membership; deterministic-transcendental Q64 pinned sin/cos helix composition. Helix root 5081e2a44d263372230fbb21d95310d0d0e28e69a528e7475b8713647cc65d0d (21 bp, 34.3 deg twist, 3.4 Å rise, identical debug/release). DISCOVERY: the three basins cover only 1231/10000 = 12.31% of the torsion circle at 10 deg half-width — non-vacuity stronger than implied (≈7/8 of random torsions outside every basin); snap catchment AI 425/1000, BI 282/1000, BII 293/1000, ties 0/1000. 36 deg classified NOT exact (cos36=(1+√5)/4 irrational, not a Pythagorean triple); only axis multiples-of-90 are exact. Pre-registered K1-K4 hold (uniform chain fails membership, helix byte-exact, snap exact integer, rotation labeled approximate). Composes interval-core 0.1.3 + deterministic-transcendental 0.1.2 + honest-core 0.1.2. MSRV 1.86 (inherited from deterministic-transcendental). Gate: 20/20 stable+1.86 (lock byte-identical 69615cbf…), clippy 1.101 clean, fmt clean. Honest limits: x86_64-pinned helix; 0/1000 membership a sample not proof; basin half-width has no measured dispersion. Repo SuperInstance/dna-snap from tarball, CI+topics.


first-life 0.1.1 [measured 2026-12-31, this line]: documentation expansion (no code/golden change). Added docs/ARCHITECTURE.md (the three organs, the life lifecycle, the LIFE1 receipt payload, the integer-island + deterministic-salt replay argument, the recognition claim classes), docs/VERIFY.md (a stranger's step-by-step verification: build/test, run, cross-process cmp, re-fold, tamper), docs/MILESTONE.md (pre-registered K1–K4, the measured bandit run, the companion M4 bridge, honest limits). README links them. Gate: 8/8 stable+1.77 (lock byte-identical 2c7f28cd…), clippy 1.101 clean, fmt clean. Repo updated from tarball.






constraint-vacuity-lint 0.1.0 [measured 2026-12-31, this line]: the vacuity detector — some rules are decoration; this crate reads a rule set and names which can never fire. Five diseases: D1 no constructible failure mode; D2 a right derived from its own subject (circular grounding, always holds); D3 negates an undefined predicate (NAF always succeeds); D4 demands a right be USED (a right is a capability — forbid absence, never require exercise); D5 forbids what the type already forbids (no-op, the polyglot lesson). For each: disease + rule + a witness that breaks it or why none can be built. Distinguishes DECLARED-unreachable defence-in-depth (visible note) from SILENT vacuity. Clean/Vacuous/Undecidable -> Accept/Refuse(Infeasible)/Inconclusive (never acceptance). Pre-registered kill: the lint is itself non-vacuous — each disease fixture flagged with the right disease, clean set passes, declared-unreachable not flagged. Gate: 30/30 stable+1.70 (lock byte-identical 5da0ec55…), clippy 0.1.99+1.101 clean (1.101 vec_init_then_push/unnecessary_map_or drift auto-fixed behavior-preserving, golden output unchanged), fmt clean. Composes honest-core+constraint-gate+polyglot-conformance by version. README authored at root (was missing; include_str! doctest). Repo SuperInstance/constraint-vacuity-lint from tarball, CI+topics.

receipt-explorer 0.1.0 [measured 2026-12-31, this line]: the recognition/inspection organ — forensic time-travel debugger. Reconstruct state at any tick by folding the journal from its root; diff two runs to the FIRST differing receipt exactly (index + diverging field, 14 named fields); render cell state/memory writes/policy evaluations as audit lines. World-state is a fold over (journal + attested payload bodies); integer-only, fixed seed, canonical RXPL1 encoding. Pre-registered kill FIRES: divergence planted at k localized to k (not k-1/k+1) with field named, confirmed by a second independent mechanism (determinism-harness fold, disjoint vocabulary — it can only say 'step 6'); identical runs report no divergence. Composes receipt-ledger+honest-core+determinism-harness 0.1.1 by version. Gate: 59/59 stable+1.70 (lock byte-identical fc8fed28…), clippy 0.1.99+1.101 clean, fmt clean. DISCOVERY: fold is over journal+attested bodies not journal alone (Receipt carries only payload_digest); totality has two directions (no effect without record != no record without reconstructible effect); two-number law generalizes to names (narrative field name needs disjoint second witness); 'unreachable fault' is the mirror of vacuity; building exposed a trap in its own diff (identical receipts over different genesis looked identical) fixed with same_chain/identical. Repo SuperInstance/receipt-explorer from tarball, CI+topics.

polis-tick1 0.1.0 [measured 2026-12-31, this line]: the law-sedimentation organ — tick-0 could declare only one dispute, before any rule existed; tick-1 lets a later shortage count as conflict even under law and keeps every adopted rule on a stack. Six agents share one commons; every act is a receipt on a hash chain; world-state is a fold over the chain. Pre-registered P1-S kill (frozen §0, never re-tuned): falsified only if the standard seed fails S1–S3 AND ≥2/8 robustness seeds fail. VERDICT: P1-S HOLDS — standard run 43 disputes / 42 under law / 43 co-signed adoptions / 4 distinct quotas / 43 load-bearing layers (S1–S4 true), 0/8 robustness failures; root independently re-ran and confirmed every number. Controls: C0 published tick-0 = 1 dispute/1 rule; C2 stationary base-2 → 1 layer vs treatment 43 (does NOT match → weak-emergence downgrade NOT triggered; declining envelope load-bearing but still stipulated); C2-schedule distinct-quota count matches (4=4) but depth 27≠43 (weak-emergence note, not a kill); C3 Min≡Latest on this never-rising sequence (finding not kill); C4 tick-0 ablation re-fold fails (instrument valid); C5 multiplier sweep 20/43/75 non-decreasing. Honest limit: 43 layers ≠ 43 distinct laws (mostly re-ratification; sedimentation depth 4); 5/6 agents ended excluded; the hold is a JOINT seeded+constitutional claim. Composes honest-core 0.1.2 + receipt-ledger 0.1.0; polis-tick0 0.1.2 test-only. Gate: 26/26 stable+1.70 (lock byte-identical ec9dc756…), clippy 1.99.1+1.101 clean, fmt clean. DISCOVERY: a path-only dev-dependency is STRIPPED by cargo package (empty [dev-dependencies] in the tarball) → C0/C4 controls would not compile in CI on the published snapshot; fixed with version+path (registry 0.1.2 for publish, path for local), lock unchanged. Repo SuperInstance/polis-tick1 from tarball, CI+topics.

life-replay-cert 0.1.1 [measured 2026-12-31, this line]: the whole-life cross-device certificate — packages grok3's byte-exact GPU replay of the first-life bandit chain as a device certificate. Names the RTX 4050 (sm_89, 20 SMs), RE-DERIVES the life on the CPU through first-life 0.1.1, and certifies the GPU's 100 launches reproduced the chain byte for byte: root a07e1d71…, sha 6fe4c339…, 2445 bytes, 20/20 receipts GPU-certified (row 80 / head 32 each), 0/100 divergent launches, claim class bit-identical. The pinned GPU chain (data/gpu_chain.bin) must equal the CPU re-derivation byte-exact; the determinism-cert/2 arm re-derives the verdict from 100 launch observations + 1 CPU oracle (101 records, 1 distinct digest). SCOPE BOUNDARY is first-class: the frozen eval (−142 blank / 230 trained) and concept-referential tally (1240/1280) are NOT receipts on the chain and stay CPU-only in an explicit cpu_only scope; a document claiming eval GPU-certified is REFUSED (UncertifiedClaim), not silently accepted. Kills all fire: forged root/len/receipt-count, eval over-claim, divergent launch (envelope re-issued), tamper/missing integrity, wrong schema, forged verdict/scope. Composes first-life 0.1.1 + determinism-cert 0.1.3 + receipt-ledger 0.1.0 + honest-core 0.1.2. MSRV 1.77 (inherited from first-life/dianoia). Gate: 18/18 stable+1.77 (lock byte-identical 014d0cc3…), clippy 1.99.1+1.101 clean, fmt clean. Honest limits: one card, one sequential integer kernel, not a throughput claim, not a second-physical-machine replay; anti-forgery is the pinned measurement + CPU re-derivation, not the SHA-256 alone. 0.1.0→0.1.1 adds RESULTS.md (docs-additive). Repo SuperInstance/life-replay-cert from tarball, CI+topics.

recognition-cert 0.1.1 [measured 2026-12-31, this line]: the claim-classed recognition certificate — classifies a WITHIN-architecture recognition event into the closed vocabulary (VoiceRecognized / GenericPreference / InsufficientEvidence) and RE-DERIVES the verdict by re-running first_life::recognize(bandit) instead of trusting the stored one. Two determinism-cert/2 arms: reconstitution (two plantings, one chain root a07e1d71 → PASS) and the frozen control (frozen mind 0 concepts vs developing mind 19 → the control envelope re-derives FAIL, i.e. it fires). A certificate whose frozen control also developed is REFUSED; the control's discrimination is checked both by the envelope machinery and an explicit zero-check. Pinned goldens from a real run: VoiceRecognized, trained_concepts 19, frozen_concepts 0, concept-referential 1240/1280, identity a0d182b1→41a07f86, reward −142→230, 20 receipts. N6 cross-model voice is explicitly scoped OUT (n6_cross_model=false); an over-claim is refused. Kills fire on refusal KIND: forged class / developed control / non-discriminating control / N6 over-claim → UncertifiedClaim; missing/tampered integrity → Malformed; doctored verdict → Inconsistent. Composes first-life 0.1.1 + determinism-cert 0.1.3 + receipt-ledger 0.1.0 + honest-core 0.1.2. MSRV 1.77 (inherited from first-life/dianoia). Gate: 24/24 stable+1.77 (lock byte-identical 945c39d0…), clippy 1.99.1+1.101 clean, fmt clean. Honest limit: within-architecture only; N6 unverified (the recognition instrument battery v2 is NOT-ACCEPTED — position bias persists). 0.1.0→0.1.1 fixes a CI defect: the MSRV/unsafe test over-asserted publish=false (a build-time flag that flips to true at publish); removed that assertion, 24/24 green on the published snapshot. Repo SuperInstance/recognition-cert from tarball, CI+topics.

niche-lineage 0.1.0 [measured 2026-12-31, this line]: the rooms v2 N3/N4 spine — niche as receipt-chain context, recognition density as a fold over recognition receipts, sedimentation gated on a pre-registered threshold (5 distinct seeds in 3 niches; PRE-REGISTRATION sha256 850953ea8e40986305df84743aeea4f09ae8b7ad819cf49fd622e9f0af4d5560, frozen before first test, not re-tuned). Kill did not fire: K-LOW 1 seed → BelowThreshold no adapter; K-HIGH 5/5 seeds 3 niches → sedimented 1 adapter; controls C-TAP (5 Tap favorites → distinct_seeds 0, tap_excluded 5), C-CRON (100 ticks no adapter), C-CRON-GATE (Cron trigger → SedimentRefused). Composes receipt-ledger =0.1.0 + origin-receipt =0.1.0 + relay-receipt =0.1.1 + policy-chain =0.1.0 + budget-meter =0.1.0; zero third-party deps, forbid(unsafe), MSRV 1.70. Root gate 14/14 stable+1.70 (1 unit + 8 controls + 1 determinism + 4 kill), clippy+fmt clean; tarball sha256 d476c9eef6fe2e7470089469662bf6eaf99b2e27ae47816eccf11558eaf914e1. Bounded prototype. Repo SuperInstance/niche-lineage from published tarball, CI+topics.

spasim-gpu 0.1.0 [measured 2026-12-31, this line]: digest-defined simulation — frozen spasim-gpu-spec/v1 + zero-dep CPU reference + golden-KAT harness (10/10 bit-exact; CUDA sm_110a existence proof). Dyadic universe: N≤4096 entities, 2D torus, i64 fixed-point @2^16, four pinned phases/tick, splitmix64 seeding + xorshift64* streams, no floats in the update loop; a disagreeing kernel is a DIFFERENT universe (divergence digest recorded). Ground floor of a GPU-kernel competition arena (gate → rank). Tarball sha256 5945e7fa2b72d64c2e5eace479eec0e7459fa7429d1a4d37a50ee87850ed3ad8. Repo SuperInstance/spasim-gpu mirrors the published tarball; CI+topics added 2026-12-31.

claim-sufficiency-cert 0.1.0 [measured 2026-12-31, this line]: the per-claim sufficiency + coverage certificate — sufficiency = the declared claim class is recomputable from retained evidence; coverage = the retained records cover the committed manifest. verify re-derives every claim verdict from the evidence; the stored verdict is checked, never trusted. Per-claim PASS/INVALID/INCONCLUSIVE; a PASS is qualified verified_only_within_committed_manifest, never an unqualified global pass. 11 fault shapes + 8 benign controls + ablation; the pre-registered kills hold (pre-registration freeze sha d3a9d657…). Pinned first-life bandit fixture: 20 receipts, chain root a07e1d71…; the eval scope is explicitly cpu_only (the eval numbers are not receipts on the chain). Composes receipt-ledger 0.1.0 + honest-core 0.1.2 + determinism-cert 0.1.3. MSRV 1.75. Gate: 30/30 stable+1.75. Published 2026-12-31 23:00:42Z (crates.io API created_at 23:00:42.159936Z); tarball sha256 5cc1e90f19243e0fd557ba46846b1238d3f7a9a7a06324a0d6591e5a69485c1a. Repo SuperInstance/claim-sufficiency-cert from published tarball (commit d51fb75), CI green (run 53054685330). First of three successive 10-minute slots against the account-wide new-crate rate limit (burst 5 then 1/10min; a sibling agent publishes on the same cadence).

proof-verification-receipt 0.1.0 [measured 2026-12-31, this line]: the bounded MOCK-corpus Lean proof receipt — hazard-scan, ingested axiom-audit, MAV2 pins, and a byte-exact mock-export rebuild a stranger re-walks. 15 pre-registered kills fire: K-SORRY names sorryAx, K-AXIOM names cheat_ax, K-TOOLCHAIN refuses a non-pin toolchain, K-TAMPER names the first bad record. Pre-registration freeze d5eb8a3d… (frozen 2026-12-31 18:38:36Z). Honest limits: live Lean CouldNotLook — no live Lean result recorded; the export is mock PVR-EXPORT1; the axiom-audit footprints are ingested, not re-run. Composes receipt-ledger =0.1.0 + honest-core =0.1.2 + manifest-audit-verifier =0.1.1 + lean-trust-scan =0.1.6. MSRV 1.70. Gate: 20/20 stable+1.70. Published 2026-12-31 23:10:43Z (API created_at 23:10:42.770746Z); tarball sha256 7e37da9f13e837ec1d93661fe27cf9d12829e4900667d95ddc2a2354d71667dc. Repo SuperInstance/proof-verification-receipt from published tarball (commit 550a5f2), CI green (run 53054738505). Second of the three successive 10-minute rate-limit slots (cadence in the claim-sufficiency-cert entry).

float-rounding-cert 0.1.0 [measured 2026-12-31, this line]: the one-float-reduction certificate against a NAMED spec (never 'IEEE' alone). Two claim classes: determined-by-construction (pinned schedule/format/rounding/FMA) vs residual-bounded — the ((1+u)^d−1)Σ|xᵢ| enclosure in a named scaled integer domain. The E4 order-sensitive control MUST discriminate: 1,048,576 seeded binary32 values, two documented orders differ; 8/21 orderings campaign. Claim A is the honest default. Honest limits: GPU E4 replay CouldNotLook, TestFloat Arm T unrun, FLOPs unmeasured; the certificate's CPU re-derivation runs from seed 0x5EED0000C0FFEE01 and its input digest a96c05b9a39bbed3 matches the E4 record. Pre-registration PREREG 55881abc…. Composes determinism-cert 0.1.3 + fidelity-cert 0.1.2 + interval-core 0.1.3 + honest-core 0.1.2. MSRV 1.75. Gate: 24/24 stable+1.75. Published 2026-12-31 23:20:53Z per root publish log (crates.io API created_at 23:20:50.124586Z — the version record was created ~3s before the publish call returned); tarball sha256 bd21dbc99d36620f6c057c4d859d548a0be76e474b1c10616c6937eafa13a4b6. Repo SuperInstance/float-rounding-cert from published tarball (commit 1687f58), CI green (run 53054794112). Third of the three successive 10-minute rate-limit slots (cadence in the claim-sufficiency-cert entry).

## Reconciliation note (2026-12-31)

[measured 2026-12-31] Ledger reconciliation against the crates.io API — every version touched below was verified live today.

- **9 rows added** to the summary table: `polis-tick1` 0.1.0, `mpc-certified` 0.1.1, `first-life` 0.1.1, `integer-island-cert` 0.1.0, `dna-snap` 0.1.0, `life-replay-cert` 0.1.1, `recognition-cert` 0.1.1, `niche-lineage` 0.1.0, `spasim-gpu` 0.1.0. The first seven condense the crates' existing prose entries in this file (denominators and honest limits kept); `niche-lineage` and `spasim-gpu` had no prose entry — both are appended at the end of this file.
- **3 stale version fields fixed** (existing summary text kept, correction clauses appended): `polyglot-conformance` 0.1.0 → **0.1.1** (0.1.0, 0.1.1); `fidelity-cert` 0.1.1 → **0.1.2** (0.1.0, 0.1.1, 0.1.2); `interval-core` 0.1.2 → **0.1.3** (0.1.0, 0.1.1, 0.1.2, 0.1.3 — 0.1.0 was missing from the old version list).
- **Count [measured 2026-12-31]:** the summary table now holds **79 rows / 79 unique crate names** (70 before this reconciliation + 9 added; no duplicate names found in the table). One further crates.io row — `packaging-hygiene-lint` 0.1.3 — sits OUTSIDE the summary table (a pre-existing stray table row in the Honest notes section); counted with it, the ledger carries **80 unique crates.io names + 2 PyPI packages** (`adoption-gate`, `determinism-cert`) = **82 verified artifacts**. The "All 37 crates" line under the table and the dated 2026-12-30 count notes above are historical snapshots, superseded by this count.
- **Root addendum [measured 2026-12-31]:** resolving the flagged determinism-cert anomaly surfaced three more missing rows, added above: `determinism-cert` 0.1.3 (crates.io Rust organ; the PyPI row is the Python sibling of the same name, correctly 0.1.0 — both live, different registries), `dianoia` 0.3.0 (0.2.0, 0.3.0), `escrow-budget` 0.1.1 (0.1.0, 0.1.1). All three GitHub repos exist (SuperInstance/<name>). Table now **82 rows / 82 unique names**; with the stray `packaging-hygiene-lint` row, **83 unique crates.io names + 2 PyPI = 85 verified artifacts**. A full owner-wide API sweep is in flight to catch any remaining gaps.
- **rooms v1 is GitHub-only** (`SuperInstance/rooms`, commit faae5273): 16 pytest green; the live 10-seed sibling experiment vs gemma2:2b is an honest negative — 10/20 self vs 10/20 sibling, 20/20 second-slot position bias, reasons not voice-referential. The PyPI name "rooms" belongs to an unrelated project (RianMahajan text-adventure engine, verified via https://pypi.org/pypi/rooms/json), so rooms was NOT published to PyPI and is not counted in this ledger.

## Reconciliation note 2 (2026-12-31, root second pass from grok6 owner sweep)

[measured 2026-12-31] Second reconciliation against the grok6 owner-wide sweep (`/home/proart/tmp/grok6-sweep-report.md`, read-only). Every version field touched in this pass was re-fetched live from `https://crates.io/api/v1/crates/<name>` on 2026-12-31 (User-Agent `nightshift-ledger`); the API results matched the sweep report exactly, no discrepancy.

- **Owner scale [measured]:** crates.io owner user_id 398500 carries **1149 crates**; **1066** are absent from this ledger (480 sibling-wave, 581 unrelated, 5 this-line — the 5 this-line crates are the rows added above). **0 dead names** (every ledger crates.io name returns HTTP 200). **5 stale version fields fixed.**
- **5 rows added** to the summary table: `actor-clocks` **0.1.1** (0.1.0, 0.1.1), `dyadic-exact` **0.1.0** (0.1.0), `gguf-mmap` **0.3.0** (0.1.0, 0.1.1, 0.1.2, 0.2.0, 0.2.1, 0.3.0), `spasim` **0.5.0** (API currently lists only 0.5.0), `tick-tape` **0.1.1** (0.1.0, 0.1.1). `spasim`'s repository field points at github.com/SuperInstance/spasim (the source now has a public home of its own; the 1974 original's listing is kept as historical provenance in HISTORY.md). `gguf-mmap` is a ledger record only — HANDOFF-THOR lists it as another agent's do-not-touch.
- **5 stale rows fixed** (existing summary text kept; correction clauses appended where noted): `splat-lattice` versions → 0.2.1 only (the old 0.1.0-0.2.1 range was wrong — the API lists only 0.2.1); `csfl-sync` max → **0.3.0**, versions + 0.2.0, 0.3.0 (published by sibling work); `eisenstein` versions → full list 0.1.0, 0.1.1, 0.2.0, 0.3.0, 0.3.1, 0.4.0, 0.4.1, 0.4.2, 0.4.3; `constraint-schedule` versions + 0.1.0; `constraint-theory-core` versions → full non-yanked list 0.1.0, 0.1.1, 0.2.0, 0.3.0, 0.3.1, 0.3.2, 0.3.3 (1.0.0-2.2.1 exist but are YANKED).
- **Count [measured 2026-12-31, counted after this pass]:** the summary table now holds **87 rows / 87 unique crate names** (82 before this pass + 5 added; no duplicate names found). With the stray `packaging-hygiene-lint` 0.1.3 row outside the summary table, the ledger carries **88 unique crates.io names + 2 PyPI packages** (`adoption-gate`, `determinism-cert`) = **90 verified artifacts**. The "All 37 crates" line under the table and the earlier dated count notes are historical snapshots, superseded by this count.
- **Mid-publish, deliberately NOT rows yet:** `claim-sufficiency-cert`, `proof-verification-receipt`, `float-rounding-cert` are mid-publish (root gated); their rows will be added on publish confirmation. **Superseded by note 3 [measured 2026-12-31]:** all three published tonight (23:00:42Z / 23:10:43Z / 23:20:53Z root publish log) and now carry summary-table rows + prose entries.

## Reconciliation note 3 (2026-12-31, night publish confirmation)

[measured 2026-12-31] The three mid-publish crates from note 2 are now live and ledgered. All three re-fetched live from `https://crates.io/api/v1/crates/<name>` (User-Agent `nightshift-ledger`): each at max_version 0.1.0 (single version, not yanked), checksums equal to the tarball sha256 recorded in the prose entries, rust_version 1.75 / 1.70 / 1.75, repository fields SuperInstance/<name>.

- **3 rows added** to the summary table after `tick-tape`: `claim-sufficiency-cert` **0.1.0** (0.1.0), `proof-verification-receipt` **0.1.0** (0.1.0), `float-rounding-cert` **0.1.0** (0.1.0); prose entries appended at the end of the entry stream.
- **Count [measured 2026-12-31, counted after this pass]:** the summary table now holds **90 rows / 90 unique crate names** (87 before this pass + 3 added; no duplicate names found). With the stray `packaging-hygiene-lint` 0.1.3 row outside the summary table, the ledger carries **91 unique crates.io names + 2 PyPI packages** (`adoption-gate`, `determinism-cert`) = **93 verified artifacts**. Supersedes note 2's count (87 rows / 88 crates.io names / 90 artifacts).
- **Publish cadence:** the three publishes won successive 10-minute slots against the account-wide new-crate rate limit (burst 5 then 1 per 10 minutes; a sibling agent publishes on the same cadence): 23:00:42Z, 23:10:43Z, 23:20:53Z (root publish log; the crates.io API created_at for float-rounding-cert is 23:20:50.124586Z).
- Note 2's "mid-publish, deliberately NOT rows yet" clause is superseded — all three are live with rows.

## Prose entries — crates published 2027-01-01 (this line) [measured 2027-01-01]

`speedplan-cert` 0.1.0 [measured 2027-01-01, this line]: Independent re-deriver of S-curve speed-plan speed, acceleration, and jerk limits. House schema, exact rationals, stored verdict never trusted. Registry: max_version 0.1.0, rust-version 1.75, license MIT OR Apache-2.0, tarball sha256 1104eb0551bf27c523da5844cf1a3609cda2c3973b2dc8bbd0dd698a54d6f067. CI run 53093804500 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`p3109-format-cert` 0.1.0 [measured 2027-01-01, this line]: Named-format receipt for IEEE P3109 draft arithmetic formats: bitwidth K, precision P, signedness, domain, saturation versus overflow, and conversion to a named IEEE format. Draft-format receipt, not a compliance stamp. Registry: max_version 0.1.0, rust-version 1.75, license MIT OR Apache-2.0, tarball sha256 f2f5d596116c29181ed48c76d5fc304ecd5be2fa6d1f56b1f25d8ccff3e7efd9. CI run 53093848046 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`training-order-cert` 0.1.1 [measured 2027-01-01, this line]: Pre-registered training-example-order commitments with per-step batch receipts; catches post-hoc fabricated provenance via the origin-receipt lateness oracle. Certifies the commitment, not the statistical test. Registry: max_version 0.1.1, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 cdd0cbfb640a290348d0670e95f72c8385abd0143f6a2556e235bd4ca805168f. CI run 53098906041 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. 0.1.1 is a prose-honesty bump: 0.1.0's README asserted "Not published to crates.io" while it was live.

`certain-memory-cert` 0.1.0 [measured 2027-01-01, this line]: Certificate over a memory-lattice store: a query returns a value only when every preferred repair under a declared partial priority agrees; otherwise NotDetermined, with disagreeing version digests on the receipt chain. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 87d698d1912831fba2716156741e6870c584ebb49dee1cadb3c4cd5bda20d819. CI run 53083646424 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`spectro-core` 0.1.0 [measured 2027-01-01, this line]: Tier-0 lexical spectrograph: echo-masked accord, exact-value mismatch, and honest verdicts for N free-text answers. no_std + alloc, forbid(unsafe_code). Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 852f0ca795f627e86a82eb3b43d88af0869929af0cf0fb99f22ceb888d2ef5ec. CI run 53095863648 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. The registry `repository` field points at `SuperInstance/Tripartite-LFM` (this repo) rather than at a crate-specific repo.

`certisum` 0.2.1 [measured 2027-01-01, this line]: CPU-reference certificate for an exact MX block reduction: MXFP4, MXFP6, and MXFP8 sums with a sha256 digest. Native exactness is claimed only against the named CPU reference when the exact bound holds. Registry: max_version 0.2.1, rust-version 1.75, license MIT OR Apache-2.0, tarball sha256 6f691f69c1dc0f594101ceb1721ce26fcce26195a4a9a4b86dd4a482161435ed. CI run 53098918338 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. 0.2.1 is a prose-honesty bump: 0.2.0's RESULTS.md claimed `certisum` was absent from crates.io while that very tarball was the served max.

`proof-statement-cert` 0.1.0 [measured 2027-01-01, this line]: Classify an inference-proof statement by claim kind and refuse to collapse a statistical score, a tamper check, or attester evidence into a stronger verdict. Registry: max_version 0.1.0, rust-version 1.75, license MIT OR Apache-2.0, tarball sha256 70b818a40e2d10e9816a081d75e426ee0e337e9a522f2fad47ef0b4c25b50694. CI run 53101994978 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`mx-block-exact` 0.1.0 [measured 2027-01-01, this line]: MX block exactness certificate: decode OCP MX v1.1 blocks into dyadic-exact values, apply the CertiSum T-bar bound, and recompute outputs the bound does not certify. Registry: max_version 0.1.0, rust-version 1.75, license MIT OR Apache-2.0, tarball sha256 cf7088850c79cad2e428d5470ccf2d92a3b5d5b374206e050f6a3053cb10f07a. CI run 53102035836 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`megatheorem-receipt` 0.1.0 [measured 2027-01-01, this line]: Axiom-partition receipt for one formal-papers work directory: Lean core three, declared PaperLib megatheorem, and undeclared extra. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 587b852414d51bdcd2434d5554d0d910941f59b3b2f94cf7f99ba2eae0a11eea. CI run 53102076057 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`erasure-class-cert` 0.1.1 [measured 2027-01-01, this line]: Certificate that refuses to collapse chain-bound deletion, output suppression, and elimination of a data point's model influence into one verdict. Registry: max_version 0.1.1, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 491b72f39dd7677e40f207934cb60bb8882a75456663a5153c1db2541fba5c57. CI run 53098952887 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. 0.1.1 is a prose-honesty bump: 0.1.0's README asserted "Unpublished." while it was live.

`folding-claim-a` 0.1.0 [measured 2027-01-01, this line]: A pre-registered spike for claim A of the exact-substrate thesis: does snapping torsions onto the dna-snap rotamer-basin codebook remove a class of geometric constraint violation at no validity cost? Registry: max_version 0.1.0, rust-version 1.86, license MIT OR Apache-2.0, tarball sha256 dc99065eb6dcec41166b92ba61596eb64eaa9f86fe6dfa00e35404085ee4dab8. CI run 53102167966 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`drift-harness` 0.1.1 [measured 2027-01-01, this line]: Reference leg and verdict machinery for the engine-drift study: BVH reading through bvh-canon, declared mapping, Q16 quantization, and motion-replay-cert agreement reports. Registry: max_version 0.1.1, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 f1c81ee9396ac3905bcc47a60dd6db5293ba6013bc7a7fdf7afd076096f330c7. CI run 53104915691 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. 0.1.0 landed at 07:00:43Z with a **red** first CI run: `tests/integration.rs` wrote its scratch output under a hard-coded `/home/proart/tmp` fallback, which does not exist on a CI runner. 0.1.1 (07:08:40Z) replaced it with `std::env::temp_dir()`; the frozen `PRE-REGISTRATION.md` and its sha256 sidecar were not touched (the freeze test still pins `8d21aa08…`) and the crate went green on run 53104915691.

`honesty-oracle` 0.1.0 [measured 2027-01-01, this line]: Two-number honesty oracle: lint published crate claims with constraint-vacuity-lint and flag rates that hide their denominator. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 95586282c097fba88ce1dde9117cb92e9fd6c1115689027956c44efc47eb64b2. CI run 53106198564 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`camel-3d` 0.1.0 [measured 2027-01-01, this line]: Staged 3D orientation predicate for integer points: an f64 filter with a certified error bound, an exact i128 expansion, and a typed overflow report. No dependencies, no unsafe code. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 d4e29d6e3258eb2d4f1931457e6c78f68fce9a976f9aa1e98059045a9b66f463. CI run 53106236407 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. K4 (C++ CGAL EPICK timing) stays **OPEN / not evaluated**: no CGAL parity is claimed. The registry `repository` field points at `SuperInstance/Tripartite-LFM` rather than at the crate's own repo.

`fiat-shamir-binding-lint` 0.1.0 [measured 2027-01-01, this line]: no_std transcript-binding hygiene lint for Fiat-Shamir transcripts: re-derives the domain-separated hash chain and refuses a transcript where a public claim is not bound before the challenges that depend on it. Certifies hygiene on a named house-authored frozen toy spec, NOT proof-system soundness. Registry: max_version 0.1.0, rust-version 1.75, license MIT OR Apache-2.0, tarball sha256 6eba741120a7ace44b64d2f2f7dc66a7cca0ef5ca581923566c5c5d980f1d00b. CI run 53103065305 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. Built by root after the worker-subagent quota was hard-exhausted: the full frozen kill battery (K-A 4/4, K-B 33/33, K-C 24/24, 32-mutant public-claim battery, 8-mutant prover battery, 24/24 fixture digest+verdict conformance) plus an anti-vacuity meta-lint, a no_std leg, and `PRE-REGISTRATION-ERRATUM-1.md` for the post-freeze changes.

`quorum-cert` 0.1.0 [measured 2027-01-01, this line]: no_std re-derivable verifier for BFT quorum / commitment certificates: exact 2f+1 threshold, no equivocation, view/round monotonicity, value binding, predecessor chaining. Stage-1 keyed commitments, not real signatures. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 8d59f2360cf49621acb3a0cb3df10473116170c0189a0f558cf8ef094784f444. CI run 53100949534 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`scitt-lineage-receipt` 0.1.0 [measured 2027-01-01, this line]: Re-derive a weight-journal lineage verdict and an RFC 9942 inclusion receipt from a DSSE statement. A valid signature is not a lineage pass. Registry: max_version 0.1.0, rust-version 1.75, license MIT OR Apache-2.0, tarball sha256 44daf6d57f3050017b9cae64a398656178c8fdec9455f03770cc2ab3d02f3659. CI run 53099883251 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`origami-deviation-cert` 0.1.0 [measured 2027-01-01, this line]: Strict canonical parser and exact outward-rounded deviation certificate for lattice DNA-origami blueprints. Registry: max_version 0.1.0, rust-version 1.86, license MIT OR Apache-2.0, tarball sha256 7dee1aa0ec47d992708991e42cf631b38657514ed15a9e499e530b74d270bb2a. CI run 53099924426 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`audio-render-cert` 0.1.1 [measured 2027-01-01, this line]: CPU-reference deterministic audio render certificate: named fixture to PCM, sha256 digest, 7-bit MIDI battery across 128 regimes, 16-bit exhaustive scaling. Registry: max_version 0.1.1, rust-version 1.86, license MIT OR Apache-2.0, tarball sha256 21922ef5f425d8dfb46f3ebf4728c5647f876452fa1fae610d5f858d45cffc5c. CI run 53101681884 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. 0.1.1 fixed the same class of CI-only scratch-path defect as `drift-harness`; the v1 freeze file was preserved and a clean-environment kill was added.

`gcode-diff` 0.1.0 [measured 2027-01-01, this line]: Re-derivable exact diff of a named G-code subset: canonical rational moves, digest-stable added/removed/changed records, malformed lines refused by line number. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 cd89f86a72337f426674daeeb1871a124a8cb1507b152d5cd103ee1ef9dfc8f8. CI run 53100006517 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. The v1 freeze was a **modelling error** (arc-centre propagation is correct diff semantics, not a violation). The corrected freeze was issued and the original kept verbatim as `PRE-REGISTRATION-v1.md`; the kill was never re-tuned to pass.

`hermes-gap-matrix` 0.1.0 [measured 2027-01-01, this line]: Typed gap matrix (P01-P03 -> Hermes sensors) with executable audit checks: drift/fleet-budget/kurtosis/Reynolds/normalization-stability detectors, pre-registered kills, honest implemented-vs-design partition. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 4102e3008773c83c2fbb12c556c5237f69a5c797797c7a096d0615eab997b86e. CI run 53059066243 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`missing-heartbeat` 0.1.0 [measured 2027-01-01, this line]: Conformance-led Missing Heartbeat slice: a simulated sensor room goes quiet; watchman, expert, and greenhorn distinguish sleep, network loss, stale state, and sensor failure under explicit authority, replay, and revocable policy. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 392f255bc0ecd2dbbafd3cbe6a09e4f10cd34ee86ac8fc3b41795fe1dcc3ad18. CI run 53069551733 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`attempt-complete` 0.1.0 [measured 2027-01-01, this line]: Zero-dep attempt-completeness packer: emits a pack manifest only if the post-prereg log range contains every attempt, fail, and abort — refuses chain breaks (10), ordering-law violations (20), dropped-attempt gaps (21), and all-failed windows (22) Registry: max_version 0.1.0, rust-version 1.75, license MIT OR Apache-2.0, tarball sha256 2a043257704ddf35429ebabd78e7b90f47c7623ef927ebfa9e9b3c711e00c7c0. No CI workflow on the repo. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. This repo has **no CI workflow** — the only new-crate repo in this batch without one. Every other repo listed here runs GitHub Actions and is green.

`bitplane-ternary` 0.1.1 [measured 2027-01-01, this line]: Dual-bitplane SWAR ternary kernels (pos/neg u64 planes) that are bit-identical to ternary-engine-q32 0.2.0, with the 0.1.0 parity kept as a regression fixture. no_std + alloc, forbid(unsafe_code), zero runtime deps. Registry: max_version 0.1.1, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 1cdd9d166ec44b6bab7f8a5d08acfeb1eb2de8aedd513e9ae1670aa8509cdb20. CI run 53074150992 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. The registry entry carries **no `repository` field**; the crate's sources live in `SuperInstance/bitplane-ternary`.

`cert-telemetry` 0.1.0 [measured 2027-01-01, this line]: Spike: do honest-core certificate rows survive deadband-link's deadband coalescing without losing the rare first-divergence row? Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 7c7904291f5eeb9f5b1d439d41126283780e7ce919b31bade78647c63bdaf674. CI run 53066116405 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`fabric-mcp-core` 0.1.0 [measured 2027-01-01, this line]: Temporal event-driven core for fabric-mcp: FabricClock, ring-buffer EventBus with EventFilter queries, CommitmentEngine promise state machine, AgentRegistry heartbeats - std-only, zero deps. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 c5379cf7f880654bcf253c2b20b8465bae28841c5b3e7e75f1bb71d04ce8f4d6. CI run 53068455547 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`hermes-invariant-audit` 0.1.0 [measured 2027-01-01, this line]: Executable audits of the P56-60 verification checklist: closed-form invariants as tests plus an F-1..F-9 code-smell scanner, with pass-fail reports and denominators. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 8ae27ff32a6db863cfa3cb5bf3589c87884a24e676becadb04949dfa2377517f. CI run 53066160189 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`scp-handoff` 0.1.0 [measured 2027-01-01, this line]: SCP v1.0 handover artifact generator and validator: handoff.md, contract.json, trace_log.txt, and context_snapshot against the Four Pillars. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 f6b2b79d3e868aebd0e6e8c952c9fa5bb45752210c3ce5ec5176df8cec33eb0a. CI run 53066205311 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`tapscript-resonance` 0.1.0 [measured 2027-01-01, this line]: Strict parser for tapscript resonance/entropy/cadence tags: named errors, canonical re-encoding, and fixture conformance. Registry: max_version 0.1.0, rust-version 1.70, license MIT OR Apache-2.0, tarball sha256 a5373ae4178cf336f1984bb39e3a73f96bc393e3544764ce3d5d7d21d54ab589. CI run 53068404933 success. The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest.

`dianoia-core` 0.3.1 [measured 2027-01-01, this line]: The domain-blind mind: anonymous observation bits, actions and outcomes; bit evidence and discovered conjunction concepts grown by integer counting; a deterministic grid-argmax policy; a closed reason grammar over discovered concepts; PLATO-room salted commitments; one mind, many worlds, one evolving identity digest. Registry: max_version 0.3.1, rust-version 1.77, license MIT OR Apache-2.0, tarball sha256 e14d977106bebbd7be55ccbdd46e3939a0696a2bd58d7467b4972c3c583941d2. CI 53106725269 (dianoia repo). The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. 0.3.1 (published 2027-01-01) carries a justified `#[allow(clippy::too_many_arguments)]` on `record_decision` (its eight parameters are already published API) and one rustfmt fix; no behaviour change.

`dianoia-worlds` 0.3.1 [measured 2027-01-01, this line]: Example worlds for the domain-blind dianoia mind: a shaped 4x4 grid, a dense bandit, an order-2 Markov sequence that needs conjunction concepts, self-play tic-tac-toe, and real chess via chess-core. Registry: max_version 0.3.1, rust-version 1.77, license MIT OR Apache-2.0, tarball sha256 3a884ea49a754391d3fe8c538f508cffcdfbcaa875e1aae9be8d4ce5b1e48120. CI 53106725269 (dianoia repo). The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. 0.3.1 (published 2027-01-01) is the version bump that keeps the family in step with `dianoia-core` 0.3.1.

`dianoia-host` 0.3.1 [measured 2027-01-01, this line]: Host binaries for the dianoia mind: run one session, write JSONL datasets of a developing mind, report the census of what a mind file understands, and measure the learning curve and the decision budget. Registry: max_version 0.3.1, rust-version 1.77, license MIT OR Apache-2.0, tarball sha256 28ed54396a3df3e819798c9b183ec98fa753eac69153d7025981ed1e3085fc94. CI 53106725269 (dianoia repo). The crate's own `RESULTS.md` and `PRE-REGISTRATION.md` carry the kill denominators and the freeze digest. 0.3.1 (published 2027-01-01) is the version bump that keeps the family in step with `dianoia-core` 0.3.1. The family now has a GitHub Actions workflow (tests, doctests, clippy with warnings denied, `cargo fmt --all --check`, docs with warnings denied, and a test run on the declared MSRV 1.77); PR #1 on `SuperInstance/dianoia`.

`zk-field-exact` 0.1.0 [measured 2027-01-01, this line]: zero-dep no_std exact modular arithmetic for Mersenne31, BabyBear, KoalaBear
and Goldilocks, with a retained conformance corpus of **9876** operations generated by the pinned Plonky3 crates.io releases
`p3-*` = 0.8.0 and held by a MAV2 manifest (per-file SHA-256 + tree digest + registry snapshot). Registry: max_version 0.1.0,
rust-version 1.70, license MIT OR Apache-2.0, tarball sha256
39ff093b1633bdb28d81ff2b88ac24a3b9063962a7eeded0d38e88f690a98d0d, published 2027-01-01T07:40:43Z. CI: run 53108303566. **The first
test run did not finish**: the Goldilocks reduction fold does not decrease its input when the value has no high limb, so a product in
[p, 2^64) spun forever; the fold now takes the canonical remainder directly. A second defect (the MAV2 manifest's schema ids were
not in the `<namespace>/<kind>/v<n>` form the verifier requires) and a third (a doc example asserted `a * b^-1 == 1`) were found in
the same run. All three are disclosed in the crate's `PRE-REGISTRATION-ERRATUM-1.md` and `RESULTS.md`; the frozen kill files were
never edited and their sha256 sidecar is re-verified in CI in place of a formatting pass over that one file. Frozen kills: K-A
3988/3988, K-B 12/12, K-C 304/304, K-D 562/562, 0 violations accepted; three conformance arms (this crate, a camel-exact 0.3.0
checked-i128 rational oracle, a u128 native-mod oracle) agree on 9876/9876 ops each.

`mst-sync-cert` 0.1.0 [measured 2027-01-01, this line]: zero-dep no_std verifier for AT Protocol Merkle Search Tree
authenticated sync, pinned to IETF draft-holmgren-at-repository-01 (draft-not-standard). It re-derives the MST
root from a key/value record set, verifies inclusion and exclusion proofs against a committed root (the path is
DERIVED from the key rather than taken on trust from the prover), certifies that a sync delta applied to a baseline
yields the claimed root, and exposes the same record set as an order-independent MAV2 tree digest — a
cross-commitment that does not go through the MST encoding. Registry: max_version 0.1.0, rust-version 1.70,
license MIT OR Apache-2.0, tarball sha256 4c145c7d73f358fed4d2e02570a07d0e635f3018885f6708a17440d8b70ec31f, published 2027-01-01T08:00:42.05645Z. CI: run 53110277073 (SuperInstance/mst-sync-cert).

Stage-1 **hash links, not signatures**: a `RootMatches` verdict means "this record set re-derives to the committed
root", never "the repository owner signed it". Frozen kills (never re-tuned): G1 golden vectors 9/9 (the official
atproto MST Interop vectors `empty`, `trivial`, `singlelayer2`, `simple`, `trim-l1`, `trim-l0`, `split-l1`,
`split-l2`, `split-back`, byte-exact), K1a tamper 11/11, K1b forged inclusion refused 9/9 and valid exclusion
accepted 3/3, K2 unicity 12/12 insertion orders, 11/11 named negatives, 0 violations accepted; anti-vacuity is
measured, not assumed (honest inclusion 11/11, honest exclusion 3/3). An independent Python oracle (a faithful port
of the atproto reference MST) agrees with the crate on 68/68 record sets, including seeded random sets up to 128
records and trees reaching layer 6.

**Three real defects were found by the first test run and all are disclosed in the crate's
`PRE-REGISTRATION-ERRATUM-1.md`, not folded silently into the source.** (E1) The golden-vector fixture concatenated
every rkey of a vector into ONE key and built ONE record, so the official vectors were never actually exercised —
the crate's own root was already byte-identical to the oracle's; only the fixture was wrong. (E2) The frozen clause
C02 `layer(key) <= root_layer`, read literally, REFUSED a valid exclusion proof for a key whose layer is above the
root layer — such a key is provably absent, so the frozen kill K1b ("a valid exclusion proof MUST verify") and that
clause collided; the implementation now settles the claim at the node where the key's layer exceeds the node's
layer, refusing an inclusion with `KeyAbsent` and accepting an exclusion, which is the reading K1b demands. Two other
models were consulted on that resolution through `llm_call.py` (deepinfra/anthropic/claude-haiku-4-5 and
deepinfra/google/gemini-3.5-flash, keys never printed) and both independently answered sound and complete with no
hole, including the empty-repo, wrong-`root_layer`, key-at-exactly-`root_layer` and key-at-`root_layer + 2` cases.
(E3) C06's "every child key inside the parent slot bounds" was not fully implemented; it now is, and a new arm of N8
crafts exactly the tree that violates it and is refused with `BadKeyRange`. The frozen `PRE-REGISTRATION.md` was
never edited (digest `5f3e34ee…954b`, re-verified in CI), and the kill definitions in its section 6 are restated
verbatim in the crate's `KILLS.md`, pinned by `kills.sha256` alongside `tests/kills.rs` — both digest checks run in CI.

## Reconciliation note 4 (2027-01-01, consolidated pass after the 24-crate wave)

[measured 2027-01-01] One consolidated pass over the whole ledger after the
publish wave completed (24/24 crates landed). Method: every crates.io name in
this file was re-fetched live from `https://crates.io/api/v1/crates/<name>`
(User-Agent `nightshift-ledger`, ~0.35 s apart, 429 backoff honoured), and
the owner's newest crates were swept for names the ledger did not carry. CI
was verified separately against the GitHub Actions API for every repo in the
wave.

- **47 summary rows had stale version fields; all 47 are now live values.**
  Every drifted row was live-ahead (no ledger row ever claimed a version that
  does not exist on crates.io — checked, 0 of 91). The rewrite took the max
  version and the full **non-yanked** version list from the API. Four rows
  additionally carried a range shorthand that did not span the live set and
  are now explicit lists: `honest-core` (0.1.0-0.1.2 -> 0.1.0, 0.1.1, 0.1.2,
  0.1.3, 0.1.4), `phi-lattice` (0.1.0-0.6.4 -> 13 versions), `deadband-link`
  (0.1.0-0.1.4 -> 5 versions), `lean-export-index` (0.1.0-0.1.6 -> 7), plus
  `root-lattices`. `constraint-theory-core` keeps its documented
  non-yanked-only convention: its six yanked versions (1.0.0, 1.0.1, 2.0.0,
  2.1.0, 2.2.0, 2.2.1) are still not listed.
- **32 rows added** to the summary table: the 14 briefed wave crates
  (`speedplan-cert`, `p3109-format-cert`, `training-order-cert`,
  `certain-memory-cert`, `spectro-core`, `certisum`, `proof-statement-cert`,
  `mx-block-exact`, `megatheorem-receipt`, `erasure-class-cert`,
  `folding-claim-a`, `drift-harness`, `honesty-oracle`, `camel-3d`), the
  crate published after the wave's own publish logs
  (`fiat-shamir-binding-lint`, `quorum-cert`, `scitt-lineage-receipt`,
  `origami-deviation-cert`, `audio-render-cert`, `gcode-diff`,
  `hermes-gap-matrix`, `missing-heartbeat`), the dianoia family members that
  were missing next to their sibling `dianoia` row (`dianoia-core`,
  `dianoia-worlds`, `dianoia-host`, all 0.3.1), and the crates carrying this
  line's house fingerprint (`attempt-complete`, `bitplane-ternary`,
  `cert-telemetry`, `fabric-mcp-core`, `hermes-invariant-audit`,
  `scp-handoff`, `tapscript-resonance`).
- **Four briefed names are still free on crates.io; the crates landed under
  variant names.** `proof-statement`, `mx-block`, `megatheorem` and
  `erasure-class` all still return HTTP 404, while `proof-statement-cert`,
  `mx-block-exact`, `megatheorem-receipt` and `erasure-class-cert` are live
  at 0.1.0. The ledger records the **live** names; the briefed names remain
  unclaimed and are available.
- **CI verified on every new-crate repo in the wave: 29 repos, 29 green.**
  `attempt-complete` is the single exception: it has no GitHub Actions
  workflow at all (every other repo in this batch runs CI). Two repos were
  red at first landing and were repaired rather than left broken:
  `drift-harness` 0.1.0 (a test wrote scratch output under a hard-coded
  `/home/proart/tmp` fallback that does not exist on a runner) and
  `audio-render-cert` 0.1.0 (same defect class). Both shipped a patch
  release — `drift-harness` 0.1.1 and `audio-render-cert` 0.1.1 — with the
  frozen pre-registrations untouched, and both are green now
  (runs 53104915691 and 53101681884).
- **CI added this pass to the two repos that had none:** `SuperInstance/adoption-gate`
  (pytest on Python 3.10-3.13 plus an sdist/wheel build; main run 53104901914
  green) and `SuperInstance/dianoia` (workspace tests, doctests, clippy with
  warnings denied, `cargo fmt --all --check`, docs with warnings denied, and
  a test run on the declared MSRV 1.77; PR #1 green). The `dianoia` CI run
  required two real fixes first: a justified
  `#[allow(clippy::too_many_arguments)]` on `dianoia-core`'s
  `record_decision` (its eight parameters are already published API) and one
  rustfmt 1.101 diff.
- **Stale present-tense "not published" prose: 6 crates, all repaired.**
  `training-order-cert` 0.1.1, `certisum` 0.2.1, `float-rounding-cert`
  0.2.1, `erasure-class-cert` 0.1.1, `proof-verification-receipt` 0.1.1 and
  `mpc-certified` 0.1.2 each shipped a patch release whose only change is
  the false claim. The older versions that carried the false sentence remain
  on crates.io as historical artifacts — that is a registry fact and is not
  editable from here.
- **Count [measured 2027-01-01]:** the summary table now holds **124 rows /
  124 unique crate names** (90 before this pass + 33 added + `mst-sync-cert`, which
  landed after this note was written). With the stray
  `packaging-hygiene-lint` 0.1.3 row outside the summary table, the ledger
  carries **125 unique crates.io names + 2 PyPI packages** (`adoption-gate`,
  `determinism-cert`) = **127 verified artifacts**. This supersedes note 3's
  count (90 rows / 91 names / 93 artifacts). The "All 37 crates" line under
  the table and the dated 2026-12-30/31 count notes above are historical
  snapshots, superseded by this count.
- **Publish cadence [measured 2027-01-01]:** the wave moved one crate per
  ~10-minute slot against the account-wide new-crate rate limit (burst 5,
  then 1 per 10 minutes), and the patient publishers rode the 429 retry-after
  instead of retrying into the wall: `honesty-oracle` 0.1.0 at 07:10:44Z
  (attempt 8) and `camel-3d` 0.1.0 at 07:20:42Z (attempt 2) closed the
  wave; `drift-harness` 0.1.0 landed at 07:00:43Z on attempt 28.
- **Two crates published after the wave:** `zk-field-exact` 0.1.0 landed at
  07:40:43Z, and `mst-sync-cert` 0.1.0 landed later the same morning (both
  published by this line, both with their frozen pre-registrations intact and
  their post-freeze defects disclosed in-crate). Its first test run hung (a non-terminating Goldilocks
  reduction fold) and two further defects surfaced in the same run; all
  three are disclosed in the crate itself rather than folded silently into
  the source, and the frozen kill battery was never edited.
- **Still open for an owner decision (facts, not defects):** 24 crates are
  MIT-only at their max version (both license files ship in 16/16 sampled
  tarballs, so this is a metadata choice, not a missing-file problem), and
  10 crates declare no `rust_version` at their max version. Three new crates
  (`spectro-core`, `camel-3d`, `gcode-diff`) point their registry
  `repository` field at `SuperInstance/Tripartite-LFM` rather than at their
  own repos, and `bitplane-ternary` carries no `repository` field at all.
  Each is a one-line manifest change and a patch publish when the owner
  wants it.
- **CORRECTION [measured 2027-01-01]:** the parenthetical above
  claiming that "both license files ship in 16/16 sampled tarballs" is
  **false** and is withdrawn. Root re-downloaded every MIT-only crate's
  published tarball and counted its license files: 18 of the 24 ship
  exactly one `LICENSE` (MIT text) and **5 ship no license file at all**
  (`aabb-collision`, `account-model`, `ackermann_function`,
  `spreadsheet-engine`, `plato-demo`); only `eisenstein` ships two, and
  both carry MIT text. The license conformance wave below repaired all 24.
- **Live, owned, and deliberately parked outside this ledger's rows: 17
  names.** `axis-animate`, `axis-slice`, `axis-space`, `delta-slot-cross-hw`,
  `devils-seat`, `erised-exocortex`, `erised-seq`, `exoj`, `exoj-core`,
  `inverse-pull`, `jev-garden`, `kv-tier`, `ns-lean-bridge`, `quilt-mhs`,
  `quilt-mhs-cli`, `traj-divergence`, `verdict-bind`. These carry sibling-lane
  or unrelated signatures (a different lane's "algebraic-AI program", a
  tensor-slicing utility, a JS/Node estate) rather than this line's
  pre-registration + kill + results fingerprint, so they are recorded here
  instead of being silently folded into this research line's record.
  `delta-slot-cross-hw` is the sharpest case: its own README says
  `publish = false`, yet it is live on crates.io — a sibling-lane decision
  that this line did not make and did not audit.

## Reconciliation note 5 (2027-01-01, metadata conformance wave)

[measured 2027-01-01, root] Every crate in this ledger was re-checked
against the crates.io API for `repository`, `rust_version` and `license`.
Every defect found was repaired by a patch publish, each gated by the
crate's own CI on the house toolchain, with the published tarball
re-downloaded and inspected afterwards. The one exception is named in the
table below: `spasim`, whose repository field pointed at a third party's
repository, was held for the owner and then given a public repository of its own.

### What was wrong, measured

| defect | crates | repair |
|---|---:|---|
| `repository` absent | 3 | `witness-receipt`, `relay-receipt`, `bitplane-ternary` now point at their own repository |
| `repository` pointing at the umbrella repo | 3 | `spectro-core`, `camel-3d`, `gcode-diff` now point at their own repository |
| `repository` pointing at a third party's repository | 1 | `spasim` -> `github.com/SuperInstance/spasim`: the crate's source now has a public home of its own |
| no declared `rust_version` | 10 | each now declares the measured house MSRV |
| `license = "MIT"` only | 24 | each now ships `LICENSE-MIT` + `LICENSE-APACHE` and declares `MIT OR Apache-2.0` |
| no license file in the published tarball | 5 | `aabb-collision`, `account-model`, `ackermann_function`, `spreadsheet-engine`, `plato-demo` now ship both files |
| a v4 lockfile in a crate declaring MSRV < 1.78 | 11 | the lock is now v3, which cargo 1.70 can read at all |

The three `dianoia-*` crates that point at `SuperInstance/dianoia` are
correct: that repository is their home, and their registry fields were
left alone.

### The MSRV rule actually applied

Each declared MSRV is the **measured floor**: the smallest toolchain on
which that crate's own test suite compiles. It is never lower than the
MSRV the crate already declared. The floors measured in this wave:

| MSRV | crates |
|---:|---|
| 1.85 | `aabb-collision`, `ackermann_function` (edition 2024) |
| 1.81 | `pythagorean-hodograph` (its own declared value, kept), `spasim` (its declared 1.70 was false: the code uses `core::error::Error`, stabilized in 1.81) |
| 1.77 | `constraint-theory-core` (its test code uses `f64::round_ties_even`, stabilized in 1.77) |
| 1.75 | `eisenstein` (its own declared value, kept) |
| 1.71 | `constraint-schedule`, `spreadsheet-engine` (a dependency declares 1.71) |
| 1.70 | the remaining sixteen |

### The lockfile format is part of the MSRV claim

A published crate always ships a `Cargo.lock`, and cargo 1.70 cannot read
a v4 lock at all ("lock file version `4` was found, but this version of
Cargo does not understand this lock file"). Four crates declared MSRV
1.70 while tracking a v4 lock, and four more shipped a v4 lock in the
tarball without tracking one. Under the house rule (v3 below MSRV 1.78)
all eleven now carry a v3 lock, and the seven crates that tracked no
lock at all now track one so that CI's `--locked` MSRV job is real.

### `spasim` got a repository of its own

The one crate this wave held back was `spasim`: crates.io pointed its
source at `github.com/jabowery/spasim`, a third party's listing of the
1974 original. The owner chose to build the repository as well, so the
crate's source now lives at `github.com/SuperInstance/spasim`, built from
the estate's staged tree. That tree was checked against the published
0.5.0 tarball first: **31 of its 34 files are byte-identical**, the
differences being cargo's normalized `Cargo.toml`, the `README.md` and
`HISTORY.md` (which the old tarball left out). The 1974 listing is kept
as historical provenance in `HISTORY.md` and
`docs/REVERSE_ENGINEERING.md`, and is never a source link again.

Building the repository also exposed that `spasim`'s declared MSRV of 1.70
was **false**: the code uses `core::error::Error`, stabilized in Rust 1.81,
so the crate does not build on 1.70. The measured floor is 1.81, which is
what 0.5.1 now declares, and its CI tests on that toolchain.

### Three crates ship a curated file list, and the license files were not in it

`actor-clocks`, `honest-core` and `tick-tape` declare an `include` list, so
cargo decides the tarball contents from that list and **ignores** the
`exclude` list entirely. The list named the old single `LICENSE` and not the
two new files, so the first publish of `actor-clocks` 0.1.2 and `tick-tape`
0.1.2 shipped without them. Both were repaired and published again as
**0.1.3**, and the rule is now in the publisher: a curated list must name
both license files.

### Every crate's CI now runs the house gate

A crate whose CI only ran tests was never gating clippy at all. Each of the
24 crates' workflows now carries a `house-gate` job that installs the house
toolchain (1.101.0) **with** the clippy and rustfmt components, runs clippy
with `-D warnings`, checks formatting, runs the tests and the doctests, and
then tests on the declared MSRV. Three crates publish a lockfile below
MSRV 1.78, so their MSRV job is a real `--locked` build.

### Code changes the gate required

- `pythagorean-hodograph` `src/bern.rs`: a range loop over `self.coeffs`
  rewritten as an iterator.
- `constraint-theory-core` `src/tile.rs` and `src/golden/turn.rs`: the
  same rewrite for the holonomy matrix and the room table.
- `constraint-theory-core` `tests/snap_determinism.rs`: `repeat(v).take(9)`
  rewritten as a range map, because `repeat_n` is Rust 1.82 and this
  crate declares 1.77.
- `constraint-theory-core`'s examples had a redundant `.clone()` on a
  `Copy` type, an unnecessary `i32` cast and an unused import. All three
  were removed.
- `sensitivity-uq`'s own battery pins the manifest's version string; the
  pin was moved to the new version.

No behaviour changed: each crate's tests, doctests and golden files pass
unchanged.

### One dev-dependency tree pinned, on purpose

`constraint-theory-core`'s benchmark dependency (`criterion`) pulls a tree
whose newest versions need edition 2024, which would have dragged the
crate's floor from 1.77 to 1.85. `clap` was pinned to 4.5.41, `rayon` to
1.10.0, `rayon-core` to 1.12.1 and `half` to 2.4.1, so the crate keeps the
MSRV it can actually support and the whole tree builds on 1.77.

### Root's own defects in this wave, disclosed

- The first manifest rewriter **dropped the original `include` and
  `autotests` fields**. `honest-core`'s gate caught it (a dormant
  `fleet_evidence_bridge` test file was auto-discovered and needs a
  `fleet-evidence` feature the crate does not have), and a tarball
  comparison caught the packaging side. Both fixers now carry the
  original `include`, `build`, `autolib`, `autobins`, `autoexamples`,
  `autotests` and `autobenches` fields forward.
- The second fix still missed the **boolean** manifest fields, because
  the field parser only matched quoted strings and arrays. Fixed and
  re-gated.
- The CI-wait helper treated this `gh` version's empty-string
  `conclusion` on an in-progress run as a failure. Fixed before any
  publish.
- **Three of the crates use `master`, not `main`** (`aabb-collision`,
  `spreadsheet-engine`, `plato-demo`). Every restore step addressed
  `origin/main`, so it silently did nothing for them and their manifests
  were left in a half-rewritten state. Root found this by diffing each
  manifest against its base and rebuilt all twenty-four crates in clean
  clones of their own repositories.
- A helper that read the manifest's `[package]` section with a
  look-ahead for the next `[` returned nothing when `[package]` was the
  last section; `plato-demo`'s reported version came back null. Fixed
  and re-measured.
- The MSRV floor search ran the test suite rather than compiling it, so
  `sensitivity-uq` failed on its own version assertion before the
  manifest had been bumped. The floor is now measured by compiling.
- A first publish attempt failed on all twenty-four crates because the
  driver stripped the leading space off the first `git status` line and
  mangled `.github/workflows/ci.yml` into a path that does not exist.
  Nothing was committed, pushed or published in that attempt; the path
  parsing was fixed and the wave re-run.
- The first version of the house-gate CI job **had no checkout step**, so
  it failed with "could not find `Cargo.toml`". Caught by `constraint-
  theory-core`'s CI; fixed before its publish.
- The gate toolchain step did not always install the **clippy and rustfmt
  components**, so a `cargo clippy` step in the same job failed with
  "`cargo-clippy` is not installed for the toolchain '1.101.0'". Caught
  by `splat-lattice`'s CI; every gate step now installs the components.
- The publisher reset the working branch to the remote base before
  committing, which **silently discarded** a patch the same wave had
  already committed on that branch (the working tree looked clean, so the
  crate was published with no change at all). The branch is now built on
  the tree's own base commit and never reset.
- The CI wait read the newest run **on the branch**, so a leftover run from
  an earlier attempt was read as this patch's verdict. It now matches the
  run whose head SHA is the commit that was pushed.
- The lockfile-un-ignore rule matched the line `Cargo.lock` but not
  `/Cargo.lock`, which is how `phi-lattice` spelled it; that crate's CI
  failed with "cannot create the lock file ... because --locked was
  passed". Fixed, and the crate was published with its lock tracked.
- Every crate published in this wave ran its full local gate (tests,
  doctests, fmt, clippy with `-D warnings`) and then its repository's CI
  on the 1.101 gate toolchain **before** the version was uploaded, and
  the published tarball was re-downloaded and checked afterwards.

### The estate's CI after the wave

[measured 2027-01-01, root] All 300 SuperInstance repositories were re-scanned
for their latest workflow run: **258 green, 6 red, 33 with no run at all, 3
still running**. Every crate named in this note is green. The six red
repositories (`SmartCRDT`, `casting-call`, `open-vectors`, `quilt-core-os`,
`quilt-k3s`, `vera`) are outside this line's crates — they carry sibling-lane
or unrelated signatures — so they are reported here rather than silently
folded into this line's record.

### What this wave does not claim

It claims the registry metadata now matches the repositories and the
house rules. It does not re-run any crate's measurement battery, and it
does not change any frozen pre-registration, kill or threshold.

## Reconciliation note 6 (2027-01-01, estate CI sweep)

[measured 2027-01-01, root] This note records a sweep of the estate's **CI
quality**, not of any crate's behaviour. No crate was re-measured, no
pre-registration was touched, and no version was published or republished.
The sweep started from a full re-scan of all 300 SuperInstance
repositories and worked down the failures it found.

### What the scan found

[measured 2027-01-01, root] Two independent scans of the same 300
repositories:

- A run-based scan (latest workflow run per repository): **161 green, 3
  red, 34 with no run at all, 102 still queued or running**.
- A file-based scan (does `.github/workflows/` contain anything): **58
  repositories have no workflow file at all** — 35 Rust, 10 JavaScript,
  5 Python, 4 Ruby, 1 TypeScript, and 3 with no detectable language.

The difference between "no run" and "no workflow file" is the point: a
repository can have runs without having a gate, and it can have a gate
whose file GitHub cannot parse, in which case the run exists and has
**zero jobs**.

### The Rust crates that had no gate at all

[measured 2027-01-01, root] Thirty-two of the thirty-five Rust
repositories without a workflow are single-crate repositories in the
house shape (edition 2021, declared MSRV 1.70–1.77, `unsafe_code =
"forbid"`, both license files). Each was cloned, given the house gate
(tests, doctests, `cargo clippy --all-targets --locked -- -D warnings`
on the 1.101 toolchain, `cargo fmt --all -- --check`, and a test pass on
the declared MSRV), and had the whole gate run locally with the same
toolchain the CI uses before a branch was pushed.

| repository | MSRV | what the gate found |
|---|---|---|
| `act-replay`, `axis-echogram`, `axis-sheet`, `call-card`, `claim-kind`, `consensus-watch`, `devils-seat`, `disagree-keep`, `dual-surprise`, `e-process`, `gsa-void`, `heading-kind`, `key-lines`, `layout-receipt`, `mean-refuse`, `nmea-hdm`, `nmea-rot`, `nmea-rsa`, `nmea-vbw`, `pass-scope`, `scale-sense`, `snap-receipt`, `speed-kind`, `tminus-refine`, `verdict-bind`, `view-axes`, `wire-letter` | 1.70–1.77 | clean; only rustfmt differences, which the same commit fixes |
| `cell-shift`, `error-demand` | 1.77 | `clippy::needless_range_loop` on a fixed-size array; rewritten to iterate the array's elements (behaviour-preserving) |
| `gsv-group` | 1.77 | `clippy::too_many_arguments` on the `sat` test fixture; documented `allow` |
| `fleet-cell` | 1.74 | a test asserted the cell address `box.thor.state`, but the address carries the **host's** box label, so the test could only pass on a machine named `thor`; it now pins the label with `--cell` |
| `kv-tier` | 1.74 | the crate's syscall layer is raw **aarch64** (`svc #0` with `x0..x8`), so it does not compile on x86_64 at all; the gate runs on `ubuntu-24.04-arm` |

[measured 2027-01-01, root] The `Cargo.lock` of each of these crates is
now committed as version 3 — the format the declared MSRV can read —
because the repositories' own `.gitignore` files excluded it.

### The other repositories the sweep reached

- `vera` — a five-crate Rust workspace with **no workflow at all**.
  `vera-core` did not compile: sha2 0.11 returns its digest as
  `Array<u8, U32>`, which has no `LowerHex`, so `format!("{:x}", …)`
  failed. It now uses `hex::encode`, the crate `vera-ledger` already
  depends on. The declared MSRV of 1.85 was also false — sha2 0.11.3
  requires rustc 1.88 — and the floor was measured by compiling the
  workspace's own test suite on each candidate toolchain (1.86 and 1.87
  fail, 1.88 compiles and its test run passes), so the declared MSRV is
  now 1.88. Nothing is published from this workspace: the crates.io
  names `vera` and `vera-core` already belong to another publisher.
- `quilt-k3s` — PR #17 fixed a `chaos-exit-code` output name that made
  the workflow file unparseable; **the same file had a second parse
  error**, this time a `+` string concatenation inside a `${{ }}`
  expression, which the expression parser rejects ("Unexpected symbol:
  '+'"). A workflow file that cannot be parsed produces runs with zero
  jobs, so every push to `main` was recorded as a failure in which
  nothing had run. The message is built with `format()` now.
- `quilt-core-os` — the snap build had three separate causes. The app
  declared `command-chain: [bin/hooks-pre]`, a file that has never
  existed in that repository (never committed, and no commit deletes it
  either), which snapcraft 9.3.0 refuses: *"The command-chain item
  'bin/hooks-pre' defined in app 'quilt-core' does not exist or is not
  executable."* The manifest also pointed its icon at
  `src/assets/quilt-core.svg`, which is not in the repository. And
  `lxc network set` was given `dns.nameservers 8.8.8.8 1.1.1.1` instead
  of `key=value`, which lxc rejects. The jobs that need a model signing
  key, a model assertion per board, and snap-store credentials — none of
  which this repository has — now say so and skip, so a green run means
  "the inputs were there and the thing was built".
- `DMLogn8n` — an archive snapshot whose CI could not run for four
  reasons that had nothing to do with the code: `monitoring.yml` was
  **invalid YAML** (embedded python snippets written at column 0 inside
  a `run: |` block, which ends the block scalar), so GitHub rejected the
  whole workflow; the CodeQL action was pinned at v2, which the runners
  now reject; `setup-node` was told to cache npm against lock files that
  are not in the repository ("Some specified paths were not resolved,
  unable to cache dependencies"); and the test job installed a root
  `requirements.txt` that is not in the tree. The steps that read
  `source_code/` — an empty submodule pointer, so the application
  sources are not in this repository — now say so and skip.
- `Tripartite-LFM` (this repository) — it had **no workflow at all**,
  and it keeps a claim about what is live on crates.io: 126 crates, each
  with a newest version and a full version list. `scripts/check_ledger.py`
  asks crates.io for every crate the ledger names and compares; a
  mismatch is an error that names the crate. The workflow runs that
  check on pushes, on pull requests, and daily.

### What the sweep does not claim

It claims that the gates above are in place and that each of them was
run locally with the same toolchain the CI uses before the branch was
pushed. It does **not** claim that a published crate's measurement
battery was re-run, that any frozen pre-registration, kill or threshold
was touched, or that any of the defects listed here were product bugs —
each one was a gate that could not see the code it was written for.

### Sweep tooling defects, recorded

- `gh pr checks` in this `gh` version has no `--json` flag, so the
  first merge watcher read every pull request as having no checks and
  merged nothing. The watcher now reads `gh pr view --json
  statusCheckRollup`.
- `gh repo clone <repo> -- --depth 1 <dir>` passes the directory to git
  as a git argument, and every clone in the first sweep pass failed. The
  correct form is `gh repo clone <repo> <dir> -- --depth 1`.
- The gate's first CI run failed on the very first crate with *"cannot
  create the lock file … because --locked was passed to prevent this"*:
  those repositories' `.gitignore` files exclude `Cargo.lock`, so the
  lock has to be force-added. Eleven of them also had rustfmt
  differences, which the same commit fixes.
- A poll of the pull-request checks at a four-minute interval is what
  the estate's API budget allows; a faster poll exhausted the hourly
  rate limit mid-sweep, which is why the first watcher had to be
  replaced.
