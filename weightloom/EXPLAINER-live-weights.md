# EXPLAINER — live weights: what a team actually gets for its evidence

**Date:** 2026-12-30. **Subject:** editing the weights of a running inference engine, and
the layers that make such an edit reviewable. This is the **narrative** explainer: one
scenario end to end. The same subject is read structurally in
[EXPLAINER-lattice-merge.md](EXPLAINER-lattice-merge.md) and adversarially in
[EXPLAINER-certificates.md](EXPLAINER-certificates.md).

**Evidence labels**, preserved from the sources: [measured] = a number produced by a command
or test suite, recorded in the cited file; [proved: path] = read directly in the cited file;
[design] = a proposal; [inferred] = reasoned, not executed; [unverified] = not checkable from the
cited material. **Paths:** `weightloom/` means `.research-cache/weightloom/`, `staging/` means
`.research-cache/staging/`, `docs/` the repository root. Every number carries its source file.

## 1. The scene

An inference engine is already running and holding a quantized model. The team wants to
change one tensor without reloading it. That is now possible: the reference tool attaches
from **outside** the engine, locates tensor regions by matching `/proc/<pid>/maps` block
starts against GGUF tensor offsets (accepted only when beginning, middle and end agree),
then writes through `/proc/<pid>/mem` after decode → edit → re-encode **in the tensor's own
storage format**. The next token the engine computes already uses the edit
(weightloom/RE-LIVE-WEIGHTS.md §1, steps 3–4). On the reference configuration the editor
reaches 648 of 882 tensors, about 34.4 GB (same file, §2.1 row 1).

The edit works, which is exactly what makes the next six failure modes matter: the write is
immediate, and immediacy is not evidence. One caveat applies throughout — the reference
tooling is a single-author corpus (17 repositories, one owner) whose deepest part was never
read, the panel server being the file whose absence leaves the largest gaps in persistence,
concurrency and privilege (same file, §7). The mechanics below are well evidenced; the
market is not evidenced at all, and the crates say so themselves ("Demand: 0 known users",
weightloom/crates/weight-journal/RESULTS.md §7).

## 2. What can go wrong

### 2.1 The write lands in the wrong place

A `/proc/<pid>/mem` request must start on a 4 KB page boundary. A request beginning off the
boundary that crosses the end of a video-memory block is copied in a straight run past that
end, so its tail lands in the **next** tensor and the intended target keeps its old bytes.
Measured on the reference implementation: **219 of 17,324** off-boundary reads returned wrong
bytes, and **146 of 146** off-boundary writes damaged the predicted neighbour. Cutting every
request at the boundary gave **17,324** right reads, **657** writes confirmed in place, and
**0** monitored tensor starts changed
(weightloom/raw/live-weights/findings/03-vram-write-spill.md §3–§4, §7).

**Which layer catches it: none.** No weightloom crate is a memory writer — they are storage,
merge, certification and verification, and say so ("It does not touch a running engine,
parse GGUF, or integrate with any live editor", weightloom/crates/weight-journal/README.md,
"What this crate is not"). Page-aligned IO was scoped as a separate crate and remains
unbuilt (weightloom/CRATE-MAP.md §3, sequencing item 5). **This failure mode is currently
uncovered**, and saying so is more honest than implying the stack closes it.

### 2.2 The edit is not attributable

The reference tool keeps a write timeline and a `diario.jsonl` log, but the journal it
maintains is a **restore** record: it says how to put the old bytes back, not the operation
that produced the new bytes, and it is bound to a single engine identity that changes on
every reload, so a journal written under an older identity is void
(weightloom/RE-LIVE-WEIGHTS.md §2.1 rows 2–3). There is no signature and no certificate
anywhere in the write path; the owner key authorizes requests without binding a weight state
to an author. The evaluation record and the write record are separate files with **no
linking identifier**, so a verdict can be attached to the wrong edit (same file, §4,
"Provenance").

**Which layer catches it.** `weight-journal` 0.1.2: an append-only, hash-chained journal
where every record names the tensor regions touched, the old and new digests, the storage
quantization format, the actor, an HLC timestamp, and the previous record's hash. Its claim
is falsifiable and measured: **18,413 of 18,413** single-byte mutations caught on a 64-record
fixture (100%), and **1,000 of 1,000** randomized mutations caught on a 1,000-record fixture,
with 0 merge-law violations over 600 random commutativity/associativity/idempotence trials
(weightloom/crates/weight-journal/README.md:3–8). Verification localizes the tamper to the
**exact record index**: 64 of 64 probes reported `InvalidRecord{index}` and 17 of 17 reported
`DigestMismatch{index}` (weightloom/crates/weight-journal/RESULTS.md, tamper-detection
table). What it does **not** give you is authenticity: digests detect a changed byte, not an
attacker who can recompute digests, and there are no signatures, keys or transparency log
(same file, honest limits 2).

### 2.3 The edit cannot be undone semantically

Because the journal stores a restore source rather than the inverse operation, an edit can
only be **overwritten**, not undone. Restore-to-file also restores the file's quantization
rather than the pre-edit live values; the pre-edit live values survive only when the tensor
already differed from the file, in which case they are spilled to a side file — "exactly
where a bug would live" (weightloom/RE-LIVE-WEIGHTS.md §4, "Restore and undo"). **Which layer
catches it:** `weight-journal` records a `Kind` of Write, Restore or Sync per entry and
retains the old digest alongside the new
(weightloom/crates/weight-journal/src/record.rs, `Record`/`Kind`), so restore intent is
explicit in the chain rather than implied by a side file.

### 2.4 The edit is not what you think it is

Quantizing a weight tensor does not just move it; it decides, once and for all, how far the
stored value can be from the value that was written. A write re-encodes the **whole**
quantized block, so values that were not edited can move inside that block, while the
reference UI shows only the requested/stored pair (weightloom/RE-LIVE-WEIGHTS.md §4,
"Quantization and fidelity"). Measured survival of an edit by format: about **99%** in Q8_0,
**71%** in Q5_1 and **31%** in Q4_K — at that strength the rounding noise is larger than the
edit itself in Q5_1 and Q4_K (weightloom/raw/siblings/weight-edits.README.md). The bit budget
does not compose either: removing bits costs **3.1× to 6.1×** the predicted sum of the
individual matrices (weightloom/raw/live-weights/findings/13-where-bits-matter.md §3).

**Which layer catches it.** `fidelity-cert` 0.1.1 turns that displayed number into a
certificate. Its claim is falsifiable and measured: **0 escapes over 100,000 blocks
(3,200,000 elements)** against a ground truth computed independently of the crate, and the
certified error of a block never exceeded the format's own step in any of those blocks
(largest observed: **1.0045** of the block scale); the threshold is 0 escapes and 0 blocks
over the step, and the test suite fails otherwise
(weightloom/crates/fidelity-cert/README.md:3–8). Tightness is reported honestly: bound/true-
error ratio mean 1.000058131, median 1.000002115, maximum 1.750000000 over the 3,200,000
elements, of which 57,770 had a true error of exactly zero
(weightloom/crates/fidelity-cert/RESULTS.md, tightness table). Two limits travel with it: the
K-quant super-block formats (`Q4_K`, `Q5_K`, `Q6_K`, `Q8_K`) are **not** covered and are
planned for 0.2, and a certificate is about one block, so a tensor is a stream of blocks each
certified separately (weightloom/crates/fidelity-cert/README.md, Limitations).

### 2.5 Two people edit at once

The reference design prevents concurrency instead of resolving it: one reservation at a time,
a second job refused rather than queued, per-tab row ownership (weightloom/RE-LIVE-WEIGHTS.md
§4, "Concurrency and merge"). So there is no three-way merge, no conflict representation, and
no order-independent convergence — and the exclusion is advisory at the hardware level,
because two root processes on the same GPU memory can still swap bytes, and two concurrent
readers produced false differences in nearly every tensor (same file, §4).

**Which layer catches it.** `tensor-region-merge` 0.1.1 merges two editors' lanes over the
base state and **never picks a winner**: divergent overlaps are reported as `Conflict`
values carrying both sides, the overlap span, and whether the base state had a digest there
(weightloom/crates/tensor-region-merge/README.md, "The rules"). Measured: commutativity,
associativity, idempotence, permutation invariance and grouping independence each over
10,000 fixed-seed three-lane scenarios, **0 violations**; **4,274 of the 10,000** scenarios
produced at least one conflict, so the laws are exercised on the conflict path and not only
the clean one; and 18 named golden conflict cases pin the behaviour (same crate, RESULTS.md,
falsifiable-MVP table).

### 2.6 Nobody can prove the run replayed

There is no way to take a recorded sequence of edits and reproduce a weight state in a fresh
engine, and no way to prove two runs of the same sequence were equivalent. Journals are bound
to one identity tuple and are void after a reload — "correct behaviour for a restore tool,
exactly wrong for an audit tool" (weightloom/RE-LIVE-WEIGHTS.md §4, "Replay"). The one
determinism property the reference tooling can show is engine-side and single-engine: stopping,
stepping and continuing a 4-layer cut-down model gave a bit-identical answer, and an edit
applied while stopped matched the same edit applied without stopping in 12 of 12 comparisons
(same file, §2.1 row 3).

**Which layer catches it.** `determinism-harness` 0.1.1: a canonical event log with exactly
one valid byte encoding per event sequence, a replay harness that fingerprints the machine's
state after every step, and a first-divergence comparison that reports the **step index**
where two traces parted. Measured: **0 drifts over 180,000 replays** (3 × 20,000 fixed-seed
random logs of 161,000 events each, three replays per log), and **30,000 of 30,000** single-byte
payload mutations localized at the injected step (100.000%, threshold 99.9%), with 0
mis-localized and 0 undetected faults across 6,000 whole-log mutations
(weightloom/crates/determinism-harness/README.md:3–9; docs/PUBLICATIONS.md:51).

## 3. What each crate catches, in one view

| Failure mode from §2 | Layer | Measured |
|---|---|---|
| Write lands in the wrong place | *(none yet — page-aligned IO scoped, unbuilt)* | — |
| Edit not attributable | `weight-journal` 0.1.2 | 18,413/18,413 tamper catch, exact index |
| Edit cannot be semantically undone | `weight-journal` 0.1.2 | restore intent recorded per entry (`Kind`) |
| Edit is not what was written | `fidelity-cert` 0.1.1 | 0 escapes / 3,200,000 elements |
| Two editors collide | `tensor-region-merge` 0.1.1 | 0 law violations / 10,000 scenarios; 4,274 conflicted |
| Nobody can prove the replay | `determinism-harness` 0.1.1 | 180,000 replays 0 drift; 30,000/30,000 localized |
| The verdict names the wrong bytes | `verdict-weight` 0.1.1 | 14 core keys; 43/43 tests; digest-stable |
| The chain from bytes to verdict is unproven | `manifest-audit-verifier` 0.1.1 | 5 checks; 17 malformed vectors rejected |
| The leaves do not fit together | `weight-audit-kit` 0.1.0 | 7 artifacts, 0 errors; 1 flipped byte → 2 errors |

Sources for the rows not expanded above: the crate README claim paragraphs at
weightloom/crates/{weight-journal,verdict-weight}/README.md;
weightloom/crates/weight-audit-kit/RESULTS.md (clean run, 0 errors; tamper run, 2 errors
naming the tree node); and staging/ci-clones/manifest-audit-verifier/README.md ("What it
checks"; 17 malformed vectors in that crate's RESULTS.md). The last row exists only in
aggregate: `weight-audit-kit` consumes the published leaves by version and demonstrates that a
journal record can become a merge input, a merged region a certified block, a certified block
a verdict, and the verdict something a third party can check without trusting the pipeline
that produced it (weightloom/crates/weight-audit-kit/README.md, "The stack story").

## 4. What the story does not cover

Nothing here has run against a live engine — the tensor in the composition proof is synthetic
and the editors are simulated (weightloom/crates/weight-audit-kit/README.md, "Honest status").
The K-quant formats are uncertified: `fidelity-cert` 0.1.1 covers the legacy 4-bit family and
the fixture uses `Q4_0` (same file). Integrity is not authorship — no crate in the stack signs
anything, and digests detect changed bytes without saying who produced them
(weightloom/crates/fidelity-cert/README.md, Limitations). Demand is unproven for the stack:
"0 known users" is stated in the crates' own honest-limits sections. And the corpus is a sample
of one author, so every gap claim inherits the single-repo, single-machine scope of the
reference measurements (weightloom/RE-LIVE-WEIGHTS.md §7).

## 5. Where to go next

Structure — the ASCII dataflow and the type/contract inventory, including what never crosses
a crate boundary: [EXPLAINER-lattice-merge.md](EXPLAINER-lattice-merge.md). Adversarial
reading — threat model per layer and pre-registered kill semantics:
[EXPLAINER-certificates.md](EXPLAINER-certificates.md). The shortlist that produced these
crates, with each falsifiable MVP and its acceptance shape: `weightloom/CRATE-MAP.md`. The
mechanism reverse-engineering this story starts from: `weightloom/RE-LIVE-WEIGHTS.md`.
