# Tripartite-LFM

A design proposal for a native model that carries its own deployment context as
first-class state: what machine it is on, why it is running, and who is reading.
Three adaptation loops — **Ethos** (hardware), **Logos** (application), **Pathos**
(user) — share one trunk, and each keeps private state the other two cannot read.
The target is NVIDIA Jetson AGX Thor.

Alongside the plan, this line has shipped 78 published Rust crates + 2 PyPI packages (ledger API-verified 2026-12-31), and a
conformance-corpus discipline: the full ledger is [docs/PUBLICATIONS.md](docs/PUBLICATIONS.md), and
[docs/VERIFY.md](docs/VERIFY.md) lists the exact commands to reproduce every headline number on
your own machine, without our hardware or API keys.

**This repository now contains a reference harness, and it still does not contain
a trained triad.** The harness in `tripartite/` runs on the Jetson AGX Thor: it
measures the machine, forecasts cost, calls a trunk that is actually present,
checks a declared goal, and records a witness. Nothing here has been trained.
The private-state ablation in §4 of the vision document has never been run. The
harness keeping three kinds of state apart is not that test. How to run it on
this Thor is in [docs/RUN.md](docs/RUN.md). What the first run measured is in
[docs/THOR.md](docs/THOR.md). Vision §15 records what that run changed.

## Start here

| If you want | Read |
|---|---|
| The argument, and what the evidence killed | [TRIPARTITE-LFM-VISION.md](TRIPARTITE-LFM-VISION.md) |
| Which claims survived contact with code | [research/claim-survival-ledger.md](research/claim-survival-ledger.md) |
| The v0.1 architecture the reframe superseded | [TRIPARTITE-LFM-DESIGN.md](TRIPARTITE-LFM-DESIGN.md) |
| The evidence base, file by file | [research/README.md](research/README.md) |
| What agents found doing real work | [research/playtest/PROTOCOL.md](research/playtest/PROTOCOL.md) — in flight |
| What has been published to crates.io | [docs/PUBLICATIONS.md](docs/PUBLICATIONS.md) |
| Estate README-vs-code honesty audit (31 repos, A/B/C grades) | [docs/ESTATE-AUDIT-2026-12-30.md](docs/ESTATE-AUDIT-2026-12-30.md) |
| The vocabulary | [docs/GLOSSARY.md](docs/GLOSSARY.md) |
| What is undecided, and what would settle it | [docs/OPEN-QUESTIONS.md](docs/OPEN-QUESTIONS.md) |
| How to run the harness on Thor | [docs/RUN.md](docs/RUN.md) |
| What this Thor measured | [docs/THOR.md](docs/THOR.md) |

## What moved out

On 2027-01-01 the workspace material that had collected here was split out: the
crate spikes (`breakthroughs/rnd/`), the nightshift operation's log
(`research/nightshift/`) and the committed working cache (`.research-cache/`). They
live, with their history and at the same paths, in the private repository
`SuperInstance/tripartite-lfm-workspace-archive`. Every spike that became a published
crate also has its own repository, built from the published tarball. Older paths
quoted in `docs/` and `research/` resolve there.

## What the evidence changed

The design began as three content experts mixed by a router. The evidence forced
a different shape: three **adaptation loops** with private state, not three
substitutable experts. That reframe is vision §1; the evidence behind it is §2,
and every §2 subsection now carries an **In code:** verdict.

The largest correction is §2.0. The harness this design proposes to compile —
`synesis` — never calls a model. Its consensus engine has no call site, its
council is dead code, its CLI returns constants, and the workspace does not build
without a shim for an empty dependency. Across the whole Rust lineage there are
zero model calls, zero loss functions, zero training loops and not one learned
parameter.

The ledger records what that does to the claims. Of sixteen rows: **two die**,
**six narrow**, **four hold**, **three are unclaimed** (proposals with no prior
art, which is a stronger position than a claim that collides with existing code),
and one is a finding rather than a claim.

## How evidence is weighted

Working code is primary. The paper corpus is secondary: by its own reviewers'
account much of it is notation or metaphor, and it is worth reading only for
nuggets the code does not state and negative results the code does not record.
Two exceptions are load-bearing and are not sketches — `constraint-native-papers`
(executed pre-registrations, a bit-identical lattice trainer across five devices)
and the proofs in `plato-papers/series`. Where §2 cites a paper, read it as a
pointer to be checked against code, not as the finding itself.

## The canon

The triad's names follow the estate's canon: **Ethos** is the hardware-centric
mind, **Logos** the application-centric mind, **Pathos** the user-centric mind.
Vision §2.11 records that this is a decision, and that the document was first
written against the inverted mnemonic. What is still open is where the **veto**
lives: `sunset-ecosystem` puts it in Logos, `synesis` in Ethos, and §7 has to
state this design's own.

## The test that decides it

If all three minds' knowledge lives in the shared trunk, they are an illusion —
three heads reading one representation. So each mind gets private recurrent state
the others cannot read, and the test is sharp: *does each mind's private state
predict something the other two cannot?* If ablating one degrades all three, the
minds have collapsed into one, and the honest move is to say so and simplify.
Vision §4; the estate's own pre-registrations ask the same question and have
never been run (§2.7).

## What exists, and what does not

**Exists.** 5,539 repositories triaged; four named code sweeps (the harness, the
Rust lineage, the lifecycle cluster, and what "compiled" actually means here); five pillar and
unlisted-repository sweeps; four paper-corpus extractions; three
external-frontier sweeps; a ledger carrying a verdict for every paper-derived
claim in §2. Sixteen reports, 10,289 lines.

**Exists, as a harness.** Instrumentation of this Thor. A reference runtime with
Ethos forecasts, Logos checks, Pathos form, an external veto, a witness chain,
and a fuel ledger. A sealed ablation pre-registration in
`prereg/private-state-ablation.md`.

**Does not exist.** Any training. A run of the ablation. The NVFP4 throughput
spike. A Logos checker for open-ended prompts. A Pathos model beyond form and
consumption counts. The strongest objection in the document (§10) is that the
first real build may be **one genuine mind and two placeholders**. The harness
is built that way on purpose: Ethos is measured, Logos can return OPEN, Pathos
can change form only.

## Repository layout

```
TRIPARTITE-LFM-VISION.md   the argument, including §15 from the first Thor run
TRIPARTITE-LFM-DESIGN.md   v0.1 architecture: the 3+1 block, the losses, the Thor blueprint
tripartite/                the reference harness
policy/                    the arbitration document the harness loads
prereg/                    the sealed private-state ablation
docs/                      glossary, open questions, Thor measurements, run notes
research/                  scout reports, the claim ledger, inventories, the play-test
tests/                     harness invariants
```

## Licence

Apache-2.0. See [LICENSE](LICENSE).
