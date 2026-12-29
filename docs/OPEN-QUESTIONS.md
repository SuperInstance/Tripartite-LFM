# Open questions

Consolidated from vision §14, design §8, the ledger's "Still open" section, and
the play-test. Each entry says what would settle it, so a question is never left
as a mood.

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
   breaking.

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
   design document's corrections table needs an entry either way.

8. **Frozen bodies against δ = 0 headroom.** Vision §2.13 records the conflict
   between frozen expert bodies and an adaptive headroom of zero. Unresolved.

9. **The precision table.** Design §8's precision table should be re-checked
   against the measured Thor results in `research/papers-engineering.md` §4.

10. **Sections that are proposals, not corpus claims.** Vision §3 (architecture),
    §4 (ablation criterion), §6 (real-world situations), §8 (precision) and §9
    (external layer) are design proposals. They should be read as proposals.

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
