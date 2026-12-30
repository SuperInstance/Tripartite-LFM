# EXPLAINER — certificates: the threat model and the kill semantics

**Date:** 2026-12-30. **Subject:** what each layer of the weightloom stack is tested
against, what each layer refuses to claim, and the pre-registered thresholds that decide
when a claim dies. This is the **adversarial** explainer. The same subject is read as a
story in [EXPLAINER-live-weights.md](EXPLAINER-live-weights.md) and structurally in
[EXPLAINER-lattice-merge.md](EXPLAINER-lattice-merge.md).

**Evidence labels**, preserved from the sources: [measured] = a number produced by a
command or test suite, recorded in the cited file; [proved: path] = read directly in the
cited file; [design] = a proposal; [inferred] = reasoned, not executed; [unverified] = not
checkable from the cited material. **Paths:** `weightloom/` means `.research-cache/weightloom/`,
`staging/` means `.research-cache/staging/`, `camel/` means `.research-cache/camel/`, `docs/`
the repository root. Every number carries its source file.

## 1. The shape of the argument

Every crate in this stack states its claim as a **falsifiable** sentence with a metric and
a threshold, and every threshold has a stated consequence: the test suite fails otherwise.
That is the whole adversarial discipline, and it is stated in the crates' own claim
paragraphs (weightloom/crates/*/README.md, first paragraph of each).

The threat model is therefore not a list of hypothetical attackers. It is: *for each layer,
what class of fault is detected, by what instrument, and what is explicitly out of scope.*

## 2. The threat model, layer by layer

**`weight-journal` 0.1.2 — the tamper.** Threat: someone changes a byte of the recorded
evidence. Instrument: a hash chain, where every record carries the previous record's hash
and `verify_chain()` fails at the **exact record index**. Measured: **18,413 of 18,413**
single-byte mutations caught on a 64-record fixture (100%) — an exhaustive sweep, every byte
XOR 0x01 — and **1,000 of 1,000** randomized mutations caught on a 1,000-record fixture
(287,045 bytes), with 0 merge-law violations over 600 random
commutativity/associativity/idempotence trials (weightloom/crates/weight-journal/README.md:3–8;
weightloom/crates/weight-journal/RESULTS.md, tamper-detection and merge-law tables).
Localization is exact: 64 of 64 probes reported `InvalidRecord{index}`, and 17 of 17
reported `DigestMismatch{index}` (same file). *Out of scope:* integrity, not authenticity
— digests detect a changed byte, not an attacker who can recompute digests, and attestation
must be wrapped externally (same file, honest limits 2). *Honest limit on the measurement
itself:* the exhaustive sweep covers the 64-record fixture fully; the 1,000-record fixture
is **sampled** (1,000 randomized mutations), not swept (same file, honest limits 6).

**`tensor-region-merge` 0.1.1 — the divergent editor.** Threat: two authors write the same
bytes and the merge silently picks one. Instrument: a join-semilattice over the union of
the edits, with conflicts **reported, never resolved**. Commutativity, associativity,
idempotence, permutation invariance and grouping independence each measured over 10,000
fixed-seed three-lane scenarios with **0 violations**; **4,274 of the 10,000** scenarios
produced at least one conflict, so the laws are exercised on the conflict path and not only
the clean one; 18 named golden conflict cases pin the behaviour
(weightloom/crates/tensor-region-merge/RESULTS.md, falsifiable-MVP and conflict-fixtures
tables). *Out of scope:* "A conflict is a report, not a decision"
(weightloom/crates/tensor-region-merge/README.md); base lookup is by **exact span** and
supersession is **whole-region** (same file, Limitations).

**`fidelity-cert` 0.1.1 — the decoder that rounds differently.** Threat: a decoder
reconstructs a value outside the bound the encoder assumed. Instrument: a per-element
interval, computed in exact rational arithmetic, with the decoder's own rounding slack
bounded at half a unit in the last place per arithmetic step. Measured: **0 escapes over
100,000 blocks (3,200,000 elements)** against a ground truth computed independently of the
crate — the harness has its own exact arithmetic, its own binary16/binary32 expansion and
its own block reader — and the certified error of a block never exceeded the format's own
step in any of those blocks, largest observed **1.0045** of the block scale; the threshold
is 0 escapes and 0 blocks over the step, and the test suite fails otherwise
(weightloom/crates/fidelity-cert/README.md:3–8). Tightness is reported honestly:
bound/true-error ratio mean 1.000058131, median 1.000002115, maximum 1.750000000 over the
3,200,000 elements, of which 57,770 had a true error of exactly zero
(weightloom/crates/fidelity-cert/RESULTS.md, tightness tables). The binary16-destination
fixture repeats the check at 10,000 blocks / 320,000 elements with 0 violations. *Out of
scope:* the K-quant super-block formats (`Q4_K`, `Q5_K`, `Q6_K`, `Q8_K`) are not certified
and are planned for 0.2; a certificate is about one block, not a tensor; and the bound
"assumes a correctly-rounded decoder" (weightloom/crates/fidelity-cert/README.md,
Limitations).

**`verdict-weight` 0.1.1 — the verdict that names the wrong bytes.** Threat: a review
decision is attached to an edit it did not judge. Instrument: a field contract — one JSON
object with the 14 required core keys, always present, in the published canonical order,
plus the single documented `extensions` slot, with `artifact_digest` (the SHA-256 of the
journal head) carrying the evidence
(weightloom/crates/verdict-weight/README.md, "The record"). Measured: **43 of 43** tests pass
in debug and release on toolchains 1.70.0, 1.85.0 and 1.99.1, and the 10-record golden JSONL
hashes to `26c9f388efaf5528a61361d281981aa385e0bc8b600ee23b69c773caf1631fa5` in every one of
those runs; the threshold is that the key set, the canonical key order and the golden digest
must all hold exactly (weightloom/crates/verdict-weight/README.md:3–9;
staging/ci-clones/verdict-weight/RESULTS.md). *Out of scope:* it does not run a JSON Schema
implementation — the contract is the published schema, transcribed into the tests with
provenance — and the journal chain is trusted as given; it records which journal the verdict
was taken over, it does not check that journal
(weightloom/crates/verdict-weight/RESULTS.md, honest limits 1 and 2).

**`manifest-audit-verifier` 0.1.1 — the chain that claims more than it holds.** Threat: a
manifest names an artifact whose bytes on disk have changed, or a crate version that does not
exist. Instrument: re-hashing and cross-checking, in five checks — schema and rule validity,
local evidence (does each pinned artifact exist and hash to the declared digest), tree
evidence (does each pinned directory fold to the declared tree digest), registry agreement
(does each pinned version exist, and does each declared range admit a published version),
and cross-crate consistency (is every `requires` edge matched by a `provides` record at a
version inside its range) (staging/ci-clones/manifest-audit-verifier/README.md, "What it
checks"). Measured: 17 named malformed vectors rejected, each with the exact error variant
and the line number it points at (staging/ci-clones/manifest-audit-verifier/RESULTS.md).
*Out of scope:* it does not judge whether an artifact is *correct*, only whether the evidence
chain is internally consistent and matches the bytes on disk; it performs no network access
and there is deliberately no `--online` mode; registry agreement is only as fresh as the
snapshot you supply (same README, "What it is not" and "Limitations").

**`determinism-harness` 0.1.1 — the replay that is not a replay.** Threat: a recorded run
is replayed and does not reproduce, or a log is corrupted and nothing says where. Instrument:
a canonical event log with exactly one valid byte encoding per event sequence, a per-step
state fingerprint, and a first-divergence comparison that reports the **step index** where
two traces parted. Measured: **0 drifts over 180,000 replays** (3 × 20,000 fixed-seed random
logs of 161,000 events each, three replays per log), and **30,000 of 30,000** single-byte
payload mutations localized at the injected step (100.000%, threshold 99.9%), with 0
mis-localized and 0 undetected faults across 6,000 whole-log mutations
(weightloom/crates/determinism-harness/README.md:3–9; docs/PUBLICATIONS.md:51).

*The honest detail that matters:* the whole-log family is not 100% localized, and the crate
says why. A random byte of the encoding lands in a checked field roughly half the time,
because the sequence number and the payload length are 16 of the ~34 bytes of a typical
event: 3,192 of the 6,000 whole-log mutations were rejected at decode and 29 were refused by
the machine, leaving 2,779 localized. Of the 30,000 payload faults, 16,797 were caught as
state divergence and 13,203 as event divergence — the step index is exact either way, but
only the state-caused subset proves the state changed
(weightloom/crates/determinism-harness/RESULTS.md, "How each fault was caught" and honest
limits 5–6). *Out of scope:* it proves equivalence of two replays of one log; it does not
prove your machine is deterministic in the first place, and a fingerprint collision will hide
a divergence (weightloom/crates/determinism-harness/README.md, Limitations).

**`weight-lattice` 0.1.1 — the peer with a different view.** Threat: two engines observe the
same artifact differently, and the merged view depends on who reported first. Instrument: a
product lattice. Commutativity, associativity, idempotence, bottom identity and delta
discipline each over 5,000 rounds of 5 ops with **0 violations**; the cell-level laws over
2,000 rounds, 0 violations; and three invariants — I1 digest monotony, I2 counts never
shrink, I3 delta idempotence — hold across every join. Ten golden fixtures and 12
malformed-decode vectors, 0 failures
(weightloom/crates/weight-lattice/RESULTS.md, property-gates and decode-rejection tables).
*Out of scope:* there is no delete — a tensor absent from one state and present in another
joins to *present*, so an observed tensor cannot be un-observed; digests are opaque and never
hashed or interpreted; actor lanes are owner-written and join by maximum, not by sum
(weightloom/crates/weight-lattice/README.md, "Limits of 0.1.0").

## 3. The kill semantics, stated in advance

The discipline the whole estate runs on is that a threshold is fixed before the measurement
and the failure is reported, not tuned away.

**Each crate's own kill rule**, quoted from its claim paragraph:

| Layer | Threshold, and what happens on failure |
|---|---|
| `weight-journal` 0.1.2 | "detection must be 100% and law violations must be 0; the test suite fails otherwise" |
| `tensor-region-merge` 0.1.1 | 0 law violations over the fixed-seed scenario runs; byte-identical output under both merge orders |
| `fidelity-cert` 0.1.1 | "0 escapes and 0 blocks over the step; the test suite fails otherwise" |
| `verdict-weight` 0.1.1 | "the key set, the canonical key order and the golden digest must all hold exactly; the test suite fails otherwise" |
| `determinism-harness` 0.1.1 | "the drift count must be 0 and the mutation localization rate must be at least 99.9%; the test suite fails otherwise" |
| `weight-audit-kit` 0.1.0 | "0 errors on the clean tree, a non-zero exit on a one-byte tamper, byte-identical reruns" |
| `manifest-audit-verifier` 0.1.1 | Exit 0 when every manifest verified with no errors, 1 when the verification found errors, 2 on a usage or I/O problem |

Sources: the claim paragraph of each crate README (weightloom/crates/*/README.md;
staging/ci-clones/manifest-audit-verifier/README.md, "Quick start"); the
`weight-audit-kit` thresholds are in weightloom/crates/weight-audit-kit/README.md:3–12.

**The end-to-end kill, measured.** One flipped bit in `artifacts/merge-report.json` makes
the same check that was clean fail with **2 errors** — a `DIGEST-MISMATCH` naming the
artifact and a `TREE-DIGEST-MISMATCH` naming the tree node — and the binary exits 1
(weightloom/crates/weight-audit-kit/RESULTS.md, "One-byte tamper"). Two runs of the same
input produce byte-identical artifacts (same file, "Determinism").

**The culture precedent: the fuzz-found camel bug.** In the adjacent camel lane, a
differential fuzzer compared an independent Python oracle against the published
`camel-cam-core` 0.1.1 over **50,000** generated pairs. It surfaced **300** disagreements
(**0.60%** of pairs) collapsing to **5 unique** minimal repros, all in one input class: a
non-simple stock polygon. The root cause was a convexity fast path that returned "contained"
without any crossing test — sound for a simple polygon, unsound for a self-intersecting one
(camel/RESULTS-P3.md §7.1). The fix gated the shortcut on stock simplicity, failed closed,
and the re-sweep found **0 disagreements** on the 5,000-pair window that had held all 30 old
disagreements, against 30 in the old binary; the five repros went from **5 differences** to
**0** (camel/RESULTS-P3-FIX.md §3, §6.1, §6.2). The crate moved 0.1.1 → 0.1.2 and the
changelog records it (camel/crates/camel-cam-core/CHANGELOG.md). **The honest limit is
recorded too:** the 50,000-pair sweep was *not* re-run after the fix; the re-sweep was 5,000
pairs over the same seed range, plus two independent controls
(camel/RESULTS-P3-FIX.md §9).

**The discipline precedent: P7's FAIL-as-measured.** In the same camel lane, the D1
evaluation harness freezes a held-out set that "is never inspected for tuning P1/P2, never
edited, never regenerated in place", and carries a **pre-registered threshold table, never
edited after the fact** (camel/EVAL.md §1, §5). The verdict it produced was **fail**: "12 of
14 pre-registered gates passed; 2 failed", with the two failing thresholds reported verbatim
— the T3 median and p99 verify-time gates (camel/results/REPORT.md §1–§3). The same posture
appears in the codec lane, where one acceptance criterion failed and is "reported, not tuned
away" (camel/RESULTS-P4.md §3).

## 4. What the adversarial reading does not establish

**No layer authenticates.** Digests detect changed bytes; none of these crates signs
anything, and each says so (weightloom/crates/fidelity-cert/README.md, Limitations; and the
same wording class elsewhere). **The composition has never run against a live engine** — the
tensor is synthetic and the editors are simulated
(weightloom/crates/weight-audit-kit/README.md, "Honest status"). **The K-quant formats are
uncertified** (weightloom/crates/fidelity-cert/README.md, Limitations). **No layer is under
attack from an adversary who can recompute digests, or who controls the manifest generator**
— the threat model above is a fault-detection model, not a security model, and the crates do
not claim otherwise. **The corpus behind the gap analysis is one author deep** — 17
repositories, one owner, and the deepest file never read (weightloom/RE-LIVE-WEIGHTS.md §7).
Every threshold in this document is a threshold on *this workspace's* test suite, on the
toolchains named in the cited RESULTS.md files.

## 5. Where to go next

Narrative reading — the same stack as a story about what can go wrong:
[EXPLAINER-live-weights.md](EXPLAINER-live-weights.md). Structural reading — the ASCII
dataflow and the type/contract inventory:
[EXPLAINER-lattice-merge.md](EXPLAINER-lattice-merge.md). The shortlist with each falsifiable
MVP and acceptance shape: `weightloom/CRATE-MAP.md`.
