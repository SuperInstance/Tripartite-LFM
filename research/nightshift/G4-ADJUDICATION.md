# G4-ADJUDICATION — fidelity-cert step-threshold disagreement

One-lens evidence. Access UTC: 2026-12-31T08:43:53Z. Lane: grok3. Labels: `[measured]` a file read or a harness run this session; `[inferred]` arithmetic from those measurements; `[unverified]` not established here.

Design input: `research/nightshift/VACUITY-GAP-CLOSURE-DESIGNS.md` section 2.3, commit `48c378ca9bd03609c822e0868ec19417ad183652`. That section records two landed prints that disagree, and it records that the MVP counts `over_step` at ratio `> 1.01` while the printed label says "over the format step".

## Verdict

The landed MVP harness was found and re-run. The RESULTS cell `0 of 100,000` is the harness count at threshold **`> 1.01`**. The label on that cell names the format step, which is ratio **`> 1.00`**.

Correct two-number pair for the format-step label, from the re-run:

**14,231 of 100,000** blocks have `max_bound / scale > 1.00`.

The same campaign at the code gate:

**0 of 100,000** blocks have `max_bound / scale > 1.01`.

All 14,231 blocks above 1.00 sit in `(1.00, 1.01]`. The landed maximum `1.004464525` is inside that interval. `[measured]`

The second landed stdout (`20,000` blocks over the format step, block ratio max `127.061607361`) was not reproduced by the landed harness. `[measured]`

## Harness

Landed sources, byte-identical harness md5 `422ce9f34c4b14a1ea5e8951c166836d`:

- `/home/proart/repofix2/sync/repos/fidelity-cert/tests/mvp_enclosure.rs`
- `/home/proart/.cargo/registry/src/index.crates.io-6f17d22bba15001f/fidelity-cert-0.1.1/tests/mvp_enclosure.rs`

The re-run used a copy of the published `fidelity-cert` 0.1.1 tree at `/home/proart/tmp-archive/g4-adjudication-20261231/fidelity-cert-0.1.1`. The canonical trees were left unchanged. Lockfile pins `interval-core` 0.1.2. Toolchain: rustc 1.99.1, cargo 1.99.1. Profile: `--release --locked --offline`.

Campaign, read from the harness: fixed SplitMix64 seed `0x5EED_F1DE_0001_0001`, five kinds, 20,000 blocks per kind, 100,000 blocks, 3,200,000 elements. Block ratio is `certificate.max_bound / parsed.scale`. The landed count is:

```213:214:/home/proart/repofix2/sync/repos/fidelity-cert/tests/mvp_enclosure.rs
    let over_step = block_ratios.iter().filter(|r| **r > 1.01).count();
    println!("blocks over the format step {}", over_step);
```

`RESULTS.md:68` prints `blocks whose certified error exceeded the format step | 0 of 100,000`. The harness print omits the denominator; the test asserts `blocks == 100_000`. `[measured]`

## Unmodified re-run

UTC 2026-12-31T08:41:56Z to 08:42:04Z. Command:

```
cargo test --offline --release --locked --test mvp_enclosure -- --nocapture --exact certified_interval_contains_the_true_error
```

The unmodified copy printed the RESULTS tightness cells and `blocks over the format step 0`. The test passed. `[measured]`

| Cell | Re-run | RESULTS.md |
|---|---|---|
| blocks | 100000 | 100,000 at line 29 |
| elements | 3200000 | 3,200,000 at line 29 |
| zero-error elements | 57770 | 57,770 at line 53 |
| ratio median | 1.000002115 | 1.000002115 at line 55 |
| ratio max | 1.750000000 | 1.750000000 at line 58 |
| block ratio max | 1.004464525 | 1.004464525 at line 67 |
| blocks over the format step | 0 | 0 of 100,000 at line 68 |

Pre-registered kill in the design doc: the run is void unless it reproduces 0 enclosure violations on 100,000 blocks and bound/true median 1.000002115, max 1.750000000. The test asserts an empty violation list and asserts 100,000 blocks and 3,200,000 elements. The run passed, and the median and max matched. `[measured]`

## Both thresholds

UTC 2026-12-31T08:42:34Z, repeated and saved at 08:43:53Z. The copy kept the same seed, the same 100,000 blocks, and the same ratio definition. Added prints only:

- `blocks ratio > 1.00 14231 of 100000`
- `blocks ratio > 1.01 0 of 100000`
- `blocks ratio in (1.00, 1.01] 14231 of 100000`
- `block_ratios_len 100000`

The original print `blocks over the format step 0` stayed on the same run, and the kill cells matched the unmodified re-run. Saved log: `/home/proart/tmp-archive/g4-adjudication-20261231/both-thresholds-release.log`. `[measured]`

So the claim's printed `0 of 100,000` used threshold `> 1.01`. The format-step count, with denominator, is `14231 of 100000`. `[measured]`

## Second stdout

Landed log `/home/proart/.minimax/background-tasks/bg_b09ea32d-80bd-4a08-99cc-1bd0776430e2/output.log`, mtime 2026-12-30 02:09:36 AKST, prints:

- zero-error elements 53847
- ratio median 1.000001501
- block ratio max 127.061607361
- blocks over the format step 20000
- `test certified_interval_contains_the_true_error ... ok`

The log names no crate path. The landed harness re-run printed 57770, 1.000002115, 1.004464525, and 0. Those four second-stdout figures were not reproduced. `[measured]`

Earlier logs from the same morning share the 53847 / 1.000001501 family and then fail a panic the landed harness does not contain (`block ratio … exceeds the format step`):

- `bg_235b5395-158d-4dc2-b12a-762e4655540f` at 02:08:04 AKST, block ratio max 127.007751938, failed
- `bg_6935cdff-fcf0-492b-96ca-edb16413d198` at 02:09:05 AKST, block ratio max 127.007751938, failed
- `bg_73693574-b0cb-4604-b226-e5b9d2a080d5` at 02:09:20 AKST, block ratio max 127.061607361, failed

The RESULTS-matching stdout is `/home/proart/.minimax/background-tasks/bg_90267679-c93e-4649-9aed-b1ceb5f2e885/output.log` at 02:10:13 AKST. A search of landed `*.rs` files for the failed-log panic text and for `DBG kind=` returned no hits. The source tree that printed the 20,000 / 127.061607361 pass was not found as a current file. `[measured]`

## What this run did not count

The MVP compares `max_bound / scale`. It does not print enclosure width `high - low`. This adjudication does not add a width census. The harness still panics on `encode_block` failure and keeps no refusal counter. Refused-valid stays uncounted. `[measured]`

G4 width-versus-step and refused-valid remain outside this note. The step-label count that the re-run supports is 14,231 of 100,000 at `> 1.00`, beside 0 of 100,000 at the harness gate `> 1.01`.
