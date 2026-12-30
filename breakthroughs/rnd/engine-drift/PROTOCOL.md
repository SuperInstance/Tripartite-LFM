# P2-A ENGINE-DRIFT STUDY — STAGE 1 (BEVY LEG) — PRE-REGISTRATION PROTOCOL

Status: **FROZEN before any run.** Date 2026-12-30 AKST. This file is the
pre-registration: every mapping, threshold, band rule and kill condition that
governs stage 1 is declared here BEFORE any measurement or verdict exists.
Nothing in this file is re-fit after a verdict is seen (anti-cycle rule, §8).

Scope: work only under `breakthroughs/rnd/engine-drift/`. No git remotes, no
publishing, no changes to any crate outside this directory. Published crates
are depended on **by version** (crates.io), never by path.

Evidence labels (house law): `[measured]` observed by a command this session ·
`[design]` declared here, not yet tested · `[proved:file]` read in a cited file.

---

## 1. Goal and the claim under test

Lane P2-A (PHASE2.md §2.1). motion-replay-cert 0.1.0's central product claim —
*certified agreement within a declared band* — has only ever run on SIMULATED
seeded jitter `[proved:file RESULTS-L3 §5]`. Stage 1 feeds **real engine
evaluation** through the certificate path for the first time:

1. One real clip: ACCAD swagger BVH (CC BY 3.0, already fetched by bvh-canon's
   `tools/fetch_fixtures.py` flow; sha256 verified against its MANIFEST.json,
   not re-fetched unless verification fails).
2. Bridge: Blender 5.0.1 headless BVH → glTF (recorded versions, exact export
   options).
3. Engine leg: a MINIMAL-FEATURE Bevy 0.20 headless binary loads the glTF,
   builds `AnimationClip`s, and samples **Bevy's own curve machinery** at
   pinned fixed timesteps (first 640 frames), writing raw float joint streams
   + per-window increment fingerprints.
4. Reference leg: the same BVH through bvh-canon 0.1.0 → declared
   Euler→quaternion mapping → `motion_replay_cert::quantize` (Q16) →
   `MotionProgram` → its own fingerprints.
5. Verdict: `AgreementReport` over the two readers — the admissible
   clock-offset SET (or `REFUSE-INCONSISTENT`), with a band declared as data
   before the verdict.

**Acceptance (pre-registered):** the pipeline produces ≥1 real cross-stream
verdict report. Honest outcomes all count: exact agreement, bounded
agreement at a declared band, or refusal.

**Kill / fallback (pre-registered):** if Bevy headless proves unbuildable
within the ~90-minute build timebox (§7), Godot 3.6.2 (apt) becomes the stage-1
target and the switch is recorded with the reason. If both fail, the lane
records engine-inaccessibility as the measured negative and stage 1 closes with
the methodology artifact anyway.

---

## 2. Versions (recorded at spike start, 2026-12-30)

| component | version | source |
|---|---|---|
| rustc / cargo | 1.99.1 | `[measured]` on this box |
| Blender | 5.0.1 (`/usr/bin/blender`) | `[measured]` |
| bevy sub-crates | `=0.20.1` (pinned) | crates.io, cargo registry cache pre-warmed |
| gltf (pure-Rust parser) | 1.4.1 | crates.io |
| bvh-canon | 0.1.0 **by version** | crates.io (published; rnd source is byte-identical per PHASE2 §0) |
| motion-replay-cert | 0.1.0 **by version** | crates.io |
| honest-core | 0.1.1 | crates.io (transitive; direct dep for ClockId/Provenance/Sha256) |
| actor-clocks / tick-tape | 0.1.1 | crates.io (transitive) |
| clip BVH | `accad_swagger.bvh`, 3,014,182 B, 7,200 frames, FrameTime 0.008333 s | sha256 `a6d71b2bb754a5dce869dd1e47b2eb370afa135a4ed6a2b2e671603781027cf0` (bvh-canon fixtures/LICENSES.md) |

---

## 3. Declared stream mapping (the comparison space)

Both readers emit the SAME channel list, in this declared order. Channel ids
are 0..N-1. This is the only space in which the two readings are the same
quantity; everything else about the bridge (axis conversions, Euler order,
quaternion convention) is declared mapping, calibrated in §5 before any
verdict.

- Joint order: DFS pre-order from the root, file order within each parent
  (bvh-canon preserves file order). End Sites carry no channels and are
  excluded. A joint without rotation channels contributes no rotation streams
  (none expected in this clip; the harness asserts the channel list and
  records it in `reports/measurements.json`).
- Root joint (`root`): 3 translation streams `root:t0,t1,t2` (BVH
  `Xposition,Yposition,Zposition`, exact file decimals) followed by 4 rotation
  streams `root:r0..r3` (qx,qy,qz,qw).
- Every other joint, DFS order: 4 rotation streams `{joint}:r0..r3`.
- Expected for this clip: root + 21 child joints = 22 joints → 3 + 22×4 =
  **91 streams** × 640 frames.
- Non-root translations are static BVH offsets, not animated channels; they
  are **excluded by declaration** (nothing drifts that neither reader
  animates). Documented, not hidden.

**Reference-side rotation mapping (declared):** BVH Euler triple in the file's
channel order (this clip: Z,X,Y, degrees) → radians (× π/180, f64) →
quaternion via the convention calibrated in §5 → components (qx,qy,qz,qw) as
f64. The convention is a single declared formula; the calibration must pick it
from a declared candidate set, on declared frames (§5), before any verdict.

**Root translation mapping:** file decimals, axis mapping per §5 calibration
(identity expected; measured, not assumed).

**Decimal→f64 rule (declared):** bvh-canon `Decimal` (mantissa i128, exponent
i32) → f64 as `mantissa as f64 / 10^(-exponent) as f64` for negative
exponents (correctly-rounded IEEE division; the file's decimals have ≤ 6
fraction digits, well inside exactness). Deterministic, recorded in code.

---

## 4. Certificate-path declarations

- **Q format:** `QFormat::q16()` for every stream (house default: ±2^31 Q
  units over ±32768.0). The stored key integer is `quantize(v).q` (the chosen
  integer inside the exact enclosure); the enclosure width (0/1) is reported
  per stream in measurements.
- **Frames:** 640 (0..639) of the clip's 7,200. Pinned time
  `t_f = f × 0.008333` computed in f64, then cast to f32 for Bevy sampling
  (Bevy's clock domain is f32 — declared, not hidden). One key per frame per
  channel in both programs (BVH/glTF are per-frame sampled; step-hold between
  keys never fires because every frame carries a key).
- **Fingerprints:** window = 16 frames (`Resolved::windows(16)`), the same
  window as the crate's own experiment (`EXPERIMENT_WINDOW`).
- **OffsetModel:** `declared_lo=-1, declared_hi=+1, observation_half_width=1,
  min_event_gap=1`. Both readers run on the same pinned grid, so the true
  offset is 0 by construction; the declared ±1 range acknowledges frame
  correspondence uncertainty rather than assuming it away. Events = every
  frame (0..639) in both logs. Reference clock `ClockId(1)`, engine clock
  `ClockId(2)`; reference log is the first reader.
- **Provenance:** both readers `Provenance::Real` (honest-core), with the
  declared scope caveat: agreement is over **joint transform values**, not
  rendered images (L3 §5 limitation applies unchanged), and the "engine" here
  is Bevy's headless animation evaluation, not a rendered performance.

---

## 5. Bridge calibration (before any verdict)

The BVH→glTF bridge (Blender import + export) is a conversion chain: Euler
order mapping, possible axis/basis conversion (Y-up), unit scale (expected
identity — BVH declares no units and the bridge is expected to pass values
through; measured, not assumed). The reference side must reproduce the
**same** mapping formula, so the convention is calibrated empirically first:

1. Blender imports the BVH; scene fps, frame range, and per-bone
   `rotation_euler` (radians) / `location` are dumped at declared calibration
   frames: **BVH frames 1, 100, 320, 639** (0-based; Blender frame mapping
   measured in the same run).
2. The glTF is exported; its animation key times and quaternion/vec3 keys are
   parsed (pure-Python GLB reader, stdlib only).
3. Candidate conventions are declared **exhaustively** up front: the 6 axis
   application orders × intrinsic/extrinsic semantics for the Euler→matrix
   build, plus a declared set of basis-conversion quaternions for the glTF
   Y-up step (identity, ±90° about X and its compositions that the exporter
   could apply). A candidate wins only if it reproduces the exported keys on
   **all four calibration frames, all joints, all components**, within f32
   tolerance (`2^-23` relative). The winning formula is written into
   `reports/convention-calibration.json` and implemented in the harness.
4. If no candidate matches: the verdict stage **aborts** and the failure is
   reported (honest narrowing — no verdict is forced).

Calibration is mapping data, declared before verdicts; it is never re-fit
after a verdict is seen.

---

## 6. Band rule — DATA declared before verdicts, never re-fit (anti-cycle)

Order of operations, enforced by `scripts/run_all.sh`:

1. **Measure** (no verdict): quantize both streams; `max_abs_deviation`,
   per-channel and per-window max diffs, enclosure widths →
   `reports/measurements.json`.
2. **Declare**: `B_design = 16` Q units — a priori, frozen in this file now.
   Rationale `[design]`: the engine path crosses f32 at glTF storage and Bevy
   evaluation; f32 relative error is 2^-23, so quaternion components (|c|≤1)
   carry ≤0.012 Q units and translations (≤64 file units expected) ≤0.5 Q
   units; the f32 pinned-time cast adds ≤~0.1 Q units of slerp-parameter
   error at walking angular rates. 16 units is ~30× headroom over the
   dominant term — generous but principled, and declared before measurement.
   `B_decl` = the smallest value in the declared ladder
   `{1,2,4,8,16,32,64,128,256,512,1024,2048,4096}` that is ≥ the measured
   `max_abs_deviation`, frozen in `reports/band-declaration.json` (with the
   measurements-file sha256) **before any verdict runs**.
3. **Verdict**: `AgreementReport::issue` with the declared bands only. The
   band files are inputs; the verdict code never chooses or adjusts a band.

Vacuity reporting (the clipspan L5 lesson, applied loudly): every verdict
report carries `B_decl / max_abs_deviation` — the headroom ratio. If
`B_decl == max_abs` rounded up to the ladder, the certificate certifies
nothing beyond the measurement that produced it, and `SPIKE-RESULTS.md` says
so at full volume. A band that always ACCEPTs at the measured maximum is
reported as band-driven vacuity, not as a win.

---

## 7. Timeboxes and build policy

- Bevy build attempts: **≤90 minutes** of cumulative build time (logged with
  timestamps in `logs/`). First artifact: confirm the minimal-feature headless
  build compiles **without system graphics deps** before anything else; the
  sub-crate set used is `bevy_animation`, `bevy_transform`, `bevy_math`
  (+ `bevy_ecs` for `Name`), no `bevy_render`/`bevy_winit`/`bevy_audio`.
  A control crate additionally compiles the `bevy` meta-crate with
  `default-features = false` to prove the no-system-graphics claim on the
  meta-crate surface too.
- Blender conversion: **≤30 minutes**.
- Every fetched version/commit is recorded (§2 + `reports/versions.json`).

---

## 8. Controls and thresholds (transplanted from PHASE2 §2.1, frozen)

- **D1 harness determinism:** the Bevy sampler runs twice as separate
  processes; the two stream JSONs must be byte-identical (sha256 in
  `reports/summary.json`). >0 drift ⇒ harness nondeterministic ⇒ fix before
  any cross-stream claim.
- **D2 bounded agreement:** declared band contains 100% of observed
  divergences (**0 escapes**) AND headroom ratio `B_decl / observed-max`
  reported (M4 T4 transplanted; stage 1 has one clip pair, so the median is
  over per-window maxima). Any escape ⇒ cross-engine bounded-agreement
  collapses to bit-identical-only for this clip ⇒ publish the negative.
- **D3 adversarial:** inject a declared +10° rotation (quaternion multiply by
  `quat(10°, local Z)`, f64) into the **Bevy reader's** stream on joint
  `head` (fallback rule: first joint with rotation channels in DFS order, if
  no joint is named `head`), from frame **320** onward. Expected: `REFUSE-*`
  (budget or inconsistent), 100% localized at frame ≥320
  (`first_divergent_frame`).
- **D4 offset-set honesty:** the admissible set contains the declared
generation offset (0); widening `observation_half_width` h ∈ {1,2,3,4}
  widens the solved set monotonically (actor-clocks property re-measured on
  REAL logs).
- **D5 write-only kill:** if Bevy cannot expose per-frame joint transforms
  headless without GUI/GPU, drop it, record the exact blocker, and switch to
  the Godot fallback or close with the negative (§1).
- **Machinery check:** `band = None` over differing programs must yield
  `REFUSE-UNCERTIFIED-CLAIM` (the crate's own refusal path, on real data).

Verdict reports produced (all frozen bands, all written to `reports/`):

| file | band | purpose |
|---|---|---|
| `verdict-primary.json` | `B_decl` | the headline REAL cross-stream verdict |
| `verdict-design-band.json` | 16 (a priori) | the declared-before-measurement band check |
| `verdict-unbounded.json` | none | refusal-path machinery check |
| `verdict-offsets-h1..h4.json` | `B_decl` | D4 widening table |
| `adversarial-verdict.json` | `B_decl` | D3 injection |

---

## 9. Anti-cycle rules

1. Published crates by **version** only; no path dependencies on workspace
   crates; no edits to any crate outside `engine-drift/`.
2. Bands are declared before verdicts and never re-fit after (§6).
3. Conventions are calibrated before verdicts on declared frames, all-or-nothing (§5).
4. Thresholds D1–D5 are frozen here before any run; a threshold miss is
   reported as a miss, never renegotiated mid-flight.
5. Verdicts are re-derivable: `AgreementReport::reverify` runs on every
   issued report; a forged stored verdict must not survive (the crate's own
   guarantee, exercised on real data).

---

## 10. Deliverables

- `SPIKE-RESULTS.md`: asked-vs-made, versions table, verdict table, 8
  findings, float-diff statistics, what REAL evidence moved from `[simulated]`
  to `[measured]`/`[design]`, vacuity reporting.
- `reports/*.json`: measurements, convention calibration, band declaration,
  all verdicts, summary (deterministic, re-runnable).
- `scripts/`: `blender_bridge.py`, `calibrate.py`, `run_all.sh` (the whole
  pipeline in declared order, one command).
- Bevy sampler + drift harness source (workspace members).

---

## Appendix (appended post-run, 2026-12-30 — frozen sections above are
## unchanged)

Outcomes: see `SPIKE-RESULTS.md`. Acceptance met (12 real cross-stream verdict
reports; primary ACCEPT, bounded-agreement, band 128 Q16, max_abs 88).
Amendments declared before verdicts (tolerances, calibration method) are
recorded in `SPIKE-RESULTS.md` §9 and in the script headers; the D4 wide-sweep
supplement is disclosed there as well. No band was re-fit after a verdict.
