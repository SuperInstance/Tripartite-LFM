# Breakthroughs — merged expert synthesis (wide copy, 2026-12-29)

Tracked-tree copy of `.research-cache/breakthroughs/BREAKTHROUGHS-MERGED.md` (including §10 GPU-spasim probe addendum). Full evidence: `.research-cache/breakthroughs/experts/` (Seed-2.0-pro, Hy4, DeepSeek-V4-Pro, deepseek-pro, limited-hardware), `provenance/`, `review/EXPERT-CLAIMS-AUDIT.md`, `gpu-spasim-probe/`, `unoq-lab/`. Labels [proved]/[measured]/[design]/[inferred]/[unverified]/[speculation]; external breakthrough truth is [unverified] here.

---

# BREAKTHROUGHS-MERGED.md — expert-panel synthesis (breakthrough compression, GPU spasim/gridclaw/PLATO, UNO Q limited hardware)

Prepared by orchestrator (deepseek-flash), 2026-12-30 ~12:38 AKST / 21:38 UTC, from:
- Expert memos: `experts/seed20pro/`, `experts/hy4/`, `experts/dsv4pro/`, `experts/deepseek-pro/`, `experts/limited-hardware/` (plus direct transcripts).
- Dated provenance audit: `provenance/PRE-EXISTING-EVIDENCE.md`, `MATRIX.tsv`, `SOURCES.tsv`.
- Red-team claims audit: `review/EXPERT-CLAIMS-AUDIT.md` (26-row audit; merge guidance followed here).
- UNO Q lab results: `.research-cache/unoq-lab/RESULTS.md` + follow-up `unoq-lab-2/` (running).
- Supporting evidence: `gln-crates/docs/STAGE2-MERGED.md`, `STAGE3-NOTES.md`, `gridclaw/catalog/CATALOG.md`, `z3-sm89/STATE.md`, `tutor-scout/STATUS.md`, `spasim-rust/work/`.

Labels: [proved]/[measured]/[design]/[inferred]/[unverified]/[speculation]. External breakthrough truth (Riemann Nov 2026, Beal, Langlands GL_n Dec 2026, weekly wave) is [unverified] here — local SciAm/input claims only.

---

## 0. Executive answer

1. **The compressible object is the claim/audit surface, not the proof.** For gln: 37,779-line Challenge.lean carries **29 `Results.*` theorems → 156 top-level clauses → 232 ∧ → 272 distinct dotted atoms → 2,306 Prop-valued declarations → 724-decl / 443-Prop strict closure**; the trust surface is **516 `sorry` + 1 environment-mutating `elab "new_file"` cluster (643 uses) + 0 axiom/unsafe/run_cmd**. Our zero-dep tools compress the *audit/reporting path* to O(10³) lines and seconds, **not the 18M-line proof witness**. No shorter proof of Riemann/Beal/Langlands is claimed or found.
2. **Honest audit output is a bounded no-verdict receipt.** At 15:31 UTC the gln audit showed **5/8 checks pass, 1 running, 2 no verdict, 0 rejected**; con-ron accepted **1,598,150 / 2,314,919 declarations = 69.037%** (1,071,000,000 lines / 61.3 GB) and declined at 1,285,000,000 lines (`arena: expr constructor at capacity`); a second decline cause is **version-skew** (v4.36 bundles). 69% coverage must never be reported as "verified".
3. **Dated precedence is real for parts of the estate, not for the gln audit itself.** Genuinely earlier than the Riemann sidebar (Nov 20, 2026) and gln repo creation (2026-12-29T06:10:22Z): `constraint-theory-core` crate 2026-03-19; `cudaclaw` first commits 2026-03-17 / crate 0.1.0 2026-04-25 (persistent GPU kernel, lock-free SPSC queue, warp-level SmartCRDT); `eisenstein` 0.1.0 2026-05-07; `gpu-ternary-engine` 2026-06-04; `gpu-bench-lab` Jun 6–11 on RTX 4050; AI-Writings `GPU_GROUND_TRUTH` 2026-06-10. Barely pre-gln: `exact-int-linalg` 0.1.1 2026-12-27 14:22Z; public `SuperInstance/Tripartite-LFM` repo created 2026-12-28T21:30:41Z (4 h 13 m before gln) — **documentation-only** (37 docs; program source untracked). **Post-gln (honest gap):** z3-sm89 09:02Z, gridclaw 09:55Z, tutor-scout 10:41Z, gln-crates 19:49Z, spasim 20:55Z on Dec 29; no earlier Lean/olean audit artifact exists. Modest claim: **the primitives/method existed and were validated months earlier at far lower compute; the gln audit crates and GPU-determinism contract are post-discovery improvements.** No boasting; no claim we reproduced or proved any external breakthrough.
4. **GPU-native spasim × gridclaw × PLATO is architecturally plausible but not free.** State = **1,932 common + 24×96 student = 4,236 f64 = 33,888 B ≈ 33.1 KB/universe**; full-state L2 residency (24 MiB) ≈ **742 universes** (common-only ≈1,628); 6 GiB fits ≈185k universes. Gridclaw belongs as **control plane only** (48 B CommandFrame/ring, HLC total order, FNV-1a128 replay digest, GC/placement/bitplane/persistent dispatcher) — **not** as join semantics for sequential arithmetic game state (no non-trivial group is an ACI join [proved]). GPU wins at large U (parallel universes) / large P (perspective fan-out), loses on a single 24-agent turn-based game due to ~7–11 µs launch/event floor and f64 throughput; exactness contract (no FMA, no float atomics, deterministic transcendentals) is the main engineering cost. Bounded GPU probe `breakthroughs/gpu-spasim-probe/` is running to replace estimates with measurements; reject Seed's fabricated 1536/1587-universe and 4.9 ms numbers.
5. **UNO Q limited hardware:** USB enumeration, `/dev/ttyACM0`, and `arduino-cli` identify the board (`2341:0078`, `arduino:zephyr:unoq`, core 1.1.0); **Linux side is currently unreachable** (ADB `3110757068 offline`; serial silent at 115200/9600/921600; no USB net/mDNS). Safe compile-only Zephyr sketches succeed: integer bench **static 29,612 B flash (3%) / 10,072 B RAM (3%)**; dynamic 86,608 B/37,340 B; six zero-dep crates pass `cargo check` for aarch64-unknown-linux-gnu; a 5,912 B freestanding no_std static bench was built. Upload was not attempted (remoteocd via offline ADB; first upload updates Zephyr loader). A follow-up connectivity/upload lane (`unoq-lab-2/`) is running. No device timings yet — all device claims remain [inferred]/[unverified] until measured.

---

## 1. Verified numbers used in this synthesis (corrected per red-team audit)

| Item | Value | Evidence |
|---|---|---|
| gln source/archive | 129,496 files / 1,235,831,223 B (+ Challenge.lean = 129,497 / 1,237,758,691 B); Challenge.lean 37,779 lines / 1,927,468 B sha256 `7192667d…` | STAGE1/2; claim-surface |
| gln export | 12,186,304,173 B zstd (12.2 GB) / 99,741,333,546 B uncompressed (99.7 GB); 2,314,919 declarations; single zstd frame; meta first line pins exporter/format 3.1.0, Lean 4.34.1 githash `5045d005…`; first 3 axiom records `propext`, `Quot.sound`, `Classical.choice` | STAGE2 |
| gln claim surface | 5,076 named decls (5,095 keyword-counted, 19 anonymous instances); 2,306 Prop-valued (1,811 def+13 abbrev+464 structure+18 class); 29 theorems, 156 top-level clauses (1–20), 232 ∧, 272 union dotted atoms (292 summed), 5 `type_of%` aliases; 647 short-name collisions, 0 FQN duplicates; GrandRiemann ×5, Words ×3, Ramanujan ×2; 516 sorry; 3 non-trailing sorry-in-instance lines (1737/15194/16494; broad rule 87/113); 643 `new_file` uses; 0 vacuity; strict closure 724 decls/443 Prop; loose 1,681/789; 4,530 ambiguity tokens; review units 443 trusted vs 2,306 untrusted | claim-surface DONE (37 tests) |
| gln audit status | 5/8 pass, 1 running, 2 no-verdict, 0 rejected; con-ron 1,598,150/2,314,919 = 69.037% (1,071,000,000 lines / 61.3 GB), declined at 1,285,000,000 lines `arena: expr constructor at capacity`; version-skew decline v4.36 bundles; density 65.115 (1 MiB) / 92.548 (8 MiB) / 740.7 (global) lines/decl | STAGE2/3 |
| gridclaw | core 48 B Command, HLC 16 B (48-bit ms), 2,670 total/1,732 non-test LoC, 0 deps; 0.3.0 fixes 93 tests; conformance-lab 5 crates/68 tests/6,273 LoC/0 external; gc 100,000/100,000 lossy runs converge (34.5% fewer entries; unsafe variant diverges 124/300); GPU leaf: 10^5 multisets GPU==CPU 0 mismatches, f64 division 9,501,697 pairs 0 mismatches, full-order GPU fold 17.5 ms vs 0.131 ms CPU (~130× slower), batch crossover B≈214/747 vs 33.9 ns dispatch; trace placement 52.7–63.6% cost cut 0 ping-pong, delta 99.78–99.99% bytes | CATALOG, labs |
| z3-sm89 | 0.7102 ms cold @2.055 GHz (~1.44e6 cycles, 98.0 T); 0.5371 ms warm @2.705 GHz (128.3 T); cycles invariant; LOP3 20k×4096 exact; RTX 4050 20 SMs, 24 MiB L2 (25,165,824 B), 6 GiB; H2D 13.3 GB/s pinned; persistent ack 9.18–10.40 µs vs launch+sync 21.95–41.40 µs | STATE.md |
| tutor-scout | ~25 ms pinned judge; natural FRR 17.60% / FAR 7.95% (no natural certification); bundle 9e115514… 12/12 verifier, 20/20 conformance, 14/14 tamper; distillation t5 AUC .9743, t18 OOD AUC .9944 (FRR 2.24%/FAR 4.17%, threshold-fragile; offline only) | STATUS.md |
| spasim | published 0.5.0 crates.io; 7,752 total / ~6,701 src LoC; 63 tests + 1 doctest; 0 deps; 1,932 common + 24×96 student = **4,236 f64 = 33,888 B ≈ 33.1 KB/universe** (NOT 4,224/34 KB); closed forms W=⌊log10(9D/11)⌋, kill range exp((1−1/n)E/S − pd^1.7)−1 | spasim work |
| UNO Q | USB 2341:0078 Uno Q attached via usbipd; /dev/ttyACM0; arduino-cli 1.6.1 + arduino:zephyr 1.1.0 FQBN arduino:zephyr:unoq; bench compile static 29,612 B flash (3%) / 10,072 B RAM (3%); dynamic 86,608/37,340; six zero-dep crates cargo check aarch64 pass; no sysroot; 5,912 B freestanding no_std static bench; Linux side unreachable (ADB offline, serial silent); upload not attempted | unoq-lab/RESULTS.md |
| L2/universe math | 25,165,824 / 33,888 = **742.6** full-state universes (common-only 1,932×8=15,456 B → 1,628; 19.5 MiB → 603) | arithmetic check |

---

## 2. Ranked theses after red-team audit

1. **Claim/audit compression is real and measured** — 29/156/232/272/2,306/443/516+1/69.0% surface; the 18M-line witness is not compressed. State counting rule + hidden TCB in the same sentence: "~950 LoC audit" trusts Lean 4.34.1 + Mathlib + 12.2 GB zstd/99.7 GB export + hardware; lines ≠ complexity.
2. **Coverage receipts beat "verified"** — `verdict-log/run/v1` (zero dep, 32 tests): 5 pass/1 running/2 no-verdict/0 rejected; five-cause non-verdict taxonomy (Capacity, VersionSkew, UnsupportedConstruct, ResourceLimit, BrokenInput + NotRun/OperatorAbort); coverage 69.037% declarations; declined ≠ rejected.
3. **No-execution trust boundary is the highest-leverage triage** — `lean-trust-scan` (0 dep, 33 ms on Challenge.lean): 516 sorry, 1 env-mutation `elab "new_file"` cluster (643 uses, resets auxLemmasExt/Match.matcherExt/sparseCasesOnCacheExt), 0 axiom/native_decide/unsafe/run_cmd/etc.; explicitly heuristic, "sorry-free ≠ sound".
4. **Constant-memory export indexing + positional capacity model** — `lean-export-index` (0 dep): 1 MiB prefix 2,275 decls / 65.115 l/decl / index 1.91% / RSS 6.2 MB; 8 MiB 12,877 decls / 92.548 / 1.59% / 17.5 MB; con-ron model reproduces 69.037% exactly; `lean-export-shard` (1 path dep): plan max2000 → 2 dependency-closed shards, duplication factor 1.7578, 0 unplaceable, broken shards rejected; feasibility remains blocked on unknown shared-base size (single zstd frame, solution decls last); fallback = capacity report + checker-side ask.
5. **Deterministic fold + receipts compress distribution** — HLC 48-bit ms, 48 B Command, FNV-1a128 replay, GC epochs 100k/100k lossy runs converge, 34.5% fewer entries; GPU fold 10^5 multisets 0 mismatches; f64 division 9,501,697 pairs 0 mismatches; explicit negative: full-order GPU fold ~130× slower at small size; no non-trivial group ACI join.
6. **Compact judge/conformal is triage only** — FRR 17.60% / FAR 7.95% natural; no natural certification; LLM teacher (DeepSeek flash 0.56%/0%, Seed 0.28%/1.67%) offline only; distilled linear student retains ranking (AUC .9743/.9944) but threshold-fragile.
7. **Closed-form/flat-state fidelity is our cleanest "better math → fewer lines" existence proof** — spasim 0.5.0: 7,752 total/~6,701 src LoC, 0 deps, 1,932-word schema, closed-form warp ladder/kill range, published crates.io 0.5.0. It is **not** evidence about number theory.
8. **GPU-spasim architecture (see §4)** — gridclaw control plane only; full-state 33.1 KB/universe; L2 ≈742 universes; crossings U/P large; exactness contract and f64 throughput are the walls; GPU probe running for measurements.

---

## 3. Dated-precedence framing (from provenance audit; modest, no boasting)

| Category | Dated artifacts | What it supports | What it does NOT support |
|---|---|---|---|
| **A. Genuinely pre-announcement (Mar–Jun 2026; pre-Riemann Nov 20 & gln Dec 29)** | `constraint-theory-core` crate 1.0.0 2026-03-19; `cudaclaw` first commits 2026-03-17 / crate 0.1.0 2026-04-25 (persistent GPU kernel, lock-free SPSC queue, warp-level SmartCRDT); `cuda-crdt`/`cuda-consensus` Apr 10–13; `constraint-kernel-verify` May 10; `eisenstein` 0.1.0 2026-05-07; `gpu-ternary-engine` 2026-06-04; `gpu-bench-lab` Jun 6–11 (RTX 4050 20 SMs/6 GB); AI-Writings `GPU_GROUND_TRUTH` 2026-06-10, lattice May 25, constraint poetry May 24 | The *methods/primitives* (persistent GPU kernels, ternary/exact arithmetic, constraint/CRDT machinery, agent-audience writing) existed and were validated months before the 2026 AI-math announcements, at far lower compute | No claim these artifacts solved or prove Riemann/Beal/Langlands; no causal claim about frontier labs |
| **B. Barely pre-gln (Dec 27–28)** | `exact-int-linalg` crate 0.1.1 2026-12-27 14:22Z; `eisenstein-quantize` crate 0.1.0 Dec 27 00:51Z; public `SuperInstance/Tripartite-LFM` repo created 2026-12-28T21:30:41Z (20 commits 72f6a9a→a9b6c73, 37 docs) — docs-only | Public repo predates gln repo creation 2026-12-29T06:10:22Z by ~4 h 13 m (docs/design only) | Not source-code precedence; not the gln audit |
| **C. Post-gln (Dec 29, honest gap)** | z3-sm89 09:02Z; gridclaw 09:55Z; tutor-scout 10:41Z; gln-crates 19:49Z; spasim 0.5.0 published 20:55Z; audit side-project CRDT/GC/GPU-leaf all Dec 29 | Post-discovery improvements: our gln audit crates, GPU determinism contract, current measurements | Must NOT be framed as prior to gln; no earlier Lean/olean audit artifact exists in estate |

Announcement anchors: gln repo created 2026-12-29T06:10:22Z, pushed 06:49:31Z; SciAm Langlands piece Dec 29; Riemann sidebar **Nov 20, 2026**; Beal date inferred ~Dec 22 [inferred]; all breakthrough truth claims [unverified] (web offline).

---

## 4. GPU-native spasim with gridclaw underneath PLATO (merged design)

**State/layout.** Full state = 1,932 common words + 24×96 student words = **4,236 f64 = 33,888 B ≈ 33.1 KB per universe**. SoA-over-universes (`[U][W]` or field-major arrays), universe-per-block/warp variants; flags via bitplanes, warp as integer log, orientation via fixed/integer trig if exactness demands; optional Q32.32 fixed point. 24 MiB L2 holds ~**742** full-state universes (≈1,628 common-only); 6 GiB holds ≈185k universes. The earlier 1,536/1,587 universe claims and 4,224-word arithmetic are rejected (see audit).

**Gridclaw under PLATO (control plane only).** 48 B CommandFrames for player/agent inputs (host→GPU ring or mapped pinned memory); HLC 16 B (48-bit ms) + deterministic total-order fold for command application/observations; replay log 48 B records + FNV-1a128 digest for determinism/rollback; GC epochs for churning perspectives; placement controller for hot cells/perspectives; bitplane step for flags/ternary fields. **Do not** use slot-join/LWW CRDT semantics for arithmetic game state (no non-trivial group is an ACI join; arithmetic updates are per-owner sequential), use them only for LWW/shared PLATO metadata/overrides. PLATO layer: shared arena/common-block state updated once per tick; per-perspective projection/observation/rendering computed in parallel from shared state (O(P) work over shared state, not O(P·S) state copies); 156-d feature vectors + optional cheap view summaries; lessons/tutor state as gridclaw cells.

**Kernel phases.** Per-tick order preserved (read `spasim-rust/work/src/sim.rs` ~1032–1278): input apply → move objects → weapons/teams (phasor damage `P/(ln(r+1)+pd^1.7)`) → torpedoes/detonation → economy/economy revolt → events/observations. Options: persistent 128-block kernel with grid barriers (cooperative groups / device-side atomic barrier) or dependent phase kernels; per-universe/perspective ownership for regular phases; warp-level specialization for perspective fan-out.

**Determinism contract.** No float atomics (int/u64 atomicMax exact); `--fmad=false` (FMA drift appears at step 2 for f64 in earlier experiments); f64 division is bit-exact on sm_89 (9,501,697 pairs 0 mismatches), but `sin/cos/log/pow` are not guaranteed — replace with exact/interval/rational forms or declare rounding; or Q32.32 for strict bits. Every timing reports cycles + measured clock state + span-vs-event; 19 s max per GPU lock hold.

**Scaling/crossover (hypotheses to be measured by GPU probe).** GPU wins when U universes and/or P perspectives are large (parallel rollouts/RL/evolution, batch observation/render); single-universe 24-agent turn-based latency is worse on GPU due to ~7–11 µs launch/event floor and small work. Estimate crossovers U~10³–10⁴ or P~10³–10⁴ [design/estimated], f64 throughput (~50× f32) vs CPU wall; L2 hot set ~742 universes; H2D 13.3 GB/s pinned. Reimplementation estimate ~3–5k lines, >50% exactness/verification (deepseek-pro) — unverified until built. Probe `breakthroughs/gpu-spasim-probe/` running measures state capacity, tick kernel bit-exactness/throughput, perspective fan-out, crossovers.

**Staged experiments (E1–E5).**
- E1 state layout + one-tick kernel bit-exact vs CPU (U=1,100,..); cycles/clock; memory — *running in probe*.
- E2 gridclaw command ring/HLC/replay digest on GPU vs CPU (small op); persistent dispatcher latency.
- E3 perspective fan-out P=24→100k observations/features + cheap views; throughput/memory; CPU crossover.
- E4 RL/evolution scaling: U parallel universes, many ticks/generations vs CPU baseline (spasim lab learn 200 gens ≈4.9 s; roundrobin 50 seeds ≈1.58 s on host).
- E5 PLATO tutor overlay/GC/placement under churn.

**Honest limits.** GPU won't help small P/U; sequential dependencies and branch divergence constrain; exact transcendentals hardest; PTX/format/driver portability; deterministic verification overhead; no claim "GPU always faster" (explicit negative: full-order GPU fold ~130× slower at small size).

---

## 5. UNO Q limited-hardware track

**Measured (lab, 2026-12-29).** USB attached via usbipd (Windows 2-1 2341:0078; WSL USB 1-2; `/dev/ttyACM0`); `arduino-cli` 1.6.1 + `arduino:zephyr 1.1.0` sees `arduino:zephyr:unoq`; ADB serial 3110757068 offline across resets; serial silent at 115200/9600/921600; no USB net/mDNS; WSL only neighbor 172.22.208.1 (unknown 192.168.0.78 not touched). Compile-only: hello/bench sketches clean; bench static **29,612 B flash (3%) / 10,072 B RAM (3%)**, dynamic 86,608/37,340; bench adds +956 B flash/+2,048 B bss over hello (512×u32 buffer); Cortex-M33 lacks __int128 so portable 32-bit-limb Q32.32 multiply used. Six zero-dep crates pass `cargo check` for aarch64-unknown-linux-gnu; no aarch64 libc sysroot; 5,912 B freestanding no_std static bench built (not executed; no transfer path). Upload not attempted (remoteocd via offline ADB; first upload updates Zephyr loader).

**Limits/unverified.** Linux side inaccessible (no uname/meminfo/cpuinfo/disk); 2 vs 4 GB variant unknown; no device timing/serial output; f64 portability across ARM unknown; no onnxruntime arm64 check; no power reading; serial output may be structurally held by router (per deadband-link-unoq README, different board).

**Top limited-hardware tool directions (limited-hardware expert, deduped against existing SuperInstance repos).**
1. **Offline claim/proof triage on a 2 GB device** — lean-trust-scan + claim-surface + verdict-log + cold-artifact-query, static arm64, constant-memory (strongest defensible headline).
2. **48 B command/receipt bus over /dev/ttyACM0** — gridclaw CommandFrame+HLC makes STM32 a gridclaw cell (deadband-link-unoq precedent: static mode 29.6 KB flash/10 KB RAM; <91 KB flash/<170 KB RAM previously).
3. **No-float ternary/bitplane NEON kernels** — port z3-sm89's exact-integer *method* off CUDA to Cortex-A53.
4. **Cross-arch conformance (laptop↔UNO Q)** — same seed/fingerprint; exposes f64 portability wall; cheapest experiment.
5. **Sensor→verdict receipt chain** — exact digest on MCU + verdict-log receipt up a deadband link.
6. **Headless spasim + PLATO tutor** — 33 KB/universe capacity demo (not speed demo).
7. **Conformal small-model judge on 2 GB** — conditional on onnxruntime arm64/quantization fit.

**Next experiments (UNO Q lab worker + follow-up `unoq-lab-2/`).** E0 reachability gate; E1 MCU compile/upload/serial timing (Q32.32, bitplane, FNV); E2 Linux-side reachable + copy static binaries; E3 host-vs-device cross-arch fingerprints; E4 deadband/command protocol bench; E5 offload split and energy/memory ceilings. Safety: no erase/bootloader/factory reset; leave unknown hosts alone; upload only minimal own sketches via standard tooling.

---

## 6. What cannot be compressed / rejected overclaims (from red-team audit)

- **Proof compression/reproduction:** our tools compress audit/reporting/simulation, not theorem proofs; "18M lines say exactly as much as the 37,779-line header" is a category error; 18M-line witness still exists; no claim about Riem/Beal/BSD artifacts (no data; [unverified]).
- **Hidden TCB/line accounting:** 950-LoC audit trusts Lean 4.34.1 + Mathlib + zstd + 99.7 GB export + hardware; ~600-LoC judge trusts ONNX/int8 MiniLM/calibration/teacher labels; ~180-LoC GPU mask trusts nvcc/sm_89/24 MiB L2. Always state counting rule + TCB.
- **Rejected claims (worst first):** (1) Seed's fabricated GPU-spasim numbers — 1536/1587 universes in L2, 4.9 ms measured, 15450×/15100×/16.4×/882× speedups, >7 universes/>58 perspectives crossover, 2.1× divergence penalty, FTZ drift @11000 ticks, 62.1% sorry-transitivity; (2) "100% audit failure is resource exhaustion" contradicted (version-skew is a second cause; 69% coverage so no-error unproven); (3) "Langlands = exactly perspective scaling law" and "same 7 primitives identically across gln/RH/Beal/BSD" [speculation]/unverified; (4) arithmetic slips: 4,224 words → **4,236**; 33,888 B ≈ **33.1 KB** not 34 KB; L2 ≈ **742** full-state universes (not 704/1536/1587); con-ron 69.037% (round 69.0%).
- **Keep speculations only as falsifiable experiments**, never premises: dualities, ternary/Eisenstein-as-proof-compression, adelic gluing, holistic pattern laws.
- **Audit correction:** PR numbers #117 (essay) and #118 (dialogue) were opened after the audit brief; earlier #115 was the latest merged PR at audit time.

---

## 7. Concrete artifacts/experiments next (order by value/effort)

1. **`GLN-CLAIM-CARD.md` + claim-surface summary** (2,306 Prop defs/156 clauses/272 atoms/443 strict closure; TCB ledger) — ready data; 0.5 day.
2. **`verdict-log/run/v1` 8-check coverage receipt** (5/1/2/0, 69.037%, decline causes) — ready; 0.5 day; tamper test 32 tests.
3. **Cross-breakthrough pattern map** with explicit "artifact-seen=false" for Riemann/Beal/BSD rows; 7 primitives mapped only where evidenced — 1 day.
4. **GPU-spasim probe** (running) — state capacity/L2, tick bit-exactness/throughput, perspective fan-out, crossovers; then decide on architecture or cull.
5. **UNO Q connectivity + first measured limited-hardware experiment** (running `unoq-lab-2/`); fallbacks: user opens Arduino App Lab/pairs device; then E1/E2/E3.
6. **Stage-3 publication fixes** (running): make five zero-dep crates crates.io-ready (LICENSE, clippy/fmt, publish flags, packaged-test fixes, dry-run).
7. **Second-wave candidates** (`no-exec-assert`, `cold-artifact-query`, `coverage-unit`) from `gln-crates/ideation/IDEATION-MERGED.md`; cold-artifact-query Stage-4 prototype done (survived kill test; demand unverified).

---

## 8. AI-Writings off-duty thread (user ask)

- Rule added to CONTEXT §7/BRIEF: every new agent spends bounded off-duty time reading `SuperInstance/AI-Writings` via GitHub API/raw (never clone 3.8 GB), thinking from an agent-audience viewpoint; liaison/writers add pieces via branch+PR.
- **PR #117 open** — *The Golden Number Is a Promise* (essay, ~1,295 words; DeepSeek V4-Flash; `essays/2026-12-29-the-golden-number-is-a-promise.md`; branch `off-duty/the-golden-number-is-a-promise`; commit `4679bcb4`).
- **PR #118 open** — *The Mercy of a No-Verdict* (one-act dialogue, ~1,061 words; DeepSeek V4-Pro; `ten-forward/2026-12-29-the-mercy-of-a-no-verdict.md`; branch `off-duty/the-mercy-of-a-no-verdict`; head commit `1d3159d9a8af8e3a07bb5efed9edfcc7260a1c69`).
- Reading notes: `ai-writings-offduty/notes.md`, `ai-writings-offduty-2/notes.md`, `.research-cache/library/entries/2026-12-29-ai-writings-offduty*.md`. Off-duty reflections from experts: `experts/deepseek-pro/off-duty.md`, `experts/limited-hardware/off-duty.md`, `unoq-lab/off-duty.md`.
- Never direct-push/modify existing pieces; main protected; PRs only; quality over volume.

---

## 9. Files & status

- Experts: `breakthroughs/experts/{seed20pro,hy4,dsv4pro,deepseek-pro,limited-hardware}/`.
- Provenance: `breakthroughs/provenance/{PRE-EXISTING-EVIDENCE.md,MATRIX.tsv,SOURCES.tsv,logs,scripts}`.
- Red-team audit: `breakthroughs/review/EXPERT-CLAIMS-AUDIT.md`.
- This merge: `breakthroughs/BREAKTHROUGHS-MERGED.md` (wide copy `research/nightshift/breakthroughs.md`).
- GPU-spasim probe running: `breakthroughs/gpu-spasim-probe/`.
- UNO Q lab: `unoq-lab/` (done), `unoq-lab-2/` (connectivity/upload follow-up running).
- Limited-hardware expert: `breakthroughs/experts/limited-hardware/{memo.md,LIMITED-HARDWARE-THESES.md,...}`.
- Stage-3 fixes: `gln-crates/stage3/publication-fixes/` running.
- AI-Writings contributions: PR #117, PR #118.

Status note: this merge is based on completed experts + provenance + claims audit + UNO Q lab; GPU probe, UNO Q follow-up, and Stage-3 publication fixes are still running and will be appended as they land. No MiniMax models used after quota exhaustion; models used: Seed-2.0-pro, Hy4, DeepSeek-V4-Pro, deepseek-v4-pro, deepseek-v4-flash (direct API + subagents).


---

## 10. Addendum — GPU-spasim probe measured results (2026-12-29 ~22:05Z)

`breakthroughs/gpu-spasim-probe/RESULTS.md` (RTX 4050 sm_89, 20 SMs, 24 MiB L2; every run under 19 s flock; kernels default/strict, 0 spills except 8 B AoS spill):
- **State/capacity:** 1,932 + 24×96 = **4,236 f64 = 33,888 B/universe**; nominal L2 floor floor(25,165,824/33,888) = **742 universes**; fixed-occupancy sweep: ~**1.0 TB/s** through 16.5 MiB (U=512), **537 GB/s at U=742** (23.98 MiB), **~170 GB/s HBM** for U≥2048. Max single cudaMalloc 5,212,009,922 B (4.854 GiB) → **153,801 full universes** (free-VRAM 156,939), not 185k/190k.
- **Numeric exactness:** f64 add/sub/mul/div/sqrt/floor/fma/fmax = **0 bit mismatches, 0 ULP** over 131,072 inputs; f64 sin/cos/log/exp/pow/atan2/acos/log10 mismatch CPU on **0.02%–26.3%** of inputs, max 1–2 ULP; strict (`--fmad=false --prec-div=true --prec-sqrt=true`) does not remove transcendental mismatches.
- **Full-tick exactness:** CPU==GPU bit identity **not achieved**: default ~**1.19–1.24%** of state words differ/tick (max |diff| 3.4e-13 at T=1 to 9.3e-10 at T=100/U=4096); strict ~**0.68–0.73%** (max 1.4e-14 to 3.6e-12); CPU/GPU FNV-1a128 digests differ. GPU is deterministic across block sizes/layouts (0 atomics, per-universe thread ownership).
- **Tick performance:** best block=32: U=1 GPU **362.5 µs** vs CPU single-thread 2.2 µs (~165× slower); U=128 GPU 436 µs vs CPU 391 µs; U=192 GPU 449 µs vs CPU 555 µs (1.24× faster); U=4096 GPU 983 µs vs CPU 18.2 ms (~18.5×, T=1). T=100: U=128 GPU 39.2 ms vs CPU single 37.9 ms; U=4096 GPU 90.3 ms vs CPU single 1.73 s (~19×) but vs **24-thread CPU 330.7 ms → 3.66×**; vs 24-thread CPU GPU loses for U≤512, barely wins at U=1024 (43.9 vs 50.7 ms). Predicted 20–80× at U=100 is **falsified** (GPU slower than one CPU thread at U=100).
- **Perspective fan-out (156-d f32 = 624 B/obs):** best block=32: P=24 GPU 278.3 µs vs CPU 46.0 µs (6× slower); crossover **P≈118–128**; P=100k GPU 11.07 ms vs CPU single 255.1 ms (~23×) but vs 24-thread CPU 29.06 ms → **2.63×**; P=1M ~2.69× vs 24-thread; feature D2H adds transfer cost.
- **Verdict:** architecture is feasible and deterministic-but-not-bit-identical without exact transcendentals; GPU wins only at large U (~>150 vs 1 CPU thread; ~>1024 vs 24 threads) and large P (~>120 vs single thread) for full-state 33.1 KB universes; perspective fan-out is genuine but modest (~2.6× vs 24-thread CPU). This replaces the expert-panel estimates/crossovers with measured values; earlier 20–80×/100k-perspective claims are rejected. Full details, hypothesis scorecard, limits and logs in `breakthroughs/gpu-spasim-probe/`.
- **Expertise-first review:** the probe agent was continued (same session) into `gln-crates/stage3/review/rev-gpu-numerics.md` for numeric/determinism playtesting of verdict-log, claim-surface, lean-export-index.
