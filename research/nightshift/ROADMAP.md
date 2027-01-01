# ROADMAP — Tripartite-LFM Nightshift

Forward plan, written 2027-01-01 ~01:21 UTC. User emphasis: **refine high-value repos toward production**, preserve ideas, publish as ready. See ONBOARDING.md for how-to, ORCHESTRATION.md for running state.

## Phase 1 — Publish wave landing (IN FLIGHT)
24 new crates queued through patient publishers (v2–v12). 13 live at writing; the rest land as sibling agents release the account-wide 1/10-min new-crate slots. ON FULL LANDING:
1. `bash /home/proart/tmp/verify-wave.sh` → confirm LIVE + CI-GREEN for all 24.
2. Fix any red CI (clippy-1.101 drift → behavior-preserving iterator rewrite + patch republish).
3. **Consolidated ledger pass**: add rows+prose for all new crates not yet ledgered + inverse-pull 0.1.1 update (claim-sufficiency/proof/float already ledgered). Update counts.
4. Update MILESTONE-REPOS-INDEX.md + ORCHESTRATION.md.
Manifest: /home/proart/tmp/publish-wave-manifest.md.

## Phase 2 — Refinement wave (IN FLIGHT): mature high-value repos
Much of the estate is bounded prototypes. Refine toward production (additive/backward-compatible, blast-radius-aware, pre-registered kills, patch=bugfix/minor=additive). In flight:
- **interval-core 0.1.4** (grok2): fix exp-bounds correctness defect (ref_exp_bounds returns None; i128 overflow) → exact outward enclosure; honest RESULTS. Unblocks the verified-meshing frontier lane.
- **honest-core 0.1.3** (grok6): additive partially-admitted verdict (budget-meter DISCOVERY gap); blast-radius re-gate of consumers.
- **forget-cert 0.2.0** (grok9): stage-2 real ChaCha20-Poly1305 AEAD (RFC 8439 vectors) replacing toy XOR; honest threat model (KMS/replica/disk still scoped).
- **relay-receipt 0.2.0** (grok3): stage-2 persistence/decode + anchored replay + signatures + witness cross-checking.
- **production-readiness-audit** (subagent): ranks the rest by value×gap → next refinement backlog (receipt-ledger, determinism-cert, dyadic-exact, camel family, first-life/recognition, weight-journal, continuity/policy/constraint/budget, etc.).
Root gates + publishes refinements as patch/minor versions (existing-crate 1/min limit, no sibling contention).

## Phase 3 — Frontier synergy builds (QUEUED ideas)
From frontier-synthesis.md (9 research lanes complete). Front-runners not yet built:
- **origami-deviation-cert** (M, new estate territory): exact-deviation cert for lattice DNA-origami blueprints; UC3B 120-design corpus; composes dna-snap+interval-core+bvh-canon pattern.
- **scitt-lineage-receipt** (M): weight-journal lineage as SCITT Transparent Statement (RFC 9943/9942/10103); re-derived semantic verdicts (differentiate from existing scitt crates).
- **gcode-diff** (M): re-derivable G-code diff (Icam Post V27 / Separation-Logic paper); camel-codec+continued-fractions+camel-exact.
- **audio deterministic-render/MIDI cert** (S/M): CPU-reference render certificate; pose-band+dyadic-exact+deterministic-transcendental.
- Long tail: step-canon, delaunay-band, nuconf-snap, valence-grade-gate, md-replay-cert, lj-cluster-verifier, model-card-cert, dataset-lineage-cert, checkpoint-witness, retention-tombstone-cert, owner-authority-cert, art12-record-cert, consent-scope-cert, blowup-cert-receipt (blocked: BlowupZoo unreleased), kepler-trust-receipt, odddot-dot-cert.
Already built this wave: speedplan-cert, p3109-format-cert, training-order-cert, certain-memory-cert, proof-statement-cert, mx-block-exact, megatheorem-receipt, erasure-class-cert, hermes-gap-matrix, hermes-invariant-audit, scp-handoff, tapscript-resonance, fabric-mcp-core, missing-heartbeat, folding-claim-a, drift-harness.

## Phase 4 — GPU experiments
`breakthroughs/rnd/gpu-mma-roofline/fire.sh` + RUNBOOK.md staged (E1–E4: cuInit, INT8 MMA vs CPU oracle, float order-sensitivity). Fire on the RTX 4050 when ready. E5 contact-sheet verdict needs human eyes. UNO Q lane on the OTHER machine (thor-agent).

## Phase 5 — Windows cleanup completion + disk
- grok5 archive-first purge freed ~4.83 GiB this pass; 441 top-level files preserved conservatively (regenerables among them can still go).
- idea-archive is the canonical idea preservation (private, scrubbed).
- **vhdx compact (~200G reclaim) needs USER** (`wsl --shutdown` + diskpart from Windows).
- Credential files: user judgment (listed, not deleted).

## Phase 6 — Documentation maturity
- MILESTONE-REPOS-INDEX.md: add ~24 new repos.
- THE-EXACT-SUBSTRATE-THESIS.md + frontier surveys: integrate the new artifacts.
- Per-crate README/RESULTS honesty sweep (two-number law, consumer-vacuity).

## Cross-cutting hardening (lifts many crates)
- Fuzzing harnesses for parsers/verifiers (bvh-canon, camel-codec, relay-receipt decode, forget-cert).
- no_std/alloc CI legs (thumbv7em/v8m) for the exact-substrate leaves.
- Performance benchmarks (bitplane SWAR, dyadic-exact GEMM, interval-core) — measured, with denominators.
- Doc sweep: README outsider voice + compiling doctests estate-wide.

## Production-readiness maturity model
prototype (bounded, honest limits) → hardened (fuzz/edge/no_std/perf) → production (real crypto/KMS where claimed, stable API, consumer-vacuity resolved, docs complete). Track each high-value crate's stage in the audit; refine the highest value×gap first. Negatives and honest scope limits are deliverables at every stage — never overclaim to look 'production'.
