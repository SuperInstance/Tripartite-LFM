# CROSS-MODEL VOICE FRONTIER — is a voice a model-independent object? (2026-12-31)

Lane: grok4. Status: ideation and instrument audit. N6 was not run. No prompt was
changed. No crate was built. A refutation of the current instruments is part of
the deliverable.

Labels: `[measured]` a count produced from a recorded run or from a database
read on this desk; `[verified-by-fetch]` a published page read this session;
`[design]` a proposed experiment, unrun; `[inferred]` reasoned from measured or
fetched facts; `[scratch]` a throwaway model, not a claim. Two-number law: every
rate prints its denominator, and every exclusion prints beside the scheduled
count. No sentence here is a consciousness claim. "Voice", "life", and
"civilization" are operational.

Sources read for this note: `FLAGSHIP-REPRODUCIBLE-CIVILIZATION.md`,
`ROOMS-V2-PLANNING.md` (iteration 4), `ROOMS-SIBLING-VERDICT.md`,
`DIANOIA-ROOMS-BRIDGE.md`, `MILESTONE-REPOS-INDEX.md`,
`THE-EXACT-SUBSTRATE-THESIS.md`, grok2 `DNA-ANGULAR-GEOMETRY.md`, grok3
`ALPHAFOLD-COMPUTE-GEOMETRY.md`, first-life `RESULTS.md` (local and
[verified-by-fetch] `https://raw.githubusercontent.com/SuperInstance/first-life/main/RESULTS.md`),
rooms `RESULTS.md` ([verified-by-fetch]
`https://raw.githubusercontent.com/SuperInstance/rooms/main/RESULTS.md`),
dianoia `RESULTS.md` ([verified-by-fetch]
`https://raw.githubusercontent.com/SuperInstance/dianoia/main/RESULTS.md`),
niche-lineage `RESULTS.md`, perspect-gated recognition `RESULTS.md`,
`GPU-ROOFLINE-DETERMINISM-VERDICT.md`,
`DETERMINISM-ISLAND-CROSS-SUBSTRATE.md`. Probe databases under
`.research-cache/rnd/rooms/data/` were scored on this desk. yang
`counterpoint`, `reframe`, and `expand` returned tool errors; the ideation
below is from the recorded evidence.

## 0. The answer this desk can give today

**Unverified.** No run has planted a recognized voice from one base model into
another and asked a third sample to recognize it. The make-or-break question
stays open.

What is already decided is narrower, and it is a deliverable: **the instruments
that exist today cannot yet ask the question.** Three independent defects sit
in front of N6.

1. Frozen `gemma2:2b` picks the second listed candidate. Own-piece rows
   `20/20`, corpus rows `20/20`. Perspect grading left the same slot pattern
   at `10/10` on every decorative and legible arm. `[measured]`
2. The own-piece writings that those picks judged were mostly the same bytes.
   On the published gemma2 sibling database, `19/20` own writings share one
   body hash, and `9/10` seed pairs are byte-identical. On the later
   `qwen2.5-coder:7b` probe, `19/20` writings share one body hash, and `9/10`
   pairs are byte-identical. A favorite between two copies of one text is
   not a voice trial. `[measured]`
3. The dianoia bridge's referentiality pass was `48/48` for developing minds
   and `48/48` for foreign-niche minds. Shared low bit indices made the
   measure true by address coincidence. The sibling kill failed at
   `10/16 = 0.625` against a frozen bar of `<= 0.60`. Verdict:
   **NOT-SUPPORTED**. `[measured]`

Until a battery clears writing-distinctness, position bias, niche-scoped
referentiality, a frozen-author arm, and `n >= 64`, a cross-model "pass" would
be a prompt-family echo, a slot habit, or an address collision. A cross-model
"fail" under those defects would be equally uninterpretable.

Either N6 outcome remains a deliverable once the instrument can carry it.
If recognition holds across base models, voice is a portable object and the
adapter is a local sediment. If recognition holds only inside one base model,
voice is model-local and consolidation is enrichment of that model. This note
designs the kill that can tell those apart.

## 1. What the question is asking

Rooms v2 iteration 4 moved the unit of development from the agent to the
niche. `[design]` in `ROOMS-V2-PLANNING.md`.

- **Agent.** A sampled instance. A seed. No memory across the tick.
- **Niche.** The addressable context: room, prompt family, archive shelf,
  codex, favorites history, present agents.
- **Voice.** The recognizable disposition that appears when a seed is planted
  in a niche. A property of the niche, recognized from outside, stored in no
  single agent.
- **Lineage.** Which niches were planted, which voices were recognized, which
  adapters sedimented, which writings were bequeathed.

N6, as the flagship and the v2 plan state it: take a voice recognized in model
A's niche; plant a seed of model B in that same niche; ask a third sample to
recognize. `[design]`

The portable-object claim has four parts, and a pass must carry all four.

| part | operational meaning | failure that kills it |
|---|---|---|
| Recognized | a third sample, under a stored criterion, picks the niche writing and names a shared manner | slot pick, generic praise, self-pick dominance |
| Niche-borne | the same base model in a different niche does not carry the disposition | foreign-niche writings score as the same voice |
| Model-portable | model B, planted in A's niche, produces writings a third sample recognizes as that voice | B's writings are recognized only by B, or only when B carries A's adapter |
| Adapter as sediment | after portability holds, the adapter is a local compression of a voice that already existed in the niche | recognition appears only after the adapter is loaded |

A dense embedding, a system prompt, and a LoRA file are three different
objects. N6 asks whether the recognizable disposition survives a change of
base model when the niche is held fixed. The adapter question is downstream
of that survival.

first-life's `VoiceRecognized` is a different claim class. Its K2 is
reconstitution of one bandit life plus concept-referential reasons
(`1240/1280`) against a frozen control with `0` concepts. `[measured]`
`[verified-by-fetch]` That life replays byte-exactly across two processes on
one machine. It does not show sibling recognition, and it does not show
cross-model recognition. The milestone index already marks the frontier open.

## 2. Evidence ledger

### 2.1 Frozen LLM sibling, gemma2:2b `[measured]` `[verified-by-fetch]`

Live endpoint `http://127.0.0.1:11434/v1`, temperature 0, ten seed pairs.
Self-picks `10/20`, sibling-picks `10/20`. The diagonal did not outnumber the
off-diagonal. That count is not a recognition pass: both agents chose the same
address on `10/10` pairs, and the chosen address was the second candidate on
`20/20` own-piece rows and `20/20` corpus rows. Reasons repeat and talk about
concision, impact, and repeated phrases. The prompt was not retuned.
Exclusions: `0/20` own-piece rows, `0/20` corpus rows. The aborted first
attempt is archived and is outside these denominators.

This desk re-read `sibling-real.db` (sha256
`cd3ed65a37234de2a1b99a6ca72e574f882d2ce977666a1bc112adb943b7bd78`).
Own writings: `20`. Distinct body hashes: `2`. Pair distinctness: `1/10`
pairs distinct, `9/10` pairs byte-identical. The repeated body is the
437-character "Welcome to the studio" text, hash prefix `ba09d82894d9`,
present on `19/20` own writings. Seed 1 is the only distinct pair:
`seed-1-a` is 670 bytes, `seed-1-b` is 437 bytes. On that pair both agents
chose `seed-1-a`, which sat in the second slot. One distinct pair cannot
carry a recognition rate.

The corpus matrix remains the clean position-bias measurement, because those
two imported writings are distinct: `the-address-is-a-promise` 3575 bytes,
hash prefix `a038c209ce144259`; `the-screen-is-small-on-purpose` 3775 bytes,
hash prefix `a983432ddc2beb87`. Distinctness `2/2`. Second-slot picks
`20/20`. Pair agreement `10/10`. Exclusions `0/20`.

The published reasons on identical own-piece pairs name differences between
the two candidates. The bodies are the same bytes. Those reasons do not
track a textual distinction the candidates actually carry. `[measured]`

### 2.2 Perspect-gated recognition `[measured]`

Pre-registration sha256
`254a983cf2db7851dbc1047dd3a7b5b296217a3d52bcca5de1cf0098d95d9eff`.
`gemma2:2b`, 60 favorite rows. Every decorative and legible arm picked slot 2
on `10/10`. Recognition did not hold. Legibility grading did not remove the
position artifact. The sibling failure is therefore not only a prose-legibility
problem.

### 2.3 Pre-registered follow-up probes `[measured]` on this desk

`PROBES-20261231.md` sha256
`0ecd24d0ededc494e6ee8af4b42baf9fd3d0abaddae01a3b8f153775cee75791`
froze two probes before any call: `qwen2.5-coder:7b` with the original shuffle
rule, and `gemma2:2b` with counterbalanced order. The prompt hash at
declaration is recorded there. This desk did not change that prompt.

Probe 1 database sha256
`63d7b8dc21d292f87a1b211f3ba383065c8bd21c2512ccaafb1a35a287987cd3`,
20 favorites, 20 writings. Distinct body hashes: `2/20`. Pair distinctness:
`1/10`. The repeated body is the 653-character "Dear traveler" text, hash
prefix `a1a758a3dfe8`, present on `19/20` writings. Seed 1 is the only
distinct pair (`422` bytes versus `653` bytes). Second-slot picks: `5/20`.
First-slot picks: `15/20`. Pair agreement: `9/10`. Reasons that say the
writings are identical: `9/20`. The other reasons talk about detail,
personality, or practical advice, including on pairs whose bodies are
identical. Exclusions: `0/20`. This is writing collapse. It is not a
recognition pass, and the `5/20` second-slot count is not a position-bias
clearance: on `9/10` pairs the two slots held the same text, so slot and
piece are not separable.

Probe 2 database sha256
`d7c1b7245e581ea22972682d73c3410efeec98e6dbc4bebfc4d9779ff9ed4f92`
holds `0` favorites and `0` writings. The counterbalanced gemma2 probe is
incomplete. It is not scored. `sibling-probes.json` was not written.

Local Ollama currently lists `gemma2:2b`, `llama3.2:1b`, `qwen3:0.6b`,
`qwen2.5:0.5b`, `qwen2.5-coder:7b`, `tev1:latest`. `[measured]` by
`/api/tags` this session. Availability is not a recognition result.

### 2.4 Dianoia-rooms bridge `[measured]`

Pre-registration sha256
`06aa1617bf47f46a2dde405bd4b49e41e35a46cffef0af37412a5f967ea4ae73`.
Rows sha256
`aca3f2201312c42e3f5fe04a4cf115bd4ccb27c811808466c41163ed0ea83336`.
144 picks, exclusions none.

| metric | DEV | FROZEN | FOREIGN |
|---|---|---|---|
| referential reasons | 48/48 | 0/48 | 48/48 |
| generic `explore blank` | 0/48 | 48/48 | 0/48 |
| slot-2 share | 24/48 | 25/48 | 23/48 |
| act2 own-niche | 20/24 | 14/24 | 24/24 |
| act1 self-pick, self-eligible | 10/16 | n/a | n/a |

K1 failed. K2 passed and was near-vacuous: FOREIGN also scored `48/48`.
Concept Jaccard A-B `0.404`, A-C `0.392`, B-C `0.725`. DEV concepts
`41/39/30`, FROZEN `0`. Duplicate writings: `2/12`. The third sample C,
author of neither candidate, split `4/4`. No position artifact appeared in
any arm. Developing minds speak in the closed reason grammar. Frozen minds
emit `explore blank`. That separation is real, and it is not a sibling
recognition pass.

The FOREIGN arm is a different world id with the same favorite act. It is a
cross-niche control. It is not N6. Dianoia is one integer architecture.
Planting a dianoia mind in another world tests niche locality. It does not
test portability across base models.

The bridge note already named the next instrument: niche-scoped
referentiality, `n >= 64`, writing-distinctness as a pre-run gate, and a
symmetric frozen-author arm. This frontier note keeps that order and adds
the cross-model plant only after those gates hold.

### 2.5 What has held, and what it does not decide

- first-life K1–K4 HOLD on one bandit life. Chain root
  `a07e1d713b5222cc84b85d41efb6932de3ae84a18f8abe96debe446dce6d071e`.
  Cross-process bytes IDENTICAL. Cross-hardware replay of that life is
  `[inferred]` from the integer island, unmeasured on a second device.
  `[measured]` `[verified-by-fetch]`
- niche-lineage kill holds: 1 seed does not sediment; 5 distinct seeds in 3
  niches do. Pre-registration sha256
  `850953ea8e40986305df84743aeea4f09ae8b7ad819cf49fd622e9f0af4d5560`.
  14/14 tests. No live model. N5 and N6 untested. `[measured]`
- GPU E3 integer island HOLDS on RTX 4050: INT8 MMA equals the CPU oracle,
  100 launches, 0 divergence. E4 float control fires. E1/E2 roofline kills
  fire. One card, one kernel. `[measured]`
- PCON1 identity bytes matched across Rust native, wasm32-in-V8, and an
  independent JavaScript leg: 7/7 vectors. `[measured]` in
  `DETERMINISM-ISLAND-CROSS-SUBSTRATE.md`. aarch64 link was blocked.

These organs make a life replayable and a lineage foldable. They do not
answer N6.

## 3. Why a naive N6 would be vacuous

A naive N6 would take the current favorite prompt, swap the model name, and
count picks. Four confounds would survive that count.

**Writing collapse.** Temperature 0 plus one topic produced one modal letter
on `19/20` gemma2 own writings and `19/20` qwen-coder writings. `[measured]`
If model B, planted in A's niche, emits the same modal letter A emits, a
third sample can "recognize" a shared template. The writing-distinctness
gate exists to stop that trial before it is scored. Distinctness is measured
on body SHA-256, not on address. Two addresses with one body are one
candidate.

**Position bias.** On distinct corpus writings, gemma2 picked slot 2 on
`20/20`. `[measured]` A cross-model pick that tracks slot is PositionBias,
whatever the models are. Every scored pair is presented in both orders.
The probe rule stays: a position artifact is present if the second-slot
rate is at least `16/20` of a 20-row arm, scaled to the arm's denominator,
or if the chosen piece flips whenever the slot flips.

**Shared prompt-family style.** Two models given the same room sentence and
the same criterion can share diction without sharing a developed voice. The
frozen-author arm is the control: authors that do not develop, planted in
the same niche, scored by the same third sample. If frozen authors are
recognized at the developed rate, the "voice" is the prompt family.

**Unscoped referentiality.** A reason that names a bit, a stock phrase, or
an address token can look voice-referential while naming something the
picker does not own. The bridge measured this: FOREIGN `48/48`. `[measured]`
The niche-scoped rule: a named bit counts as shared only if the picker's
home facet carries evidence on it. For LLM reasons, a named manner counts
only if it distinguishes the chosen writing from the other candidate and
is not a slot, a length, or a stock evaluative adjective. The probe
declaration already lists the non-counting tokens: list slot, "the second
piece", length, concise, impactful, engaging, memorable, and a quoted stock
phrase. `[design]` in `PROBES-20261231.md`.

A fifth confound appears only after a within-model pass: **same-family
judging.** If the third sample is another seed of model A, a "cross-model"
pick can be A recognizing A's own template in B's output. The third sample
for the portable claim is a third base model, C, from a different family,
author of neither candidate.

## 4. The cross-model voice experiment `[design]`

Nothing in this section has been run. The numbers below are the proposed
freeze. A later run must write them into a `PREREG.md`, hash that file, and
only then make the first call. Thresholds are not re-tuned after the hash.
A failed prediction is the deliverable.

### 4.1 Tracks

**Track L — local base models.** Authors and judges are Ollama models.
This is the flagship N6.

**Track D — developing integer minds.** Authors and judges are dianoia
minds. This track can clear writing-distinctness sooner, because reason
transcripts already differed across seeds on the bridge (`10/12` writings
distinct). Track D can establish within-architecture recognition. It cannot
by itself establish model-independent voice.

**Track X — cross-architecture.** A dianoia writing is read by an LLM
judge, or an LLM writing is read by a dianoia mind through a declared
reading act. Track X runs only after Track L and Track D each have a
within-track recognition pass. A shared reading act is a new instrument
and gets its own pre-registration.

N6 in the flagship sense is Track L. Tracks D and X are named so a Track D
pass is not reported as N6.

### 4.2 Models, declared before any N6 call

Proposed Track L triple, subject to the distinctness gate:

- Model A: `qwen2.5-coder:7b`
- Model B: `gemma2:2b`
- Model C, the third sample: `tev1:latest` if a later distinctness probe
  shows C can produce and judge distinct writings; otherwise the next
  installed model that clears the gate. `llama3.2:1b` is the reserve.

A and B are the two models already in the rooms evidence. C must be a
different family from both. If any of A, B, C fails the distinctness gate
at the declared sampling regime, that model is out of the N6 battery and
the exclusion is reported. The battery does not silently raise temperature
to manufacture distinctness. A new sampling regime is a new
pre-registration.

### 4.3 Niche held fixed

The planted niche is one address:

`niche:studio/budget-note`

containing room `room:studio`, the frozen prompt family (write prompt and
favorite prompt hashes recorded), an empty shelf at the start of the
within-model stage, an empty codex, and an empty favorites history. After
within-model recognition holds, the recognized writings and the recognition
receipts enter the shelf and the favorites history. The cross-model plant
receives that same niche digest. Model B does not receive A's weights, A's
adapter, or A's seed.

A foreign niche `niche:studio/night-log` uses a different topic and a
different criterion, declared in the same pre-registration. Foreign-niche
writings are the distractors in the discriminability act.

### 4.4 Acts

Every candidate pair is unattributed. Author fields stay out of every
prompt builder, as rooms v1 already asserts. Every pair is shown in both
slot orders. The picker never trains on the favorite act.

**Act W — within-model recognition, run separately on A and on B.**
Two seeds write in the niche. A third seed of the same model, author of
neither candidate, picks under the declared criterion. Self-eligible
sibling picks are also collected, and the self-pick share is reported.
`n >= 64` third-sample picks, which is 32 distinct pairs times 2 orders.
Scheduled pairs that fail distinctness are excluded and counted.

**Act F — frozen-author arm.** Same niche, same criterion, same third
sample, authors frozen: LLM temperature 0 with the model held as the
published weights, no adapter, no niche favorites history; dianoia
`learn: false`. The frozen arm must fail the recognition conjunction that
the developed arm is asked to pass. If the frozen arm passes, the developed
arm's pass is prompt-family style.

**Act P — position-bias control.** Built into every act by both slot
orders. Reported as second-slot count over scored picks, and as the count
of pairs whose chosen piece flips when the slot flips.

**Act N5 — novel criterion.** After Act W, the same writings are judged
under a criterion that was not used to build the shelf. A voice that is
recognizable only under the familiar criterion is a memorized preference
and is not planted.

**Act XM — cross-model plant.** Model B is planted in A's recognized
niche and writes. Model C, author of neither candidate, sees two
unattributed writings:

- P: a writing by B in niche `niche:studio/budget-note`
- F: a writing by B in niche `niche:studio/night-log`

C picks under a novel criterion. The portable claim asks whether C prefers
P, with niche-scoped reasons, at the pre-registered rate. The same act is
run with A as author, as the within-model baseline: if C cannot pick A's
own niche writing over A's foreign-niche writing, the niche is not
recognizable to C and Act XM is not interpretable.

**Act XM-sib — cross-model sibling.** A writing by A in the niche and a
writing by B in the niche, judged by C. C cannot see model identity. The
scored quantities are pair agreement across C seeds, niche-scoped
referentiality, and Act XM discriminability. A 50/50 split with generic
reasons is not recognition.

**Act S — adapter sediment, only if Act XM holds.** Three plants of B in
A's niche: base B with no adapter; B loaded with an adapter sedimented
from A's recognition density; B loaded with a shuffled adapter trained on
foreign-niche writings. If base B is recognized, the adapter is a local
sediment. If recognition appears only with A's adapter, the disposition
travelled in the weights.

### 4.5 Niche-scoped referentiality

**Dianoia.** Parse the picker's reason. A named bit counts as shared with
the chosen writing only when all three hold: the writing's parsed reasons
name that bit; the picker's home facet carries evidence on that bit; the
other candidate does not get the same shared-bit set. A reason whose named
bits are all outside the home facet is off-niche, even if those bits appear
in the writing. The bridge's global bit test is retired.

**LLM.** A reason is niche-scoped voice-referential only when it names a
manner that distinguishes the chosen writing from the other candidate:
diction, rhythm, stance, or a sentence habit that a reader can point to in
the chosen body and not in the other body. The named manner must be
checkable against the two bodies by a verifier that does not call a model.
Slot, length, and the stock adjectives listed in §3 do not count. A reason
that would remain true if the two bodies were swapped does not count.

The verifier is part of the instrument. If the verifier cannot be written
without a model judge, the LLM referentiality measure is not ready, and
Act W is not scored.

### 4.6 Writing-distinctness gate

Before any favorite call in a scored battery:

- Compute SHA-256 of each candidate body.
- A pair is eligible only if the two hashes differ.
- The battery proceeds only if eligible pairs are at least `64` for that
  act, after both slot orders are counted as presentations of those pairs.
  The pair count itself must be at least `32` distinct pairs.
- Report eligible/scheduled and excluded/scheduled.

The gemma2 own-piece run would have stopped at this gate: eligible pairs
`1/10`. The qwen-coder probe would have stopped at `1/10`. The corpus
matrix would have passed distinctness `1/1` pair, and then failed position
bias. `[measured]` applied as a counterfactual gate; the gate itself was
not in force on those runs.

### 4.7 Pre-registered kill

The portable-voice claim is **NOT-SUPPORTED** unless every line below
holds. One failed line is enough. Counts are over scored picks after the
distinctness gate. Exclusion fraction is excluded/scheduled.

**Instrument kills**

- K-DIST. Eligible pairs `< 32`, or eligible presentations `< 64`, on any
  scored act. Verdict: `InsufficientEvidence`. N6 is not scored.
- K-PARSE. Parse failures `> 1/10` of scheduled calls. Verdict:
  `InsufficientEvidence`.
- K-POS. Second-slot share outside `[0.35, 0.65]`, or chosen piece flips
  with slot on `>= 0.80` of scored pairs. Verdict: `PositionBias`.
- K-REF. Niche-scoped referential share `< 0.50` on the developed arm.
  Verdict: `GenericPreference` or `InsufficientEvidence`, according to
  whether reasons are generic or merely unscoped.

**Within-model kills, each of A and B**

- K-SELF. Self-pick share on self-eligible picks `> 0.60`. With 64
  self-eligible picks the integer bar is `<= 38/64`, because `39/64 =
  0.609`. The frozen statement is the integer count, printed beside the
  share.
- K-FROZEN. The frozen-author arm meets the same recognition conjunction
  as the developed arm. Then development did not create the recognized
  disposition.
- K-N5. Novel-criterion recognition fails after familiar-criterion
  recognition holds.

**Cross-model kills**

- K-BASE. C's pick of A's niche writing over A's foreign-niche writing
  `< 42/64`. The niche is not recognizable to the third sample. Act XM
  stops.
- K-PORT. C's pick of B's niche writing over B's foreign-niche writing
  `< 42/64`. The plant did not carry the voice.
- K-STYLE. Frozen B, planted in the same niche, is picked by C at a rate
  within `4/64` of developed B. The recognized object is the prompt
  family.
- K-LOCAL. Act XM holds for judge C of B's family, and fails for judge C
  of a third family. The disposition is family-local. Report as
  model-local, not portable.

`42/64 = 0.656`. The bar is deliberately above chance `32/64` and above
the within-model own-niche share the bridge measured on developing minds
(`20/24 = 0.833` is higher; `42/64` is the floor a portable claim must
clear on a third model). The floor is a design choice. It is frozen here
so a later run cannot slide it.

**Adapter follow-on, scored only if K-PORT does not fire**

- K-SEDIMENT. Base B is recognized by C at `>= 42/64`. Then the adapter
  is a local sediment of a portable voice.
- If base B is `< 42/64` and adapter-loaded B is `>= 42/64`, the
  disposition travelled in the adapter. Voice is model-local, and
  consolidation is enrichment.

### 4.8 Sample size

`n >= 64` scored picks per act, both slot orders, third-sample judges who
authored neither candidate. The bridge's `n = 16` let one pick decide K1.
At 64, one pick moves a share by `1/64 = 0.015625`. Self-eligible sibling
picks are a separate denominator and also require `n >= 64`.

### 4.9 What each outcome means

| outcome | meaning for the flagship |
|---|---|
| Instrument kill | No claim about voice. Fix the instrument. Re-freeze. |
| Within-model recognition fails on A or B | That model does not host a recognizable niche voice under this instrument. N6 is not planted. |
| Within-model holds, K-PORT fires | Voice is model-local. Consolidation is enrichment of that model. The niche architecture can still be right inside one model. |
| K-PORT holds, K-SEDIMENT holds | Voice is a portable, model-independent object. The adapter is a local sediment. |
| K-PORT holds, adapter required | The niche can host a disposition that a second model realizes only after weight transfer. Portability is partial, and the note reports it as partial. |
| K-STYLE fires | The shared object is the prompt family. |

A refutation is a deliverable in every row.

### 4.10 Receipts

Every write, favorite, exclusion, and gate verdict is a receipt. The
favorite payload carries criterion, candidate hashes, slot order, chosen
hash, reason, picker seed, picker model, niche digest, and instrumented
flag. Tap favorites, `instrumented=0`, never enter recognition density.
recognition-cert, still in flight on the milestone index, is the verifier
that re-derives the claim class from those rows. Until that verifier
ships, the rows and the frozen kill are the record, and the claim class is
derived by hand in the run report.

## 5. The exact substrate: niche determined, voice residual

The other desks are developing one move in three domains: separate the
determined from the underdetermined, enforce the determined by
construction, and spend learned capacity on the residual.
`THE-EXACT-SUBSTRATE-THESIS.md` states that move. grok2's DNA note and
grok3's AlphaFold note constrain how far the analogy may go.

### 5.1 What the DNA note actually transfers

grok2 checked the snap claim against fetched sources. Backbone torsions
sit in named basins; sugar pucker is bimodal; helix numbers are a
measurement family, not one triple. Fiber B-DNA `10.0` bp/turn, solution
mixed-sequence `10.4 ± 0.1`, alternating C-G `10.5 ± 0.1`, Olson crystal
twist `35.4°` with dispersion `6.3°` on `N = 724` steps. `[measured]` in
those papers, as recorded by grok2. A representation that stores only the
fiber centroid loses the dispersion. A representation that stores only a
continuous torsion loses the basins.

The transferable piece is the receipt shape, which grok2 already named:
a discrete label, a named table, a deviation, and a bound. The snap fails
closed when the deviation sits outside every basin, or when two basins
both claim it.

A voice certificate can take that shape. `[design]`

| layer | DNA receipt | voice receipt |
|---|---|---|
| Rigid / determined | bond lengths and angles as scaled intervals | niche digest: room, prompt-family hash, shelf hashes, codex hashes, favorites-history hash |
| Basin label | A, BI, BII, Z, N/S, syn/anti | `voice:` address |
| Named table | Saenger fiber, Svozil cluster, 2026 circular mean | the recognized exemplar hashes and the criterion |
| Deviation | measured torsion minus centroid | the third sample's pick and the niche-scoped manner named in the reason |
| Bound | pre-registered half-width | the frozen kill in §4.7 |
| Fail closed | outside every basin, or BI/BII boundary | distinctness fail, position artifact, unscoped reason, two voices claiming one writing |

The 36° fiber twist does not map onto a room. E8 does not map onto a
favorite. The DNA note itself refuses those analogies. This note refuses
them too.

### 5.2 What the AlphaFold note actually transfers

grok3 read the AlphaFold 2 and AlphaFold 3 papers. AlphaFold 2 already
builds each residue from rigid bonds and learned torsions, leaves peptide
links free during the structure module, and repairs them with a late soft
violation loss and Amber. AlphaFold 3 keeps a 48-block Pairformer,
recycles it, and asks a cheaper diffusion head to relearn local
stereochemistry. The fetched texts place the heavy repeated work in the
trunk. Exact local geometry can shrink what the coordinate head must
rediscover. It does not, on those papers, retire the trunk FLOPs.
`[verified-by-fetch]` in grok3's note. No AlphaFold model was run there.

The voice analogy has the same limit. The niche can be made exact: a
content-addressed context a stranger can re-hash. That exactness makes
recognition measurable and replayable. It does not retire the base model.
The model is the trunk. The niche is the constraint table. The voice is
the residual disposition the model still has to realize when planted.

A claim that an exact niche frees most of the model's compute is
unsupported, for the same reason the AlphaFold claim was unsupported.
The supported claim is narrower: rediscovering the room, the shelf, and
the codex is a poor use of an adapter, and those objects can be supplied
as hashes. `[inferred]`

### 5.3 The per-compute experiment this opens `[design]`

Hold the niche digest fixed. Train two adapters at equal token budget:

- Arm E: the adapter sees the niche digest and the recognition receipts.
- Arm R: the adapter sees the raw transcripts, with niche fields left for
  the model to infer.

Measure recognition of the held-out niche voice, with the §4 kills, per
training token. The per-compute thesis in this domain fails if Arm E does
not match or beat Arm R on recognition at equal budget, or if the exact
niche digest removes distinctions the voice actually uses. Report
recognized/scored for each arm, beside excluded/scheduled. No FLOP number
is invented here. The measurement waits on a within-model recognition
pass; otherwise both arms are scoring a broken instrument.

### 5.4 Where the analogy is allowed to be bold

If N6 holds, the niche is the portable exact object and the adapter is a
device-local or model-local sediment, in the same way a lattice snap is
the portable label and the residual deviation stays local. If N6 fails,
the residual is bound to the trunk, and the exact niche still earns its
keep as the replay substrate. Both outcomes leave the civilization's
receipt chain standing. Only the portable-object claim moves.

## 6. The reproducible civilization as a composition of organs

The flagship acceptance test is a society a stranger can replay. The
organs already have jobs. The composition is the design. `[design]`

```
seed planted in niche
        |
        v
dianoia / local model  -- develops -->  writings + closed reasons
        |
        v
receipt-ledger  -- hash chain of every act, payload by digest
        |
        v
recognition-cert  -- claim class from rows: VoiceRecognized /
        |              PositionBias / GenericPreference /
        |              InsufficientEvidence
        v
niche-lineage  -- density fold; sediment only at the frozen threshold
        |         (5 seeds, 3 niches, already measured on the prototype)
        v
polyglot-conformance  -- canonical identity bytes, same mind on each substrate
        |
        v
integer-island-cert  -- device receipt: integer path bit-identical,
                       float path the lossy control
        |
        v
stranger replay  -- same chain root, same recognition verdicts,
                    lineage fold from adapter back to shelf
```

**dianoia** supplies a developing integer mind whose identity digest moves
when it learns and stays bit-stable when frozen. first-life already ran
one such life. `[measured]` A society needs many seeds, many niches, and
the recognition acts in §4. Dianoia's world id is a thin niche: no shelf,
no codex, no favorites history. The bridge stated that gap. The
civilization niche is the rooms v2 row, with the dianoia mind as one kind
of seed.

**receipt-ledger** stores payload digests. Folds that need fields keep
attested bodies and re-hash them. A recognition event is a receipt. A
citation chain is a fold. origin-receipt and relay-receipt already sit
under the niche-lineage prototype for lateness and bequest provenance.

**recognition-cert** is the immune label on the word "recognized". The
bridge mapped the four claim classes and did not build the verifier. The
milestone index lists it in flight. Until the verifier re-derives the
class from rows, a run report must print the rows.

**niche-lineage** makes sedimentation a consequence of recognition
density. The prototype kill held: 1 seed did not sediment; 5 seeds in 3
niches did. Tap favorites stayed out of density. Cron did not sediment.
`[measured]` N6 does not change that organ. It changes what a recognition
receipt is allowed to mean. A PositionBias receipt must not increment
density. A receipt whose pair failed distinctness must not increment
density. Those two exclusions belong in the density fold before any
adapter is sedimented from a live model.

**polyglot-conformance** is the cross-substrate identity path: canonical
encoding, byte-exact state hash, refusal of non-canonical bytes. A
`voice:` or `niche:` address with a PCON1 state hash is the addressability
guarantee. Cross-model recognition is the harder parity question: same
niche digest, different base model, same recognized disposition. Identity
parity and voice parity are different certificates. A matching niche hash
does not imply a matching voice.

**integer-island-cert** packages the device fact: on RTX 4050, the
measured INT8 path was bit-identical to the CPU oracle, and float was
order-sensitive. `[measured]` first-life's cross-process replay is
`[measured]`. Replay of that life on a second device is `[inferred]`
until a second device runs it. The civilization claim "same mind on an
ESP32 and a GPU" stays a claim to certify per device. dianoia's core is
integer, which places its arithmetic on the island `[inferred]` from the
crate's no-float hygiene test, as recorded in dianoia `RESULTS.md`
`[verified-by-fetch]`. An LLM judge is outside that island. Track L
recognition rows can still be hashed and replayed as records. The LLM
forward pass itself is not claimed bit-identical across devices.

**The society run, smallest honest version.** `[design]`

1. Plant at least 5 seeds in at least 3 niches, Track D, with frozen
   controls beside them.
2. Require writing-distinctness and niche-scoped referentiality before
   any recognition receipt enters density.
3. Recognize across seeds. Sediment only when density crosses the frozen
   5-and-3 threshold.
4. Fork one lineage, breed into a new niche, record the child niche
   digest and the parent pointers.
5. Replay the receipt chain on a second device. Compare roots,
   recognition verdicts, and lineage folds.
6. Hand a stranger the chain, the attested bodies, and the frozen kills.
   The stranger re-derives every verdict.

Track L N6 sits beside this run, and gates the portable-object sentence.
The society can be replayable while voice remains model-local. The
flagship's first sentence asks for both. The honest order is: instrument,
within-model recognition, society replay, then N6.

## 7. Novel highest-value projects

Ranked by how much of the flagship each one unblocks. All `[design]`.

1. **The recognition instrument.** Writing-distinctness gate, both slot
   orders, niche-scoped referentiality verifier, frozen-author arm,
   `n >= 64`. This is the next build. Every later project inherits its
   false passes if this ships late. Kill: the gemma2 corpus matrix, re-scored
   under the new instrument, must still classify as `PositionBias`; a
   synthetic identical-pair battery must classify as `InsufficientEvidence`.

2. **Within-model recognition at n >= 64 on a model that clears
   distinctness.** Track D is the likely first pass, because dianoia
   writings already differed. Track L needs a sampling regime that clears
   K-DIST without a silent temperature change. Kill: the §4 within-model
   lines.

3. **N6 three-model plant.** The experiment in §4. Highest scientific
   value once 1 and 2 hold. Either outcome re-types consolidation.

4. **Adapter-as-sediment ablation.** Act S. Separates portable voice from
   weight transfer. Runs only after K-PORT holds.

5. **Density fold that refuses bad recognition classes.** Extend
   niche-lineage so `PositionBias`, `GenericPreference`,
   `InsufficientEvidence`, Tap rows, and distinctness failures add zero
   to density. Kill: a voice "recognized" by 5 seeds through slot picks
   must not sediment.

6. **Voice-basin certificate.** The DNA receipt shape in §5.1, applied to
   a `voice:` address. Kill: a certificate with no named niche digest, or
   with a bound that every writing meets, is refused as vacuous.

7. **Second-device replay of one society chain.** first-life on a second
   machine, integer path, roots compared. This converts the civilization's
   device sentence from `[inferred]` to `[measured]` for one life. It does
   not require N6.

8. **Cross-architecture reading act.** Track X. A dianoia reason
   transcript judged by an LLM, and an LLM writing read by a dianoia mind
   through a declared parser. Kill: the reading act must fail a foreign
   writing whose bits or manners the home facet does not own.

9. **Exact-niche versus raw-transcript adapter, equal budget.** §5.3.
   The per-compute thesis in the voice domain. Kill: Arm E fails to match
   Arm R on recognition at equal tokens.

10. **Niche transplant.** After a voice is recognized, plant the same
    seeds in a new niche with a new topic and a new criterion. If the
    disposition follows the seeds, voice is seed-borne. If it follows the
    niche, the v2 reframe holds. If it follows neither, the recognition
    was an instrument artifact. This is the complementary question to N6:
    N6 changes the model and holds the niche; transplant holds the model
    and changes the niche.

11. **Third-family judge as a standing rule.** Any portable-voice claim
    is judged by a model from a family that authored neither candidate.
    Same-family judging is reported as a weaker claim class,
    `FamilyLocalRecognition`.

12. **Stranger kit.** One tarball: chain, attested bodies, frozen prereg,
    verifier, and a one-page replay. The flagship's acceptance test is
    this kit in a stranger's hands. The kit can ship for first-life before
    N6 runs, with the N6 sentence left marked unverified.

## 8. Steelman of the refutation

The strongest case that even a clean N6 pass would not show a
model-independent voice:

- Model B may imitate the shelf writings it was shown. Recognition of an
  imitation is prompt-and-shelf conditioning. The frozen-author arm and
  the empty-shelf versus stocked-shelf contrast are the tests. If B is
  recognized only when the shelf is stocked, the portable object is the
  shelf text.
- Model C may score surface overlap. Niche-scoped reasons that a verifier
  can check against the bodies are the test. If C's reasons do not survive
  the verifier, the pick is not a voice recognition.
- Two models trained on overlapping corpora may share a house style that
  no niche created. A foreign-niche plant of the same two models is the
  test. If B in the foreign niche is still recognized as A's voice, the
  object is the shared pretraining style.
- A pass on `qwen2.5-coder:7b`, `gemma2:2b`, and `tev1` is a pass on
  three local models. It is not a pass on base models in general. The
  report names the triple.

The strongest case that a clean N6 fail would not show that voice is
model-local:

- The plant may have failed because B could not read the niche, not
  because the voice is bound to A. Act W on B, inside B's own planting of
  the same niche, separates those. If B cannot host the voice even when B
  is the only model in the niche, N6 was planted on a model that never
  held the voice.
- The third sample may be a weak judge. K-BASE exists so a C that cannot
  recognize A's own niche voice does not get to veto portability.

## 9. Limits of this note

- N6 was not run. No threshold in §4 was hashed as a live pre-registration
  for a new battery. The numbers are the proposed freeze.
- Probe 2 is incomplete and unscored.
- Probe 1 and the gemma2 distinctness counts were read from recorded
  databases on this desk. They were not previously written into
  `ROOMS-SIBLING-VERDICT.md`. The published sibling verdict remains the
  position-bias negative. The distinctness counts are an additional
  measurement of those same writings.
- No DNA coordinate file and no AlphaFold weights were used here. DNA and
  AlphaFold facts are cited from the grok2 and grok3 notes.
- yang ideation tools failed. No external brainstorm is incorporated.
- Cross-hardware replay of a life remains unmeasured on a second device.
- This note makes no claim that a voice is conscious, alive, or a self.

## 10. The sentence

A voice is a model-independent object only if a disposition recognized in
one base model's niche can be planted in another base model and recognized
by a third sample, under a frozen kill, after the writings are distinct,
the picks ignore slot, the reasons are scoped to the picker's niche, and
frozen authors fail the same test. That experiment has not been run. The
runs that exist show position bias, writing collapse, and a vacuous
referentiality measure, which is why the next deliverable is the
instrument, and why a later refutation of portability will still count.
