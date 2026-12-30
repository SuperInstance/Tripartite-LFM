# Night-shift research notes (2026-12-29)

Two adjacent overnight research programs, run on one RTX 4050 Laptop (sm_89, WSL2) plus CPU:
ternary/Z3 GPU kernels (**z3-sm89**) and a vector TUTOR judge + perspective-based shared vector
board (**tutor-scout** / V-TUTOR). Canonical working records live under `.research-cache/`
(gitignored working area on this machine): `z3-sm89/STATE.md`, `tutor-scout/STATUS.md`,
`notes/z3-sm89.md` (chronology), and `notes/HANDOFF-2026-12-29.md` (cold-start guide).

| file | what it is |
|---|---|
| [ternary-sm89.md](ternary-sm89.md) | Compact external synthesis of z3-sm89 (snapshot + 2026-12-29 evening additions): proved Boolean-rank-3 algebra, ternary b1 kernel numbers with clock states (opt2 0.7102 ms cold event / 0.703 ms span / 1,433,832 cycles / 87.8 % issue efficiency; warm-boost 0.5371 ms span), clock model (cold 2.055 / warm 2.715 / streaming 2.04 / sustained 2.31 GHz; **24 MiB L2** per cudaDeviceProp, correcting earlier 12 MB), delivery surface (C ABI + Rust FFI + small-M, PCIe ~13.3 GB/s, consensus, persistent mailbox), synthetic layer budget (prefill/decode splits, CUDA-graph decode, pack/transfer dominance), shared-GPU tenancy (co-tenancy ×2, clock drop, host CPU dispatch), persistent dispatcher microVM (9.18–10.40 µs command→ack), killed ideas, open questions, evidence index. |
| [vtutor.md](vtutor.md) | Compact external synthesis of V-TUTOR (snapshot + 2026-12-29 evening additions): the hybrid judge (NLI entailment + cosine + conformal thresholds, pinned 5-pair protocol), headline numbers on template/natural held-out sets and cross-family Seed-2.0-pro (FRR 15.13 % / FAR 7.92 % frozen; 15.41 % / 6.67 % pinned-recal), the kill-switch verdict (hybrid, not standalone embedding regions), negative results (E− augmentation, veto traps, fusion, matched negatives, natural reteach t17, Hamming look), LLM-judge headroom (FRR 0.28–0.56 %, offline/teacher only, t20), surviving machinery (6-unit bundle v0.1 hash 9e115514…6c4e + verifier 12/12 / tamper 14/14 / conformance 20/20, N=10,000 board + embed-on-write, v0.2 demo 32/32, v0.3 demo 36/36), open blockers and evidence index. |
| [methods-and-process.md](methods-and-process.md) | Lab notes: crew/ownership rules, claim labels, GPU lock and clock-state protocol, statistical rules (split-conformal bound, clamp-void rule, beta-Bernoulli monitor, pinned batch protocol), traps catalogued, and environment quick reference. |
| [gln-crates-release.md](gln-crates-release.md) | Stage-3 release record: five gln-crates published to crates.io (claim-surface 0.1.0, lean-trust-scan 0.1.1, verdict-log 0.1.0, lean-export-index 0.1.1, lean-export-shard 0.1.0), baselines, and the readiness-audit fixes (lockfile v3 vs MSRV, packaged-extract test defect, doc corrections). Later patch maxima are in [docs/PUBLICATIONS.md](../../docs/PUBLICATIONS.md) (claim-surface 0.1.2, lean-trust-scan 0.1.2, verdict-log 0.1.1). |
| [csfl-sync-release.md](csfl-sync-release.md) | csfl-sync 0.1.0 -> 0.1.2 and deadband-link 0.1.1 release arc + outside-fix batch: DegreePolicy (Heuristic default / Uniform opt-in, d>=1 clamp), O1-O3 closed, PROTOCOL_VERSION 2 unchanged, 79 tests; rational-rotations 0.1.1 published; outside-builder loop state; research lanes alongside. |
| [outside-fix-loop.md](outside-fix-loop.md) | Closed-loop outside-builder method and results: 6 builder projects, the retest rule (no finding closed without the retest; builder projects are permanent consumer fixtures), ob-05/ob-06 27 findings triaged (10 fix-now / 11 fix-later / 5 by-design / 1 kill), 6 fix-now packages + MET bundle published, per-builder retest scores (ob-01/03/04/05/06), additive-only limits, builder misreports flagged in TRIAGE §4, residual open work. |
| [breakthroughs.md](breakthroughs.md) | Merged expert-panel synthesis (wide copy of `breakthroughs/BREAKTHROUGHS-MERGED.md`): breakthrough compression, GPU spasim/gridclaw/PLATO probes, UNO Q limited-hardware track, claim audit; labels and provenance pointers. |
| [gridclaw.md](gridclaw.md) | gridclaw (0.2.0) research digest: pure-Rust zero-dep cell-grid command engine, 48-byte `Command`, bounded SPSC ring, LWW CRDT state, `SpreadsheetBridge`, catalog/lab evidence. |
| [gln-crates-ideation.md](gln-crates-ideation.md) | gln-crates second-wave ideation merge: crates.io gap-check of Seed-2.0-pro + Hy4 long-think transcripts, 65 free candidate names, top picks `no-exec-assert`/`cold-artifact-query`/`coverage-unit`, overclaims caught. |
| [gln-crates-seeds.md](gln-crates-seeds.md) | gln-crates seed bank (SuperInstance x Langlands / AI-proof simulation): unverified hypotheses for research beyond the current lanes. |
| [gln-crates-stage2.md](gln-crates-stage2.md) | gln-crates Stage-2 merge: ranked first crates to build from the independent Pro and M4 syntheses. |
| [../weightloom/LIVE-WEIGHTS.md](../weightloom/LIVE-WEIGHTS.md) | weightloom lane brief: the Aero-by-AI live-weights tooling class (AGPL, 2026-12), what the spreadsheet moment is missing (merge semantics, provenance-as-data, constraint pre-commit, exactness certificates), our clean-room position and honest unverified list. |
| [camel-fuzz-bug.md](camel-fuzz-bug.md) | The full arc of the differential-fuzz-discovered verifier bug: 50k adversarial pairs vs an independent Python oracle, the non-simple-stock convex fast-path soundness hole, the one-line fix and its pre-registered verification (repros 5/5 flipped, 0-disagreement re-sweep, controls unchanged), released as camel/camel-cam-core 0.1.2. |

**Status:** evening results are now reflected in the syntheses: z3-sm89 — synth-layer-bench
(bounded synthetic layer budget, 24 MiB L2 finding), tenancy-bench (cross-GPU co-tenancy ×2,
clock drop, host-load dispatch effects), persistent-dispatch microVM (small-M command→ack
9.18–10.40 µs warm). V-TUTOR — t17 natural reteach, t18 cross-family Seed-2.0-pro held-out (no
family gap; natural FAR ~7.9 % reproduces), t19 6-unit bundle, t20 LLM-judge headroom (NLI
capacity gap, offline/teacher only), t21 v0.3 6-unit capstone demo (36/36 checks). **In flight /
not in this snapshot:** z3-sm89 synth-attn-bench (attention extension) and tutor-scout t22
slot/role gate + t23 teacher-student probe (no RESULTS.md landed). The syntheses here are
snapshots — when in doubt, `STATE.md` / `STATUS.md` win.

## CLAY-NS program opened (2026-12-30): OpenAI Sept-2026 forced-NS blowup paper banked (openai-ns.pdf) + root notes (NOTES-ROOT.md); team lanes: grok1 deconstruction, grok2 estate+frontier assets, qwen4-max multi-paradigm program. NavierStokes flagship name verified free; Navier-Stokes taken 2026-12-27 by unrelated wgpu sim.

## Millennium-family program extension (11:20): four pasted strategy files banked at clay-ns/food/
(open-problems map, estate landscape + DEC gap, five foundational tools, wave execution plan).
Crates.io names verified FREE today: HadwigerNelson, Hadwiger-Nelson, Sheaf-Theoretic,
Collatz-solver, Dynamical, Ramsey-Numbers (crates.io normalizes case; hyphen variants are distinct).
Team: qwen1 NS program, grok1 OpenAI deconstruction, grok2 estate+frontier assets, qwen2 families critique.
ROOT stance for synthesis: (a) the food map cites repos that may not exist (sheaf-cohomology, cudaclaw,
cfd-rs, triple-snap, penrose-ks, smartCRDT, superinstance-hdc-core) - lanes must correct against gh-api
reality; (b) contracts-first wave plan (trait engine) collides with our zero-dep-leaf law - minimal
migration-safe variant only; (c) repos are created when the first artifact builds, never as placeholders.

## Certified-Design vision seeded (12:40): reverse-engineering Claude 3D Builds (Dec-21-2026 beta; Partdown text format, opaque B-rep kernel, disclaimer physics) into an OPEN, agent-agnostic, CERTIFIED-BY-CONSTRUCTION analog built on the existing fleet (camel-exact/PH curves/rational-rotations geometry, pose-band tolerance machinery as part-bands, camel CAM verifiers, synoptics lenses for design/CAM/inspection differentials, MAV2 provenance, VERIFY.md contract). Seed: .research-cache/vision/certified-design/VISION-SEED.md; deep ideation lanes queued.

User evidence addendum (HN thread + teardown, 2026-12-30): iteration-cost pain, tolerance-regression vs the cadquery flow, safety-critical ME wanting design history, adoption-as-diffusion (two independent voices), and a neighbor already moving (CompileCAD typed-geometry direction) - all appended to VISION-SEED.md as the M4 vision-round evidence base.

Relative-precision 3D-representation ideation seeded (.research-cache/vision/relprec-3d/IDEATION-SEED.md): user intuitions on spline-vs-polygon economy, negative-space-driven snap placement, relative precision; blind M4 + qwen4-max lanes queued at next slots.

## Compounding upgrade plan registered (12:56): evidence-graph (queryable claim corpus), kill-library (falsified register), transfer-engine (systematized cross-domain blind lenses), night-reverify (continuous trust telemetry via our own cert shape), public-surface (MCP + timely audit writeup + demos). These five turn the fleet from parallel lanes into a knowledge organism; dispatch order: evidence-graph schema -> kill-library ingest (same schema) -> night-reverify -> transfer waves -> public surfaces as artifacts mature.

Relprec lens A (M4) landed - it attacked the seed with OUR OWN data and found two live defects: root-lattices CVP "certificates" are f64+1e-9 (ob-05 measured a false contains on D4 - fix-or-reword task registered P1) and packing!=covering (3D covering-optimal is BCC/A3*, unshipped; FCC costs 1.43x more points); lattice-vs-grid 3D gain measured at only 0.257 dB; Farouki s-t-inversion impossibility caps exact-at-any-parameter claims (we bracket, never close); origin-relative 3x refuted by our aperiodic-kernel C8 audit once origin bytes charged. Central verdict: relative precision converts accuracy into VACUITY-vs-REFUSAL regime choice - seed must assign regimes per target (synthesis task queued for after blind lens B, now running).

Algebraic-AI program opened (13:20): user pasted 4 files (post-neural table, RTX-4050 SWAR/tensor-core porting, self-refining situation-agnostic kernel, lazy dual-space inverse pull) banked at .research-cache/algebraic-ai/src-*.md; blind high-level pair dispatched: M4 falsification lens (claims vs our measured corpus incl. aperiodic-kernel C8 lesson + root-lattices today), qwen4-max build program (bitplane-ternary parity spike vs ternary-engine-q32 goldens, pull-query honest scaling, rule-core-as-data + conformance corpus, parity-fit CSP, hybrid prototype w/ drift-free replay claims). Root synthesizes both; positioning line guarded: parametric exact pattern universes + verified state continuity, not learned priors.

PLE seed written (.research-cache/algebraic-ai/PLE-SEED.md): per-layer embeddings re-read as coordinate charts over DEPTH; 5 fleet mappings (per-generation local windows in the algebraic engine, per-lens views in synoptics, per-block-scale=bound precedent, PLE tables as region-merge/journal targets, exception-slice storage via bands - geometric-space compute saving = locality replacing global dense ops). Literature anchored today (arXiv 2612.13575 per-layer n-grams, Memory Grafting 2605.20948, RecurrentGPT 2608.15062, PMLR Layer-by-Layer). Lens queued to build ON the algebraic pair surviving core.

te-workspace architecture banked (src-te-workspace.md): abi/core/simd/cuda/wgpu/runtime + EngineBackend + shadow-oracle. Review lane queued (te-workspace-review) after M4 audit + bitplane parity results; pre-flagged corrections: FNV128 receipts are deterministic NOT cryptographic; te-core=our published q32 crate (extend, never fork); i128-ban vs our exact-heritage needs check; shadow-oracle upgrades to full-CI-replay per our conformance law.

Algebraic-AI blind pair COMPLETE (audit + program both landed, zero coordination). Verdict: 3 claims survive (integer GPU bit-reproducibility; exact Z[lambda] with COMPUTABLE depth bound g_max=floor(((B-1)ln2+ln sqrt5)/ln lambda); phason gamma refinement as fixed-dim LP), 4 need restatement (incl O(1): memory YES time Theta(g^2) - 1.5e7x at g=10k; boundary detection 0% for s>=0.7 mandates refusal bands; self-refining loop contradicts frozen-threshold law as designed - guardrail section fixes it). te-workspace + inverse-pull specs banked as src-*.md; P0.2 inverse-pull build dispatched (regime-table artifact testing M4s [inferred] g<=22 bound; checked-arithmetic rebuild of wrapping reference code). P0.1 bitplane running; PLE + te-review queued behind.
