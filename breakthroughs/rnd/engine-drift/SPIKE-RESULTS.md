# P2-A ENGINE-DRIFT STUDY — STAGE 1 (BEVY LEG) — SPIKE RESULTS

Date: 2026-12-30 AKST. Lane: P2-A (PHASE2.md §2.1). Scope: everything under
`breakthroughs/rnd/engine-drift/`; no git remotes, no publishing, no crate
changes outside this directory. Pre-registration: `PROTOCOL.md` (frozen before
any run; amendments are recorded in §9 and were declared before verdicts).

Evidence labels (house law): `[measured]` observed by a command this session ·
`[design]` declared, not tested · `[proved:file]` read in a cited file.

---

## 0. Verdict summary — asked vs made

**The pipeline produced 12 real cross-stream verdict reports from the crate's
own machinery, the first `Provenance::REAL` agreement reports in the motion
program's history. Acceptance (≥1 real cross-stream verdict) is MET.** The
headline: **ACCEPT, bounded-agreement, band 128 Q16 units, max observed
deviation 88 Q16 units, admissible offset set clock2 ∈ [-1, 1]** — Bevy 0.20.1
headless evaluation of a Blender-bridged ACCAD clip, certified against the
bvh-canon file reading under the declared mapping.

| asked | made |
|---|---|
| 1. Minimal-feature Bevy 0.20 headless binary, no system graphics deps, confirmed first | **Done.** `bevy-sampler`: bevy sub-crates `=0.20.1` (animation/math/transform) + pure-Rust `gltf` 1.4.1; compiled with zero system graphics/audio/window deps; a control crate additionally compiles the `bevy` meta-crate `default-features = false` and constructs `App::new()` headless `[measured]`. No Godot fallback needed (timebox 3m08s of 90m). |
| 2. Real clip: CC-BY ACCAD BVH → Blender 5.0.1 headless → glTF → Bevy headless, sampled at pinned fixed timesteps via Bevy's own machinery, 600+ frames, raw float streams + per-window fingerprints | **Done.** ACCAD swagger (sha256 verified, CC BY 3.0) → `reports/bridge/clip.glb` (6,386,720 B; 66 channels × 7,200 keys, all LINEAR) → `bevy-sampler` sampled 640 frames via `AnimationClip::sample_clamped` (slerp for Quat, lerp for Vec3 — Bevy's own evaluators) → `reports/bevy-stream-run1.json` (2,047,295 B, 44 channels); fingerprints via `motion_replay_cert::Resolved::windows(16)` in `drift-harness`. |
| 3. Independent reference reader: bvh-canon → MotionProgram (Q16) → fingerprints; run the crate's comparison machinery on Bevy-vs-reference; emit the admissible offset set or refuse | **Done.** bvh-canon 0.1.0 (by version) → calibrated mapping → `quantize` Q16 → `MotionProgram` → `AgreementReport`: primary **ACCEPT** + design-band **REFUSE-BUDGET** + unbounded **REFUSE-UNCERTIFIED-CLAIM** + h-sweeps + wide-sweep + adversarial **REFUSE-BUDGET**. Offset sets reported, never a boolean. |
| 4. Pre-registered kill/acceptance: ≥1 real cross-stream verdict; Bevy unbuildable → Godot 3.6.2; both fail → engine-inaccessibility negative | **Acceptance met** (§0). Bevy built on the first attempt — the Godot leg was not needed and was not attempted. |
| 5. Timeboxes: Bevy ≤90 min build, Blender ≤30 min, versions recorded | **Met with margin.** Bevy build 3m08s of the 90-min budget, first attempt (logs/build-attempts.log); Blender bridge runs + calibration well inside the 30-min cap (run starts in logs/timebox.log; each bridge run <1 min); `reports/versions.json` records every version fetched. |

Deliverables: this file + `reports/*.json` (12 verdict files, adversarial
localization, measurements, band declaration, per-window fingerprints for both
readers, convention calibration, versions, summary, two sampler runs) +
`scripts/` (`blender_bridge.py`, `calibrate.py`, `run_all.sh` — the whole
pipeline is one command, deterministic) + `bevy-sampler/` and `drift-harness/`
sources + `PROTOCOL.md` (frozen pre-registration).

---

## 1. Versions `[measured]` (full table in `reports/versions.json`)

| component | version |
|---|---|
| rustc / cargo | 1.99.1 |
| Blender (bridge + oracle of the import) | 5.0.1, embedded Python = system 3.14.4 |
| numpy (for the Blender exporter; scope-local `pip --target`, sys.path bootstrap — Blender sanitizes PYTHONPATH) | 2.6.0 |
| bevy sub-crates (pinned) | =0.20.1 (animation, math, transform, ecs); meta-crate =0.20.1 `default-features=false` (control) |
| gltf / gltf-json | 1.4.1 |
| bvh-canon | **0.1.0, by version from crates.io** (no path dependency) |
| motion-replay-cert | **0.1.0, by version from crates.io** (no path dependency) |
| honest-core / tick-tape / actor-clocks | 0.1.1 / 0.1.1 / 0.1.1 |
| clip | `accad_swagger.bvh`, 3,014,182 B, 7,200 frames, FrameTime 0.008333 s, sha256 `a6d71b2b…1027cf0` (verified against bvh-canon `fixtures/LICENSES.md`; CC BY 3.0, fetched by its `fetch_fixtures.py` flow, never re-fetched) |

---

## 2. The pipeline, as run (`scripts/run_all.sh`, one command)

```
[0] fixture sha256 verified against bvh-canon's manifest
[1] cargo build --workspace            (3m08s cold; deps pre-cached in the registry)
[2] blender_bridge.py                  BVH -> clip.glb + bridge-characterization.json
[3] calibrate.py                       file->glTF mapping calibrated, frozen (pre-verdict)
[4] bevy-sampler ×2                    D1: two runs byte-identical (sha256 92dd4ceb…)
[5] drift-harness measure              measurements.json (NO verdict fields)
[5b] drift-harness fingerprints        fingerprints.json (both readers, window 16)
[6] drift-harness declare-band         band-declaration.json (frozen before verdicts)
[7] drift-harness verdicts             8 verdict files + adversarial-localization + summary
```

Declared comparison set (PROTOCOL §3 + calibration outcome): **31 channels** —
root translations `root:t0..t2` (identity mapping, calibrated) + rotations of
the 7 joints whose mapping is constant over the full 640-frame window
(`head`, `lhand`, `rhand` zxy-left; `root` zxy-right; `lfoot`, `ltoes`, `rtoes`
xyz-left). 640 frames × 1 key per frame per channel per reader.

---

## 3. Verdict table `[measured]` (all files in `reports/`)

| file | band (Q16) | verdict | claim | max_abs | offsets (clock2) | reverify |
|---|---|---|---|---|---|---|
| `verdict-primary.json` | **128** (B_decl, measured-declared) | **ACCEPT** | bounded-agreement | **88** | **[-1, 1]** | ACCEPT |
| `verdict-design-band.json` | 16 (B_design, a priori) | **REFUSE-BUDGET** | bounded-agreement | 88 | [-1, 1] | REFUSE-BUDGET |
| `verdict-unbounded.json` | none | **REFUSE-UNCERTIFIED-CLAIM** | bounded-agreement | 88 | [-1, 1] | REFUSE-UNCERTIFIED-CLAIM |
| `verdict-offsets-h1..h4.json` | 128 | ACCEPT ×4 | bounded-agreement | 88 | [-1, 1] (capped by the declared range — see §6 D4) | ACCEPT |
| `verdict-offsets-wide-h1..h4.json` | 128, declared range [-8, 8] | ACCEPT ×4 | bounded-agreement | 88 | **[-2,2] → [-4,4] → [-6,6] → [-8,8]** | ACCEPT |
| `adversarial-verdict.json` | 128, +10° injection | **REFUSE-BUDGET** | bounded-agreement | **5522** | [-1, 1] | REFUSE-BUDGET |

Primary report excerpt (`verdict-primary.json`): schema
`motion-replay-cert/agreement/v0`, tick_window 16, model
`{declared_lo:-1, declared_hi:1, observation_half_width:1, min_event_gap:1}`,
band 128, offsets `clock1:[0,0] clock2:[-1,1]` (both full), compared_windows
40, first_divergent_window 0 (baseline f32 noise diverges in every window —
expected, not a localization failure), max_abs_deviation 88, claim
`bounded-agreement`, verdict `ACCEPT`, all five crate predicates checked, both
readers `Provenance::REAL` with 640 events each:
`reference-bvh-canon-0.1.0` (clock 1) and `bevy-headless-0.20.1` (clock 2).
`reverify` re-derives the verdict on every report (forgery-resistance on real
data).

---

## 4. Float-diff statistics `[measured]` (`reports/measurements.json`)

Per-channel max absolute deviation (Q16 units) and motion energy (file units /
quaternion-component span):

| channels | max dev (Q16) | motion energy | reading |
|---|---|---|---|
| `root:t0` | 38 | 363.15 | f32 bone-local round-trip noise |
| `root:t1` | 5 | 4.13 | same, small values |
| `root:t2` | **88** | 438.49 | the study's max — translation noise |
| `root:r0..r3`, `head:r0..r3`, `lhand:r0..r3`, `rhand:r0..r3` | **0–1** each | 0.04–0.21 | rotations agree to ≤1 Q16 unit (f32 quaternion noise) |
| `rtoes:r0..r3` | 0 | 0.004–0.022 | tiny motion, exact agreement |
| `lfoot:r0..r3`, `ltoes:r0..r3` | 0 | **0.0** | strictly static in the window — zero-signal channels |

Quantization enclosure widths (of 19,840 quantizations per reader): reference
`width0=3, width1=19837` (file decimals are non-dyadic — expected); Bevy
`width0=886, width1=18954` — f32 values land exactly on the Q16 grid when
|v| ≥ 128 (f32 exponent ≥ 7 ⇒ the ×2^16 product is an integer) and are
half-grid below it. A coherent, fully explained picture.

Per-window (16-frame) max deviations: `[61, 57, 53, 48, 45, 40, 36, 32, 29,
25, 22, 17, 13, 8, 4, 4, 9, 12, 16, 22, | 5518, 5494, 5490, 5478, …]` — the
first 20 windows are translation noise (≤61 < B_decl), windows 20+ carry the
adversarial injection (≥5478) in the adversarial run.

**The drift is bridge-driven, not engine-driven**: the calibration measured
the bridge's file→glTF translation error independently at 1.31e-3 file units
(↔ 86 Q16) and the stream measured 88 Q16 — the same term. Bevy's evaluation
at pinned key times (aligned to 4.8e-7 s) adds no measurable drift on top:
rotation channels agree to ≤1 Q16 unit.

---

## 5. Bridge calibration `[measured]` (`reports/convention-calibration.json`)

The BVH→glTF mapping was calibrated BEFORE any verdict, over the full 640-frame
window, with a declared search space and tolerances (rotation 1e-4 per
quaternion component; translation 1e-2 file units — amendment declared in
`calibrate.py` before the run, after the measured ~1.3e-3 round-trip error was
observed).

- **Exporter formula decoded** (source-read: `io_scene_gltf2/blender/exp/joints.py`
  + `fcurves/sampler.py`, Blender 5.0.1): node transform = `quat(correction @
  R(pose))`, correction = per-bone rest constant (root: `YupBasis @
  rest_matrix_local`; child: `parent_rest⁻¹ @ child_rest`), then the Y-up
  component swizzle.
- **Net translation mapping = identity** (the importer's axis conversion
  `(x,y,z)→(x,-z,y)` cancels the exporter's Y-up conversion), max error
  1.31e-3 file units over 640 frames.
- **Rotation mapping: 7 of 22 joints calibratable** as a constant per-joint
  quaternion `G` (`q_gltf = G ⊗ q_file` or `q_file ⊗ G`) over the full window:
  `head`/`lhand`/`rhand` (zxy-left, spreads 1.0e-6..5.9e-7), `root`
  (zxy-right, 3.0e-7), `lfoot`/`ltoes`/`rtoes` (degenerate — static or
  commuting angles; all 12/12/6 candidates fit).
- **15 of 22 joints NOT calibratable** (spine + limbs): best spreads
  7e-4 (`thorax`) … 5.7e-1 (`rtibia`) — recorded per joint in the calibration
  JSON, excluded from the certificate comparison, and reported as a measured
  negative (finding 4). The bridge bakes per-bone rest structure into node
  transforms that no constant-mapping formula in the declared space reproduces.
- Key-time grid: exported dt = 1/(fps·fps_base) — **measured exporter
  semantics** (multiplication, not Blender's playback division); with
  fps=120, fps_base=1.00004 the grid equals the file's FrameTime 0.008333 to
  4.6e-7 s. `export_optimize_animation_size=False` kept exact per-frame keys
  (7,200 per channel, no decimation).

---

## 6. Controls (PROTOCOL §8, all pre-registered) `[measured]`

- **D1 harness determinism — PASS.** Two separate sampler processes, byte-
  identical streams (sha256 `92dd4ceb…` both; `summary.json` → `d1_determinism`).
- **D2 bounded agreement — PASS at the declared band, with the a priori band
  refusing.** 0 escapes at B_decl=128 (max_abs 88 ≤ 128); headroom ratio
  B_decl/observed-max = 128/88 = **1.45**. The a priori B_design=16 REFUSED
  (88 > 16) — reported, not hidden (finding 3).
- **D3 adversarial — PASS, 100% localized.** +10° local-Z injection into the
  Bevy reader's `head` from frame 320: `REFUSE-BUDGET`, max_abs 5522; the
  declared localization rule (first window whose max deviation exceeds B_decl)
  names **window 20 = frame 320 exactly** (`adversarial-localization.json`;
  baseline windows ≤61, injection windows ≥5478).
- **D4 offset-set honesty — PASS on the wide control, with a disclosed design
  flaw.** Every set contains the declared generation offset 0. The primary
  model's declared range [-1, 1] *dominates* for all h ∈ {1..4} (set capped at
  [-1, 1]) — the widening property is unobservable under that declaration.
  The supplementary wide sweep (declared range [-8, 8], added to complete the
  pre-registered D4 test after the cap was observed; no band or primary
  verdict touched) widens **exactly** as actor-clocks predicts: [-2,2] →
  [-4,4] → [-6,6] → [-8,8], +2 per unit of half-width — first measured on
  REAL logs.
- **D5 write-only kill — NOT TRIGGERED.** Bevy exposed per-frame joint
  transforms headless with no GUI/GPU.
- **Machinery check — PASS.** `band = None` over differing programs →
  `REFUSE-UNCERTIFIED-CLAIM`; `reverify` re-derives every verdict.

---

## 7. Eight findings

1. **The SIMULATED-only gap in L3 §5 is closed for stage-1 scope.** The crate's
   agreement machinery ran on two independently produced streams — a file
   reading (bvh-canon 0.1.0) and a real engine evaluation (Bevy 0.20.1
   headless) — both `Provenance::REAL`, and issued ACCEPT (bounded-agreement,
   band 128, max_abs 88) plus refusal-path verdicts (design-band REFUSE-BUDGET,
   unbounded REFUSE-UNCERTIFIED-CLAIM, adversarial REFUSE-BUDGET) and sweep
   ACCEPTs. scout-a's falsifier
   ("two independently recorded engine logs") has its first instance; Risk 1's
   tripwire (REAL = 0 at phase-2 midpoint) is cleared for this scope.

2. **The measured drift is bridge-driven, not engine-driven.** Rotation
   channels agree to ≤1 Q16 unit (Bevy's slerp evaluation at pinned key times
   is essentially exact); the 88-unit maximum is root-translation f32 noise
   from Blender's bone-local round-trip — independently measured at 1.31e-3
   file units by calibration and 88 Q16 by the stream (the same term). At
   pinned key times the engine adds no measurable drift on top of the bridge.

3. **The a priori band was wrong by ~176× — and the machinery caught it, which
   is the point of pre-registration.** B_design=16 (frozen before measurement,
   rationale: f32 relative error on ≤64-unit translations) REFUSED against the
   measured 88: translations reach 438 file units and the round-trip error is
   1.3e-3 absolute, not 2^-23 relative. The band was NOT re-fit — both verdicts
   stand side by side (design REFUSE-BUDGET, measured-declared ACCEPT). The
   anti-cycle rule worked exactly as designed.

4. **The Blender 5.0.1 BVH→glTF rotation mapping is only partially
   calibratable — a measured negative.** 7 of 22 joints have a constant
   per-joint mapping over the full window; 15 (all spine + limb joints) have
   none in the declared search space (spreads 7e-4…5.7e-1). The exporter
   bakes per-bone rest structure (source-decoded: `correction = rest-relative
   constants`) into node transforms. The certificate comparison therefore
   covers 4 moving + 3 static rotation joints; the excluded joints MOVE (large
   motion energies) — the exclusion is a bridge-mapping limit, not a vacuity
   dodge, and is reported as such.

5. **The exporter's exact formula is now documented** (finding 4's mechanism):
   node transform = `quat(correction_matrix @ R(pose))` with rest-constant
   corrections + Y-up swizzle; net translation = identity (importer/exporter
   conversions cancel); key-time grid = 1/(fps·fps_base) (exporter multiplies;
   Blender playback divides — measured). This is reusable knowledge for any
   future BVH→glTF drift work.

6. **D4's widening property is demonstrated on REAL logs for the first time**
   ([-2,2]→[-8,8], +2 per half-width unit) — and the primary model's declared
   [-1,1] range was found to dominate/cap the set, a pre-registration design
   flaw disclosed rather than papered over.

7. **Vacuity is reported loudly (the clipspan L5 lesson, applied).** At
   B_decl=128, the 19 moving-rotation streams (max dev ≤1) have headroom
   ratios ≤128 — their agreement certifies nothing beyond the measurement that
   set the band; the 3 translation streams carry the real signal (headroom
   1.45). `lfoot`/`ltoes` are strictly static in the window (motion energy 0.0)
   — zero-signal channels kept for completeness and flagged. A band that
covers the measured max is band-driven vacuity by construction, and this
   report says so at full volume.

8. **Bevy minimal-headless feasibility is confirmed, with a documented
   environment repair.** Sub-crate Bevy (animation/math/transform) + `gltf`
   compile and sample headless with zero system graphics deps (3m08s cold,
   24 cores); the meta-crate `default-features=false` control also compiles
   and constructs an `App`. The Blender 5.0.1 exporter needed numpy, absent
   from the box's Blender Python — repaired scope-locally (`pip --target
   .scratch/pydeps`, sys.path bootstrap, since Blender sanitizes PYTHONPATH).
   No Godot fallback was needed; the stage-1 target stayed Bevy.

---

## 8. What moved from [simulated] to [measured] / [design]

| claim | before | after this spike |
|---|---|---|
| "certified agreement within a declared band" (L3 headline) | `[simulated]` seeded jitter only (RESULTS-L3 §5) | **`[measured]`** on real engine output: ACCEPT at declared band 128, max_abs 88, offset set [-1,1] (stage-1 scope: 1 clip, 640 frames, transform space) |
| scout-a falsifier "two independently recorded engine logs" | not done | **`[measured]`** first instance (bvh-canon reading + Bevy evaluation, both REAL) |
| Risk 1 tripwire "REAL = 0 at phase-2 midpoint" | would have fired | **cleared for stage-1 scope** (REAL = 1 report family) |
| Bevy minimal headless build | `[design]` "build to be confirmed at spike start" | **`[measured]`** confirmed: compiles, runs, no system deps, deterministic (D1) |
| D1–D5 thresholds | `[design]` | **`[measured]`** outcomes: D1 pass, D2 pass-at-declared/a-priori-refuses, D3 pass+localized, D4 pass-on-wide-cap-on-primary, D5 not triggered |
| BVH→glTF bridge conventions | `[design]` candidate sets | **`[measured]`** calibration data (frozen constants; 7/22 joints calibratable; 15 measured negative) |
| actor-clocks widening on real logs | `[proved:file]` synthetic only | **`[measured]`** wide sweep [-2,2]→[-8,8] |
| Adversarial refusal on real data | `[proved:file]` synthetic only | **`[measured]`** REFUSE-BUDGET + exact frame-320 localization |

---

## 9. Protocol amendments + honest limitations

**Amendments (all declared before verdicts ran):**
1. Calibration tolerances: rotation 1e-4/component, translation 1e-2 file
   units (the draft's 2^-23-relative was unachievable against the measured
   ~1.3e-3 f32 bone-local round-trip) — declared in `calibrate.py`'s header.
2. Calibration method: per-joint constant-G search (6 compositions × {left,
   right} × full-window constancy) instead of the draft's pure cube-rotation
   enumeration — declared in `calibrate.py`'s header after the structural
   probes; the search space is exhaustive for constant-mapping formulas.
3. D4 wide sweep (declared range [-8, 8]) added as a supplementary control
   after the primary model's [-1, 1] cap was observed — the primary verdict
   and its frozen model were NOT touched; the cap is disclosed in `summary.json`.
4. The B_design rationale's translation assumption (≤64 units, ≤0.5 Q units)
   was falsified by measurement (438 units, 88 Q units); B_design stayed
   frozen at 16 and refused — recorded, not re-fit.

**Limitations (the not-certified list, stage-1 scope):**
- One clip (ACCAD swagger), 640 of 7,200 frames, 31 of the clip's 91 potential
  channel streams; the Godot leg was not attempted (Bevy succeeded; the
  fallback chain's first link was never reached).
- Agreement is over **joint transform values**, not rendered images (L3 §5
  limitation applies unchanged). "Engine" = Bevy's headless animation
  evaluation, not a rendered performance.
- 15 of 22 rotation joints are excluded from the certificate comparison
  (bridge-mapping limit, finding 4); the compared rotation set is 4 moving +
  3 static joints.
- The primary offset model's declared range [-1, 1] dominates the solved set
  (D4 cap, finding 6).
- B_decl=128 is measured-declared (band-driven vacuity for rotation channels,
  finding 7); the a priori band refused.
- The numpy bootstrap is environment-dependent (recorded in versions.json).
- `Resolved` costs frames×streams memory (L3 §5) — fine at 31×640.

---

## 10. Reproducibility

- **One command**: `bash scripts/run_all.sh` (fixture sha256 check → build →
  bridge → calibration → sampler ×2 with D1 gate → measure → declare-band →
  verdicts). Deterministic: no wall-clock in any verdict path (timestamps only
  in declaration/summary provenance fields), BTreeMap ordering, pinned crate
  versions (`=0.20.1`, `=1.4.1`, `=0.1.0`, `=0.1.1`), Cargo.lock committed in
  the workspace.
- **Key digests** (full list in `reports/versions.json`): BVH
  `a6d71b2b…1027cf0`; clip.glb `8cd79226…`; bevy stream
  `92dd4ceb…` (both runs); calibration `ca6b0115…`.
- **Anti-cycle compliance**: published estate depended on by version only;
  bands declared before verdicts, never re-fit; conventions calibrated before
  verdicts; thresholds frozen in PROTOCOL.md before any run; verdicts
  re-derivable via `reverify` (all eight pass).
