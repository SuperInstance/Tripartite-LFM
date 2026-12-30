# gridclaw — wide digest (2026-12-29)

Tracked-tree copy of `.research-cache/gridclaw/catalog/WIDE-DIGEST.md`. Full evidence: `.research-cache/gridclaw/catalog/CATALOG.md` + `LAB-INDEX.tsv` + the lab RESULTS files under `.research-cache/gridclaw/`.

---

# gridclaw — research digest (2026-12-29)

**What it is.** gridclaw (`SuperInstance/gridclaw`, 0.2.0) is a pure-Rust, **zero-dependency**
cell-grid command engine: frozen **48-byte `#[repr(C)] Command`** (CommandType 0..=9,
`QUEUE_SIZE = 1024`), bounded lock-free **SPSC ring** (only `unsafe`), CPU
`Backend/Engine/Machine`, **LWW CRDT** `CrdtState` (24 B/`LwwCell`), and `SpreadsheetBridge`
(formula/dependency metadata only, **no evaluation**). Repo HEAD `4a76321`: 2,670 src lines
total / 1,732 non-test, **74 tests** (62+12), 0 doctests, 0 deps. The published 0.2.0 tarball has
identical `src/` but stale "62 tests / in progress" metadata and no `tests/`.

**Why it matters.** Not "replace floats with geometric groups", but: which arithmetic is exact and
bounded; how to make merge ACI; how to make time/replay deterministic across CPU/GPU; how to place
cells without oscillation. Result: a **zero-dependency crate kit**, a **conformance oracle**, and
measured negative results falsifying the geometric-CRDT pitch.

**Crate kit (prototypes; 0 external Rust deps; tests verified):** `gridclaw` 0.3.0 proposal (fixes
B1–B5/B8; 93 tests; ABI unchanged; unmerged); `gridclaw-clock` (16 B HLC, 3.95 ns/op),
`gridclaw-exact`, `gridclaw-join` (slots/LWW/tags 10–12), `gridclaw-replay` (append-only 48 B log,
FNV-1a 128), `conformance` (68 workspace tests); `gridclaw-gc`, `gridclaw-quantize-proto`,
`gridclaw-tropical` + `gridclaw-placement`, `gridclaw-gpu-cuda` leaf v0, `gridclaw-exact-proto`.
Not built: `cellid`, `telemetry`, `recalc`, `transport`, `capability`, no_std core split, cubecl.

**Headline findings ([measured] / [proved] / [simulated] / [design]):**
1. **CPU/GPU float drift is FMA [measured].** 10^7-step rotation: residual 5.98e-1 (CPU f32) vs
   6.08e-1 (GPU); first mismatch step **132** f32 / **2** f64; `--fmad=false` bit-identical over
   10^7 steps. Reduction order alone gives **23** GPU hashes over 100 permutations of 1e6 values
   (CPU seq 100/100 distinct). Float `atomicAdd` is **100/100 nondeterministic**; integer add and
   per-replica `atomicMax` slot join are ACI (1 hash; 10.9e9/s at R=8, 64 B/cell).
2. **ACI merge vs groups [proved].** No non-trivial group is a join (`x*x=x` ⇒ `x=e`, SO(2)
   included). Z[i]+gcd reduces 0% of primitive rotors (i64 overflow **18–55** compositions);
   Cayley 14–28; quaternions 24–46; Q32.32 bit-exact but lossy (abs 9.31e-5, rel 7.59e-6, rotation
   residual 1.98e-4 @10^6); **no exact dyadic non-axis rotation exists**. Working: LWW,
   per-replica slots/PN, tropical max-plus (exact to 9,223,372,036 steps @ weight 10^9), checked
   fixed-point, interval hull/meet as lattice joins only (rotation wraps at step 2216).
3. **Time must be logical [proved + measured].** `clock64` is not cross-SM (cold 2.0546 vs warm
   2.7189 GHz; cycles invariant, spans scale; per-SM intercept 0.40M–2.59M cycles; ordering flips).
   48-bit ns wraps in 3.26 days and Unix µs exceeds 2^48, so HLC uses 48-bit **ms** (~8,925 y) +
   16-bit logical + node in 16 B, monotone across 10^6 backsteps.
4. **Placement + delta on real traces [simulated + measured].** Five V-TUTOR traces (design
   two-node topology): adaptive saves **52.7–63.6%** vs do-nothing, p95 6.03→1.03 µs, 0 ping-pong;
   single-node+GPU saves 0% (GPU is a batch sink, worthwhile only q≳11–17). Real s=2.3e-5–6.7e-4 is
   747–21,509× below s≈0.5: 48 B deltas save **99.78–99.99%** bytes and ~1.5k–43k× merge work, but
   12.8 B/frame heartbeat is 23–47% of delta traffic. Hysteresis floors: cycles h≥1.0027, event-wall
   h≥1.0414, unpinned wall h≥1.323; sync coupled controllers oscillate (57.0 vs 22.7 µs randomized
   backoff); prefetch p*≈0.18.
5. **GC safety is conditional [proved + measured].** Epoch/tombstone GC converges on
   **100,000/100,000** lossy/dup/reorder/partition/churn runs, cuts entries **34.5%** (7.54 vs
   11.52), no resurrection. Requires stability floors from all members' prefix-contiguous
   watermarks, collected floors + per-(replica,epoch) seq reset, and authoritative membership.
   Violating the first two diverged 124/300 seeds; unilateral membership diverges permanently
   despite a full ack barrier.
6. **GPU leaf v0 [measured].** GPU fold equals CPU/conformance byte-for-byte on 10^5 multisets,
   10^5-op log, bitplane 20k steps, 5,000-frame compat log. Crossover vs 33.9 ns dispatch:
   **B≈214** event / **B≈747** host sync (vs tight CPU join 8.4k–11.7k / 40.6k–51.2k). Full-order
   GPU scan is ~130× slower than CPU at 64×8/100k (negative). **f64 division is bit-exact** on
   9,501,697 pairs (0 ULP, all builds/warm); f32 division maps NaN bits to 0x7fffffff, fastdiv
   17.4–29.8% mismatch, fastmath 100% subnormal mismatch.
7. **0.3.0 fixes + oracle [verified].** 0.2.0's dispatcher overwrote cell ids (cell 7 → cell 0),
   used non-monotonic wall µs, deadlocked on dropped consumer; bridge aliased out-of-grid coords
   and had no evaluator. 0.3.0 fixes B1–B5/B8 (93 tests); `LogicalClock` raises dispatch+pop
   29.82M → **537.4M cmds/s** (~18×). Conformance: perms/duplicates/partial merges → one FNV-1a 128
   hash, LWW 50k pairs 0 mismatch, every replay prefix == live, every bit flip/truncation rejected.
   Docs prototype: 41 integration + 1 doctest, `check-docs.sh` 16/16, defect demos B1–B11.

**Next steps.** Settle D1 `batch_data` ownership (0.3.0 keeps it reserved, cell id in `id`;
M4/GPU propose packing HLC/replica/flags), D2 B1 as a breaking 0.3.0 change (4 ported tests
rewritten), D3 digest shape (64-bit vs FNV-1a 128). Land 0.3.0 + corrected docs, promote the crate
kit, add authoritative membership + packed acks for GC, calibrate placement on hardware, extend the
GPU leaf (replica ≤1024, cells×replicas ≤16, no persistent kernel), and publish a reproducible
conformance/benchmark suite. Open: real interval/direction cells, denominator-swell vs declared
distortion, canonical chain definition (D6).

**Evidence links (under `.research-cache/gridclaw/`):** labs `baseline-audit/RESULTS.md`,
`gpu-experiments/RESULTS.md`, `exact-math-lab/RESULTS.md`, `placement-sim/RESULTS.md`,
`docs-proposal/IMPL-REPORT.md`, `conformance-lab/RESULTS.md`, `quantize-lab/RESULTS.md`,
`gridclaw-0.3-proposal/RESULTS.md`, `trace-placement/RESULTS.md`, `gc-epochs-lab/RESULTS.md`,
`gpu-leaf-v0/RESULTS.md`. Full catalog: `catalog/CATALOG.md`; table: `catalog/LAB-INDEX.tsv`;
strategy: `docs/PRO-*.md`, `docs/M4-*.md`.
