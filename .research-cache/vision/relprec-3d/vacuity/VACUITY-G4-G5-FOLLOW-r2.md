# VACUITY-G4-G5-FOLLOW-r2 — fidelity-cert and interval-core companion follow-through

One-lens evidence. Access UTC: 2026-12-31T07:12:39Z. Lane: grok4 / vacuity. `VACUITY-G4-G5-FOLLOW-r2.md` was absent at write time, so this is the named deliverable. `VACUITY-G4-G5-FOLLOW.md` and `VACUITY-G4-G5-FOLLOW-r1.md` are also absent. Prior notes were left unchanged. No crate was re-run. No `cargo test`. No README was edited. No git. No delete. Claim-binder `DESIGN.md` was not opened. Labels: [measured] a landed file read this session; [inferred] arithmetic from those files; [unverified] a GAP field still unpublished. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.

This pass re-reads `VACUITY-CENSUS.md` G4 and G5, re-reads landed RESULTS, and searches the named local trees for a landed width table, an `entire()` comparison, a format-step width census, or a refused-valid count. It invents no enclosure width and invents no vacuous fraction.

## 1. Destination and required re-reads

`VACUITY-G4-G5-FOLLOW-r2.md` was absent at write time. [measured]

| file | this session |
|---|---|
| `vacuity/VACUITY-CENSUS.md` | 82 lines, sha256 `ef4fbc8f50492bd2668fc4d90eb96d46cf0c7c3e69605af95d293f979af46a30` |
| `vacuity/VACUITY-CENSUS-CHECK-r2.md` | 165 lines, sha256 `c83a7eb054898acd1228074453d35bd00371dbc112a63bc6bd9fdaa50f6d84ff` |
| `vacuity/VACUITY-G4-FIDELITY.md` | 96 lines, sha256 `dab3461df9ce553ebeed44881429b7916464105301eb3a0f1b438f0f8a650d65` |
| `vacuity/VACUITY-G4-FIDELITY-CHECK.md` | 21 lines, sha256 `b9b5b3d7cb7cee0d32ff6fdc984899064fd11b61277cb8861b204a2ad71eccbf` |
| `vacuity/VACUITY-G5-INTERVAL.md` | 107 lines, sha256 `2effd12ea573c630461229bbc6c19b96f86e2702fbd5ff172ff7401e602e5ede` |
| `vacuity/VACUITY-G5-INTERVAL-CHECK.md` | 27 lines, sha256 `97e8c2fe590fd7bcc8f8375ef475c727efd454ee59b6bcab80fe53b909d7ac07` |
| `vacuity/VACUITY-GAP-REMAIN-r3.md` | 312 lines, sha256 `05631cddbbc28c1f83c8b891df8ae0d3f1cf881c445989cc24d9cb23b245b995` |
| `vacuity/VACUITY-WIDTH-REMAIN.md` | 268 lines, sha256 `79eb45b836a0854a5b2e0ce17b49175ef175dde961b387d6375369305e8dcd99` |
| `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md` | 204 lines, md5 `34c5823ca031416f372a26a06cc5c6ec`, sha256 `a7de5c56c2c80c0c50a65f9d50f4a0f901e0e6b6ba5e0b1e824e62265e6d1bdc` |
| `/home/proart/repofix2/sync/repos/interval-core/RESULTS.md` | 103 lines, md5 `5e740edd4366a8cbcc1a37952a0380dc`, sha256 `04dd68b4bad495524224ccc8074534e8d26f703d4778001b36f61b3d024cc892` |
| `docs/PUBLICATIONS.md` | 200 lines, md5 `bf7abe7f81af55ff39ec77fc0b81daa9`, sha256 `9b0f2a308c58d799cbdc2211aeb2f9372b9807ec7eca3e5af99b568ef8076ccf` |

[measured]

Census rows re-read this session:

- `VACUITY-CENSUS.md:27` leaves G4 GAP. Two numbers that ship today: **0** enclosure violations on 100,000 blocks beside step-exceeded **0/100,000** and max block ratio **1.004464525**. Missing companion: enclosure width versus format step; refused-valid count. [measured]
- `VACUITY-CENSUS.md:28` leaves G5 GAP. Two numbers that ship today: **0** violations on 2,634 ops beside **370** expected typed-error matches. Missing companion: issued enclosure width versus `entire()` or a declared band. [measured]
- `VACUITY-CENSUS.md:50-51` reprints the G4 and G5 RESULTS cites. [measured]

Prior G4/G5 notes restated GAP:

- `VACUITY-G4-FIDELITY.md:36` restates G4 GAP; `:88-90` names enclosure-width versus format step and refused-valid. [measured]
- `VACUITY-G4-FIDELITY-CHECK.md:20` keeps G4 restated GAP. [measured]
- `VACUITY-G5-INTERVAL.md:40` restates G5 GAP; `:98-101` names issued enclosure width versus `entire()` or a declared band, plus refused-valid. [measured]
- `VACUITY-G5-INTERVAL-CHECK.md:26` keeps G5 restated GAP. [measured]
- `VACUITY-GAP-REMAIN-r3.md:64-65,109` keeps G4 GAP. G5 is carried GAP at `:65`. [measured]
- `VACUITY-WIDTH-REMAIN.md:101,225` keeps G5 GAP. [measured]
- `VACUITY-CENSUS-CHECK-r2.md:53,67` keeps G5 and G4 GAP. [measured]

## 2. Law, vacuous rule, and close rule

Two-number law: every published band-certificate count ships its exclusion fraction beside it, per rung. Both numbers or neither. [measured `SYNTHESIS-RELPREC.md:25,30`]

Vacuous ACCEPT, same clauses as `VACUITY-ANNEX.md:8-12`: accepted envelope equals the declared range; enclosure width ≥ declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. Containment with 0 violations leaves the vacuous fraction uncounted (`VACUITY-ANNEX.md:18`). [measured]

G4 operative definition (`VACUITY-ANNEX.md:78`): vacuous if certified enclosure width ≥ format step, or the cert would accept any admissible quantized value. Annex band for this crate is the format step, equal to the block scale (`VACUITY-ANNEX.md:32`). Enclosure width is `high - low` of the certified error interval (`src/cert.rs:30,32`). [measured]

G5 operative definition (`VACUITY-ANNEX.md:85`): vacuous if an issued enclosure equals `entire()` or is wider than a declared band. RESULTS declare no acceptance band. `entire()` = `[MIN, MAX]` (`RESULTS.md:32`). [measured]

**Closed.** A landed file prints the named companion, with path and line.
**GAP.** Related counts landed. The named companion is still unpublished. The missing artifact is named. No number is invented for an absent field. This file prints no vacuous fraction for G4 or G5.

## 3. Search of landed files

### 3.1 RESULTS copies

A walk of `/home/proart/repofix2`, `/home/proart/projects/tripartite-lfm`, and `/home/proart/.cargo/registry/src`, skipping `.git` and `target/`, found 14 `fidelity-cert` `RESULTS.md` copies and 30 `interval-core` `RESULTS.md` copies. All 14 fidelity copies share md5 `34c5823ca031416f372a26a06cc5c6ec`, sha256 `a7de5c56c2c80c0c50a65f9d50f4a0f901e0e6b6ba5e0b1e824e62265e6d1bdc`, and 204 lines. All 30 interval copies share md5 `5e740edd4366a8cbcc1a37952a0380dc`, sha256 `04dd68b4bad495524224ccc8074534e8d26f703d4778001b36f61b3d024cc892`, and 103 lines. [measured]

A search of those RESULTS copies for `enclosure width`, `refused-valid`, `refused_valid`, `vacuous`, `width table`, `declared band`, `high-low`, and `format-step width` returned 0 hits. The only `entire()` hit on interval RESULTS is the D3 design sentence at line 33. [measured]

`/home/proart/projects/tripartite-lfm/breakthroughs/rnd/fidelity-cert` and `/home/proart/projects/tripartite-lfm/breakthroughs/rnd/interval-core` are absent. Landed RESULTS under tripartite-lfm sit in `.research-cache`, including:

- `.research-cache/weightloom/crates/fidelity-cert/RESULTS.md`
- `.research-cache/staging/ci-clones/fidelity-cert/RESULTS.md`
- `.research-cache/rnd/night-reverify/crates/fidelity-cert-0.1.1/RESULTS.md`
- `.research-cache/breakthroughs/rnd/interval-core/RESULTS.md`
- `.research-cache/staging/ci-clones/interval-core/RESULTS.md`
- `.research-cache/rnd/night-reverify/crates/interval-core-0.1.2/RESULTS.md`

Those copies match the sync hashes above. [measured]

No `*.json` or `*.jsonl` campaign file exists in the sync trees, the weightloom fidelity-cert tree, the research-cache interval-core tree, the ci-clone trees, or the night-reverify extracts. [measured]

### 3.2 Tree searches for the named companions

Trees searched, skipping `.git` and `target/`:

- `/home/proart/repofix2/sync/repos/fidelity-cert/`
- `/home/proart/repofix2/sync/repos/interval-core/`
- `/home/proart/projects/tripartite-lfm/.research-cache/weightloom/crates/fidelity-cert/`
- `/home/proart/projects/tripartite-lfm/.research-cache/breakthroughs/rnd/interval-core/`
- `/home/proart/projects/tripartite-lfm/.research-cache/staging/ci-clones/fidelity-cert/`
- `/home/proart/projects/tripartite-lfm/.research-cache/staging/ci-clones/interval-core/`
- `/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/crates/fidelity-cert-0.1.1/`
- `/home/proart/projects/tripartite-lfm/.research-cache/rnd/night-reverify/crates/interval-core-0.1.2/`

On the four fidelity trees, a search for `refused-valid`, `refused_valid`, `enclosure width`, `vacuous`, `high-low`, `format-step width`, `.width(`, and `is_entire` returned 0 hits. A further search of the sync fidelity tree for `high - low` and `refused` returned 0 hits. [measured]

On the four interval trees, a search for `refused-valid`, `refused_valid`, `enclosure width`, `vacuous`, `high-low`, `format-step width`, and `.width(` returned 0 hits. `is_entire` hits are the README API row, `src/lib.rs:117`, and `tests/conformance.rs:490`. Those hits are the predicate, not an issued-width census. [measured]

A tripartite-lfm walk for companion phrases found vacuity notes, annex prose, and other-crate SPEC lines. None of those files is a landed G4 width table, a G4 refused-valid count, a G5 issued-width versus `entire()` table, or a G5 declared-band width census. [measured]

## 4. G4 — fidelity-cert

Canonical path: `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md`. [measured]

- Header: `# RESULTS - fidelity-cert 0.1.0 (task wlt-04)`. `RESULTS.md:1`. [measured]
- Binary32 fixture: **100,000** blocks, **3,200,000** elements, **0** enclosure violations. `RESULTS.md:29`. [measured]
- Binary16 destination: **10,000** blocks, **320,000** elements, **0** violations. `RESULTS.md:30`. [measured]
- Elements with true error exactly zero: **57,770**. `RESULTS.md:53`. [measured]
- bound/true median **1.000002115**; maximum **1.750000000**. `RESULTS.md:55,58`. [measured]
- Block `max_bound/scale` maximum **1.004464525**. `RESULTS.md:67`. [measured]
- `blocks whose certified error exceeded the format step | 0 of 100,000`. `RESULTS.md:68`. [measured]

Two-number pair that can ship today: **0** enclosure violations on 100,000 blocks beside step-exceeded **0/100,000** and max block ratio **1.004464525**. That pair is containment and certified-error versus scale. It is the pair named in `VACUITY-CENSUS.md:27`. This file prints no vacuous fraction. [measured]

### 4.1 Width fields that landed, and why they leave G4 GAP

- `ElementBound` stores `low` and `high`. `src/cert.rs:30,32`. That is the per-element enclosure API. No landed campaign file prints `high - low`. [measured]
- `src/block.rs:440-453` builds each element interval from `difference.hull(difference.neg())` plus decoder slack, then keeps `largest` as the max `high_bound`. RESULTS publishes that max bound versus scale. It publishes no enclosure-width census. [measured]
- The MVP loop uses `elements[index].high` as the certified upper bound of the true error and `certificate.max_bound / scale` as the block ratio. `tests/mvp_enclosure.rs:126,163-170`. It never subtracts `low` from `high`. [measured]
- The MVP counts `over_step` as block ratios `> 1.01`, then prints `blocks over the format step`. `tests/mvp_enclosure.rs:213-214`. RESULTS.md:68 writes `0 of 100,000` with no 1.01 threshold. The landed max ratio 1.004464525 is above 1.0 and at most 1.01. This pass invents no count of blocks with ratio `> 1.0`. [measured]
- `src/float.rs:17,19` names binary16 / binary32 significand width in bits. That is format metadata. [measured]
- The two-block fixture `/home/proart/repofix2/weight-audit-kit-0.1.0/kit-demo/artifacts/certificates.jsonl:1-2` stores `max_bound` hex and `elements: 32`. It stores no per-element `low`/`high`, no width, and no format-step comparison. [measured]
- CI log `.research-cache/staging/ci-clones/logs/fidelity-cert.log:30-34` records `mvp_enclosure` 2 tests passed. It prints no width histogram and no refused-valid count. [measured]
- Landed stdout `/home/proart/.minimax/background-tasks/bg_90267679-c93e-4649-9aed-b1ceb5f2e885/output.log:11-23` reprints the RESULTS tightness cells and `blocks over the format step 0`. A second landed stdout, `/home/proart/.minimax/background-tasks/bg_b09ea32d-80bd-4a08-99cc-1bd0776430e2/output.log:1-13`, prints zero-error elements **53847**, ratio median **1.000001501**, block ratio max **127.061607361**, and `blocks over the format step 20000`. Those four figures disagree with RESULTS.md:53,55,67,68. The second log names no crate path. Neither log prints enclosure width or refused-valid. The disagreement stays unsmoothed. [measured]
- Annex `VACUITY-ANNEX.md:82` already records that the 0/100,000 line is a certified-error versus step cell, and that per-element width `high-low` is unpublished. [measured]

Enclosure width versus format step remains unpublished. [unverified]

### 4.2 Refused-valid

Annex refused-valid: a case the oracle or campaign marks in-band / valid / admissible, and the crate refuses (`VACUITY-ANNEX.md:14`).

- RESULTS prints enclosure violations. `RESULTS.md:27-30`. It prints no refusal census. [measured]
- The MVP panics if `encode_block` fails. `tests/mvp_enclosure.rs:117-119`. It keeps no refusal counter. [measured]
- `CertError::Overflow` is documented for values whose exact expansion leaves the `i128` range. `RESULTS.md:171`; `README.md:160`; `src/error.rs:30`. No campaign count of Overflow, or of any other refusal of a valid block, is printed. [measured]
- `.research-cache/clay-ns/grok2/sources/converge-20261230/motion/fidelity-cert.md:79` records that vacuity / refused-valid enclosures are uncounted in RESULTS.md. [measured]

Refused-valid remains unpublished. [unverified]

### 4.3 G4 verdict

| row | status | two numbers that ship today | missing artifact |
|---|---|---|---|
| G4 fidelity-cert | GAP | **0** enclosure violations on 100,000 blocks beside step-exceeded **0/100,000** and max block ratio **1.004464525** | enclosure width versus format step; refused-valid count |

**G4 stays GAP.** Missing artifacts: a per-block or per-element enclosure-width (`high - low`) versus format-step count on the 100,000-block / 3,200,000-element campaign printed at `RESULTS.md:29`; a refused-valid count on that campaign. Containment with 0 violations leaves the vacuous fraction uncounted. This pass invents neither count.

## 5. G5 — interval-core

Canonical path: `/home/proart/repofix2/sync/repos/interval-core/RESULTS.md`. The annex-cited copy `.research-cache/breakthroughs/rnd/interval-core/RESULTS.md` matches these lines. [measured]

- Line 19 prints `2634-op conformance suite`. Line 20 prints `0 violations` and `370 typed-error`. Line 21 prints `expectations matched`. `RESULTS.md:19-21`. [measured]
- Table cell: `ops=2634, violations=0, skipped_ref_overflow=21, errors_matched=370, exp_band_fallbacks=0`. `RESULTS.md:43`. [measured]
- Property suite: 5,000 rounds / 99,277 ops, 0 violations. `RESULTS.md:22,45`. [measured]
- D2: `entire = [MIN, MAX]`. `RESULTS.md:32`. [measured]
- D1 records a design cost of up to ~1 unit width per irrational endpoint. `RESULTS.md:31`. Algebraic results are “verified *tight*” with no width tally. `RESULTS.md:21`. Geometric tail width ~2.4e-8 is the exp reference band. `RESULTS.md:62`. [measured]

Two-number pair that can ship today: **0** violations on 2,634 ops beside **370** expected typed-error matches. That pair is the pair named in `VACUITY-CENSUS.md:28`. This file prints no vacuous fraction. [measured]

`errors_matched=370` counts expected typed failures that the harness required. `RESULTS.md:20-21,43`; `README.md:39-42`. Those 370 matches are expected errors. They are a companion to the 0-violation count. They are not an issued-width census. [measured]

`exp_band_fallbacks=0` is the count of exp reference checks that fell into the rational-series middle band. `RESULTS.md:43,62`. That field is a reference-check fallback. It is not a declared acceptance band for issued enclosures. [measured]

Claim-binder log `.research-cache/vision/claim-binder/runs/logs/interval-core-0.1.2.log:11` reprints `ops=2634 violations=0 skipped_ref_overflow=21 errors_matched=370 exp_band_fallbacks=0` and prints no width field. CI log `.research-cache/staging/ci-clones/logs/interval-core.log:19` records `conformance_suite ... ok` and prints no width field. [measured]

### 5.1 Width and `entire()` fields that landed, and why they leave G5 GAP

- `Interval::entire()` constructs `[i128::MIN, i128::MAX]`. `src/lib.rs:100-107`; the function body is lines 102-107. `is_entire` is `src/lib.rs:117-118`. README: `Interval::entire()` = `[i128::MIN, i128::MAX]`. `README.md:44-45`. [measured]
- `Interval::width` returns `high - low`, saturating at `i128::MAX` when the span exceeds the subtractable range. Doc comment `src/lib.rs:127-129`; `pub fn width` is lines 130-138. README lists `width` on the public API. `README.md:55`. A search for `.width(` on the named interval trees returned 0 hits. The API is unused by the landed tests. [measured]
- Conformance exp-singleton check: `if got.high - got.low > 1` records a violation. Comment at `tests/conformance.rs:355`; the `if` is lines 356-357. That is a pass/fail width-sanity slice on exp singletons. RESULTS prints no width histogram from it. [measured]
- Conformance print line: `ops`, `violations`, `skipped_ref_overflow`, `errors_matched`, `exp_band_fallbacks`. `tests/conformance.rs:494-500`. No width field. No `entire()` count. [measured]
- Property print line: `seed`, `rounds`, `ops`, `containment_checked`, `skipped_reference`, `violations`. `tests/property.rs:419-425`. No width field. [measured]
- Empty/entire structural laws call `Interval::entire()` and check `hull` identity plus `is_entire` on that constructed whole. `tests/conformance.rs:477-491`. That is a predicate check on `entire()` itself. It does not count issued operation results equal to `entire()`. [measured]
- `exp entire` expects `Overflow`. `tests/conformance.rs:423-427`. That is a typed-error expectation, already inside the 370 matches. It is not an issued enclosure. [measured]
- Property construction can draw `Interval::entire()`. `tests/property.rs:69`. That draw is an input generator. RESULTS prints no count of issued results equal to `entire()`. [measured]
- D3: `div` by an interval containing zero returns `DivByZero`, and the design forbids a silent `entire()`. `RESULTS.md:33`; `README.md:48-49`. That rule is a typed-error policy. RESULTS prints no count of issued enclosures equal to `entire()`. [measured]
- No landed RESULTS, README, CHANGELOG, or test print declares an acceptance band for issued enclosures. [measured]
- `ENCLOSURE-ESTATE-REMAIN-AUDIT-CHECK.md:79` records that width versus `entire()` or a declared band stays GAP. [measured]

Issued enclosure width versus `entire()` or a declared band remains unpublished. [unverified]

### 5.2 G5 verdict

| row | status | two numbers that ship today | missing artifact |
|---|---|---|---|
| G5 interval-core | GAP | **0** violations on 2,634 ops beside **370** expected typed-error matches | issued enclosure width versus `entire()` or a declared band |

**G5 stays GAP.** Missing artifact: a landed count of issued enclosure widths compared with `entire()` = `[i128::MIN, i128::MAX]`, or a landed count of issued enclosure widths versus a declared acceptance band, beside the 2,634-op / 0-violation / 370-error companions. The width API at `src/lib.rs:130-138` and the exp width-sanity check at `tests/conformance.rs:356-357` compute per-result widths and then discard the census. This pass invents no width.

## 6. PUBLICATIONS.md, current 200-line file

Live `/home/proart/projects/tripartite-lfm/docs/PUBLICATIONS.md` is 200 lines, md5 `bf7abe7f81af55ff39ec77fc0b81daa9`, sha256 `9b0f2a308c58d799cbdc2211aeb2f9372b9807ec7eca3e5af99b568ef8076ccf`. [measured]

Row lines this session:

- `fidelity-cert` **0.1.1** at line 78. The row reprints 100k blocks / 3.2M elements, 0 enclosure violations, bound/true median **1.000002**, and 0 blocks over one format step. RESULTS.md:55 prints **1.000002115**. That PUBLICATIONS row prints no enclosure-width census and no refused-valid count. [measured]
- `interval-core` **0.1.2** at line 79. The row reprints 2,634 conformance ops, 0 containment violations, and 5,000 property rounds. That PUBLICATIONS row prints no issued-width census versus `entire()` or a declared band. [measured]

PUBLICATIONS md5 split, left unsmoothed:

- `VACUITY-CENSUS-CHECK-r2.md:16` recorded main-checkout `docs/PUBLICATIONS.md` 200 lines, md5 `c0dbc45a0ee5ccdb44bc7ba9bbe8b84e`, sha256 `8f7de776c101f5e5c9a7b55f4e5acd23bb86ab23d433cf806d1693f7c83d13a1`. [measured]
- A later measure, reprinted in `VACUITY-G2-WIDTH-FOLLOW-r5.md:21`, recorded 200 lines and md5 `bf7abe7f81af55ff39ec77fc0b81daa9`. Live md5 this session matches that later measure. [measured]
- Line count stayed 200 across both recorded md5s. The md5 split stays unsmoothed. [measured]

Line-cite split, left unsmoothed: `VACUITY-GAP-REMAIN-r3.md:95` cites `docs/PUBLICATIONS.md:76` for fidelity-cert 0.1.1. Live fidelity-cert row is line 78. `VACUITY-CENSUS.md:69-70` already cites lines 78 and 79. [measured]

## 7. Version notes that leave the GAP rows open

- Sync fidelity `Cargo.toml:16` is `0.1.0`. Weightloom `Cargo.toml:3` is `0.1.0`. Ci-clone `Cargo.toml:5` and night-reverify `Cargo.toml:16` are `0.1.1`. PUBLICATIONS line 78 lists **0.1.1**. Every fidelity RESULTS copy still headers **0.1.0** at line 1. [measured]
- Sync interval `Cargo.toml:16` and research-cache `Cargo.toml:3` are `0.1.1`. Breakthroughs `/home/proart/repofix2/breakthroughs/rnd/interval-core/Cargo.toml:4`, ci-clone `Cargo.toml:5`, and night-reverify `Cargo.toml:16` are `0.1.2`. PUBLICATIONS line 79 lists **0.1.2**. README line 10 still says `v0.1.0`. CHANGELOG tops at `[0.1.1]`. RESULTS text is identical across those version headers. [measured]
- README.md:7-8 prints largest observed **1.0045** of the block scale. RESULTS.md:67 prints **1.004464525**. [measured]

These version and rounding splits stay unsmoothed. None of them adds a width table.

## 8. Gaps that stay open

| row | status | missing artifact named this pass |
|---|---|---|
| G4 fidelity-cert | GAP | enclosure width versus format step; refused-valid count |
| G5 interval-core | GAP | issued enclosure width versus `entire()` or a declared band |

Closed this pass: none. Both rows stay GAP because the named companions are still unpublished. A later landed print or JSON of those companions, beside the RESULTS containment cells, would close them. This pass did not re-run either crate and does not invent those numbers.

## 9. Honest limits

No crate was re-run. Counts are from files read this session. The 1.01 threshold is read from the MVP source; the printed `blocks over the format step` integers are read from landed stdout. The disagreeing 20000-block stdout is recorded as a landed log and is not substituted for RESULTS. The 370 typed-error matches stay in the expected-error unit. This file is one-lens evidence, not a final fleet verdict.
