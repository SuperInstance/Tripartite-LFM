# ESTATE SCOUT — SYNERGY + NOVEL PROJECT IDEATION (2026-12-31)

Fresh scout of SuperInstance (GitHub user, crates.io user id 398500). **1112 crates.io crates,
4000+ GitHub repos**, multiple agent lanes pushing daily. quilt-atlas regenerates the living
map every 6h. This note records what OTHER lanes are building, where our work intersects,
and novel projects that compose the estate. [verified-by-fetch] for repo/README reads;
[scratch] for ideation; kills proposed, not yet pre-registered.

## Clusters observed (the estate's shape)
1. **Integer developing mind**: dianoia (domain-blind mind that develops understanding in pure
   integers; earned log-odds weights, discovered concepts via integer mutual information,
   emergent annealing, closed reason grammar, PLATO room-format salted commitments,
   identity digest = current understanding; one mind many worlds via facets), tiny-chess-agent
   (one shared weight matrix, canonical SHA-256 identity), plato-room-core (room event-log).
2. **Digest-defined determinism**: spasim-gpu (frozen spec/v1 + golden KAT, bit-exact CPU↔CUDA
   sm_110a, dyadic i64 fixed-point, no floats/atomics/unordered reductions — 'a kernel that
   disagrees is a different universe'), determinism-cert (claim-classed cross-device consistency:
   bit-identical / bounded-agreement, verifier re-derives verdict, in-toto), perspect
   (perspectives as measurable values, grades encodings decorative/partially/legible,
   reproduces spasim-matrix E5 bit-exactly), spasim-matrix.
3. **Quilt / federation**: quilt-atlas (living map), quilt-mhs (Anthropic Model Hardware
   Standard, MockMHS + conformance), quilt-pincher (reflex engine, cloud/workstation/ESP32),
   quilt-elf (Cloudflare Workers housekeeping), fleet-cell/fleet-evidence (fleet JSON →
   quilt-cell records, hash-chained witness-tape).
4. **Fluid/PDE/conservation**: lau-fluid-dynamics, cfd-rs, wave-conservation, lau-conservation-laws,
   lattice-climate, quilt-fluidics, finite-difference-pde, numerics-ode, sheaf-laplacian,
   harmonic-analysis, fft-core.
5. **Agent coordination (musical)**: agent-counterpoint, agent-choir, agent-call-response,
   agent-cadence, agent-rhythm, agent-harmonic-field, agent-field (Dec 29), entropy-flow-rs
   (Dec 29), lau-ecosystem-unified (Dec 29), superinstance-splay-tree (Dec 29).
6. **Exact-math substrate (our lane + siblings)**: interval-core, continued-fractions,
   cyclotomic-exact, deterministic-transcendental, e-process, root-lattices, phi-lattice,
   honest-core, receipt-ledger, polyglot-conformance, constraint-vacuity-lint, receipt-explorer.
7. **GGUF/quantization**: gguf-mmap, fleet-cert, fidelity-cert, weight-diff, moe-scan,
   nvfp4-codec, expert-forge, ternary-engine-q32, ternary-tensor-parallel.

## Where our recent work intersects (synergy map)
- **GPU E3/E4 (integer island holds, float order-sensitive, roofline falsified)** → feeds
  spasim-gpu (digest-defined bit-exact sim), determinism-cert (claim-classed device certificate),
  polyglot-conformance (cross-substrate identity). Our RTX 4050 measurement is a new device
  anchor for the island claim.
- **rooms v2 (niche/voice/development reframe) + the sibling negative (frozen gemma2:2b
  position bias)** → dianoia is a mind that GENUINELY develops, is integer/deterministic, and
  already speaks PLATO room-format commitments. It is the developmental agent rooms v2 needs.
- **constraint-vacuity-lint + metric-scaffolding audit + frontier (mpc D2 fixed)** → quilt-atlas
  maps the estate; an honesty oracle could walk it. gitpp-oracle is the pattern (continuous
  differential conformance, append-only ledger, fails closed).
- **perspect (legibility grading, E5 battery)** → rooms recognition (is a voice legible to a
  reader?) and the still-open E5 contact-sheet human verdict.

## Novel project ideas (ranked; compose OUR crates by version, zero deps at leaves)

### 1. dianoia-rooms bridge — developmental recognition in a niche (STRONGEST)
What: run the rooms sibling/recognition experiment with dianoia minds (which develop) instead
of a frozen LLM. A mind develops in a rooms niche; its identity digest IS the voice address;
its closed-grammar reason commitments are the recognition signal; another mind recognizes the
concept vocabulary. Composes: dianoia + rooms + plato-room-core + witness-receipt + receipt-ledger.
Novel claim: recognition emerges across developing integer minds in a shared niche, where it
FAILED for a frozen LLM (position bias). The v2 thesis (unit = niche, voice = niche property)
tested with an agent that actually accumulates understanding. Pre-registered kill: cross-pick
matrix diagonal must not dominate AND reasons must be concept-referential AND no position
artifact; a frozen-mind control must fail where a developing mind passes. Why now: directly
resolves the rooms sibling negative and operationalizes v2 N1/N2/N5 with existing organs.

### 2. recognition-cert (voice-cert) — claim-classed recognition certificate
What: generalize determinism-cert's claim-classing to recognition. A certificate names its
class: voice-recognized / position-bias / generic-preference / insufficient-evidence; records
the cross-pick matrix WITH denominators, a reason voice-referentiality score, the novel-criterion
result; the verifier re-derives the verdict from the rows (never trusts the stored verdict).
Composes: determinism-cert (pattern) + rooms (rows) + witness-receipt + honest-core + perspect
(reader accuracy). Novel claim: 'recognized' is never a bare adjective — it is a claim class
with a constructible failure mode (the sibling negative becomes a position-bias certificate).
Kill: a forged voice-recognized cert with a position-bias matrix must be refused by the verifier.
Why now: the falsifiable instrument the rooms v2 thesis lacks; turns the negative into a typed
receipt. Pairs with idea 1.

### 3. integer-island device certificate — package GPU E3/E4 as a portable receipt
What: turn the RTX 4050 measurement into a determinism-cert claim-classed certificate
(bit-identical class: INT8 MMA + reduction, 100 launches 0 divergence, GPU==CPU oracle digest;
float control: bounded-agreement FAILS, order-sensitive). Other devices reproduce it; the
verifier re-derives from per-device values. Composes: determinism-cert + spasim-gpu (digest
discipline) + honest-core + the gpu-mma-roofline kernels. Novel claim: a device-anchored
integer-determinism island certificate with the float control baked in — 'this card's integer
path is an island, its float path is not', falsifiable per device. Kill: a device whose INT8
MMA diverges across launches or disagrees with the CPU oracle must fail bit-identical class.
Why now: our GPU result is fresh and un-packaged; this makes it a reusable estate organ.

### 4. estate honesty oracle — fleet-wide vacuity/overclaim conformance
What: a continuous oracle (gitpp-oracle pattern) that walks quilt-atlas's map, runs the D1–D5
vacuity lint + the two-number companion check on each crate's published claims, and emits an
append-only honesty receipt per crate (fails closed). Composes: quilt-atlas (map) +
constraint-vacuity-lint + the metric-scaffolding corrections + honest-core + receipt-ledger.
Novel claim: the whole 1112-crate estate gets a live honesty conformance surface, not a
one-off audit; the mpc-certified D2 class of defect is detected automatically. Kill: a crate
whose headline rate denominator includes the checker loop (the 5 metric-scaffolding cases)
must be flagged; a clean crate must pass. Why now: scales our audit work to the estate; the
atlas already enumerates the frontier.

### 5. perspect-gated recognition — legibility before judgment
What: grade each candidate writing's encoding with perspect (decorative/partially/legible)
BEFORE the rooms favorite test; test whether recognition failure is partly a legibility problem
(the reader can't see the voice). Composes: perspect + rooms + the E5 battery. Novel claim:
recognition is gated on legibility — a voice not legible to the reader cannot be recognized,
and the sibling negative may be a legibility artifact as much as a position bias. Kill: a
legible encoding must yield higher voice-referential recognition than a decorative one at the
same seed. Why now: connects the open E5 contact-sheet verdict to rooms; cheap probe.

### 6. niche-lineage sedimentation organ — the v2 spine
What: build v2 N3/N4 as a receipt-ledger fold: a niche is a receipt-chain context; recognition
density is a fold over recognition receipts; sedimentation is a policy-chain-gated compression
triggered when density crosses a pre-registered threshold. Composes: receipt-ledger +
origin-receipt + relay-receipt + policy-chain + budget-meter. Novel claim: lineage is the
artifact (forkable/breedable), consolidation is sedimentation gated on recognition density not
a cron. Kill: a voice recognized by 1 seed must NOT sediment; 5 seeds in 3 niches must. Why
now: the v2 architecture's load-bearing layer; ideas 1/2 produce the recognition receipts it folds.

## Routing note
MiniMax Token Plan probe (interval-core docs fix) is RUNNING post-restart (not instant-2056) —
quota likely reset on the new day; builders can route to Flash/M4 again. Grok tmux desks died
with the WSL restart (grok CLI at ~/.local/bin/grok); re-launch or route to MiniMax. GPU bridge
UP — fire.sh reusable for further device experiments.
