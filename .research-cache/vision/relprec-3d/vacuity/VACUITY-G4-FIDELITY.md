# VACUITY-G4-FIDELITY — fidelity-cert width vs format step; refused-valid

One-lens G4 close attempt, access date 2026-12-30. Inputs: `VACUITY-ANNEX.md`, `VACUITY-FOLLOWTHROUGH-r2.md`, `VACUITY-WIDTH-PROBE.md`, and the fidelity-cert trees named below. No crate was re-run. No crate source or README was edited. `VACUITY-G4-FIDELITY.md` was absent at write time, so this is the named deliverable. Labels: [measured] local files read this session; [inferred] arithmetic from those files; [unverified] not exposed.

## 1. Law, vacuous rule, and close rule

Two-number law (`VACUITY-FOLLOWTHROUGH-r2.md:7`; `VACUITY-ANNEX.md:6-18` context): every published band-certificate count ships with its exclusion or refused-valid companion when the file exposes it. Both numbers or neither. [measured]

Vacuous ACCEPT, same clauses as `VACUITY-ANNEX.md:8-12`: accepted envelope equals the declared range; enclosure width ≥ declared band; the cert would accept any admissible value; or the issued ACCEPT excludes nothing at the declared probe. For this crate the annex band is the format step, equal to the block scale (`VACUITY-ANNEX.md:32,77-82`). Enclosure width is `high - low` of the certified error interval (`src/cert.rs:30,32`). Containment with 0 violations is not 0% vacuous (`VACUITY-ANNEX.md:18`). [measured]

**Closed.** A landed file exposes both (a) a per-block or per-element enclosure-width versus format-step count and (b) a refused-valid count, each with path and line.
**Restated GAP.** Related containment and tightness counts landed. One or both named fields are still unpublished. The missing artifact is named. No vacuous fraction is invented for an absent field.

## 2. Search

Trees read:

- `/home/proart/repofix2/sync/repos/fidelity-cert/`
- `/home/proart/projects/tripartite-lfm/.research-cache/weightloom/crates/fidelity-cert/`
- `/home/proart/projects/tripartite-lfm/.research-cache/staging/ci-clones/fidelity-cert/`
- `/home/proart/repofix2/e2/cmp/fidelity-cert-0.1.0/` and `fidelity-cert-0.1.1/`
- cargo registry extracts of `fidelity-cert-0.1.1`

`/home/proart/projects/tripartite-lfm/breakthroughs/rnd/fidelity-cert` is absent. [measured]

Eleven `RESULTS.md` copies under those trees, plus the two registry 0.1.1 extracts, share SHA-256 `a7de5c56c2c80c0c50a65f9d50f4a0f901e0e6b6ba5e0b1e824e62265e6d1bdc` and are 204 lines. [measured]

`rg` for `high-low`, `enclosure width`, `refused-valid`, `refused_valid`, and `vacuous` on the named trees, excluding `target/`, returned no hits. Hits for `width` were significand-bit constants in `src/float.rs`. Hits for `format step` were the RESULTS cell, the README claim, and the MVP print. [measured]

No campaign JSON of the 100,000-block run is landed. The only certificate dump found is the two-block fixture `/home/proart/repofix2/weight-audit-kit-0.1.0/kit-demo/artifacts/certificates.jsonl`. [measured]

## 3. Verdict

| GAP id | status | count if closed | missing artifact if restated |
|---|---|---|---|
| G4 | restated GAP | — | per-block or per-element enclosure width versus format step; refused-valid count |

Closed this pass: none. Restated GAP: G4.

## 4. Landed RESULTS counts, re-read

Canonical path for the cells below: `/home/proart/repofix2/sync/repos/fidelity-cert/RESULTS.md`. The other RESULTS copies named in section 2 match these lines. [measured]

- Header: `# RESULTS - fidelity-cert 0.1.0 (task wlt-04)`. `RESULTS.md:1`. [measured]
- Binary32 fixture: **100,000** blocks, **3,200,000** elements, **0** enclosure violations. `RESULTS.md:29`. [measured]
- Binary16 destination: **10,000** blocks, **320,000** elements, **0** violations. `RESULTS.md:30`. [measured]
- Elements with true error exactly zero: **57,770**. `RESULTS.md:53`. [measured]
- bound/true median **1.000002115**; maximum **1.750000000**. `RESULTS.md:55,58`. [measured]
- Block `max_bound/scale` maximum **1.004464525**. `RESULTS.md:67`. [measured]
- `blocks whose certified error exceeded the format step | 0 of 100,000`. `RESULTS.md:68`. [measured]

Annex memory cells 100,000 / 3,200,000 / 0 / 1.000002115 / 0 of 100,000 / 1.004464525 / header 0.1.0 match these lines. [measured]

Two-number pair that can ship from RESULTS: 0 enclosure violations on 100,000 blocks beside the 0/100,000 step-exceeded cell and max block ratio 1.004464525. That pair is containment and certified-error versus scale. It is not a vacuous-width fraction. This file prints no vacuous fraction. [measured]

## 5. Numbers that disagree across landed files

- Published version. `docs/PUBLICATIONS.md:72` lists fidelity-cert **0.1.1**. Registry `Cargo.toml:16` and ci-clone `Cargo.toml:5` are `version = "0.1.1"`. Sync `Cargo.toml:16` and weightloom `Cargo.toml:3` remain `0.1.0`. Every RESULTS copy, including the 0.1.1 tarball, still headers **0.1.0** at line 1. `/home/proart/repofix2/sync/meta/fidelity-cert.json` records `max_version` **0.1.0** and `num_versions` 1; that snapshot disagrees with PUBLICATIONS and the registry extract. [measured]
- PUBLICATIONS.md:72 rounds the bound/true median to **1.000002**. RESULTS.md:55 prints **1.000002115**. [measured]
- README.md:7-8 prints largest observed **1.0045** of the block scale. RESULTS.md:67 prints **1.004464525**. The same README sentence says the certified error of a block never exceeded the format's own step. [measured]
- The MVP counts `over_step` as block ratios **> 1.01**, then prints `blocks over the format step`. `tests/mvp_enclosure.rs:213-214`. RESULTS.md:68 writes `0 of 100,000` with no 1.01 threshold. The landed max ratio 1.004464525 is above 1.0 and at most 1.01. This pass does not invent a count of blocks with ratio > 1.0. [measured]
- Landed stdout `/home/proart/.minimax/background-tasks/bg_90267679-c93e-4649-9aed-b1ceb5f2e885/output.log:11-23` reprints the RESULTS tightness cells and `blocks over the format step 0`. A second landed stdout, `/home/proart/.minimax/background-tasks/bg_b09ea32d-80bd-4a08-99cc-1bd0776430e2/output.log:1-13`, prints zero-error elements **53847**, ratio median **1.000001501**, block ratio max **127.061607361**, and `blocks over the format step 20000`. Those four figures disagree with RESULTS.md:53,55,67,68. The second log names no crate path. Neither log prints enclosure width or refused-valid. [measured]

## 6. Width fields that landed, and why they do not close G4

- `ElementBound` stores `low` and `high`. `src/cert.rs:30,32`. That is the per-element enclosure API. No landed campaign file prints `high - low`. [measured]
- `src/block.rs:440-453` builds each element interval from `difference.hull(difference.neg())` plus decoder slack, then keeps `largest` as the max `high_bound`. RESULTS publishes that max bound versus scale. It does not publish enclosure width. [measured]
- The MVP loop uses `elements[index].high` as the certified upper bound of the true error and `certificate.max_bound / scale` as the block ratio. `tests/mvp_enclosure.rs:126,163-170`. It never subtracts `low` from `high`. [measured]
- `src/float.rs:17,19` names binary16 / binary32 significand width in bits. That is format metadata. [measured]
- The two-block fixture stores `max_bound` hex and `elements: 32`. `certificates.jsonl:1-2`. It stores no per-element `low`/`high`, no width, and no format-step comparison. [measured]
- Vacuous clause 2 needs enclosure width versus the format step. The landed 0/100,000 cell counts certified error against a printed step gate. Max block ratio 1.004464525 already sits above 1.0. That cell is not a vacuous-width census. [measured]

## 7. Refused-valid

Annex refused-valid: a case the oracle or campaign marks in-band / valid / admissible, and the crate refuses (`VACUITY-ANNEX.md:14`).

- RESULTS prints enclosure violations, not refusals. `RESULTS.md:27-30`. [measured]
- The MVP panics if `encode_block` fails. `tests/mvp_enclosure.rs:117-119`. It keeps no refusal counter. [measured]
- `CertError::Overflow` is documented for values whose exact expansion leaves the `i128` range. `RESULTS.md:171`; `README.md:160`; `src/error.rs:30`. No campaign count of Overflow, or of any other refusal of a valid block, is printed. [measured]
- `tests/certificate_verify.rs` checks typed mismatches on tampered certificates. Those are expected verification failures, not a refused-valid census of admissible blocks. [measured]
- `rg` for `refused` / `refuse` on the 0.1.1 registry tree returned no hits. [measured]

Refused-valid remains GAP. [unverified]

## 8. Missing artifact

G4 remains GAP because no landed file exposes both of:

- a per-block or per-element enclosure-width (`high - low`) versus format-step count on the 100,000-block / 3,200,000-element campaign printed at `RESULTS.md:29`, and
- a refused-valid count on that campaign.

A later landed print or JSON of those two counts, beside the RESULTS containment cells, would close G4. This pass did not re-run the crate and does not invent either count. Containment with 0 violations is not 0% vacuous.

## 9. Honest limits

No crate was re-run. Counts are from files read this session. The 1.01 threshold is read from the MVP source; the printed `blocks over the format step` integers are read from landed stdout. The disagreeing 20000-block stdout is recorded as a landed log and is not substituted for RESULTS. This file is one-lens evidence, not a final fleet verdict.
