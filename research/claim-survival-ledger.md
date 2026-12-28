# Claim survival ledger — paper-derived claims in TRIPARTITE-LFM-VISION.md §2

**Purpose.** The paper corpus was over-weighted relative to the working repositories. This ledger
records, for every paper-derived claim currently standing in §2 of the vision document, what would
confirm it against code and what would kill it. When the code scouts land, the revision is mechanical:
walk the table, mark each row, and rewrite §2 accordingly.

**Status key.** `PENDING` — awaiting a code scout. `HOLDS` — confirmed against code.
`NARROWS` — true but needs restating in narrower terms. `DIES` — contradicted by code.

**Source type.** *sketch* = `SuperInstance-papers` / `plato-papers` / `quilt-whitepapers` design
documents. *working* = a repository with real commits, experiments or CI.

---

## The claims

| # | Claim in §2 | Source | Type | Confirms if | Kills if | Settled by |
|---|---|---|---|---|---|---|
| 2.1 | The three minds can be treated as forecasters scored under a strictly proper rule | `mcode-pack.md`, `05-system-three.md` | sketch | synesis or the lineage already scores forecasts against outcomes | no repo scores a forecast; the triad only votes on confidence | synesis scout, lineage scout |
| 2.2 | Private state is "already written in weight form" (Hebbian `Δw = η·x·y·corr`, decay `e^(−λt)`) | `WEIGHT_SYSTEM_SPECS.md`, `PATTERN_INDUCTION_SPECS.md` | sketch | a repo implements the Hebbian weight graph or pattern induction | the specs have no implementation anywhere | compile-lineage scout |
| 2.3 | The hardware mind needs no global clock (cycle constraint, rate-based state) | OCDS white paper | sketch | origin-relative frames are implemented and used | no implementation exists | lineage scout |
| 2.4 | The corpus already supplies the cost model (`α·ComputeOps + β·MemoryBytes + γ·ModelInferenceCost`) and the L0–L3 ladder | `TILE_COMPILATION_RESEARCH.md`, `CELL_ONTOLOGY.md` | sketch | synesis has real hardware tiering that supersedes it | synesis-manifests tiering is the real mechanism and the paper's cost model is unused | synesis scout |
| 2.5 | The tile algebra is bookkeeping a compiler already does; the observe→induce→crystallise→route loop is what compiles | scout judgement over SMP corpus | judgement | confidence-cascade and pattern induction are real code; the loop is implemented | the loop is as stubbed as the distillation pipeline | compile-lineage scout |
| 2.6 | The corpus has never run its own pipeline — no loss function, stub training bodies | `DISTILLATION_PIPELINE.md` | sketch (negative) | — | any repo in the estate has a real loss function and training loop | compile-lineage scout |
| 2.7 | The private-state ablation is already pre-registered and unrun | `constraint-native-papers` | **working** | pre-registrations and freeze artefacts still absent | `RB1/` or `E4/` artefacts exist | already verified by engineering scout |
| 2.8 | Budget / law / floor with a refusal stream is the observable that makes three minds commensurable | `constraint-native-papers` | **working** | executed experiments and refusal counts stand | — | already verified; survives |
| 2.9 | The band law gives three verdicts, and OPEN is the one designs get wrong | `WP-12`, `WP-03`, `WP-08` | sketch | the comparator module exists with its tests and byte-pinned vendored copy | WP-12 is prose with no runnable module | lineage scout, compile-lineage scout |
| 2.10 | Exactness buys cross-machine agreement, not drift-freedom; and exact-integer GPU training is a measured NO-GO | `plato-papers/series`, `papers/09-exact-training` | mixed — series is *sketch*, 09 is **working** | the five-device checksum and the GPU NO-GO stand | — | already verified; survives |
| 2.11 | The triad vocabulary is not in the corpus | org-wide search | negative | — | the triad is pervasive in *code* (synesis-agents, tripartite-agent, Equipment-Consensus-Engine) — then the claim narrows to "absent from the papers, pervasive in the code" | lineage scout, synesis scout |
| 2.12 | Four different conservation laws share γ, and `C = log₂(3)` is entailed by choosing a 3-state alphabet | `papers-core` scout | sketch + scout inference | only one law is implemented anywhere | a repo implements one of them and it is load-bearing | lineage scout |
| 2.13 | Frozen weights are δ = 0, so a compiled model needs a live non-crystallised channel | `papers/57-anomalous-conservation` | sketch | no code contradicts it | a repo shows frozen weights adapting | compile-lineage scout |

---

## Expected outcomes, stated in advance

Recorded before the scouts report so the revision cannot be rationalised after the fact.

1. **§2.11 will narrow, not die.** The papers do not contain the triad vocabulary, but the code
   plainly does — `synesis-agents` is literally titled "Agent persona specifications: Pathos, Logos,
   Ethos". The honest revision is that the triad is absent from the papers and pervasive in the code,
   which makes the role-canon question answerable rather than open.

2. **§2.6 is the most fragile claim and the most important.** If any repository in the estate contains
   a genuine loss function and training loop, then the estate's *code* is ahead of its *papers*, and
   §5's central claim — that the loss is the unclaimed contribution — must be rewritten. This is the
   single question with the highest chance of overturning a load-bearing part of the design.

3. **§2.4 will likely be superseded.** `synesis-manifests` exists specifically for hardware capability
   manifests and tier calculation. If it is real, the hardware mind's cost model should be derived
   from synesis rather than from a tile-compiler research document.

4. **§2.7, §2.8 and the `papers/09-exact-training` half of §2.10 should survive intact**, because they
   come from repositories with executed experiments, committed results and checksums. These are the
   parts of the paper sweep that were not sketches, and they should not be discounted along with the
   rest.

5. **§2.1, §2.2, §2.3 and §2.13 are paper-only arguments with no code behind them.** Whatever the
   scouts find, these should be relabelled in §2 as *design proposals* rather than as descriptions of
   what the estate already does. That relabelling is the largest single correction the rebalance
   requires, and it does not depend on the scouts' results.

---

## Not yet audited

- §3 architecture, §4 ablation criterion, §6 real-world situations, §8 precision, §9 external layer.
  These are design proposals rather than corpus claims, but §8's precision table cites frontier
  hardware research and should be re-checked against the measured Thor results in
  `papers-engineering.md` §4.
- `TRIPARTITE-LFM-DESIGN.md` (v0.1) still leans on the PLATO conservation law as a law. §2.12 shows
  it is a scaling relation. The design doc's corrections table needs an entry.