# Research index

Sixteen scout reports, two machine-readable inventories, a claim ledger and a
play-test protocol. This file maps each artefact to the claim it supports, so a
reader can go from a sentence in the vision document to the evidence for it
without guessing.

## How to read these reports

Every report states its own method and its own notation. Three conventions recur:

- `[inference]` — the scout's reasoning, not something the source asserts.
- `[unverified]` / **unverified** — asserted somewhere, not confirmed by the scout.
- `[V]` / `[INFERENCE]` / `[UNVERIFIED]` — the same three states, used by the
  theory-paper extraction.

Quotes are verbatim and carry a path; line numbers are from the file as cloned.
Where a scout built or ran something to check a claim, it says so and says where
the scratch copy lives.

## Named code sweeps

These four were written to answer specific questions in vision §2, and §2 was
revised against them.

| File | Covers | Feeds |
|---|---|---|
| [synesis-council.md](synesis-council.md) | The harness being compiled: consensus arithmetic, the three agents, the hardware layer. Includes the empirical proof that the consensus path errors while the council path returns a failed consensus as success | §2.0, §2.4, §7 |
| [tripartite-lineage.md](tripartite-lineage.md) | The Rust/TS canon — `tripartite-rs`, `Tripartite1`, `Equipment-Consensus-Engine` and its PHP/Ruby ports, `baton-system`, `tripartite-room` — plus the absence of weights | §2.0, §2.15, design §1.1 |
| [sunset-ecosystem.md](sunset-ecosystem.md) | The role canon, the agent lifecycle and the conservation claims, across `sunset-ecosystem` and seventeen satellites | §2.2, §2.8, §2.11, §2.12, §7 |
| [compile-lineage.md](compile-lineage.md) | What "compiled" actually means here: `open-mind`, `engine-ensign`, and the estate's trainers | §2.5, §2.6, §2.14 |

## Pillar and unlisted-repository sweeps

Written before the named sweeps, against the original design brief.

| File | Covers | Feeds |
|---|---|---|
| [p1-consensus.md](p1-consensus.md) | Separation of powers, deliberative consensus, baton handoffs, closed-loop control | design §1.1, §3.1 |
| [p2-substrate.md](p2-substrate.md) | PLATO rooms and tiles, conservation-law variants, QUF/QuiltWire, JL+i8, rhythm | design §1.3, §3.2 |
| [p3-silicon.md](p3-silicon.md) | CUDACLAW, kev/flux, the ternary stack, PTX reality, thor-fp4 | design §5 |
| [unlisted-math.md](unlisted-math.md) | Fifteen ranked mathematics repositories outside the brief, a second tier, and a not-usable list | design §1.2, §3.3 |
| [unlisted-ml.md](unlisted-ml.md) | ML primitives, MoE routing, ternary/BitNet, early exit, trace-to-training pipelines, and the documented dead ends | design §4 |

## Paper-corpus extractions

| File | Covers | Feeds |
|---|---|---|
| [papers-core.md](papers-core.md) | `SuperInstance-papers` core ideas: TOPICS, the seed-proto set, papers 01–05, LEDGER, CHARTER, ARCHITECTURE | the paper-derived rows of §2 |
| [papers-engineering.md](papers-engineering.md) | `constraint-native-papers` and `flux-papers`: executed pre-registrations and EMSOFT-grade specifications | §2.7, §2.10, §8 precision |
| [papers-smp.md](papers-smp.md) | Spreadsheet, tile and seed-model-programming research in `SuperInstance-papers` | §2.5 |
| [papers-theory.md](papers-theory.md) | `papers`, `plato-papers`, `quilt-whitepapers`, extracted with explicit verification labels | §2.12, §2.13 |

## External frontier

Primary sources only — arXiv, Hugging Face model cards and configs, vendor
documentation, NVIDIA technical briefs. Vendor claims are marked as such.

| File | Covers | Feeds |
|---|---|---|
| [frontier-arch.md](frontier-arch.md) | LFM2/2.5/3, MoE upcycling, adaptive depth, hybrid conv/attention ratios, ternary and 1.58-bit models, discrete output heads, deliberation as layers | design §2, §4, §5 |
| [frontier-hw-quant.md](frontier-hw-quant.md) | Jetson AGX Thor specifications (`sm_110a`, FP4/FP8 rates, the 273 GB/s roofline), PTX on `sm_110a`, NVFP4/MXFP6/ternary verdicts | design §5, §9 |
| [frontier-theory.md](frontier-theory.md) | Differentiable voting and consensus inside networks, sheaf routing, optimal transport, invariants | design §2.3, §3.1 |

## The ledger

[claim-survival-ledger.md](claim-survival-ledger.md) is the join between the
vision document and the evidence. One row per paper-derived claim in §2, with
what would have confirmed it, what would have killed it, and — now that the
sweeps have landed — the verdict: `HOLDS`, `NARROWS`, `DIES` or `UNCLAIMED`.
It also scores the five expectations the document pre-registered, and carries two
sections on what the Rust-lineage and `synesis` sweeps added.

## Inventories

| File | Contents |
|---|---|
| [inventory-full.jsonl](inventory-full.jsonl) | All 5,539 repositories owned by the account, with description, language, size and dates |
| [inventory-superinstance.json](inventory-superinstance.json) | The same inventory as JSON |

These are the triage source for every sweep. They are large (1.5 MB and 248 KB)
and machine-readable; they are not meant to be read.

## The ideation panel — deferred, nothing was run

[ideation/](ideation/) holds two prompts and four notes recording that the panel
never ran. The configured deepinfra key authenticates — `GET /v1/models` returns
167 models including both allowed ids — but every completion returns
`402 Payment Required`, so the failure is balance, not credentials. No substitute
model was used. Re-running needs balance on the account behind that key, not a
code change.

## Moved out of this repository (2027-01-01)

The nightshift operation's log (`research/nightshift/`), the crate spikes
(`breakthroughs/rnd/`) and the committed working cache (`.research-cache/`) now live,
with their history and at the same paths, in the private repository
`SuperInstance/tripartite-lfm-workspace-archive`. Where a report below or a document
in `docs/` cites one of those paths, read it there.

## Known noise

- `ideation/Qwen-Qwen3-8-Max.md`, `ideation/moonshotai-Kimi-K3-1-Pro.md`,
  `ideation/zai-org-GLM-5-4.md` — three-line stubs recording a 402 for models
  outside the two this project is allowed to use.

None of these carry information. They are listed rather than deleted because
deleting tracked files is a decision for the maintainer.

## Play-test

[playtest/](playtest/) holds the protocol for a controlled comparison on real
work: four arms (one reviewer with no lens, three carrying the canon's lenses),
two stages, ground truth established by the coordinator. Findings are not written
yet; see [playtest/PROTOCOL.md](playtest/PROTOCOL.md) for what it can and cannot
show.
