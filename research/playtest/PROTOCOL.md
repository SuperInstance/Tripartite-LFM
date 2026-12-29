# Play-test protocol — does the triad buy anything on real work?

Written 2026-12-29. This is a controlled comparison on real work, run to give the
Tripartite-LFM documentation something to cite that is not a paper claim.

## The question

On real work, does a three-lens arrangement (the estate canon: Ethos = hardware,
Logos = application, Pathos = user) find and judge defects better than one careful
reviewer at the same budget — and does the disagreement between the three carry
information?

## What this can and cannot show

It tests the **orchestration-level predecessor** of the design: three objectives
arguing over one task. It does **not** test the compiled model, the three
adaptation loops in weight form, or the falsifiable criterion in
`TRIPARTITE-LFM-VISION.md` §4 — those need training runs on the target hardware.
Nothing here should be written up as evidence for those claims.

## Task A — defect hunt (pilot)

**Work:** find the defects a careful reviewer would flag before calling
`servo-mind-rs` (crate + repository) production grade. Cover the public API and its
docs, the persistence/event-log design, the CI and release workflows, repository
governance, and the changelog.

**Why this task:** it is real work someone needs done, its answer is verifiable, and
the output feeds the hardening track directly.

**Ground truth:** established by the coordinator, not by the arms. Each merged
candidate is checked against the code and the registry; a candidate is *real* only
if its evidence reproduces.

## Arms

| Arm | Lens |
| --- | --- |
| single | none — judge on the evidence alone |
| ethos | what this instance can afford and verify, and therefore what must be refused |
| logos | correctness: does the code do what the docs say, is the design sound |
| pathos | what an adopter needs, and where they are misled or left without it |

Same model, same effort, same rules, same budget. Only the lens differs.

**The lens-to-task mapping is the coordinator's, not the design's.** "Hardware mind"
has no natural reading on document work; mapping it to *verifiability and refusal* is
an interpretation, and whether that mapping is honest is one of the things this
play-test is meant to expose.

## Stages

1. **Discovery.** Each arm independently produces a ranked findings list with
   evidence, a verdict, a confidence, and a refusal list. No arm reads another's
   output.
2. **Adjudication.** The coordinator merges the candidates into one fixed list and
   establishes ground truth. Each arm then verdicts *that* list, blind to the other
   arms and to the ground truth.

Stage 1 measures discovery. Stage 2 measures judgement, and — because every arm
verdicts the same items — lets consensus rules be scored offline.

## Metrics

- **Discovery recall:** real defects found, per arm and per lens.
- **Precision:** fraction of an arm's findings that reproduce.
- **Adjudication accuracy:** correct verdicts on the fixed list, per arm.
- **Refusal quality:** refusals that correctly withheld an unverifiable claim, versus
  refusals that withheld something verifiable.
- **Disagreement information:** whether arms disagreeing on an item predicts that the
  item is a real defect (the "refusal stream" question in §2.8/§2.9).

## Consensus rules scored offline against ground truth

- plain majority of the three verdicts;
- the estate's own weights (pathos 0.25 / logos 0.45 / ethos 0.30) with its 0.85
  threshold, as `synesis` defines them;
- the same with a veto, veto held by Ethos (as `synesis` has it) and by Logos (as
  `sunset-ecosystem` has it) — the open question in §7.

## Limits

One task, a cheap model, a small number of arms, and ground truth established by the
coordinator. This is a pilot: it can show that a lens arrangement does or does not
pay for itself on this kind of work, and it can show which consensus rule would have
decided best. It cannot settle the design.

## Attempt log

**Attempt 1 — failed, no data.** Four arms were dispatched against a shared working
copy of the repository that carried a 3.6 GB `target/` directory, with instructions
to build, test and lint as part of the review. Two arms ended about four minutes
in, within 265 ms of each other, having written nothing; the other two produced no
output at all in six minutes and were stopped. **No arm wrote a report file.** The
cause was not established. The leading suspect is contention — four agents
serialising on one cargo build lock — but that is inference, not a finding, and the
two silent arms had no cargo process running when they were stopped.

Because no arm produced output, there is no attempt-1 data to contaminate the
comparison: all four arms of attempt 2 run under identical instructions.

**Attempt 2 — protocol changes.** Each change answers the failure, and each applies
to all four arms equally:

1. **A clean checkout.** One read-only clone with no `target/` (278 MB, 752 tracked
   files, `ee2fd8d`), shared by all arms. No builds, so no lock to serialise on.
2. **The gates are given, not re-run.** Every arm is told which gates are already
   green — fmt, clippy on both feature sets, 171/165 tests, 48 book doctests,
   rustdoc, `cargo deny`, `cargo-semver-checks`, both templates — and is told not
   to report them. This removes the largest budget sink and the largest source of
   false positives, and it is identical information for every arm.
3. **Write early, append as you go.** The report file is created before any
   investigation and appended to as each finding is verified, so an arm that is cut
   off still leaves a usable partial. This is the change that makes the experiment
   survive the failure mode above.
4. **A stated budget and a cap.** About thirty tool calls, at most twelve ranked
   findings, and a coverage note naming what was not reached.
5. **The deliverable is the file.** The final message is a three-line receipt, so a
   transcript can never be mistaken for a result.
