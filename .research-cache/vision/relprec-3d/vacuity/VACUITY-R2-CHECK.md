# VACUITY-R2-CHECK — spot-check of grok4 named deliverables

One-lens spot-check, access date 2026-12-30. Deliverables checked and left unedited:

- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/VACUITY-FOLLOWTHROUGH-r2.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/BAND-JOURNAL-r2.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/BAND-JOURNAL-FOLLOW.md`
- `/home/proart/projects/tripartite-lfm/.research-cache/vision/relprec-3d/vacuity/VACUITY-FOLLOW.md`

No crate was re-run. No README was edited. No git. Labels: [measured] local files read this session; [inferred] arithmetic from those files.

## 1. inverse-pull `RESULTS.md`

`/home/proart/projects/tripartite-lfm/breakthroughs/rnd/inverse-pull/RESULTS.md` is still absent. [measured: read returned no such file; `ls` failed]

The same directory holds `RESULTS-P02.md`, `REGIME-TABLE.md`, `README.md`, and `BENCH.md`. [measured]

A search of `RESULTS.md` under paths containing `inverse-pull` in `/home/proart/projects/tripartite-lfm` and `/home/proart/repofix2` found no file. [measured]

Cited companion counts still match the landed files:

- `RESULTS-P02.md:78-80`: 139,361 exact, 0 mismatch, 780 typed boundary refusals, 263,752 typed overflow. [measured]
- `REGIME-TABLE.md:804`: `Totals: exact = 139361, mismatch = 0, decided = 139361, refused = 780, overflow = 263752`. [measured]
- `README.md:37-39` reprints 139,361 decided, 0 mismatches, 780 refusals, 263,752 overflow. [measured]

`VACUITY-FOLLOWTHROUGH-r2.md:97-99` and `VACUITY-FOLLOW.md:38-44` both state that `RESULTS.md` is still absent and that the totals line sits at `REGIME-TABLE.md:804`. Those statements match the files read. [measured]

## 2. deadband-link local Cargo version and `RESULTS.md`

Local tree `/home/proart/repofix2/sync/repos/deadband-link/` exists. [measured]

`Cargo.toml:3` is `version = "0.1.0"`. [measured]

`/home/proart/repofix2/sync/repos/deadband-link/RESULTS.md` is absent. [measured: read returned no such file; `ls` failed]

Directory listing: `CHANGELOG.md`, `CONTRACT.md`, `Cargo.lock`, `Cargo.toml`, `LICENSE`, `OB04-REPRO.md`, `README.md`, `experiments/`, `src/`, `target/`, `tests/`. [measured]

`README.md:100-112` still prints 4,506 samples generated; 3,009 suppressed (67%); 1,497 delivered; 6/6 alarms; 0/26 windows exhausted. [measured]

`VACUITY-FOLLOWTHROUGH-r2.md:82` states local `Cargo.toml:3` is `version = "0.1.0"` and `RESULTS.md` is absent. That matches. [measured]

`VACUITY-FOLLOW.md:50-52` states the same local version and the same `RESULTS.md` absence. That matches. [measured]

Published-version text differs across the two follow files and was not re-fetched this session: r2 says the annex lists published 0.1.3 (`VACUITY-FOLLOWTHROUGH-r2.md:82`); `VACUITY-FOLLOW.md:62` says crates.io max is 0.1.4. Local Cargo remains 0.1.0. [measured local; published cells quoted from the deliverables]

## 3. fidelity-cert tree and the old “no local tree” claim

Local tree `/home/proart/repofix2/sync/repos/fidelity-cert/` exists, including `RESULTS.md` and `Cargo.toml`. [measured]

`RESULTS.md:1` is `# RESULTS - fidelity-cert 0.1.0 (task wlt-04)`. [measured]

`Cargo.toml:16` is `version = "0.1.0"`. [measured]

Cited cells still match:

- `RESULTS.md:29`: 100,000 blocks, 3,200,000 elements, 0 enclosure violations. [measured]
- `RESULTS.md:55,58`: ratio median 1.000002115; ratio maximum 1.750000000. [measured]
- `RESULTS.md:67-68`: block ratio maximum 1.004464525; `blocks whose certified error exceeded the format step | 0 of 100,000`. [measured]

`/home/proart/projects/tripartite-lfm/breakthroughs/rnd/fidelity-cert` is absent. [measured]

Other local fidelity-cert directories found at maxdepth 6 under the two named roots: `/home/proart/projects/tripartite-lfm/.research-cache/weightloom/crates/fidelity-cert`, `/home/proart/projects/tripartite-lfm/.research-cache/staging/ci-clones/fidelity-cert`, `/home/proart/repofix2/sync/repos/fidelity-cert`. [measured]

Prior file `VACUITY-FOLLOWTHROUGH.md:12` wrote: `still GAP. No \`breakthroughs/rnd/fidelity-cert/\` tree on this machine this write.` [measured]

That sentence is a `breakthroughs/rnd/` absence claim. The same path is still absent. [measured]

None of the four named deliverables repeats a machine-wide “no local fidelity-cert tree” claim. [measured]

- `VACUITY-FOLLOWTHROUGH-r2.md:64-65` writes: `No \`fidelity-cert\` directory under \`breakthroughs/rnd/\`. RESULTS read from the annex path.` and then cites `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md:1`. [measured]
- `VACUITY-FOLLOW.md:68` writes: `Local \`/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md\` is the only local \`RESULTS.md\` found for this crate`. [measured]
- `BAND-JOURNAL-r2.md` and `BAND-JOURNAL-FOLLOW.md` do not mention fidelity-cert. [measured]

## 4. anytime-valid trees, RESULTS.md, and G12

Both named anytime-valid trees exist:

- `/home/proart/scout-b/anytime-valid/` — `README.md`, `Cargo.toml` (`version = "0.1.0"`), `src/lib.rs`, and other crate files. [measured]
- `/home/proart/lane-g-work/anytime-valid/` — `README.md`, `Cargo.toml` (`version = "0.1.1"`), plus `target/`. [measured]

A maxdepth-5 directory search under `/home/proart` for `anytime-valid` found those two trees. [measured]

`RESULTS.md` is absent in both trees. [measured]

Both `README.md:12` lines carry: `Ville type-I simulation (peek every obs, stop on reject, alpha=0.05, 400 trials) within bound in tests.` [measured]

`VACUITY-FOLLOWTHROUGH-r2.md:116` cites `/home/proart/lane-g-work/anytime-valid/README.md:12`. That citation matches. [measured]

`VACUITY-FOLLOW.md:128` cites both local README copies. That citation matches. [measured]

### G12 — anytime-valid-quantized

Maxdepth-5 search under `/home/proart` for `anytime-valid-quantized` / `anytime_valid_quantized` returned no path. [measured]

The same search bound also returned no `nvfp4-transport-harness.md`. [measured]

A maxdepth-8 search found a local tree:

`/home/proart/projects/tripartite-lfm/.research-cache/scout-a/repos/anytime-valid-quantized`

That directory is depth 6 under `/home/proart`, so a maxdepth-5 search does not reach it. [measured] [inferred from path parts]

The tree contains `README.md`, `nvfp4-transport-harness.md`, `paper-4bit-transport-reframe.md`, `guard-order/`, `nvfp4-transport/`, and `.git`. [measured]

`README.md:1` is `# anytime-valid-quantized`. [measured]

`README.md:88` says nothing in the repository should be read as a claim that a 4-bit e-value testing pipeline has been built. [measured]

`nvfp4-transport-harness.md` is depth 7. Lines 126-142 tabulate `E[transported]` on sampled and boundary nulls. [measured]

`RESULTS.md` is absent in that tree. [measured]

**Disagreement — G12 local-tree claim versus the deeper local tree.** Quote both:

- `VACUITY-FOLLOWTHROUGH-r2.md:30`: `no local tree found this session`
- `VACUITY-FOLLOWTHROUGH-r2.md:120`: `A maxdepth search under \`/home/proart\` this session found no \`anytime-valid-quantized\` tree and no \`nvfp4-transport-harness.md\`.`
- `VACUITY-FOLLOWTHROUGH-r2.md:149`: `anytime-valid-quantized was not found locally.`
- Local files: tree present at `/home/proart/projects/tripartite-lfm/.research-cache/scout-a/repos/anytime-valid-quantized`; `nvfp4-transport-harness.md` present in that tree.

The r2 sentences do not name the maxdepth integer. A maxdepth-5 search matches the “found no” result. The unbounded local fact is that the tree exists. [measured]

`VACUITY-FOLLOW.md:134` cites `nvfp4-transport-harness.md:126-142` and does not claim the local tree is absent. That citation matches the harness file read this session. [measured]

anytime-valid itself has two local trees and no `RESULTS.md`. G12’s “no local tree” sentence is about anytime-valid-quantized. [measured]

## 5. Band-journal S2 stored-record ratios and M-exact digest mismatches

Recomputed from `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/band-journal-spike/results/spike_results.json`. Stored-record ratio = `value_records / records_total_lossless`. M-exact stored count is `exact.record_count`. [measured]

| corpus | S2 naive value records | S2 M-lossless stored | recomputed ratio | JSON `records_ratio_naive_over_lossless` | M-exact `record_count` | M-exact ratio |
|---|---:|---:|---|---|---:|---|
| cq_warehouse | 2207 | 125 | 2207/125 = 17.656 | 17.656 at every S2 rung | 125 | 17.656 |
| bd_warehouse | 1173 | 22 | 1173/22 = 53.31818181818182 | 53.31818181818182 at every S2 rung | 22 | 53.31818181818182 |
| gridfinity_build123d | 4549 | 99 | 4549/99 = 45.94949494949495 | 45.94949494949495 at every S2 rung | 99 | 45.94949494949495 |

S2 ratios are constant across the seven rungs. [measured]

M-exact digest fields exist:

| corpus | S2 `digests_checked` | S2 `digest_mismatches` | S1 `digests_checked` | S1 `digest_mismatches` | JSON lines |
|---|---:|---:|---:|---:|---|
| cq_warehouse | 65 | 0 | 65 | 0 | `:42-43`, `:257-258` |
| bd_warehouse | 210 | 0 | 210 | 0 | `:476-477`, `:691-692` |
| gridfinity_build123d | 145 | 0 | 145 | 0 | `:910-911`, `:1125-1126` |

S2 checked 65+210+145 = 420; mismatches 0. S1 checked 420; mismatches 0. [measured] [inferred sum]

`SPIKE-RESULTS.md:104-105` prints M-exact digests checked 65 / 210 / 145 and mismatches 0 / 0 / 0. [measured]

`BAND-JOURNAL-FOLLOW.md:53-57` writes:

- `2207/125 = 17.656`
- `1173/22 = 53.318181818182`
- `4549/99 = 45.949494949495`

The three integer ratios match the JSON. [measured]

`BAND-JOURNAL-FOLLOW.md:73,90,106,145-147` writes M-exact digest divergences `0 of 65`, `0 of 210`, `0 of 145`, and S2/S1 mismatches 0 on 420. Those counts match the JSON fields. [measured]

`BAND-JOURNAL-r2.md:27` writes `cq S2 2207/125 = 17.656`; `bd 1173/22 = 53.318`; `gridfinity S2 4549/99 = 45.949`. The integer ratios match. The r2 decimals are shortened. [measured]

`BAND-JOURNAL-r2.md:31` writes `M-exact digest mismatches 0 of 65, 0 of 210, 0 of 145 on S2 and on S1`. That matches the JSON. [measured]

**Quoted decimal presentations that differ from the JSON / recomputed float, without changing the integer ratios:**

- `BAND-JOURNAL-FOLLOW.md:54,57`: `53.318181818182`
- JSON `spike_results.json:489` and recomputed `1173/22`: `53.31818181818182`
- `BAND-JOURNAL-FOLLOW.md:55,57`: `45.949494949495`
- JSON `spike_results.json:923` and recomputed `4549/99`: `45.94949494949495`
- `BAND-JOURNAL-r2.md:27`: `53.318` and `45.949`
- JSON / recompute: `53.31818181818182` and `45.94949494949495`

## 6. Clipspan 125/182

`breakthroughs/rnd/clipspan/RESULTS-L5.md:119`: `125 of 182 cells exclude *nothing* under the +10° probe`. [measured]

`RESULTS-L5.md:28`: `wide bands: 125 cells exclude nothing`. Line 28 does not print the denominator 182. [measured]

`RESULTS-L5.md:127-129`: at a zero band the probe is excluded on 100% of frames in all 34 main cells. [measured]

`RESULTS-L5.md:119-121` names the 125: every cell at bands 1/2° and 2°, the ACCAD `head` chain already at 1/8°, all 24 interval-flavour synthetic chains already at 1/64°, and the synthetic sweep at 1/8°. [measured]

`breakthroughs/rnd/clipspan/target/campaign/summary.json`: 182 `probe_excluded_fraction` fields; 125 of them are `0`. [measured]

Citations in the named deliverables:

- `VACUITY-FOLLOWTHROUGH-r2.md:7`: `125/182 vacuous beside band-0 exclusion 34/34` (`RESULTS-L5.md:28,119,127-129`). The fraction matches `RESULTS-L5.md:119`. [measured]
- `VACUITY-FOLLOWTHROUGH-r2.md:127,142`: `125 vacuous` / `exclusion 57/182`; `125/182 = 68.7% vacuous, 57/182 = 31.3%`. 125/182 = 0.6868…; 57/182 = 0.3131…. [measured] [inferred]
- `BAND-JOURNAL-r2.md:54`: `125/182 vacuous cells on the wide rungs`, citing `SYNTHESIS-RELPREC.md:26-28` and `VACUITY-ANNEX.md:29,62-63`. [measured]
- `BAND-JOURNAL-FOLLOW.md`: no `125/182` citation. [measured]
- `VACUITY-FOLLOW.md`: no `125/182` citation. [measured]

Where the four named files print 125/182, the fraction matches `RESULTS-L5.md:119` and the `summary.json` 125/182 count. [measured]

**Quoted gloss difference on the same 125/182 count:**

- `BAND-JOURNAL-r2.md:54`: `125/182 vacuous cells on the wide rungs`
- `SYNTHESIS-RELPREC.md:27`: `the 125/182 "vacuous" cells are the WIDE rungs {1/2°, 2°}`
- `RESULTS-L5.md:119-121`: the 125 include ACCAD `head` at 1/8°, interval-flavour synthetics at 1/64°, and the synthetic sweep at 1/8°, beside the 1/2° and 2° cells

`VACUITY-ANNEX.md:29` prints `125/182 = 68.7% probe-vacuous`. `VACUITY-ANNEX.md:62-63` prints 57/182 and band-0 34/34, and does not itself print 125/182. [measured]

## 7. Disagreement list

1. G12 local tree. `VACUITY-FOLLOWTHROUGH-r2.md:30,120,149` says no local `anytime-valid-quantized` tree and no `nvfp4-transport-harness.md`. Local tree and harness exist at depth 6 and 7 under `/home/proart`. Maxdepth-5 search found neither path.
2. S2 decimal presentations. Integer ratios 2207/125, 1173/22, and 4549/99 match. `BAND-JOURNAL-FOLLOW.md` prints `53.318181818182` and `45.949494949495`; JSON and recompute print `53.31818181818182` and `45.94949494949495`. `BAND-JOURNAL-r2.md` prints `53.318` and `45.949`.
3. Clipspan 125/182 gloss. The fraction matches. `BAND-JOURNAL-r2.md:54` and `SYNTHESIS-RELPREC.md:27` place those cells on the wide rungs `{1/2°, 2°}`. `RESULTS-L5.md:119-121` includes 1/8° and 1/64° cells in the same 125.

No other checked local-file claim in the six requested items disagreed on the integer counts, file presence, or Cargo version named above.

## 8. Honest limits

This note is one-lens evidence, not a final fleet verdict. crates.io and GitHub were not re-fetched. The anytime-valid-quantized tree was confirmed present; its alarm census was not re-scored. A later blind re-run is expected.
