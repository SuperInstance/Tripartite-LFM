# P3/P4 — Peer-to-Peer Execution, CUDACLAW Doctrine, Bare-Metal Silicon, Quantization, Edge Compilation

Scout: Explore (read-only). All claims below were verified by reading the actual repos
(via `gh api` file reads and shallow clones into `/tmp/p3`). Anything not verifiable is marked
"unverified".

---

## 1. CUDACLAW doctrine — canonical statement, witness log, coordination without a coordinator

**Canonical doc:** `SuperInstance/kev-substrate-competition/CUDACLAW_DOCTRINE.md` (filed by Mavis,
2026-09-22, quoting Casey). This is the only full doctrine document found. Pointer files:
`SuperInstance/kev-substrate/CUDACLAW_POINTERS.md`, `SuperInstance/kev-substrate-mojo/CANON.md`,
`SuperInstance/kev-substrate-mojo/README.md`.

**One-line definition** (`kev-substrate-mojo/README.md`, "The CUDACLAW doctrine"):

> "CUDACLAW = **CUDA** + **PTX** + **CLAW**. The claw: many legs doing independent work, peer-to-peer, no central coordinator. A pod, not a pack."

Doctrine decomposition (CUDACLAW_DOCTRINE.md): CUDA = NVIDIA compute framework; PTX = "Parallel Thread
eXecution, the IR that lets you target specific SM architectures"; CLAW = "like a crab: many legs, no
hierarchy, all working at once."

**"Conventional (pack) vs CUDACLAW (claw)" table**, verbatim from the doctrine:

| Conventional | CUDACLAW |
|---|---|
| One big kernel | Many small substrate-cell kernels |
| Synchronous barriers | Async, fire-and-forget with witness-log |
| ThreadIdx = position | CellId = position (substrate carries semantics) |
| Shared memory = coordination | Witness-log = coordination |
| Block size = optimization | Cell graph = optimization |
| One SM, one purpose | Many SMs, one substrate |

**"Many legs doing independent work" operationally** (doctrine, "Why this fits kev-substrate"):

- Each *decision* is its own cell = its own small kernel.
- State tokens are loaded once into a "substrate shared memory" (the witness-log).
- Each cell reads from the substrate, computes its decision, writes its witness.
- "No global sync needed — the substrate IS the shared state."
- Horizontal: many cells run in parallel, each one independent.
- This maps to kev's `option_isolation=True` mode (per-option sub-branches), extended to per-cell.

**Witness-log / prev_hash chain — exact structure.**
`kev-substrate-mojo/src/substrate/cell.mojo:16-48`:

```mojo
struct Cell:
    var id: String
    var conversation_id: String
    var prev_hash: String  # hex
    var hash: String       # hex
    var cell_type: String
    var state: String      # JSON
    var source: String
    var timestamp_ms: Int64
```

- Hash is FNV-1a 64-bit over the canonical concatenation
  `id|conversation_id|prev_hash|cell_type|state|source|timestamp_ms` (`cell.mojo:42-46`).
- `fnv1a_64` (`src/substrate/fnv1a.mojo:12-21`): offset basis `0xcbf29ce484222325`, prime
  `0x100000001b3`, XOR-then-multiply per byte. Fleet canary for "café Δ 日本語" =
  `0x024a555471370b18d` (`fnv1a.mojo:1`, `CANON.md`).
- `format_hash` emits `0x` + 16 hex digits **most-significant nibble first**; the file records a
  2026-09-30 bug fix where the original loop emitted nibbles LSB-first and produced reversed hashes
  (`fnv1a.mojo:38-44`).
- Chain property: "The chain forms a witness-log: every cell knows what came before it."
  (`cell.mojo:11`).
- Cell types named in the docstring: `'canon', 'witness', 'observation'` (`cell.mojo:7`).

**Coordination without a coordinator** (`kev-substrate-mojo/README.md`, "Connection to CUDACLAW"):

- `Cell` = one leg of the claw; `prev_hash` chain = the body the legs share; the substrate worker =
  the shore the claw grips; the witness-log = the coordination without coordinator.
- The five-step call flow: (1) one leg calls kev for inference, (2) same leg builds a Cell, (3) same leg
  POSTs to substrate, (4) the substrate updates its witness-log, (5) next call sees the new state
  automatically ("leg reads body, no sync needed"). "The claw walks. The body holds. The shore doesn't move."

**Horizontal-abilities benchmark** (doctrine):

```
horizontal_score = (cells_per_second × calibration_quality) / (cost + power_draw)
```
with `calibration_quality` = Brier score on the held-out suite (lower is better), `cost` = $/1M cells,
`power_draw` = watts under benchmark load.

**Related but distinct (do not conflate):** `SuperInstance/cudaclaw` (Rust+CUDA persistent-kernel
dispatch library) is the *implementation* named after the doctrine, not the doctrine itself:
`cudaclaw/README.md` documents a GPU-resident persistent worker kernel polling a lock-free command
queue in unified memory (`Command` = 48 bytes, `CommandQueueHost` = 49,192 bytes, 1024-slot ring
buffer), warp-level dispatch of 32 agents per warp scheduler, and `__nanosleep(100)` yield in the
poll loop. Its own README is careful: sub-µs dispatch and 10–100× throughput are **design targets, not
measurements**; the host push latency is the only measured number, and "with no GPU the collector
returns simulated numbers". The GPU-side cell model is `kernels/smart_crdt.cuh`: `struct Cell` is
`__align__(32)`, exactly 32 bytes (`double value; uint64_t timestamp; uint32_t node_id; CellState
state; uint32_t padding[3]`), `CellState` = ACTIVE/DELETED/CONFLICT/MERGED/PENDING, and conflicts
resolve by Lamport timestamp with node-id tiebreak (`compare_timestamps`, higher node id wins) via
64-bit `atomicCAS` on a spin loop (max 1000 spins, `__nanosleep(10*spin_count)` backoff every 10
spins). `cudaclaw/CHARTER.md` is only a 15-line vessel charter ("Mission: GPU-accelerated SmartCRDT
orchestrator using persistent CUDA kernels with warp-level parallelism").

**Neural analogue for Tripartite-LFM:** the 3+1 MoE block = one "leg"; the weighted-consensus router
= per-cell routing decision; the witness-log = an append-only hash chain over the block's decision
records (prev_hash = FNV-1a over the canonical decision tuple) so that a run is auditable without a
central scheduler; "no top-down scheduler" = no global token-level barrier in the router, i.e. the
router's weights are read from a shared substrate state rather than computed by a coordinator.

---

## 2. kev-substrate-mojo — SplineSnap and QuantumEther

Repo: `SuperInstance/kev-substrate-mojo` (Mojo port of `SuperInstance/kev-substrate`), 6 source
files + 5 test files, all "drafted" per CANON.md status list — **Mojo toolchain access, compile+run
tests, and FNV-1a parity are all unchecked boxes**, i.e. the port is unbuilt/unverified.

### SplineSnap (`src/splines/snap.mojo`)

```mojo
struct SplineSnap:
    var snap_id: String
    var t: Float64          # time coordinate (t-minus style)
    var position_x: Float64 # position in question space
    var position_y: Float64 # confidence is y, or second dim
    var question: String
    var answer_type: String # "noul" | "choice" | "score"
    var answer_value: String
    var confidence: Float64
    var basis: String       # quantum basis
    var extra_dims: String  # JSON dict (duck/batten, etc.)
```

State-transition rules (exact thresholds):

- `is_duck()` = `confidence >= 0.7` — "high-confidence (≥ 0.7) precision plug in a known gap".
- `is_batten()` = `confidence < 0.7` — "low-confidence (< 0.7) spacer that organizes, doesn't fill".
- `classification()` is three-valued, not two: `>= 0.95 → "skip"` ("trust the substrate, no snap
  needed"), `>= 0.7 → "duck"`, else `"batten"`.
- `make_snap()` (`snap.mojo:73-81`): `snap_id = "snap-" + current_nanos()`,
  `t = current_nanos()/1e9`, `position_x = (hash(question) % 1000)/1000.0`, `position_y = confidence`,
  default `basis = "|+⟩/|−⟩"`.
- Free function `classify(confidence)` (`snap.mojo:84-90`) duplicates the same three-way rule.

### QuantumEther (`src/quantum/ether.mojo`)

**This is the single biggest gap between the brief and the code.** The "multi-basis projection" is a
deterministic mock, stated in the source itself:

```mojo
    def measure_in_basis(self, basis: String) -> Tuple[Int, Int]:
        # Simplified deterministic mock for compile-test
        # Real impl would sample from |amplitude|^2 probabilities
        if basis == "Z":
            return (0, 0)  # Bell correlation: same outcome
        elif basis == "X":
            return (0, 0)  # In X basis, |Φ+⟩ = (|++⟩ + |--⟩)/√2 → same outcome
        elif basis == "mixed":
            return (0, 1)  # Mixed basis → anti-correlation
```

The only real math present: `BellState` holds the four real amplitudes of |Φ+⟩ = (|00⟩+|11⟩)/√2 with
`inv_sqrt2 = 0.7071067811865475`; the docstring claims "Every room (every perspective) sees the same
maximally-entangled Bell state" and "the unmeasured space IS the substrate". But there is **no
superposition, no measurement probability sampling, and no basis-change (Hadamard) matrix** — the X
branch even returns the same outcome as Z while claiming (++|--)/√2. The claim "X basis should see 00,
01, 10, 11 with equal probability" is documented in the docstring but contradicted by the code.

**Neural analogue:** SplineSnap's duck/batten/skip triple is a *routing/anchor policy*: "duck" = a
confident anchor point (analogous to a GQA global anchor), "batten" = a low-confidence spacer that
organizes without filling (analogous to LIV gated-conv short-window state), "skip" = the substrate
already knows, so no snap needed (analogous to bypassing the local block entirely). The
confidence→class map is the closest existing artefact to a differentiable trust gate.

---

## 3. flux-mesh / flux-isa-* — transport, adaptation, autonomy, ISA semantics, version negotiation

### flux-mesh (`SuperInstance/flux-mesh`) — specification-only repo (no Rust crate)

`SPEC.md` = "Common Space Pattern — Formal Specification": 12 invariants, operational semantics
(agent cycle, One Delta signal, port selection), 22/22 tests "verified against live fleet" (claimed).

Core objects: Room, Tile, **Port** (`SPEC.md:68`), Agent, Blind-Width Function.

Port is a capability boundary that declares its physics:

```
Port = { name, capability (analytical|creative|reasoning|implement|openclaw),
         provider, model, physics }
PortPhysics = { latency_ms, latency_std_ms, cost_per_1k, reliability[0,1], throughput, bottleneck }
```

Invariants P1 (declared physics: `latency_ms ≥ 0 ∧ reliability ∈ [0,1]`) and P2 (capability coverage:
every capability has ≥1 port).

**Blind-Width Function** `B: Agent × Role → [0,1]`, `B(a,r) = r.blind_width`, drives:
`context_size = B(a,r) × max_context`; `speed = max_speed × (1 − B(a,r))`;
`threshold = base_threshold × (1 − B(a,r))`; port-selection bias toward cheaper ports as B→0 and
more capable ports as B→1. Invariant B1 (monotone in role width), B2 (One Delta convergence:
as compiled-script coverage grows, B → 0, so perception fires less and the system converges to
hardware speed for known patterns).

**Transport/adaptation** (`FLUX-MESH.md`): "The system doesn't care if nodes are connected over the
internet or sitting on the same RAM or linked by LiDAR or radio or Bluetooth or smoke signals and
cameras. FLUX adapts the protocol. The rooms port to each other." Core principle (line 52): "FLUX is
not just a constraint language. It is the universal protocol adaptation layer." Adaptation layers:
Protocol Adaptation, Language Translation, Hardware Abstraction. Implementation phases: Phase 1
protocol matrix, Phase 2 plugin architecture (nodes "discover nodes and negotiate protocols
automatically"), Phase 3 automation compiler. Universal invariant (line 195): "Every room speaks FLUX.
Every room is reachable through the mesh. The transport doesn't matter — FLUX adapts."

### flux-isa-authority (`SuperInstance/flux-isa-authority`) — 807-line Python arbiter

Purpose: resolve "fatal opcode numbering conflicts between VM implementations" (Python `flux-runtime`
vs Go `greenhorn-runtime` assigning different numbers to the same instruction → compiled bytecode
becomes unrunnable across implementations).

Components: `OpcodeRegistry` (single source of truth), `ConflictDetector`, `ArbitrationEngine`
(strategies: oldest-wins, voting, largest), `VersionNegotiator`, `CanonicalISAStore`,
`MigrationPlanner`.

Conflict detection has three passes: `_find_number_collisions`, `_find_mnemonic_divergences`,
`_find_format_mismatches` (`arbiter.py:268/299/330`). Versions are content-addressed:
`ISAVersion.compute_hash()`; "Old versions are never modified" (`arbiter.py:649`).

**Version negotiation** (`arbiter.py:533-630`): `CapabilityAdvertisement {isa_version, ...}` with
`compatible_with()` and `compatibility_score()`; `VersionNegotiator.negotiate()` is "analogous to
TLS version negotiation" and returns the agreed version plus `suggested_version` =
`min(caps_a.isa_version, caps_b.isa_version)` (string min — **not** semver-aware), plus
`_detect_limitations()` and a `fleet_compatibility_matrix()`.

### flux-isa-thor — **empty.** Tree is only `.gitignore` + `LICENSE`; size 1 KB; archived=true;
description "Preserved workspace artifact". The real Thor ISA work moved into
`SuperInstance/flux-vm-core`: "**One FLUX machine. mini / std / edge / thor are resource profiles of
it, not separate VMs.**" 50 opcodes, `Profile::MINI/STD/EDGE/THOR` = capability tier + budgets
(stack `STACK_CAP=256`, cells `CELL_CAP=256`, calls `CALL_CAP=64`, outputs `OUTPUT_CAP=64`; fuel
MINI 4,096 / STD 1,000,000 / EDGE 10,000,000 / **THOR 100,000,000**). Semantics: "state' = step(state,
opcode) under a per-profile budget", `fuel_used + fuel_remaining == budget` (conserved, auditable).
Two historical ISA dialects disagreed on `ADD` (0x01 mini vs 0x10 edge/std/thor vs 0x09 v3).
Determinism: the step function reads no clock, no randomness, no host state; NaN never silently
truthy; a run succeeds only by reaching `HALT`.

**Neural analogue:** the ISA-authority conflict detector + version negotiation is a ready-made model
for the *internal* instruction format: a canonical opcode registry with content-addressed versions and
capability advertisement is exactly how a native compiler would negotiate a target profile (e.g.
"thor" = sm_110a + tcgen05 + NVFP4 available). The fuel ledger maps onto a per-block compute budget
under the conservation law.

---

## 4. cuda-instruction-set — format, confidence propagation, A2A, assembler/disassembler, and the VM question

Repo: `SuperInstance/cuda-instruction-set` (Rust, 903-line `src/lib.rs`). It "encodes and decodes
instructions; it does not execute them."

**Opcode map (128 instructions, `Opcode` enum, `#[repr(u8)]`):**

| Range | Category |
|---|---|
| 0x00–0x07 | Control (JMP, CALL, RET, HALT) |
| 0x08–0x17 | ArithConf — arithmetic with confidence propagation |
| 0x18–0x1F | Logic (bitwise with confidence) |
| 0x20–0x27 | Compare (confidence-aware) |
| 0x28–0x2F | Stack (typed) |
| 0x30–0x37 | Perception (IO, sensor fusion) |
| 0x38–0x4F | **A2A** (agent-to-agent) |
| 0x50–0x57 | Memory (capability-based regions) |
| 0x58–0x5F | Type (boxed values, casting) |
| 0x60–0x67 | SIMD (4-wide vector ops) |
| 0x68–0x6F | Instinct (biological instinct activation) |
| 0x70–0x77 | Energy (ATP budgets, apoptosis) |
| 0x78–0x7F | System (debug, barriers, resources) |

**Encoding:** one opcode byte then operands. Fixed operand bytes: 0 for NOP/RET/DUP/HALT/YIELD/NOP_SYS;
1 for ENTER/LEAVE; 3 for MOVI/JMP/JZ/JNZ/CALL (register byte + little-endian `i16`); 2 for the
remaining Control/ArithConf/Logic/Compare/Stack/SIMD; everything else (A2A, Memory, Type, other
Perception/Instinct/Energy/System) is a little-endian `u16` length prefix followed by that many
bytes. "Jump offsets are in bytes, counted from the first byte of the jump instruction."
(`src/lib.rs:24-38`, `fixed_len()` at :502).

**Confidence propagation** — exact formulas (`src/lib.rs:52-85`):
```rust
pub struct Confidence(pub f32);
pub fn fuse(a, b) -> Confidence {          // series combination
    if a <= 0.0 || b <= 0.0 { return ZERO; }
    Confidence::new(1.0 / (1.0 / a + 1.0 / b))
}
pub fn chain(a, b) -> Confidence { Confidence::new(a.0 * b.0) }   // sequential composition
```
Doc comment is explicit and important: "`Confidence::fuse` combines two values in series,
`1 / (1/a + 1/b)`, which is never larger than either. **It is not Bayesian evidence fusion.**"
`new()` clamps to [0,1] and maps NaN→0. Constants: ZERO 0.0, CERTAIN 1.0, HIGH 0.95, MEDIUM 0.5,
LOW 0.1. `ConfValue { value: i64, confidence }` is the typed value carrier.

**A2A encoding** (`A2AMessage`, `src/lib.rs:686-742`):
`{ sender_id: u32, intent: String, confidence: Confidence, payload_hash: u64, trust_level: f32,
priority: u8 }`. Wire format: `u32 LE sender_id` + `u8 intent_len` (≤255, else error) + intent
bytes + `f32 LE confidence` + `u64 LE payload_hash` + `f32 LE trust_level` + `u8 priority`.
Decode returns `None` unless the buffer is exactly one encodable message; confidence must be in
[0,1] and trust_level finite.

**Assembler/disassembler:** `Assembler` (emit, label, emit_jmp, assemble → `Result<Vec<u8>, String>`)
and `Disassembler::disassemble(data) -> Vec<String>` producing `{:04X}: {op} {operands}` lines.
Sibling `SuperInstance/cuda-assembler` (v0.2.1) adds a *text* front end:
`asm.assemble("MOVI R0, 3\nloop: CDEC R0\nJNZ R0, loop\nHALT")` → 11 bytes; two-pass label
resolution; error set `UnknownOpcode|BadRegister|BadImmediate|UndefinedLabel|DuplicateLabel|ParseError`;
`#![forbid(unsafe_code)]`, zero deps; `disassemble` roundtrips for audit logs. Its CONTRACT.md
warns: "Not CUDA/PTX or GPU codegen despite the name", and points to `flux-vm-core` to *run* bytecode.

**Is there a VM here?** Not in `cuda-instruction-set` itself — it is a codec only ("this crate encodes
and decodes instructions; it does not execute them"). The execution engine is `flux-vm-core`
(50 opcodes, one step function, profiles incl. THOR) and the text front end is `cuda-assembler`.
So a *control head* is architecturally available: `flux-vm-core` is already a no_std, allocation-free,
fuel-conserving VM with a THOR profile of 100M fuel, and `cuda-instruction-set` supplies a 128-opcode
agent-oriented ISA with confidence-carrying arithmetic and an A2A message format. **However**, the
128-opcode ISA and the 50-opcode VM are different opcode tables — the exact divergence the
`flux-isa-authority` arbiter was built to arbitrate. Any internal tool-call head must pick one table
and register it as canonical.

Also relevant: `SuperInstance/cuda-a2a` (Rust, A2A protocol with `Intent`, `Priority`,
`TrustScore` with `record(cooperative)`/`tick()`/`cooperation_rate()`, `Inbox`, `FleetRouter`,
`fuse_confidence(a,b)`, `negotiate()`, `NegotiationResult`) and `SuperInstance/cuda-confidence`
(foundational confidence primitive).

---

## 5. The ternary stack — representation, LUT/SIMT, bit packing, tensor-parallel sharding, BitNet training, Eisenstein A₂ lattice

### Weight/activation representation
- `ternary-quantize` (`src/lib.rs`, 751 lines): `enum Trit { Neg, Zero, Pos }`; `QuantizeConfig
  { threshold, scale }`; `quantize_f32_to_ternary` (deterministic threshold); `stochastic_quantize`
  (with `SimpleRng`, seeded `next_u32`); `learn_threshold`; `per_channel_quantize` /
  `per_channel_dequantize`; metrics `mean_squared_error`, `max_error`, `distribution_shift`,
  `trit_distribution` → `(neg, zero, pos)` counts; `QuantizationReport`.
- `ternary-llm` (`src/lib.rs`, 607 lines): **BitNet-style** quantizer —
  `bitnet_quantize(weights) -> (Vec<Trit>, scale)` with `scale = mean(|w|)` (sum of abs / n),
  clamped `scale.max(eps)`; `bitnet_dequantize` = `t * scale`. `TernaryLinear::forward` computes
  `scale * (W_trit @ x) + bias` with an integer accumulator cast at the end. Blocks:
  `TokenEmbedding`, `TernaryAttentionHead` (scale = `1/sqrt(head_dim)`), `TernaryFFN`,
  `TernaryTransformerBlock`, `rms_norm(x, eps)`, `softmax`, `scaled_dot_product` (causal mask).
  `KvCache` stores **ternary-quantized keys and values** with per-entry `key_scale`/`value_scale`
  (`KvCacheEntry`) — i.e. KV-cache compression via the same 1.58-bit scheme.
- `ternary-hardware`: `Trit` with `ternary_not/and/or`, `Trit::consensus(other)`,
  `Tryte([Trit; 6])` (balanced-ternary 6-trit word = ±729 range), `TernaryRegister`,
  `TernaryMemory`, `TernaryALU` (add/subtract/negate/multiply/and/or/not/compare/shift),
  `tryte_to_binary`/`binary_to_tryte`, `balanced_ternary_to_decimal`/`decimal_to_balanced_ternary`.
- `ternary-tensor`: `TernaryTensor` (shape + flat data), `matmul`, `chain_multiply`,
  `contract(tensor, axes)`, `SparseTernaryTensor` (`nnz`, `density`), `cp_decompose`
  (CPD), `Trit::add`/`multiply`.

### LUT / SIMT paths
`ternary-tnn` is the LUT crate: `lut_matmul(weights, input, rows, cols)` where the weight triple
maps to **add / subtract / skip, no floating-point multiplies**: `1 => x, -1 => -x, _ => 0.0`. Under
the `simd` feature and exactly 16×16 blocks it delegates to a Zig NEON path
(`simd_matmul_16x16`, "Future: tile larger matrices into 16×16 blocks" — i.e. the tiling is not
implemented). Also `TernaryActivation::quantize_threshold(x, threshold)`, `quantize_weights` (returns
trits + per-group scales), `TernaryConv1d/2d`, and **straight-through estimator**:
`ste_gradient(grad_output, weight) -> f32` — "pass gradient through if |w| ≤ 1, zero otherwise", i.e.
the bounded-region identity-gradient substitution of BitNet-style STE. Op counting:
`count_ops_ternary(m,n,k) = m*n*k` vs `count_ops_float = 2*m*n*k`.

Note: the SIMD fast path is **Zig NEON** (ARM), not CUDA/SIMT. There is no CUDA/SIMT ternary kernel
found in the ternary crates — the GPU-facing ternary work is elsewhere (see bit packing and
`cuda-swarm-tiler`).

### Bit packing
- `ternary-checkpoint` (`src/pack.rs`): `pack(weights)` with **default threshold 0.2**; encoding
  **2 bits per trit, 16 trits per u32**: `00 = -1, 01 = 0, 10 = +1, 11 = unused (treated as 0 on
  unpack)`; `pack_with_threshold`, `pack_ternary`, and `unpack`. Checkpoint container:
  magic `"TERN"`, `VERSION = 1` (`merkle_root` covers packed data only), `VERSION_SEALED = 2`
  (merkle_root also covers header and scales); `CheckpointHeader { magic, version, shape, num_trits,
  threshold, num_scales, num_packed }`; SHA-256 + Merkle tree (`src/merkle.rs`).
- `ternary-pack` (experimental): `PackedTrits` (2-bit pack, `storage_bytes`,
  `density_vs_f32`), `GpuTritReg { packed: u32 }` = "16 ternary values packed into one u32", and
  `xnor_popcount(&self, other) -> i32` — the XNOR+popcount trick for ternary Hamming similarity.
  Its header warns the two crates' packed words are **not** interchangeable.
- `ternary-shard-split`: "Since ternary weights pack 16 to a u32, sharding is clean: each shard gets
  a multiple of 16 trits"; `split_even`, `split_aligned`, `split_by_layers`, `merge`, `validate`,
  `imbalance_factor`.

### Tensor-parallel sharding
`ternary-tensor-parallel`: `TensorParallelConfig { world_size, rank }`; `TernaryMatrix` with
`matvec`; `column_parallel(weight, world_size)` and `row_parallel(weight, world_size)` split a
ternary matrix, with `all_gather_sim` and `reduce_scatter_sim` (simulated collectives — **no real
distributed runtime**), plus `column_parallel_matvec` and `row_parallel_matvec_reduce`.

### Eisenstein / A₂ hexagonal lattice (`eisenstein-quantize`)
`src/lattice.rs` (192 lines):
- `HexPoint { a: i64, b: i64 }` on the hexagonal **A₂** lattice; Euclidean mapping
  `x = (a + b/2) * spacing`, `y = (b * √3/2) * spacing`.
- `from_euclidean` snaps via the **3-candidate algorithm**: "round in skewed coords, then check the
  two adjacent candidates. This is the correct nearest-neighbor for the A₂ Voronoi cell (hexagonal)."
- `neighbors() -> [Self; 6]` (the six nearest neighbors on the hexagonal lattice),
  `origin()`, `quantize_batch`, `compare_quantization` → `(hex_mse, rect_mse, hex_advantage_pct)`.
`src/integer.rs`: `Eisenstein { a: i64, b: i64 }` = a + bω with ω = (-1+√-3)/2, ω² + ω + 1 = 0;
`conj()` = (a−b) − bω; `norm() = a² − ab + b²`; `is_unit()` (norm == 1; the six units ±1, ±ω, ±ω²).
`src/error.rs` for the error type. Repo size 46 MB — it vendors heavy test/property machinery.

### BitNet-style training rules
Present in `ternary-llm` (absmean scale + STE-free inference path) and `ternary-tnn` (explicit
`ste_gradient` with the |w| ≤ 1 identity region). **Not present:** the BitNet b1.58 training
recipe proper (no sign/quant-noise backward with clamp on grad scaling, no magnitude-aware weight
decay, no RMSNorm-on-weights). `ternary-llm` is inference-only with a
`forward`/`forward_float` pair.

**Neural analogue:** ternary weights = 2-bit packed trits at 16/u32 with a per-group float scale is a
direct fit for the Mixture-of-Experts' "shared Synthesizer" and expert weights; the `xnor_popcount`
trick is a candidate for the 6-bit trust head's *distance* computation; the A₂ hexagonal lattice is the
natural grid for a **balanced** ternary distribution (three states, six neighbors — matching the
pythagorean48 direction codebook's hexagonal 48-direction structure).

---

## 6. cuda-neural-compiler — quantization paths, METL binary, layer scheduling

Repo: `SuperInstance/cuda-neural-compiler` (Rust, single 508-line `src/lib.rs`; README is 2 lines).

- `QuantMode { INT4, INT8, FP16, Mixed }`. `Mixed` policy: "Use INT4 for layers with >1K weights,
  INT8 otherwise" (the 1024-weight threshold is a literal constant).
- `QuantTensor { name, original_bits, quant_bits, original_size_bytes, quant_size_bytes,
  compression_ratio, scale, zero_point, data }`; scale = `max_abs / max_val` with
  `max_val` = 7.0 (INT4, range [-8,7]), 127.0 (INT8), `max_abs` (FP16); `zero_point = 0`.
- **Packing is bit-level, not byte-level**: `bytes_per_weight = (bits+7)/8` is computed but the packer
  accumulates `accum |= bits << accum_bits` and flushes when `accum_bits >= 8`, so INT4 really packs
  two weights per byte (the `bytes_per_weight` variable is unused for sizing). FP16 path stores raw
  `i16 LE`.
- `Layer { id, name, input_channels, output_channels, kernel_size: Option<(usize,usize)>, weights,
  biases, quant_mode, activation, cycles_estimate, memory_bytes }`; `Activation { Relu, Gelu, Sigmoid,
  Tanh, None }`; `weight_count() = in*out*kh*kw`; `total_params() = weight_count + out_channels`.

**METL format** — "Metal Binary for inference chips":
- `MetlHeader { magic: [b'M',b'E',b'T',b'L'], version: u16 = 1, num_layers: u16, input_size: u32,
  output_size: u32, quant_mode: u8, checksum: u32 }` → 20 bytes + 3 padding bytes + checksum
  (`to_bytes` writes magic, version, num_layers, input_size, output_size, quant_mode, 3 pad bytes,
  checksum).
- `MetlLayer { layer_id: u16, op_code: u8, input_dim: u32, output_dim: u32, weight_offset: u32,
  weight_size: u32, bias_offset: u32, activation: u8, cycles: u32 }` → 24 bytes.
- `op_code`: 1 = Conv (when `kernel_size` is Some), 0 = Dense. `activation`: 0 None, 1 Relu,
  2 Gelu, 3 Sigmoid, 4 Tanh.
- Biases are stored **INT16** (per-layer scale), `(b / quant.scale).round().clamp(-32768,32767)`.
- Checksum: a plain **wrapping additive sum of all bytes** (`all_data.iter().fold(0u32, |acc,&b|
  acc.wrapping_add(b as u32))`) — not a cryptographic hash.
- `MetlBinary::compression_ratio()` = FP32-equivalent size / (weight+bias bytes).

**Layer scheduling** (`schedule(layers, bram_size_kb)`): maintains `current_memory`; if
`current_memory + layer_mem > bram_size_kb*1024`, unloads up to 2 non-pipelineable layers with
`s.layer_id + 2 < i`; `can_pipeline = i > 0 && layers[i-1].output_channels ==
layer.input_channels`; cycles = `weight_count * (1.0 if pipelined else 1.5)`; pipelined layers advance
the cycle counter by `cycles/2` (half-cycle overlap); `peak_memory_bytes = peak * 4` (4 bytes/param);
`pipeline_depth` = count of pipelineable layers.

**Reusability for a Thor build:** the *structure* (per-layer quantization descriptor, offsets into a
packed weight blob, activation/op codes, a schedule with pipelining and a memory ceiling) is reusable;
the *implementation* is not Thor-relevant — "Metal Binary for inference chips" targets an
Apple-Metal-style inference chip, the memory model is BRAM-sized (FPGA), and there is **no NVFP4 /
MXFP6 / block-scale / mixed-precision-FP4 path, no tcgen05, no sm_110**. The checksum is too weak to
trust for a runtime artifact. Concretely: use it as a *format sketch* (header + layer table + packed
weights + offsets), not as the Thor loader.

---

## 7. Thor-specific material — what exists, what is built, what is deployed

### The single best source: `SI-Thor/thor-fp4` (2026-11-02) — **real, measured NVFP4 on sm_110**
This is the highest-signal artifact in the entire ecosystem for this brief.

- `thor_fp4.Linear` is an `nn.Linear` drop-in; weights live in **NVFP4** = e2m1 codes (2 per byte)
  with **one UE4M3 scale per 16 elements** plus a per-tensor scale; activations quantized on the fly
  on the GPU; matmul runs on **sm_110 block-scaled tensor cores via cuBLASLt** (TN only), BF16/FP32
  output, transposes handled inside.
- Around it: calibrating PTQ quantizer, **QAT with straight-through estimator**, shape-aware
  conversion (`convert(model, policy="auto")`), CUDA-graph capture, dual-path verification, and
  **its own CUTLASS sm_110a kernels** including the MXFP8-activation × MXFP4-weight mix that cuBLASLt
  refuses on this silicon.
- **Hardware fact quoted from the README**: "The Thor's tcgen05 tensor cores take block-scaled FP4
  directly: e2m1 codes (2 per byte) with one UE4M3 scale byte per 16 elements, in a 128-row ×
  4-scale-factor tile layout — byte index `(a·(S/4)+d)·512 + 16·c + 4·b + e` for scale (row r, sf
  column s) with a=r/128, b=(r%128)/32, c=r%32, d=s/4, e=s%4. This is NVIDIA's NVFP4 format and
  CUTLASS's `SfKMajorAtom`."
- **Workaround discovered**: cuBLASLt has the kernels but only for TN operand order, only when the
  caller supplies block-scale tensors *in that tile layout* (scale pointers must be set even to query
  an algorithm); several plausible calls return algorithms that compute wrong values (row-major
  output) or none (MXFP4, any mixed FP4/FP8 pair). The library issues the GEMM as
  `out = act @ Wᵀ` computed via `(W @ actᵀ)ᵀ` because "cuBLASLt's column-major D buffer *is* a
  row-major `(W @ actᵀ)ᵀ`" — getting torch's layout with **zero transpose kernels** (the lab paid up
  to 5–14× the GEMM's time transposing). Per-tensor scale rides the GEMM's `alpha`.
- Measured (README): **405 TFLOPS bare** (2048³); 2.5–4.3× BF16; ~half FP8's joules; FP4 weights
  3.55×/3.56× smaller than BF16; **166–220 GB/s memory bandwidth**; **122 GB shared CPU/GPU memory**
  (unified, so *residency* limits concurrent models).
- **DIRECTIONS.md (director-level design notes, 2026-10-31)** — directly reusable for Tripartite-LFM:
  - **Certified FP4**: every FP4 weight is its block scale times an e2m1 code, so its quantization error
    is bounded by half a grid step times its block's scale — both known at load time. For the final
    layer, the error on each output logit is bounded by `Σ |x_i| · ε_i` where `x` are the layer
    inputs and `ε_i` are per-weight error bounds; the bound costs **one extra GEMV with |x| against
    a precomputed error matrix** (itself FP4-sized). If the winning logit beats the runner-up by more
    than the sum of their two error bounds, "the FP4 answer is provably the same answer BF16 would
    give" — precision promotion per sample per layer (recompute only that sample's final layer in
    BF16). Measured: the lab's tile scorer kept its BF16 top-1 only **71 % of the time** in FP4.
    This is a *hard* analogue for the pythagorean48 trust head: a certified-vs-learned gate.
  - **Bandwidth, not FLOPs**: at small M the GPU waits on weight bytes; a fused FP4-weight GEMV that
    dequantizes *in registers* (never writing a BF16 copy) targets ≥2.5× at M ≤ 8.
  - Retrieval at dim 2048–4096 lands at K ≥ 2048, exactly FP4's fast regime (371–456 TFLOPS).
  - **Shape models for the metal**: wide-shallow layers with K ≥ 2048; activation quantization fused
    into the previous layer's epilogue; FP4-aware QAT from the start; 2:4 structured sparsity on top
    if cuSPARSELt/CUTLASS supports sparse block-scaled FP4 on sm_110.
  - Keep the critic/provenance in BF16 (FP8 already cost 15–22 % output error there).
- **Small-K penalty measured**: at K = 320–1280 the same kernels run **2.4–3× slower than BF16**.
- **CUTLASS patch** (`patches/cutlass-4.4.1-sm110.patch`, applied to pristine CUTLASS 4.4.1): CUTLASS
  has **no sm_110 builders**, but `cute/arch/config.hpp` already gates the **tcgen05 block-scaled MMA
  kinds (`kind::mxf4nvf4`, `kind::mxf8f6f4`) for `SM110A`**, so the sm_100 block-scaled collective
  builders compile and run for `-arch=sm_110a` once they accept an `arch::Sm110` tag. The patch adds
  `struct Sm110 { kMinComputeCapability = 110; }` and lets `sm100_blockscaled_umma_builder.inl`
  accept `arch::Sm110`. **This is the verified, load-bearing path to real Blackwell block-scaled MMA
  on Thor.**
- Kernel sources: `csrc/cutlass_kernels.cu` (NVFP4×NVFP4 `kind::mxf4nvf4`, UE4M3 per 16;
  MXFP8×MXFP4 `kind::mxf8f6f4`, UE8M0 per 32 — the mix cuBLASLt refuses; MXFP4×MXFP4), all compiled
  `-arch=sm_110a`; `ArchTag = cutlass::arch::Sm100` with `OpClass =
  cutlass::arch::OpClassBlockScaledTensorOp`; `csrc/fused_kernels.cu` (fused epilogue: bias+GELU+
  MXFP8 quantization inside the GEMM epilogue; C ABI `tfc4f_gemm`), constraints
  **K % 128 == 0, N % 32 == 0, N % 16 == 0, bias required**; `csrc/thor_fp4_core.cu` (device-side
  activation quantizers: NVFP4 e2m1 + UE4M3, MX e2m1/e4m3 + UE8M0 per 32, plus `reblock_scales`
  and `reblock_scales_ue8m0`).
- **NOTES.md records a real bug**: the fused epilogue used `LinCombPerRowBiasEltActBlockScaleFactor`
  (bias indexed by *row*) with an N-length bias vector → wrong bias semantics and out-of-bounds reads
  producing whole-row NaNs at M > N; fixed by switching to `LinCombPerColBiasEltActBlockScaleFactor`.
  Any Tripartite-LFM fused-epilogue design on sm_110a inherits this hazard class.
- Build requirements: Thor (sm_110), CUDA 13.2+, cuBLASLt ≥ 13.4, PyTorch ≥ 2.4 (measured with
  torch 2.15.0+cu132). `make core` ~40 s; `make cutlass` ~20 min, ~5 GB RAM.

### Other Thor material
- `SI-Thor/rolling-perception` — "Rolling perception for the AGX Thor: phase-interleaved,
  continuous-stream perception substrate"; Rust workspace with `crates/cuda-thor` (Rust→CUDA,
  `build.rs` emits `cargo:rustc-link-search=native=...`) and `crates/harbor-watch` with a
  1280-frame JSONL fixture + truth file (a real captured-dataset harness).
- `SI-Thor/ecology-thor` — Rust "cognitive ecology kernel for the AGX Thor: WHY-ledger + attention
  auction"; `crates/ecology-core` (attention.rs, freshness.rs, journal.rs, rails.rs, snapshot.rs,
  tick.rs, why.rs) and `crates/ecology-cuda` with hand-written PTX
  (`kernels/ptx/warp_max_f32.ptx`) and a golden test including `golden/chain_hash.txt`.
  **Notable PTX facts**: `redux.sync.op.u32` requires sm_80+, the f32 flavor requires **sm_100a+**
  (not portable to their build), so they use the **monotonic integer transform** (for non-negative
  IEEE-754 floats, the bit pattern as unsigned int preserves order, so a float max over a warp is a
  single `redux.sync.max.u32`) — "the integer flavor with the transform above is the portable trick —
  same speed class, works on Ampere through Blackwell". Their Makefile: Thor is sm_110 and "needs
  CUDA 13's ptxas"; the CI wheel (nvcc 12.9) knows only up to sm_100, so the hand-written PTX
  deliberately targets **sm_90** and the driver JITs it for sm_110 on device.
- `SuperInstance/agent-world` — "A Minecraft world on the Jetson AGX Thor (192.168.0.78), with four
  builders"; **a small decision model ("d1-2B :8094 — the reflex") on the same box, batched across all
  four builders into one call**; LAN-only. This is the closest thing to an existing Liquid-style
  deployed decision model on the target.
- `SuperInstance/thor-rom` — **mislabeled relative to its own description**. The repo description
  says "Jetson Thor ROM image builder — JetPack 7, Isaac ROS 4.1, FP4 models, MIG partitioning, A2A
  server", and `src/rom.py` docstring repeats it, but the code is a **config generator for Orin-class
  devices**: `JetsonModel { ORIN_NANO, ORIN_NANO_SUPER, ORIN_NX, THOR }` (a THOR enum value exists
  but the four presets are Orin Nano ×3 + Orin NX), `ROMConfig` with `enable_isaac_ros: bool = False`
  (docstring: "Heavy, Orin NX+ only"), and it emits Ollama + `deepseek-r1:1.5b`/`phi3:mini` models,
  Docker, A2A-R, watchdog, thermal management, GPS/Gazebo extras. **No MIG partitioning, no FP4, no
  JetPack 7, no Isaac ROS 4.1 code paths exist** — grep finds those strings only in the docstring.
- `SuperInstance/quilt-jetson` (3.2 MB, active 2026-12-28) — Rust **Orin**-targeted Quilt runtime:
  badge reads "Jetson Orin | Nano | AGX"; 8 cell kinds (Value, Formula, Api, Program, Sensor,
  Listener, Router, Io) + vision cells with `tensorrt://`/`onnx://` endpoints (YOLOv8, ResNet),
  ROS2 bridge via `rclrs` behind `--features ros2`, SQLite persistence, web UI on :8080,
  federation over `quilt://` URIs + WebSocket. **No Thor/Blackwell path**; TensorRT/ONNX, not NVFP4.
- `SI-Thor/thor-arena` — deterministic sim harness for AI coding agents on a Jetson Thor
  (`CONTRACT-plane.md`, `bots/coder-lancer/` with dozens of numbered candidate/probe artifacts).
- `SI-Thor/thor-portal`, `thor-agent`, `thor-world` — LAN portal on `thor.local`, resident Thor
  session agent with hardware tools, and the live-wire world generator (MCP server + Three.js).
- `SuperInstance/plato-jetson` — **not found in the inventory** (no repo of that name).
- `SuperInstance/engine-ensign` — ESP32 engine-monitoring agent, "git-native, tripartite-compiled";
  PlatformIO firmware for 4 engine profiles (Cummins 6BTA, dual outboard, generic diesel, Yanmar
  4LH-STE) with dashboards and a `protocol/` dir. **Edge-relevant but not Thor** (ESP32, not Jetson).
- `SuperInstance/Edge-Native` (24 MB, Python, 2026-08-21) — "Embed intelligence in distributed IoT";
  inspect before reuse. `SuperInstance/edge-compiler` (TypeScript, 2026-08-21) — "Compile and optimize
  models for specific hardware targets"; `src/quantize.ts` implements **INT8 only**: scale =
  `absmax/127`, `q_i = clamp(round(x_i/scale), -128, 127)`, zero_point 0, blob = 4-byte magic +
  4-byte LE float32 scale + payload (`HEADER_BYTES = 8`), with dequantize `(q - zp) * scale` and
  `sizeReductionFraction()`. Runs on Cloudflare Workers (wrangler.toml) — i.e. an *edge* compiler, not
  a Jetson one.
- `SuperInstance/open-mind` (92 MB) — tree-sitter multi-language code index, "tripartite execution
  decisions"; unrelated to silicon.
- `SuperInstance/cuda-claw` — 5 KB, CHARTER only ("GPU-accelerated SmartCRDT orchestrator", 5KB) —
  a stub, not an implementation.
- `SuperInstance/flux-isa-thor` — empty/archived (see §3).

---

## 8. Real PTX in the ecosystem — what exists vs what is only planned

**Verified inventory of `.ptx` files** (all hand-written PTX found in the named repos):

| File | `.version` | `.target` | Content |
|---|---|---|---|
| `conservation-spectral-ptx/src/conservation_kernels.ptx` | 7.5 | sm_75 | Laplacian L = D − A; power iteration with warp-shuffle norm; conservation operator C(v) = α·D⁻¹Av + (1−α)v with FMA |
| `ptx-bench/ptx/warp_dot.ptx` | 8.0 | sm_89 | warp dot product |
| `ptx-bench/ptx/warp_reduce.ptx` | 8.0 | sm_89 | warp reduction |
| `ptx-bench/ptx/warp_softmax.ptx` | 8.0 | sm_89 | warp softmax |
| `ptx-bench/ptx/blake2b.ptx` | 8.0 | sm_89 | BLAKE2b |
| `grand-pattern-ptx/src/kernels/*.ptx` (7 files) | 8.0 | **sm_70** | balance_check, batch_predict, correlation_matrix, cosine_similarity, decay, merge_candidates, vibe_compute |
| `SI-Thor/ecology-thor/.../warp_max_f32.ptx` | — | sm_90 (deliberate) | single `redux.sync.max.u32` via the monotonic-integer transform |

**tcgen05 / kind::mxf8f6f4 / kind::mxf4nvf4 / sm_110a / sm_100a:** a repo-wide code search across
`SuperInstance` for `tcgen05`, `mxf8f6f4`, `sm_110a` returns **no hits in any SuperInstance repo**.
All of that material lives in the **`SI-Thor` org**, in `thor-fp4` — and it is reached through CUTLASS
C++ templates (`OpClassBlockScaledTensorOp`, `arch::Sm100`, `Sm1xxBlockScaledOutputConfig<32>`),
not through hand-written PTX.

**Verbatim, what actually exists in `thor-fp4` (all quoted from the repo):**

- `patches/README.md`: "`cute/arch/config.hpp` already gates the tcgen05 block-scaled MMA kinds
  (kind::mxf4nvf4, kind::mxf8f6f4) for `SM110A`, so the sm_100 block-scaled collective builders
  compile and run for `-arch=sm_110a` once they accept an `arch::Sm110` tag. The patch adds the tag
  and lets the sm_100 block-scaled builder take it."
- `csrc/cutlass_kernels.cu`: "NVFP4 x NVFP4 (kind::mxf4nvf4, UE4M3 scale per 16)";
  "MXFP8 x MXFP4 (kind::mxf8f6f4, UE8M0 scale per 32): FP8 activations x FP4 weights — a mix cuBLASLt
  13.4.1 refuses on sm_110 (heuristic status 7/15 for every combination; measured) but the tensor
  cores take through CUTLASS"; "MXFP4 x MXFP4: likewise refused by cuBLASLt on sm_110".
- `csrc/fused_kernels.cu`: "Mainloop: MXFP8 activations x MXFP4 weights (kind::mxf8f6f4) — the mix
  cuBLASLt refuses on sm_110"; constraints "K % 128 == 0, N % 32 == 0 (the SF store tiles), N % 16 == 0
  (e4m3 D alignment), bias is required (the EVT reads the bias pointer unconditionally)".
- `csrc/thor_fp4_core.cu`: "the sm_110 tensor cores read: e2m1 codes packed 2/byte plus one UE4M3
  scale per 16 elements in the tcgen05 128x4-tile layout"; "MX quantization (e2m1 or e4m3 codes, UE8M0
  scale per 32)".
- Build line: `nvcc -arch=sm_110a -O2 -std=c++17 ...` (both CUTLASS kernels).

**Only planned / not present anywhere:**
- **MXFP6** (6-bit microscaling) — no implementation anywhere; the brief's "MXFP6" has no referent
  in this ecosystem. The closest real formats are MXFP4/MXFP8 (UE8M0 per 32) and NVFP4 (UE4M3 per 16).
- **Ternary on tensor cores** — no ternary (trit) kernel on any GPU was found. The ternary stack is
  CPU/scalar Rust (add/subtract LUT matmul) with 2-bit packing. There is no trit tensor-core
  MMA path in this ecosystem.
- **Hand-written sm_110a / Blackwell PTX** — none. The Blackwell block-scaled MMA is reached via CUTLASS
  templates, and the one hand-written Blackwell-relevant PTX in the fleet deliberately targets **sm_90**
  and JITs.
- **2:4 sparsity on sm_110** — DIRECTIONS.md lists it as a hypothesis to test ("if cuSPARSELt or CUTLASS
  supports sparse block-scaled FP4 on sm_110"), i.e. unverified.

---

## 9. Table — repo → file → symbol → what it does → candidate neural analogue

| Repo | File | Symbol | What it does | Candidate neural analogue |
|---|---|---|---|---|
| kev-substrate-competition | CUDACLAW_DOCTRINE.md | (doctrine) | Canonical CUDACLAW: many legs, peer-to-peer, substrate is the coordination, witness-log = coordination | Overall architecture law: MoE experts as legs, no top-down scheduler |
| kev-substrate-mojo | src/substrate/cell.mojo:16 | `struct Cell` | id, prev_hash, hash, type, state, source, timestamp_ms | Per-decision record in the append-only witness chain |
| kev-substrate-mojo | src/substrate/fnv1a.mojo:12 | `fnv1a_64` / `format_hash` | FNV-1a 64, canary 0x024a555471370b18d, MSB-first hex | Fast cheap chain hash for prev_hash linkage on-device |
| kev-substrate-mojo | src/splines/snap.mojo:13,40-55 | `SplineSnap`, `is_duck`, `is_batten`, `classification` | confidence ≥0.7 duck, <0.7 batten, ≥0.95 skip | Anchor vs. gated-short-window vs. bypass routing policy |
| kev-substrate-mojo | src/quantum/ether.mojo:12-48 | `BellState`, `measure_in_basis` | |Φ+⟩ amplitudes; **deterministic mock** measurement | Would be a multi-basis *projection head* — but must be built from scratch |
| flux-mesh | SPEC.md:68-145 | `Port`, `PortPhysics`, `B(a,r)` | Capability ports with declared physics; blind-width drives context size, speed, threshold, port bias | Expert selection with declared per-expert cost/latency; blind-width = router temperature |
| flux-isa-authority | src/isa_authority/arbiter.py:236,384,566 | `ConflictDetector`, `ArbitrationEngine`, `VersionNegotiator` | Opcode conflict detection, arbitration strategies, TLS-like version negotiation | Canonical ISA registry + content-addressed versions for the internal head |
| flux-vm-core | README / src | `Profile::{MINI,STD,EDGE,THOR}`, `step()`, fuel ledger | One VM, profiles as budgets; THOR fuel 100,000,000; `fuel_used+fuel_remaining==budget` | Per-block compute budget under conservation law; THOR profile = Thor build |
| cuda-instruction-set | src/lib.rs:106,52-85,502,686 | `Opcode` (128), `Confidence::fuse/chain`, `fixed_len`, `A2AMessage` | 1-byte opcode + operands; fuse = 1/(1/a+1/b); chain = a*b; A2A wire format | Internal control/tool-call head ISA; confidence carried per value |
| cuda-assembler | CONTRACT.md | `Assembler::assemble/disassemble`, `AsmError` | Text→bytecode, two-pass labels, signed i16 immediates | Programmable head: emit tool-call ops from the model |
| cuda-a2a | src/lib.rs | `TrustScore`, `FleetRouter`, `fuse_confidence`, `negotiate` | Trust scoring + routing + negotiation | Trust-weighted dispatch between experts/agents |
| cuda-confidence | src/lib.rs | `Confidence` | Foundational confidence primitive | Per-expert confidence channel into the router |
| ternary-quantize | src/lib.rs:61,89,165,204 | `QuantizeConfig`, `quantize_f32_to_ternary`, `stochastic_quantize`, `learn_threshold` | Deterministic + stochastic trits, learned threshold, per-channel scales | Ternary expert weights; threshold = learned gate |
| ternary-llm | src/lib.rs:18,36,42 | `bitnet_quantize`, `bitnet_dequantize`, `TernaryLinear` | absmean scale, trit weights, scale·(W@x)+b | Ternary-weight expert head |
| ternary-llm | src/lib.rs:324-356 | `KvCache`, `KvCacheEntry` | Ternary-quantized K/V with per-entry scales | Compressed rolling state (LIV analogue) |
| ternary-tnn | src/lib.rs:285,297-340 | `ste_gradient`, `lut_matmul` | STE (identity for |w|≤1); LUT matmul = add/sub/skip, no multiplies; 16×16 Zig NEON path | Ternary MAC path (add/sub instead of FMA) |
| ternary-pack | src/lib.rs:42,152,182 | `PackedTrits`, `GpuTritReg`, `xnor_popcount` | 2-bit packing, 16 trits/u32, XNOR+popcount similarity | Compact expert weights; XNOR+popc for the trust head distance |
| ternary-checkpoint | src/pack.rs, src/format.rs | `pack`, `CheckpointHeader`, VERSION/VERSION_SEALED, Merkle | Threshold 0.2 default; "TERN" magic; Merkle root over packed data | Model artifact with integrity seal (Merkle over packed weights) |
| ternary-shard-split | src/lib.rs | `split_aligned`, `split_by_layers`, `imbalance_factor` | Shard at 16-trit boundaries | Weight sharding across Thor unified-memory partitions |
| ternary-tensor-parallel | src/lib.rs | `column_parallel`, `row_parallel`, `all_gather_sim`, `reduce_scatter_sim` | Column/row split of ternary matrices (simulated collectives) | Expert-parallel sharding scheme (shape only, no runtime) |
| eisenstein-quantize | src/lattice.rs:12,37,85 | `HexPoint`, `from_euclidean` (3-candidate), `neighbors` | A₂ hexagonal lattice snap, 6 neighbors, hex-vs-rect MSE | Grid for balanced-ternary / 6-bit direction codebook |
| eisenstein-quantize | src/integer.rs | `Eisenstein`, `norm() = a²−ab+b²`, `conj` | Eisenstein integers a+bω, ω²+ω+1=0 | Exact arithmetic backbone for the trust lattice |
| cuda-neural-compiler | src/lib.rs:9,66,107,139,302 | `QuantMode`, `MetlHeader`, `MetlLayer`, `LayerSchedule`, `schedule()` | INT4/INT8/FP16/Mixed; METL container; BRAM-memory schedule with pipelining | Reusable *schema* for the Thor model artifact (needs FP4/MX rewrite) |
| edge-compiler | src/quantize.ts | `quantizeFloat32ToInt8`, `encodeQuantizedBlob` | INT8 absmax/127, 8-byte header (magic+scale) | Cloudflare-edge quantization pattern (not Thor) |
| cudaclaw | kernels/smart_crdt.cuh | `Cell` (32B, align 32), `compare_timestamps`, `merge_op`, `CrdtState` | GPU-resident Lamport-ordered CRDT cells, atomicCAS merge, warp aggregation | Consensus state among parallel experts; conflict resolution |
| cudaclaw | README.md | `Command`(48B), `CommandQueueHost`(49192B) | Lock-free ring queue in unified memory, persistent kernel | Rolling-state ring buffer on Thor's unified memory |
| conservation-spectral-ptx | src/conservation_kernels.ptx (sm_75), src/driver.cu | `kernel_laplacian`, `kernel_power_iteration`, `kernel_conservation` | Laplacian, power iteration, C(v)=αD⁻¹Av+(1−α)v | Conservation-law operator (needs sm_110 re-target) |
| ptx-bench | ptx/*.ptx (sm_89) | warp_dot / warp_reduce / warp_softmax / blake2b | Hand-written warp primitives + benches | Reference implementations for a hand-written Thor PTX layer |
| grand-pattern-ptx | src/kernels/*.ptx (sm_70) | balance_check, vibe_compute, … | Fibonacci dual-direction kernels | Low relevance (sm_70, non-neural) |
| ptx-room | README.md | tolerance ladder (syntax/register/occupancy/perf) | Agents submit PTX, CI compiles with `nvcc -ptx` | CI gate for generated kernels (syntax→regs→occupancy→perf) |
| thor-fp4 (SI-Thor) | csrc/thor_fp4_core.cu, csrc/cutlass_kernels.cu, csrc/fused_kernels.cu | NVFP4/MX quantizers, `tfc4_gemm`, `tfc4f_gemm` | Real sm_110a block-scaled MMA (mxf4nvf4, mxf8f6f4), tcgen05 128×4 SF tile layout, fused epilogue | **The** Thor quantization/GEMM substrate for every expert |
| thor-fp4 (SI-Thor) | patches/cutlass-4.4.1-sm110.patch | `arch::Sm110`, sm100_blockscaled_umma_builder | Enables CUTLASS block-scaled builders on sm_110a | Required build patch for any Thor FP4/MX kernel |
| thor-fp4 (SI-Thor) | DIRECTIONS.md §1 | certified FP4 (Σ\|x_i\|·ε_i) | Arithmetic error bound → provable answer equivalence | **Certified trust head** — replaces a learned confidence gate with a proof |
| thor-fp4 (SI-Thor) | DIRECTIONS.md §2,§4 | FP4 GEMV; metal-shaped models | Bandwidth-bound small-batch path; wide-shallow K≥2048; fused act-quant epilogue | Router/expert geometry for the target silicon |
| ecology-thor (SI-Thor) | crates/ecology-cuda/kernels/ptx/warp_max_f32.ptx | monotonic-integer transform + `redux.sync.max.u32` | Order-preserving float→uint trick for warp max | Hand-written PTX pattern usable on Thor (sm_90 PTX JIT'd) |
| rolling-perception (SI-Thor) | crates/cuda-thor | Rust→CUDA bindings, 1280-frame fixture + truth | Continuous-stream perception on Thor with a real captured dataset | Streaming input path / eval harness for the model |
| agent-world | README.md | d1-2B reflex on :8094 | Deployed Liquid-style decision model on a Thor, batched across 4 agents | Deployment precedent for a small fast decision head |
| thor-rom | src/rom.py | `JetsonModel`, `ROMConfig`, `generate_setup_script` | Orin-era config generator (Ollama, A2A-R); **no MIG/FP4/JetPack7 code** | Do not reuse as a Thor reference |
| quilt-jetson | src/cells/*.rs, src/federation/transport.rs | `CellKind` (8), TensorRT/ONNX vision cells, ROS2 bridge, SQLite | Orin mid-tier Quilt runtime, `quilt://` federation | Edge runtime skeleton (cell kinds map to experts) |
| flux-isa-thor | (empty) | — | Archived, 1 KB, only .gitignore + LICENSE | Superseded by flux-vm-core's THOR profile |
| pythagorean48-codes | src/lib.rs:13,86,100 | `TrustVector(u8)`, `all_directions()`, `from_f32`, `bits() = 5.58496` | 48 exact rational directions; nearest-neighbour quantize; log₂(48)≈5.585 bits | The 6-bit trust head codebook (already exists, exact, zero-drift) |
| tripartite-rs-archive | src/consensus.rs:42,253 | `AgentWeights{pathos .25, logos .45, ethos .30}`, `calculate_aggregate` | Weighted consensus: pathos·w_p + logos·w_l + ethos·w_e; ethos can veto | Router's default expert weights (fixed constants) |
| plato-mythos | README.md | MoE experts = rooms; ACT halting = deadband; MLA KV | Rooms→MoE experts, curriculum→recurrent depth | Depth/halting analogue for the liquid block |
| snap-lut | snap_lut.h, generate_snap_table.py | 1024-entry BRAM LUT, 65 Pythagorean triples, Q4.12 fixed point | Deterministic WCET snapping with zero FP | A LUT-based trust/anchor head (integer-exact, certifiable WCET) |

---

## 10. Contradictions with the project brief (explicit list)

1. **"QuantumEther multi-basis projection"** — in `kev-substrate-mojo/src/quantum/ether.mojo` the
   measurement is a **deterministic mock** returning (0,0)/(0,0)/(0,1) for Z/X/mixed; no sampling, no
   Hadamard, no basis rotation. The brief's multi-basis projection must be built from scratch, not ported.
2. **"MXFP6"** — no MXFP6 (or any 6-bit microscaling) implementation exists anywhere in the ecosystem.
   The real formats are NVFP4 (e2m1 + UE4M3 per 16) and MXFP4/MXFP8 (e2m1/e4m3 + UE8M0 per 32).
3. **"Ternary quantization" on the target** — the ternary stack is **CPU/scalar** (add/subtract LUT
   matmul, 2-bit packing, 16 trits/u32). There is **no trit tensor-core MMA** and no ternary CUDA
   kernel; the GPU-side ternary work is only a Zig **NEON** SIMD path.
4. **"sm_110a / sm_100a" PTX** — no SuperInstance repo contains tcgen05, `kind::mxf8f6f4`,
   `kind::mxf4nvf4`, or `sm_110a`. All Blackwell block-scaled MMA material is in the **SI-Thor org**
   (`thor-fp4`) and is reached through **CUTLASS C++ templates**, not hand-written PTX. The SuperInstance
   hand-written PTX tops out at sm_89/sm_90/sm_70.
5. **"thor-rom: JetPack 7, Isaac ROS 4.1, FP4 models, MIG partitioning"** — these appear only in the
   repo description and module docstring. The code is an **Orin**-era config generator (Ollama +
   r1:1.5b/phi3:mini); `enable_isaac_ros` is a bool defaulting False; there is no MIG, no FP4, no
   JetPack 7 logic.
6. **"quilt-jetson"** targets **Orin/Nano/AGX Orin** with TensorRT/ONNX, not Thor, and has no
   Blackwell/FP4 path.
7. **"cuda-neural-compiler … METL"** — METL is "**Metal Binary for inference chips**", an FPGA-BRAM
   memory model with INT4/INT8/FP16/Mixed only and an **additive-sum checksum**. No NVFP4/MXFP6/
   block-scale path; reusable as a format sketch only.
8. **"cuda-instruction-set as an internal VM"** — the ISA crate explicitly **does not execute**; the
   executing VM is `flux-vm-core` (50 opcodes, THOR profile, fuel-conserved), while the ISA crate has
   128 opcodes. The two opcode tables must be reconciled via `flux-isa-authority` before either can be
   the head's ISA.
9. **"flux-isa-thor"** — empty and archived; the Thor ISA is now a *profile* of one VM (fuel 100M).
10. **"BitNet-style training rules"** — only the *inference-side* pieces exist (absmean scale,
    STE's identity-region gradient). The b1.58 training recipe (grad clipping/scaling around the
    sign function, magnitude-aware decay) is not implemented anywhere found.
11. **Confidence "propagation"** is explicitly **not** Bayesian fusion in
    `cuda-instruction-set` (`1/(1/a+1/b)`), which conflicts with any reading of "confidence
    propagation" as evidence combination.
12. **Measured-vs-target hygiene (worth carrying into the design doc)**: `cudaclaw`'s sub-µs dispatch
    and 10–100× throughput are **design targets, not measurements**; `thor-fp4`'s 405 TFLOPS / 2.5–4.3×
    BF16 / 166–220 GB/s / 71 % top-1 retention are **measured on real Thor silicon** with the box state
    recorded in BENCHMARKS.md.

---

## 11. Unknowns / risks

- **unverified**: whether the claimed 405 TFLOPS / 122 GB unified-memory figures hold on the exact
  Tripartite-LFM shapes (they were measured on 2048³ GEMMs and d1-2B-sized models).
- **unverified**: MXFP6 hardware support on sm_110 — NVIDIA's published sm_110 feature set was not
  consulted; no MXFP6 code exists in the ecosystem to check against.
- **unverified**: whether `flux-vm-core`'s THOR profile (100M fuel, 50 opcodes) can express a
  *control/tool-call head* with the 128-opcode agent ISA; the mismatch is asserted by the
  arbiter's own README, but no merge plan exists.
- **unverified**: `thor-fp4`'s "107 tests" and the "make cutlass" build were not executed here (no Thor
  hardware, no CUTLASS checkout); all thor-fp4 claims are read from the repo's own README/NOTES/
  BENCHMARKS.
- Risk: the ecosystem's "cuda" repos are overwhelmingly **host-side Rust orchestration with GPU
  ambitions**, not CUDA kernels. Only `cudaclaw` (CUDA C++ kernels), `thor-fp4` (real CUTLASS sm_110a),
  `conservation-spectral-ptx`, `ptx-bench`, `grand-pattern-ptx`, and `ecology-thor` contain device code.
- Risk: the CUTLASS sm_110 story depends on a **local patch to CUTLASS 4.4.1**; a Tripartite-LFM build
  must carry or re-derive that patch.
- Risk: the fused-epilogue bias bug class (row- vs column-indexed bias in CUTLASS block-scaled
  epilogues) silently produces wrong results and whole-row NaNs; it was only caught by zero-bias tests
  failing to distinguish row from column.

## 12. Suggested next step

Adopt `SI-Thor/thor-fp4` as the *numerical substrate* of the Thor build: copy its CUTLASS
`arch::Sm110` patch, its NVFP4/MXFP8 quantizers and the tcgen05 128×4 scale-tile layout into the
Tripartite-LFM weight format, and re-use its certified-FP4 bound (`Σ |x_i| · ε_i`, one extra FP4
GEMV) as the *hard* branch of the pythagorean48 trust head, with the learned confidence as the soft
branch only for the uncertified remainder. Shape the expert geometry per DIRECTIONS.md §4 (wide,
shallow, K ≥ 2048; fused activation quantization in the previous expert's epilogue) and let the
weighted-consensus router (defaults from `tripartite-rs-archive`: pathos .25 / logos .45 / ethos .30)
run in the *bandwidth-bound* regime the DIRECTIONS note describes for small batches.

