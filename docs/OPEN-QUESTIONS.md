# Open questions

Consolidated from vision §14, design §8, the ledger's "Still open" section, and
the play-test. Each entry says what would settle it, so a question is never left
as a mood. The status notes near the end record what the 2026-12-29/30 work did
and did not settle.

## Settled by decision

- **The role canon.** Design §8.2 asked which naming was authoritative. It is
  settled: Ethos = hardware, Logos = application, Pathos = user. Vision §2.11
  records the decision and the inverted mnemonic the document was first written
  against. `TRIPARTITE-LFM-DESIGN.md` uses the names only as `synesis`'s agent
  identifiers, so no rename applies there.

## Open — design decisions

1. **Where the veto lives.** `synesis` puts it in Ethos, `sunset-ecosystem` in
   Logos, and vision §7 has to state this design's own. *Settled by:* a decision,
   or by scoring veto variants against ground truth — which the play-test's second
   stage is built to allow.

2. **The `NotReached` policy.** The estate's engines ship the Logos output when a
   mind does not reach a verdict; only a veto blocks. Should the compiled model
   reproduce "disagreement is fine, ship anyway", or internalise something
   stricter? *Settled by:* a decision, ideally after the veto question.

3. **Wire compatibility.** `pythagorean48` (48, u8) has live consumers; the
   (60, 6-bit) form has exact closure. Transcode at the boundary, or migrate the
   consumers? *Settled by:* a decision that names the consumers it accepts
   breaking. Status note (2026-12-30): still open — the crates.io patch releases
   and csfl-sync's PROTOCOL_VERSION 2 bump do not concern this codebook.

4. **Synthesizer authority.** The Synthesizer has no counterpart in any
   repository. Can it override Ethos? `court` offers a constitution that
   overrides all votes; `ConflictResolution` offers a four-way strategy selector.
   *Settled by:* a decision.

5. **Where training happens.** Thor fine-tunes but cannot pretrain. *Settled by:*
   confirming the off-Thor budget for design stages 4–6.

6. **How the canon reads on work that has no hardware in it.** The play-test maps
   Ethos to "what this instance can afford and verify, and therefore what must be
   refused". That mapping is the coordinator's, not the design's. *Settled by:*
   the play-test's findings, and by a decision about whether the mapping is honest
   or a convenient fiction.

## Open — evidence follow-ups

7. **The conservation framing.** Vision §2.12 shows the "law" is a scaling
   relation over ecosystem statistics. Either re-derive it or drop it — and the
   design document's corrections table needs an entry either way. Note
   (2026-12-30): the aperiodic-kernel working record's related ternary-gauge
   conservation claim (C12, γ+η=C) was not tested and is [unverified]; nothing in
   the last day's work re-derives or drops this framing.

8. **Frozen bodies against δ = 0 headroom.** Vision §2.13 records the conflict
   between frozen expert bodies and an adaptive headroom of zero. Unresolved.

9. **The precision table.** Design §8's precision table should be re-checked
   against the measured Thor results in `research/papers-engineering.md` §4.

10. **Sections that are proposals, not corpus claims.** Vision §3 (architecture),
    §4 (ablation criterion), §6 (real-world situations), §8 (precision) and §9
    (external layer) are design proposals. They should be read as proposals.

## Status notes from the 2026-12-29/30 work

None of the numbered open questions above was settled by the last day's results;
the item that decides the project is unchanged. The recent measurements narrow the
space and are recorded here so they are not re-litigated. Working records are
gitignored; tracked release summaries are in `research/nightshift/`.

- **csfl-sync DegreePolicy (ob-03 follow-up) [measured].** `fountain::DegreePolicy`
  now exposes `Heuristic` (default, the 0.1.1 algorithm extracted verbatim) and
  `Uniform` (opt-in, Binomial(k, 1/2) clamped to d `>= 1`). In-crate reproduction
  at K=64 over 200 seeds: heuristic mean 90.885 droplets / succ@K 0.000 vs uniform
  mean 65.620 / succ@K 0.295 (-27.8 %). O1–O3 from the ob-03 retest are closed in
  0.1.2; `PROTOCOL_VERSION` stays 2 and 79 tests pass. The wire layout is
  unchanged, so this does not answer question 3. See
  `research/nightshift/csfl-sync-release.md`.
- **Lattice-phase MVP — negative result [measured].** `phase-core` + `phase-gate`
  build (27 tests pass, clippy/fmt clean), but the phase/gate machinery does not
  beat plain newtypes on what the MVP demonstrates: the test-local plain-newtype
  baseline reproduces the promotion invariants in 59 implementation lines (41
  code-ish) vs 385 code-ish lines for the two crates. `Phase`/`Pressure` are
  vocabulary-only (no typed promotion consults them) and `Seed`/`GateError` improve
  API shape only. Recommendation: use plain sealed newtypes at boundaries; do not
  ship the `phase-*` family. Evidence: `.research-cache/lattice-phase/mvp/RESULTS.md`
  (gitignored, task ll-02).
- **Bare-lattice falsification [measured/proved in working record].** The five
  claimed advances were tested before building: C1 modular-clock join
  DECORATIVE-REJECT (associativity violations for every W > 1; 84/4096 triples at
  W=2; 2-bit parity blind to 25 % of desyncs), C2 saturating-sum wells CONDITIONAL
  (not idempotent: 254/256 uqadd8 violations; per-node max lanes the survivor), C3
  XOR shadow DECORATIVE-REJECT, C4 fountain-CRDT fusion CONDITIONAL (OR/join
  registers only), C5 SWAR parity tear-free reader REAL but narrow. The D1 MVP
  prototype (19 tests pass, 0 dependencies, no_std) did not trigger kill conditions
  1–5 (laws, frame integrity, size_of, no alloc/unsafe, torn snapshots); hardware
  WCET, on-target single-copy-atomicity and a csfl-sync consumer bridge remain
  [unverified]. Nothing was published. Evidence: `.research-cache/bare-lattice/`
  (gitignored, tasks bl-01/bl-02).
- **Aperiodic-kernel claim status [measured].** Consolidated status of C1–C19:
  1 proved (C2), 3 partly-proved (C1, C5, C14), 1 conditionally-true (C10),
  9 refuted (C3, C4, C6, C7, C8, C9, C11, C13, C18), 5 unverified (C12, C15, C16,
  C17, C19). Refuted universal wording must not be repeated; corrected statements
  are in the working record's `CORRECTIONS.md`. Evidence:
  `.research-cache/aperiodic-kernel/CLAIM-STATUS.md` (gitignored).
- **Outside-fix retest status [measured].** Six builder projects (ob-01..ob-06)
  exercised the crates; 27 findings from ob-05/ob-06 were triaged (10 fix-now /
  11 fix-later / 5 by-design / 1 kill), and the fix-now packages + metadata bundle
  are published. Retest verdicts: ob-01 9 resolved / 2 by-design-document;
  ob-03 5 resolved + F10 manifest (metadata now live) / 7 open; ob-04 7 resolved / 1 by-design /
  1 not applicable / 2 open by scope; ob-05 3 resolved / 3 partial / 4 by-design /
  7 fix-later; ob-06 5 partial (additive-only) / 1 by-design-document / 4 out of
  scope; 0 regressions in each retested builder. ob-02 has no closed-loop retest
  recorded. All additive-only fixes leave legacy paths unchanged, and fix-later
  items stay open. See
  [research/nightshift/outside-fix-loop.md](../research/nightshift/outside-fix-loop.md).

## Blocked on resources

11. **The ideation panel.** Deferred, not cancelled. The key authenticates and both
    allowed model ids are present in the live list, but completions return
    `402 Payment Required`. *Settled by:* balance on the account behind that key.
    The prompt is at `research/ideation/prompt-v2.md`.

## The one that decides the project

**Run the private-state ablation.** Vision §12 puts it second, after
instrumentation and before any architecture: run the estate's RB1 or E4, or file
an equivalent pre-registration to the same standard, before anything is built on
the answer. If three minds do not separate, stop building three minds. Everything
else on this page is downstream of that result.
