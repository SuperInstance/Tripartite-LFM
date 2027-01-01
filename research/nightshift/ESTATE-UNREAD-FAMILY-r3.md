# ESTATE-UNREAD-FAMILY-r3 — CUDA-search remainder bodies

Access date: 2026-12-30. Lane: grok2. Fetch window UTC: `2026-12-31T06:12:06Z`–`06:26:33Z`, follow-up `06:27:24Z`–`06:32:49Z`. Cache: `sources/converge-20261230/estate-unread-family-r3/`. Method: live `user:SuperInstance cuda` search, repo lookup, recursive tree, and implementing bodies via GitHub API and `raw.githubusercontent.com`. User-Agent `grok-desk-research/1.0`. HTTP 403 would have stopped that host. This pass saw HTTP 403 **0** and status 0 **0**. No clone. No git. No `cargo test`. No GPU compile. `ESTATE-AUDIT.md` left unchanged (256 lines). `ESTATE-UNREAD-FAMILY-r2.md` was already present at this write, so this is the r3 path and r2 was not overwritten. Blind lens: claim-binder design files were not read. Labels: `[measured]`, `[inferred]`, `[unverified]`. One-lens evidence, not a Clay verdict.

## Named audits already on disk `[measured]`

grok2 root named notes include `ESTATE-AUDIT.md`, `ENCLOSURE-AUDIT.md`, `LEAN-AUDIT.md`, `LEAN-EXTRA-AUDIT.md`, `NUMERICAL-BODIES-AUDIT.md` plus CHECK, `DSP-BODIES-AUDIT.md` plus CHECK and r2, `METAL-LATTICE-AUDIT.md` plus CHECK, `METAL-LATTICE-SIBLING-AUDIT.md` plus CHECK, `CUDA-METAL-EXTRA-AUDIT.md`, `RUNTIME-CUDA-REMAIN-AUDIT.md`, `ESTATE-UNREAD-REMAIN-AUDIT.md` plus CHECK, `ESTATE-REMAIN-FAMILIES.md` plus CHECK, `ESTATE-AUDIT-FOLD.md` plus CHECK, `ESTATE-AUDIT-FOLD-r2.md`, conservation search/body notes through `CONSERVATION-SEARCH-REMAIN-AUDIT.md` and `CONSERVATION-BEYOND58-BODIES-R2.md`, Hodge/spectral/lattice/fluid/PDE family notes, and the newly landed `ESTATE-UNREAD-FAMILY-r2.md`.

`sources/` named notes include `audit-metal.md`, `audit-metal-r2.md`, `audit-fluids.md`, `audit-hodge*.md`, `audit-lattice-remaining*.md`, and conservation-search rest notes. `audit-metal-r2.md` recorded CUDA search `total_count` 110 and opened only the first page of 10.

## Candidate check before choosing `[measured]`

| Candidate | Size | Named body audit already on disk | Why not chosen |
|---|---:|---|---|
| Enclosure / e-process leftovers | 7 crates | `ENCLOSURE-AUDIT.md`; `enclosure-recheck/` opened crate `src/` | Small. Recheck already opened implementing modules. |
| Lean triage leftovers | 5 + 2 extra names | `LEAN-AUDIT.md`, `LEAN-EXTRA-AUDIT.md`; `lean-recheck/` opened `.rs`/`.py` | Small. Recheck opened the Lean triage sources. |
| Numerical bodies leftovers | 3 crates | `NUMERICAL-BODIES-AUDIT.md` plus CHECK; DSP bodies plus CHECK | Named audit plus check. Bodies were read. |
| Conservation search README censuses | 125 remain / 117 beyond-58 | later body audits opened those names | README census later received source-body audits. |
| CUDA leftovers outside the two metal-lattice audits | **100** of 110 search hits | no named body audit of this 100-name remainder | Largest remaining certificate-adjacent family. |

`METAL-LATTICE-AUDIT.md` named 14. `METAL-LATTICE-SIBLING-AUDIT.md` named 61 sibling lookups. Union coverage inside the live CUDA search is 10 names: `cudaclaw-bridge`, `quilt-cuda`, `superinstance-gpu-compute`, `constraint-gpu-kernels`, `gpu-sheaf-laplacian`, `flux-vm-gpu`, `gpu-symplectic-integrator`, `flux-gpu`, `async-gpu-dispatch`, `ternary-lattice`. The other 100 search hits are this family.

Some of those 100 names appear in older notes (`cudaclaw`, `lau-math-cuda`, `conservation-spectral-cuda`, `cuda-constraint-checker`, and several conservation-search hits). Those older notes are not a named body audit of the 100-name CUDA-search remainder. This pass opened the remainder bodies.

## Live search `[measured]`

`GET https://api.github.com/search/repositories?q=user:SuperInstance+cuda&per_page=100` pages 1–2, window start `2026-12-31T06:12:06Z`:

| Page | HTTP | `total_count` | `incomplete_results` | Items |
|---|---:|---:|---|---:|
| 1 | 200 | 110 | false | 100 |
| 2 | 200 | 110 | false | 10 |

Unique names: **110**. Remain after the two metal-lattice audits: **100**. Saved: `search/page-1.json`, `search/page-2.json`, `search/census.json`, `search/remain-names.txt`.

## HTTP counts `[measured]`

Recount of every `*.status` sidecar under the r3 cache:

| Surface | Files | 200 | 404 | 403 | 0 | Other |
|---|---:|---:|---:|---:|---:|---:|
| `search/*.status` | 2 | 2 | 0 | 0 | 0 | 0 |
| `repos/*.status` | 100 | 100 | 0 | 0 | 0 | 0 |
| `trees/*.status` | 100 | 100 | 0 | 0 | 0 | 0 |
| `raw/**/*.status` | 618 | 618 | 0 | 0 | 0 | 0 |
| **Total** | **820** | **820** | **0** | **0** | **0** | **0** |

GitHub API: 202 HTTP 200 (2 search + 100 repo + 100 tree). `raw.githubusercontent.com`: 618 HTTP 200 (348 first-wave implementing files + 270 follow-up CUDA / Lean / markdown bodies). All 100 remain repo lookups and all 100 recursive trees returned HTTP 200. No tree was truncated.

## Names opened `[measured]`

All 100 remain names returned GitHub HTTP 200. Bodies opened this pass:

`cudaclaw`, `plato-tile-spec-c`, `eisenstein-cuda`, `flx-cuda`, `tile-cuda`, `snapkit-cuda`, `flux-cuda`, `holodeck-cuda`, `cuda-claw`, `SuperInstance`, `cuda-constraint-checker`, `lau-math-cuda`, `grand-pattern-cuda`, `ternary-cuda-kernels`, `lau-cudaclaw-bridge`, `conservation-spectral-cuda`, `cuda-constraint-engine`, `constraint-theory-core-cuda`, `ternary-cuda-kernels-v2`, `gpu-persistent-homology`, `constraint-kernel-verify`, `constraint-bench-suite`, `bordercollie`, `crdt-bench`, `jetsonclaw1`, `device-router`, `marine-gpu-edge`, `oxide-pipeline`, `tropical-attention-kernel`, `lau-math-opencl`, `flux-hardware`, `jc1-ct-bridge`, `ternary-registry`, `oxide-loadshed`, `oxide-capacity`, `ternary-inference-sim`, `ternary-signal-flow`, `ternary-backpressure`, `oxide-raft-log`, `ternary-paxos`, `ternary-mirror`, `oxide-tenancy`, `flux-vm-dispatch`, `ternary-priority-queue`, `native-conservation-core`, `ternary-intent-cache`, `ternary-watermark`, `ternary-version`, `warp-ternary-vote`, `ternary-consensus`, `ternary-lease`, `ternary-gc`, `ternary-reassembly`, `oxide-checkpoint`, `oxide-canary`, `ternary-semaphore`, `ternary-antidote`, `oxide-chunk`, `oxide-epoch`, `ternary-topology`, `ternary-routing`, `oxide-federation`, `ternary-shard`, `ternary-benchmark`, `ternary-gate`, `ternary-retry`, `oxide-workflow`, `ternary-interpreter`, `ternary-sketch`, `ternary-rate-limiter`, `ternary-search-index`, `kev-substrate-competition`, `flux-tensor-midi`, `conservation-compiler`, `fleet-phase`, `federated-ternary`, `flux-autoscale`, `construct-hotswap`, `construct-supply-chain`, `intent-flux-bridge`, `construct-provenance`, `conservation-languages`, `oxide-gradient`, `oxide-health-monitor`, `oxide-slotmap`, `oxide-tombstone`, `oxide-ring`, `ternary-fault-tree`, `oxide-lease-grid`, `ternary-bloom-filter`, `oxide-sandbox`, `oxide-compile-cache`, `oxide-barrier`, `oxide-journal`, `oxide-circuit-breaker`, `ternary-dispatch`, `ternary-pack`, `oxide-energy-balance`, `mud-arena`, `flux-importer`.

`cuda-claw` and `jetsonclaw1` trees contain no implementing source. Their opened bodies are markdown: `cuda-claw` `README.md`, `CHARTER.md`, `DOCKSIDE-EXAM.md`; `jetsonclaw1` `README.md`.

## NS-token hits `[measured]`

Case-insensitive grep of all 618 landed raw bodies for `navier`, `stokes`, `leray`, `incompressible`, `continuum`:

| Token | Line hits |
|---|---:|
| `navier` | 0 |
| `stokes` | 0 |
| `leray` | 0 |
| `incompressible` | 0 |
| `continuum` | **1** |

The single hit is a repository-name link, not an operator:

```250:250:sources/converge-20261230/estate-unread-family-r3/raw/SuperInstance/README.md
**The beam-quilt programme (October 2026):** [beam-quilt](https://github.com/SuperInstance/beam-quilt) (the spec: state → transmission → state, receivers sovereign, every crossing booked on both sides) · [quilt-engine](https://github.com/SuperInstance/quilt-engine) (the reference implementation) · [chrono-tensor](https://github.com/SuperInstance/chrono-tensor) (time-first: many iterators, shifting overlapping context windows) · [chrono-flight](https://github.com/SuperInstance/chrono-flight) (the fleet's flight recorder) · [continuum-runtime](https://github.com/SuperInstance/continuum-runtime) (the runtime sketch) · [tells](https://github.com/SuperInstance/tells) (leaderless sensor neurons — a line of GPS tells along a hull, fused into a steering compass)
```

No opened implementing body contains those five tokens.

## Per-body certification `[measured]`

For every opened body: continuum-operator certificate **no**; Navier–Stokes residual certificate **no**. Closest discrete objects are graph Laplacians, a CSR heat kernel `e^{-tL}`, Eisenstein snaps, constraint bounds, sonar delay-and-sum, and ternary fleet algebra.

| Name | Opened bodies | What the opened source shows | Continuum operator | NS residual |
|---|---|---|---|---|
| `cudaclaw` | 12 CUDA/Rust | persistent CRDT worker (`kernels/executor.cu:1-6`) | no | no |
| `plato-tile-spec-c` | 5 C/H | host tile init (`src/tile.c:13`) | no | no |
| `eisenstein-cuda` | 2 | Eisenstein norm `a^2 - a*b + b^2` (`include/eisenstein.cuh:6`) | no | no |
| `flx-cuda` | 12 | GPU priority scheduler (`src/flx_cuda.cu:2-8`) | no | no |
| `tile-cuda` | 12 | tile-field CUDA wrappers (`src/tile_cuda.cu:2-5`) | no | no |
| `snapkit-cuda` | 32 | Eisenstein snap / reduce / topology | no | no |
| `flux-cuda` | 3 | FLUX bytecode VM on device (`src/flux_cuda.cu:15-20`) | no | no |
| `holodeck-cuda` | 4 | GPU MUD combat tick (`kernels/holodeck_kernels.cu:2-8`) | no | no |
| `cuda-claw` | 3 markdown | README claims a CUDA workflow runtime; tree has no `.cu` | no | no |
| `SuperInstance` | README + 12 fleet-metrics | profile README; `fleet-metrics/src/lib.rs:1` γ+η=C reporting | no | no |
| `cuda-constraint-checker` | 4 | int8 bounds kernel (`src/constraint_checker.cu:10-18`) | no | no |
| `lau-math-cuda` | 8 | CSR Laplacian, `e^{-tL}`, Noether charges | no | no |
| `grand-pattern-cuda` | 4 | cosine-similarity kernel (`src/kernels.cu:18-20`) | no | no |
| `ternary-cuda-kernels` | 5 | ternary jam session (`kernels/ternary_jam.cu:2-8`) | no | no |
| `lau-cudaclaw-bridge` | `src/lib.rs` | adapter traits to CUDAclaw (`src/lib.rs:1-8`) | no | no |
| `conservation-spectral-cuda` | 8 | dense graph Laplacian `L = D - W` | no | no |
| `cuda-constraint-engine` | 12 | bounds + Eisenstein norm (`src/kernels.cu:2-5`) | no | no |
| `constraint-theory-core-cuda` | `lib.rs` + FFI | CSP FFI; names `sonar_physics_kernel` (`src/lib.rs:15-18`) | no | no |
| `ternary-cuda-kernels-v2` | 9 | same jam / harmony / groove kernels | no | no |
| `gpu-persistent-homology` | 7 | union-find H0 persistence (`src/h0_persistence.cu:4-10`) | no | no |
| `constraint-kernel-verify` | 3 | exhaustive constraint harness (`verify.cu:2-4`) | no | no |
| `constraint-bench-suite` | 6 | CUDA / AVX constraint benches (`gpu/cuda_bench.cu:2-4`) | no | no |
| `bordercollie` | 3 Python | fleet herding agent (`bordercollie.py:2-6`) | no | no |
| `crdt-bench` | 11 | CRDT merge microbench (`cuda/bench.cu:1-3`) | no | no |
| `jetsonclaw1` | README | edge-node charter; tree has no source | no | no |
| `device-router` | 12 Python/JS | ML device router (`device_router/router.py:1`) | no | no |
| `marine-gpu-edge` | 12 | sonar delay-and-sum (`src/sonar_beamformer.cu:1-10`) | no | no |
| `oxide-pipeline` | `src/lib.rs` | 5-layer GPU pipeline sim (`src/lib.rs:3-5`) | no | no |
| `tropical-attention-kernel` | 5 | max-plus attention (`src/tropical_attention.cu:4-16`) | no | no |
| `lau-math-opencl` | 9 | OpenCL matmul (`lau_cl_matrix.c:8-12`) | no | no |
| `flux-hardware` | 15 | FLUX constraint CUDA graphs (`cuda/flux_cuda_graphs.cu:2-5`) | no | no |
| `jc1-ct-bridge` | 5 | constraint-theory bridge (`src/lib.rs:1-6`) | no | no |
| `native-conservation-core` | 8 | ternary MAC kernel (`src/ternary_mac_kernel.cu:2-6`) | no | no |
| `flux-tensor-midi` | 245 CUDA/Lean + first-wave 12 | N-queens, snap, deadband, MIDI, archived GPU experiments | no | no |
| `conservation-languages` | 20 | ternary cancellation in  several languages; Lean sketch | no | no |
| `mud-arena` | 12 | MUD evolution engine (`src/evolve.py:3-8`) | no | no |
| `kev-substrate-competition` | 12 | MAP-Elites archive (`gan/qd.py:1-6`) | no | no |
| remaining 63 `ternary-*` / `oxide-*` / construct / flux host crates | mostly `src/lib.rs` | GPU-fleet schedulers, ternary votes, leases, journals, packers | no | no |

The 63 host crates opened as `src/lib.rs` (and a few examples/tests) are ternary GPU-fleet bookkeeping: registries, Paxos/Raft logs, leases, GC marks, Bloom filters, packers, autoscale, provenance. Their module docs name GPU queues, ternary `{-1,0,+1}` signals, or CRDT merge. None states a continuum operator or an NS residual. `[inferred]` from those opened `lib.rs` headers.

## Sharp cites `[measured]`

1. **Graph heat kernel, not a continuum heat certificate.** `lau-math-cuda` `lau_heat_kernel_cuda.cu:1-2`: `Parallel heat kernel e^{-tL} computation`. The matvec is CSR SpMV at `:25-36`.
2. **Graph Laplacian.** Same repo `lau_laplacian_cuda.cu:1-3`: `Graph Laplacian on GPU` / `CSR Laplacian construction, batched spectral gap, power iteration`.
3. **Dense conservation Laplacian.** `conservation-spectral-cuda` `src/laplacian.cu:95-97`: `Build unnormalized Laplacian: L = D - W`.
4. **Double-precision name, float cuSOLVER call.** `conservation-spectral-cuda` `src/eigen.cu:4` says `dsyevd`. `:205` calls `cusolverDnSsyevd`.
5. **Discrete persistence.** `gpu-persistent-homology` `src/h0_persistence.cu:4-10` is union-find H0 on a filtration of edges.
6. **Sonar beamforming.** `marine-gpu-edge` `src/sonar_beamformer.cu:7-10` writes delay-and-sum `delay(i) = i * d * sin(theta) / c`.
7. **Eisenstein snap claim.** `snapkit-cuda` `src/eisenstein_snap.cu:3-6` claims `H¹ = 0 guarantee` for an Eisenstein lattice snap. That sentence is a crate claim about hexagonal snap, not a continuum Hodge or NS residual check.
8. **Ternary energy invariant.** `oxide-energy-balance` `src/lib.rs:3-5` says it “Proves ternary operations preserve algebraic invariants”. `:8` stores `Energy(pub i32)` as a sum of ternary values.
9. **Lean sketch still has `sorry`.** `conservation-languages` `lean/CONSERVATION_PROOF_SKETCH.lean:172-175` states `theorem conservation_law` as `mutualInfo + condEntropy = ternaryEntropy`. `:208` is `sorry`. The file is a ternary Shannon-chain sketch, not an NS proof.
10. **Markdown-only CUDA hits.** `cuda-claw` `README.md:1-3` claims a GPU CLAW runtime. `CHARTER.md:4` says `GPU-accelerated SmartCRDT orchestrator`. The live tree is four markdown/license blobs. `jetsonclaw1` `README.md:1-3` is an edge-node charter with no source files.
11. **Constraint bounds.** `cuda-constraint-checker` `src/constraint_checker.cu:10-18` checks `int8` values against `lo`/`hi`.
12. **Persistent CRDT worker.** `cudaclaw` `kernels/executor.cu:1-6` is a persistent GPU kernel polling a command queue and writing SmartCRDT cells.

## Verdict `[measured]`

The largest certificate-adjacent family still without a named body audit was the 100-name CUDA-search remainder outside `METAL-LATTICE-AUDIT.md` and `METAL-LATTICE-SIBLING-AUDIT.md`. All 100 names are live. 618 bodies were opened. NS-token hits: `navier` 0, `stokes` 0, `leray` 0, `incompressible` 0, `continuum` 1 (a README link to `continuum-runtime`). None of the opened bodies certifies a continuum operator or a Navier–Stokes residual. The family is CUDA/OpenCL kernels, GPU-fleet host crates, ternary algebra, constraint checkers, sonar/MUD toys, and two markdown-only CUDA names.

## Gaps

- GPU kernels were not compiled or run. Tests were not re-run.
- `SuperInstance` tree has 727 blobs; this pass opened README plus 12 `fleet-metrics` sources.
- `flux-tensor-midi` tree has 6041 blobs; this pass opened the 244 CUDA/PTX files, one Lean file, and the first-wave 12 bodies. Other blobs stay unread. `[unverified]` for unread non-CUDA files in that tree.
- Small host crates were classified from `src/lib.rs` (plus a few examples). Unopened README/`tests/` files on those crates stay unread.
- `conservation-languages` Lean sketch was read; a Lean build was not run. The 16 `sorry` tokens in that file stay on the sketch.
- `ESTATE-AUDIT.md` was not edited. `ESTATE-UNREAD-FAMILY-r2.md` was not overwritten.

## Seams

1. A CUDA receipt can cite `lau-math-cuda` and `conservation-spectral-cuda` as graph-Laplacian / CSR heat kernels; the receipt has to say those kernels were not run here and that `e^{-tL}` is a graph operator.
2. `cuda-claw` and `jetsonclaw1` can be listed as live CUDA-search names whose trees contain no kernel source.
