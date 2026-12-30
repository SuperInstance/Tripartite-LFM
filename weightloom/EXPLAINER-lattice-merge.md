# EXPLAINER — lattice and merge: the shape of the weightloom stack

**Date:** 2026-12-30. **Subject:** how the weightloom crates fit together — what crosses
a crate boundary, in what shape, and what never crosses one at all. This is the
**structural** explainer. The same subject is read as a story in
[EXPLAINER-live-weights.md](EXPLAINER-live-weights.md) and adversarially in
[EXPLAINER-certificates.md](EXPLAINER-certificates.md).

**Evidence labels**, preserved from the sources: [measured] = a number produced by a
command or test suite, recorded in the cited file; [proved: path] = read directly in the
cited file; [design] = a proposal; [inferred] = reasoned, not executed; [unverified] = not
checkable from the cited material. **Paths:** `weightloom/` means
`.research-cache/weightloom/`, `staging/` means `.research-cache/staging/`, `docs/`
the repository root. Every number carries its source file.

## 1. The dataflow

The stack is a chain of small, independently-published crates. Every arrow below carries a
file; every file is pinned by digest; the pinning itself is verified.

```text
  fixture (synthetic Q4_0 blocks)
     |  two editors write concurrently
     v
  weight-journal 0.1.2         tensor-region-merge 0.1.1
  append-only, hash-chained;   3-way over byte regions;
  one lane per actor;           conflicts REPORTED, never
  verify_chain() -> exact index resolved; provenance kept
     | .wj / .wjm (canonical bytes)   | merge-report.json
     +--------------+-----------------+ {applied[], conflicts[],
                    |                 |  provenance, stats}
                    v
          fidelity-cert 0.1.1 -> interval-core 0.1.2
          per-element interval certificate per block
          (checked i128, outward rounding)
                    | certificates.jsonl
                    | {kind, block_digest, scale_bits,
                    |  elements[32]{low,high}, max_bound}
                    v
          verdict-weight 0.1.1 -> verdict-log/run/v1
          14 core keys + one extensions slot
                    | verdict.jsonl
                    v
          manifest-audit-verifier 0.1.1 (MAV1 / MAV2)
          re-hashes every artifact; checks pins, ranges,
          trees, cross-crate edges
                    ^
          weight-audit-kit 0.1.0 <- the only crate that depends
          runs the chain, writes the  on the others (exact pins)
          tree, verifies it in process

  parallel, not in the chain:
    weight-lattice 0.1.1      merges OBSERVATIONS of weight state,
                               not edit descriptions;
    determinism-harness 0.1.1  proves a replay is a replay.
```

Sources: weightloom/crates/weight-audit-kit/README.md, "The pipeline" (the ASCII diagram
this section is drawn from) and "The leaves, and what each one contributes"; the artifact
set and its digests are in weightloom/crates/weight-audit-kit/kit-demo/manifest.mav; the
dependency edges are the `cargo tree` output in weightloom/crates/weight-audit-kit/RESULTS.md.
The two crates drawn beside the chain are not stages of it: `weight-lattice` and
`determinism-harness` have no dependency edge into the audit chain at all.

## 2. The two merges are not the same merge

This is the distinction most easily lost, and both crates state it explicitly. The first
merges **edit descriptions** — who claimed which bytes — over a tensor's byte space, and on
divergence reports a `Conflict` and applies neither side; the second merges **observations of
state** — what each engine thinks the artifact currently is — over tensor ids and per-actor
lanes, joining them field-wise into one convergent view without picking a winner. The merge
is commutative, associative, idempotent and permutation-invariant, with conflict provenance
identical under a lane-order swap; the lattice adds bottom identity and delta discipline,
with invariants I1 digest monotony, I2 counts never shrink, and I3 delta idempotence.

Measured, from each crate's own harness, both of which pin their PRNG seed so the runs
reproduce bit-for-bit. For `tensor-region-merge`: commutativity, associativity and
idempotence each over 10,000 fixed-seed three-lane scenarios with 0 violations; permutation
invariance 10,000, 0 violations; grouping independence 2,000, 0 violations; conflict
provenance identical under a lane-order swap across 880 conflicted scenarios, 0 violations.
For `weight-lattice`: commutativity, associativity, idempotence, bottom identity and delta
discipline each over 5,000 rounds of 5 ops, 0 violations; the cell-level laws over 2,000
rounds, 0 violations.

Sources: weightloom/crates/tensor-region-merge/README.md, "The guarantees";
weightloom/crates/weight-lattice/README.md, "The guarantees" and "Relationship to
`tensor-region-merge`" — "the merge tells you which regions disagree, and the lattice
tells you what two engines agree the artifact looks like once they have exchanged what
they saw"; and the two crates' RESULTS.md tables (falsifiable-MVP and property-gates).
Both are join-semilattices over the **union** of what they are given, which is why equality
is stated at the level of a canonical summary rather than of the call arguments:
`DedupStats::input_edits` differs between `merge(a, b)` and `merge(a, b, c)` because it
describes the call, not the merged state
(weightloom/crates/tensor-region-merge/README.md, "Where strict equality does not hold").

## 3. The type and contract inventory

| Edge | What crosses it, and in what shape |
|---|---|
| `weight-journal` → everything downstream | The record is fixed-size: `seq: u64` (the 0-based append index), `tensor_id: u64` (stable id from `tensor_id_from_name`), `regions: [Region; MAX_REGIONS]` of `{offset: u64, len: u64}` with a `region_count: u8`, `old_digest`/`new_digest: [u8; 32]` (SHA-256 of the old and new bytes of the touched regions), `quant_format: QuantFormat` (F32/F16/Q4_0/Q4_1/Q4_K/Q5_0/Q5_1/Q8_0/Q8_1), `actor: u32`, `ts: u64` (a hybrid-logical-clock word whose join is `max`), `prev_hash: [u8; 32]` (the previous record's hash; genesis is `GENESIS_HASH`), and `kind: Kind` (Write / Restore / Sync). The canonical encoding is magic `WLJN`, version 1, big-endian fixed layout: **one valid byte string per journal**. Merge conflicts carry two kinds, `RegionOverlap` and `LaneDivergence` — the second is where the same `(actor, seq)` position carries different content in the two inputs. |
| `tensor-region-merge` → the merge report | `Edit` is `{offset: u64, len: u64, value_digest: [u8; 32], actor: u32, seq: u64}`; `Base`/`BaseRegion` is the pre-edit state, looked up by **exact** span; `Lane` is one editor's canonical, ordered set of region edits; `AppliedRegion` is a region that merged cleanly, with a count and a provenance list; `Conflict` carries `kind`, `left`, `right`, `left_provenance`, `right_provenance`, `overlap`, `base_at_left`, `base_at_right` and `base_at_overlap`; `ConflictKind` is `SameSpan` (exactly the same span) or `PartialOverlap` (overlapping but different spans); and `Summary` is the order-independent summary plus its canonical byte encoding. |
| `fidelity-cert` → the certificate | Six fields: `kind` (the format of the block), `block_digest` (SHA-256 of the block bytes), `scale_bits` (the block's binary16 scale, as stored), `elements` (32 intervals, one per element: `low`, `high`, and the element index), `max_bound` (the largest certified bound over the block), and `max_bound_hex` (the same bound in hexadecimal, for logs and diffs). The bound is computed with outward rounding in a scaled integer domain whose unit is 2^-32 of the block scale, using the interval arithmetic of `interval-core`. |
| `verdict-weight` → the `verdict-log/run/v1` record | One JSON object with the 14 required core keys, always present, in the published canonical order, plus the single documented `extensions` slot — shown below. The link that carries the evidence is `artifact_digest`: the SHA-256 of the journal head, or `null` when no journal is attached. `Outcome::Accepted` → `status: "pass"`; `Outcome::Rejected(codes)` → `status: "reject"`, `cause: null`, with reason codes in `extensions.verdict_weight.reject_codes`; `Outcome::NoVerdict(why)` → `status: "no_verdict"` with the published cause the reason maps to. A no-verdict is never a rejection. One documented judgement call: the published cause taxonomy has no "the check covered too little" entry, so `WhyNoVerdict::CoverageTooSmall` maps to `resource_limit` — the closest published cause — and the record's diagnostic says which reason it was. |
| `manifest-audit-verifier` → the MAV2 manifest | Line-oriented text, magic `MAV2`; blank lines and `#` comments are ignored. The directives are `manifest <crate>@<version>`, `schema <namespace>/<kind>/v<n>`, `generated_ms <milliseconds>`, `provides <crate>@<version> artifact <path> sha256 <64 hex> schema <id>` (a pinned local artifact), `requires <crate>@<range> artifact <path> [by <consumer>]` (a consumption edge a `provides` record must satisfy), `declares <crate>@<range> artifact <path>` (an edge declared but not pinned locally), `tree <name> root=<relpath> files=<N> sha256=<64 hex>` (a pinned directory and its tree digest), `conforms-to <crate>@<range> artifact <path> [schema <id>]` (the consumer implements the named schema), and `mirrors <crate>@<range> artifact <path> [schema <id>]` (the consumer mirrors the named layout) — the last two being couplings by shape rather than by bytes. The tree digest is defined exactly: sort the files by path relative to the tree root, concatenate `<relpath>\n<sha256hex>\n` for each, take the SHA-256 of that; the fold needs no filesystem. Version ranges read the way Cargo reads them (`^`, `=`, `>=`, `>`, `<=`, `<`, `*`, comma-separated conjunctions); a bare version is a caret requirement. |

Sources for the table: weightloom/crates/weight-journal/src/record.rs and src/merge.rs
(`Record`, `Region`, `QuantFormat`, `Kind`, `ConflictKind`) with that crate's README "What is
in the box"; weightloom/crates/tensor-region-merge/src/edit.rs and src/merge.rs (`Edit`,
`Base`, `Lane`, `AppliedRegion`, `Conflict`, `ConflictKind`, `Summary`) with its README;
weightloom/crates/fidelity-cert/README.md, "The certificate" and "How the bound is computed";
weightloom/crates/verdict-weight/README.md, "The record" and "Verdicts", plus RESULTS.md
discrepancies 1; and staging/ci-clones/manifest-audit-verifier/README.md, "The manifest
format" and "### MAV2", plus that crate's `docs/manifest-format.md`.

The `verdict-log/run/v1` record in full:

```json
{"check":"weight-edit","tool":"verdict-weight","tool_version":"<this crate's version>",
 "started_at":"...","ended_at":"...","exit_code":null,"status":"pass",
 "cause":null,"coverage":{"checked":4096,"total":8192,"unit":"region_bytes"},
 "peak_mem_bytes":null,"diagnostic":"...","artifact":"weight-journal",
 "artifact_digest":"sha256:...","timeline":[...],"extensions":{...}}
```

## 4. What never crosses a boundary

This is the part that makes the stack composable rather than merely connected.

- **No model bytes.** Every crate in the chain moves *descriptions* of bytes, not bytes.
  `tensor-region-merge` "does not read or write GGUF, touch a running engine, or patch
  memory"; it merges edit descriptions over a byte space, and applying the result is the
  caller's job (weightloom/crates/tensor-region-merge/README.md, "What it is not"). The live
  path is a thin read-only hook marked `[design-pending]` (weightloom/crates/weight-audit-kit/
  README.md, "The live-GGUF path").
- **No digests are interpreted.** `tensor-region-merge` "never hashes and never interprets
  a digest; it only compares digests for equality" (same file). `weight-lattice` likewise:
  "Digests are opaque: the crate compares digests, it never hashes and never interprets them"
  (weightloom/crates/weight-lattice/README.md).
- **No signatures, keys or transparency log.** Every crate says so in its own limitations:
  "The digest is integrity, not authorship… It detects a changed block; it says nothing about
  who produced it" (weightloom/crates/fidelity-cert/README.md, Limitations). The same wording
  class appears in weight-journal, verdict-weight, manifest-audit-verifier and
  determinism-harness.
- **No network.** `manifest-audit-verifier` performs no network access, in the library or
  in the binary, and there is deliberately **no `--online` mode**; the registry is a
  pre-fetched snapshot file (staging/ci-clones/manifest-audit-verifier/README.md, "The
  registry snapshot").
- **No clock.** `verdict-weight` "reads no clock, touches no file and opens no socket";
  timestamps are caller-supplied milliseconds (weightloom/crates/verdict-weight/README.md).
  `weight-lattice`'s `HlcWord` never reads a clock; the caller owns the physical clock
  (weightloom/crates/weight-lattice/README.md). `weight-journal` timestamps are
  caller-provided HLC words it neither generates nor checks (same crate, Limitations).
- **No conflict resolution, and no verdict judgement.** `tensor-region-merge` "does not
  resolve conflicts. A conflict is a report, not a decision", and `weight-journal` merge
  reports conflicts and never silently resolves them
  (weightloom/crates/tensor-region-merge/README.md and
  weightloom/crates/weight-journal/README.md). `verdict-weight` "never decides whether an
  edit is acceptable; it records the decision it is given" (same crate, "What it is not").
- **No correctness judgement of artifacts.** `manifest-audit-verifier` "does not judge
  whether an artifact is *correct*, only whether the evidence chain is internally consistent
  and matches the bytes on disk" (staging/ci-clones/manifest-audit-verifier/README.md, "What
  it is not"). An artifact produced incorrectly still verifies.

**Crosses only as files.** The chain moves artifacts on disk — `.wj`, `.wjm`,
`merge-report.json`, `certificates.jsonl`, `verdict.jsonl`, `manifest.mav` — and each is
pinned by SHA-256 in the manifest. The composition crate "consumes six published crates by
their crates.io versions and never forks or modifies them"
(weightloom/crates/weight-audit-kit/README.md, "The stack story"). The dependency edges are
exact pins, not ranges — `=0.1.2`, `=0.1.1` — because the MAV2 manifest names an *exact*
upstream version for every artifact, and a caret requirement would let a patch release
silently change what the manifest claims (same file, "Why the pins are exact"; the pins are
listed in weightloom/crates/weight-audit-kit/Cargo.toml).

## 5. Where the structure is thin

The sources are explicit about the following, and this document does not improve on them.
**The leaves carry no dependency on each other** — only `weight-audit-kit` has dependency
edges, and it has them "in one place, visible in one `Cargo.toml`"
(weightloom/crates/weight-audit-kit/README.md, "Why this crate breaks the zero-dependency
default"). **The composition adds no law of its own**: "The pipeline cannot resolve a conflict
because the merge crate will not resolve one; it cannot claim a fidelity it did not certify
because the certificate is recomputed from the stored bytes; it cannot pass its own manifest,
because the check is the verifier crate's" (same file, "The stack story").

**Base lookup is by exact span, and supersession is whole-region.** A base region that
merely covers an edit's span does not establish a base digest for it, so such an edit is
treated as divergent rather than as a revert; and a later edit that only partially overlaps
an earlier one drops the earlier edit in full, so bytes outside the later edit's span fall
back to base content (weightloom/crates/tensor-region-merge/README.md, Limitations). **The
lattice has no delete**: a tensor absent from one state and present in another joins to
*present*; there is no tombstone, so an observed tensor cannot be un-observed, and tombstone
semantics are deferred past 0.1.0 (weightloom/crates/weight-lattice/README.md, "Limits of
0.1.0"). **Conflict detection is O(n²)** in the number of distinct applied groups (same
crate, Limitations). **The whole composition is proven at fixture level**: no stage has run
against a running model, the tensor is synthetic and the editors are simulated
(weightloom/crates/weight-audit-kit/README.md, "Honest status").

## 6. Where to go next

Narrative reading — the same stack as a story about what can go wrong:
[EXPLAINER-live-weights.md](EXPLAINER-live-weights.md). Adversarial reading — threat model
and kill semantics: [EXPLAINER-certificates.md](EXPLAINER-certificates.md). The shortlist
with each falsifiable MVP and acceptance shape: `weightloom/CRATE-MAP.md`.
