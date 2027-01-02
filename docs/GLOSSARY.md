# Glossary

Terms used across the vision and design documents, with what the evidence says
about each. A pointer is given for every entry; where a term is a metaphor the
evidence has already demoted, the entry says so.

## The design

**Adaptation loop** — a mind that accumulates knowledge (of the machine, of the
purpose, of the reader) and changes how the system behaves. The reframe from
"three content experts", which are substitutable. Vision §1.

**Triad / the three minds** — Ethos (hardware), Logos (application), Pathos
(user). The names follow the estate's canon. Vision §2.11 records that adopting
them was a decision, and that the document was first written against the inverted
mnemonic.

**Trunk** — the only channel the three minds share. Vision §4.

**Private state** — per-mind recurrent state the other two cannot read. The thing
the ablation tests. Vision §4.

**The private-state ablation** — the falsifiable criterion: does each mind's
private state predict something the other two cannot? Pre-registered twice in the
estate (`PREREGISTRATION-BATHTUB.md`, `PREREGISTRATION-C3.md`), never run.
Vision §4, §2.7.

**Band law** — a three-verdict rule in which the third verdict means *no priors*
rather than *low confidence*. Vision §2.9 calls it the most portable idea in the
document and notes that no threshold in the estate has a null branch, so it is
unclaimed prior art.

**Refusal stream** — a mind declining to assert what it cannot verify. Vision
§2.8: the vocabulary is real, the law is absent, and no refusal stream exists
anywhere in the estate.

**Budget / law / floor** — the three quantities that would make three minds
commensurable. Vision §2.8.

**Veto / `NotReached`** — in the estate's engines, `NotReached` still ships the
Logos output; only a veto blocks. For the reference harness the veto is external:
no mind holds it. Ethos can refuse on hardware feasibility and Logos can fail a
declared check; neither refusal is the veto. See `docs/ADR-001-veto.md`. The
older engines still disagree with each other; that disagreement is historical.
Vision §7, design §8.1.

**Synthesizer** — the component that combines the three minds; the design models
it as a sheaf diffusion. It has no counterpart in any repository. Design §2.2–2.3,
§8.4.

**Certified exit gate** — a gate that certifies when the model may stop.
Design §3.5.

**Blind-width head** — an output head whose width is not fixed in advance.
Design §3.6.

**Entropic optimal transport gate** — the differentiable consensus: the design
replaces a weighted sum of self-reported confidences with a transport problem
between the minds' marginals. Design §3.1; the weighted-sum version it replaces
is what `synesis` actually implements (§2.1).

**Upcycling** — re-partitioning an existing base model into the 3+1 block rather
than retraining. Design §4.1.

## The estate's substrate

**PLATO tiles and rooms** — the estate's storage vocabulary: a tile is a unit of
knowledge, a room is a scope of tiles. `p2-substrate.md`.

**Conservation law (γ, C = log₂(3))** — the claim that a quantity is conserved
across the ecosystem. Vision §2.12: three different meanings of γ and three of η
live in the code, and the 1.283 constant is a regression over ecosystem
statistics. It is a scaling relation, not a law; the design document still leans
on it as one and needs a correction entry.

**pythagorean48** — a codebook. The (48, u8) form has live consumers
(`fleet-coordinate`, `holonomy-consensus`, `aboracle`); the (60, 6-bit) form is
the one with exact closure. Whether to transcode at the boundary or migrate the
consumers is undecided. Design §8.3.

**Baton handoff** — the estate's protocol for passing work between agents.
`p1-consensus.md`.

**L0–L3 ladder** — a tier ladder for capability or cost. Vision §2.4: `synesis`
has a real one in `crates/synesis-models/src/hardware.rs`, `open-mind` has one,
and neither fits anything yet.

**`privox`** — a path dependency of `synesis` whose upstream repository exists
but is empty (HTTP 409). A shim built from `crates/synesis-privacy` is what makes
the workspace compile. `synesis-council.md`.

## Compilation

**Compile lineage** — what "compiled" means in this estate. Vision §2.5: the
observe → induce → crystallise → route loop is real in `zeroclaw-arena`, but
induction there is Monte-Carlo statistics, and `open-mind`'s routing half never
consults its own compiled artefact. `compile-lineage.md`.

**δ = 0 / frozen weights** — a compiled artefact with no adaptive headroom. Vision
§2.13: three witnesses agree that a compiled model needs a live channel, because
frozen weights cannot adapt.

## Hardware

**`sm_110a`** — the compute capability of Jetson AGX Thor's Blackwell GPU. Not
`sm_121` (which is GB10/DGX Spark), and renamed from `sm_101` in CUDA 13.0.
`frontier-hw-quant.md`.

**NVFP4 / MXFP6 / ternary** — the quantization formats the design considers.
Design §5; the verdicts are in `frontier-hw-quant.md`.

**273 GB/s roofline** — the memory-bandwidth ceiling the Thor spike measures
decode against. Design §9, `frontier-hw-quant.md`.
