# MILESTONE REPOS — documentation index (2026-12-31)

The documentation hub for the first-life milestone cluster of the
[Reproducible Civilization flagship](FLAGSHIP-REPRODUCIBLE-CIVILIZATION.md). Each repo
below is an organ of the flagship; this index maps what it is, its verdict, how a
stranger verifies it, and how it connects to the others. Evidence labels preserved;
nothing here is a consciousness claim.

## The flagship in one line

Grow a small society of developing integer minds whose whole life is a byte-exact,
content-addressed, honest-by-construction receipt chain a stranger can replay on their
own hardware and verify without trusting the author. The first milestone is **one
verifiable life**. The make-or-break frontier is **cross-model voice recognition**.

## The cluster map

| Repo / artifact | What it is | Status | Verdict |
|---|---|---|---|
| **first-life** (crates.io 0.1.1, [GitHub](https://github.com/SuperInstance/first-life)) | One verifiable life: a dianoia mind develops in a niche, every session a receipt on a hash chain; recognition vs frozen control; byte-exact replay. | published | K1–K4 HOLD; VoiceRecognized; cross-process chain byte-identical |
| **dianoia-rooms-bridge** (prototype) | The recognition thesis tested with developing minds: concept-table overlap across seeds in a shared niche. | prototype, run once | NOT-SUPPORTED at n=16 (K1 10/16=0.625 vs ≤0.60 bar); concept Jaccard 0.404/0.725 real signal; frozen-LLM position bias does not reproduce |
| **niche-lineage** (prototype) | The v2 N3/N4 spine: niche as receipt-chain context, recognition density as a fold, sedimentation gated by policy-chain. | built, gated | kill holds: 1 seed no sediment, 5 seeds/3 niches sediment; 14/14 tests; lineage queryable in one fold |
| **recognition-cert** (crates.io 0.1.1, [GitHub](https://github.com/SuperInstance/recognition-cert)) | Claim-classed recognition certificate (VoiceRecognized / GenericPreference / InsufficientEvidence); re-derives from two plantings + a frozen control that must stay at 0 concepts; N6 scoped out. | published | 24/24 tests; VoiceRecognized; control fires; N6 over-claim refused |
| **integer-island-cert** (crates.io 0.1.0, [GitHub](https://github.com/SuperInstance/integer-island-cert)) | Device-anchored determinism receipt: INT8 MMA bit-identical class, float control order-sensitive; packages the GPU E3/E4 result. | published | 27/27 tests; integer bit-identical, float control FAILS to bounded-agreement |
| **life-replay-cert** (crates.io 0.1.1, [GitHub](https://github.com/SuperInstance/life-replay-cert)) | Whole-life cross-device certificate: re-derives the first-life bandit chain on the CPU, certifies the GPU's 100 launches reproduced it byte-exact (root a07e1d71, 2445 bytes, 20/20 receipts); the frozen eval stays CPU-only. | published | 18/18 tests; bit-identical; 0/100 divergent; eval over-claim refused |
| **estate honesty oracle** (grok2 prototype) | Continuous vacuity/overclaim conformance over quilt-atlas: D1–D5 lint + two-number companion, append-only ledger, fails closed. | bounded slice | kill holds on fixtures: scaffolding flagged 5/5, e-process Clean 1/1, vacuous-headline D1 |
| **perspect-gated recognition** (grok3 probe) | Does legibility grading defeat the rooms position bias? Grade encodings with perspect, then run the favorite act. | probe | honest negative: every arm still picked slot 2 (10/10); legibility alone does not defeat position bias |
| **rooms** (v1, [GitHub](https://github.com/SuperInstance/rooms), commit faae5273) | Single-process addressed-judgment runtime (M0–M5); v2 planning documented (4-iteration dialogue + niche reframe, N0–N6). | GitHub-only publish (PyPI name collision) | 16 pytest green; live 10-seed sibling experiment vs gemma2:2b honest negative: 10/20 self vs 10/20 sibling, 20/20 second-slot position bias, reasons not voice-referential |

## The organs it composes (published, gated)

- **dianoia** 0.2.0 — the developing integer mind (earned log-odds weights, discovered
  concepts, closed reason grammar, identity digest = understanding). MSRV 1.77.
- **receipt-ledger** 0.1.0 — the hash chain (RCPT1 receipts, push/root/anchor/verify/replay_checked).
- **honest-core** 0.1.2 — Digest, closed Verdict vocabulary, canonical rows.
- **witness-receipt** 0.1.0 / **origin-receipt** 0.1.0 / **relay-receipt** 0.1.1 — recognition,
  anti-confabulation, provenance.
- **policy-chain** 0.1.0 / **budget-meter** 0.1.0 — sequence governance + metering (sedimentation gate).
- **polyglot-conformance** 0.1.1 — cross-substrate byte-exact identity.
- **constraint-vacuity-lint** 0.1.0 — D1–D5 vacuity detection (the immune system).
- **receipt-explorer** 0.1.0 — the Atelier (forensic time-travel inspection).
- **determinism-cert** / **spasim-gpu** / **perspect** (sibling lanes) — claim-classed device
  consistency, digest-defined simulation, legibility grading.

## The stranger's end-to-end verification path

1. **One life.** Clone first-life, `cargo test` (8), `cargo run --bin first-life`. Check the
   chain root `a07e1d71…`, reward −142→230, 19 concepts, VoiceRecognized. Run twice, `cmp`
   the chains: IDENTICAL. See first-life `docs/VERIFY.md`.
2. **The spine.** In niche-lineage, confirm 1 seed does not sediment and 5 seeds in 3
   niches do; trace a lineage from adapter back to archive shelf in one fold.
3. **The immune system.** Run the honesty oracle fixtures: the 5 metric-scaffolding crates
   are flagged, a clean crate passes.
4. **The frontier (open).** Cross-model voice: plant a voice recognized in model A's niche
   into model B; ask a third sample to recognize. Not yet run; either result is fundamental.

## The measured anchors (this session)

- **GPU E3 integer island HOLDS** (RTX 4050): INT8 MMA == CPU oracle byte-for-byte
  (`8d131e91…`), reduction == oracle (`ffdb763b`), 100 launches 0 divergence. E4 float
  control fires (order-sensitive, lossy). E1/E2 roofline kills fire (not compute-roofed:
  int plateau/roof 0.171, float 0.254). See GPU-ROOFLINE-DETERMINISM-VERDICT.md.
- **first-life**: chain root `a07e1d71…`, 20 receipts, 2445 bytes, sha `6fe4c339…`;
  identity `a0d182b1…`→`41a07f86…`; 1240/1280 concept-referential steps.
- **bridge**: concept Jaccard A-B 0.404, B-C 0.725; DEV 41/39/30 concepts vs FROZEN 0;
  rows digest `aca3f220…` reproducible; 0/144 commitment verify failures.

## Honest limits (cluster-wide)

- Cross-process replay is [measured]; **cross-hardware replay is now [measured]** (grok3
  DIANOIA-GPU-KERNEL): the first-life bandit mind replayed on the RTX 4050 via a sequential
  integer GPU kernel — 100 launches, 0/100 divergent, chain root a07e1d71… + SHA 6fe4c339…
  + 2445 bytes byte-identical to the CPU crate (cmp), GPU-vs-oracle 6/6, C-oracle-vs-Rust 4/4
  + 20/20 session traces. The kernel is a GPU execution of the mind (1 block/1 thread), not
  a parallel speedup; no throughput claim. The life is the same life on CPU and GPU.
- The bridge verdict is NOT-SUPPORTED at n=16 (pre-registered, not re-run); the next step
  is a niche-scoped referentiality measure + n≥64 + writing-distinctness gate + symmetric
  frozen-author arm.
- The perspect probe is a negative: legibility grading did not defeat the position bias;
  the rooms sibling failure is not only a legibility problem.
- One life, one world, one seed is the trunk standing up — not a society, not the
  cross-model frontier. "Life" and "voice" are operational, not consciousness claims.

## Source notes

- [FLAGSHIP-REPRODUCIBLE-CIVILIZATION.md](FLAGSHIP-REPRODUCIBLE-CIVILIZATION.md) — the vision.
- [ESTATE-SCOUT-SYNERGY-IDEATION.md](ESTATE-SCOUT-SYNERGY-IDEATION.md) — the scout + 6 ideas.
- [DIANOIA-ROOMS-BRIDGE.md](DIANOIA-ROOMS-BRIDGE.md) — the bridge design + run.
- [ROOMS-V2-PLANNING.md](ROOMS-V2-PLANNING.md) — the niche reframe (iteration 4).
- [ROOMS-SIBLING-VERDICT.md](ROOMS-SIBLING-VERDICT.md) — the frozen-LLM negative.
- [GPU-ROOFLINE-DETERMINISM-VERDICT.md](GPU-ROOFLINE-DETERMINISM-VERDICT.md) — the island result.
- [GROK-METRIC-SCAFFOLDING-AND-FRONTIER.md](GROK-METRIC-SCAFFOLDING-AND-FRONTIER.md) — the audit findings.
