# VACUITY-G11-FAR — anytime-valid numeric FAR over 400 trials

One-lens G11 close attempt, access date 2026-12-30. Lane: grok4 / vacuity. Inputs: `VACUITY-ANNEX.md` e-process / anytime-valid section, `VACUITY-FOLLOWTHROUGH-r2.md` G11, `VACUITY-FOLLOW.md`, `VACUITY-R2-CHECK.md` G11 notes, and the two unquantized trees named below. No crate was re-run. No crate source or README was edited. `VACUITY-G11-FAR.md` was absent at write time, so this is the named deliverable. Labels: [measured] local files read this session; [inferred] arithmetic from those files; [unverified] not exposed.

## 1. Law, vacuous rule, and close rule

Two-number law (`VACUITY-FOLLOWTHROUGH-r2.md:7`): every published band-certificate count ships with its exclusion or refused-valid companion. Both numbers or neither. [measured]

Annex operative definition for e-process / anytime-valid (`VACUITY-ANNEX.md:115`): vacuous monitor never alarms; refused-valid analogue is FAR on a true null. G11 is the anytime-valid numeric-FAR row (`VACUITY-ANNEX.md:121`; `VACUITY-FOLLOWTHROUGH-r2.md:29`). [measured]

**Closed.** A landed file exposes a numeric FAR count over the 400 trials, with path and line.
**Restated GAP.** The files still print the previously recorded README sentence, or related source that computes a rate without printing it. The missing numeric count is named. No FAR percentage is invented. “Within bound” is not a numeric FAR.

G12 anytime-valid-quantized is a different row (`VACUITY-FOLLOWTHROUGH-r2.md:30`; `VACUITY-ANNEX.md:121`). This note does not score that row.

## 2. Search

Trees read:

- `/home/proart/scout-b/anytime-valid/` — `Cargo.toml` `version = "0.1.0"` (`Cargo.toml:3`); no `target/`; no `RESULTS.md`. [measured]
- `/home/proart/lane-g-work/anytime-valid/` — `Cargo.toml` `version = "0.1.1"` (`Cargo.toml:3`); `target/` present; no `RESULTS.md`. [measured]

`src/lib.rs` is byte-identical across those two trees. `examples/demo.rs` is byte-identical. README line 12 is identical. [measured]

`find` of both trees for `*.json`, `*.txt`, `*.log`, `*.md`, `*.csv`, and `RESULTS*` returned:

| path | kind |
|---|---|
| `/home/proart/scout-b/anytime-valid/README.md` | README |
| `/home/proart/lane-g-work/anytime-valid/README.md` | README |
| `/home/proart/lane-g-work/anytime-valid/target/.rustc_info.json` | rustc metadata |
| `/home/proart/lane-g-work/anytime-valid/target/debug/.fingerprint/anytime-valid-6ee2e769eeafaa89/example-demo.json` | cargo fingerprint |
| `/home/proart/lane-g-work/anytime-valid/target/debug/.fingerprint/anytime-valid-9a59d18fa0c85bc8/lib-anytime_valid.json` | cargo fingerprint |
| `/home/proart/lane-g-work/anytime-valid/target/debug/.fingerprint/anytime-valid-ab8d9fa460c67f10/test-lib-anytime_valid.json` | cargo fingerprint |
| `/home/proart/lane-g-work/anytime-valid/target/package/anytime-valid-0.1.1/.cargo_vcs_info.json` | package vcs info |
| `/home/proart/lane-g-work/anytime-valid/target/package/anytime-valid-0.1.1/README.md` | packaged README |

[measured]

No results JSON, no captured test stdout, and no FAR table landed in either tree. The lane-g `target/debug/deps/anytime_valid-ab8d9fa460c67f10` test binary is present. `strings` on that binary shows the assertion fragments `type-I ` and ` exceeds Ville bound`. Those fragments are the failure-message template. They are not a printed reject count. [measured]

A case-sensitive / case-insensitive search of both trees for `FAR`, `false alarm`, `false-alarm`, `alarm count`, `within bound`, and `400 trials` hit only the three README line-12 copies named above. [measured]

## 3. Exact sentences the files print

### 3.1 README type-I sentence — still the recorded text

`/home/proart/scout-b/anytime-valid/README.md:12`:

```
Bernoulli p=0.65 vs H0 p0=0.5 (seeded): t=100 e=0.62, t=200 e=47.35, t=300 e=10398 (rejects at alpha=0.01), t=400 e=2.81e6. Ville type-I simulation (peek every obs, stop on reject, alpha=0.05, 400 trials) within bound in tests.
```

`/home/proart/lane-g-work/anytime-valid/README.md:12` is the same line. [measured]

`/home/proart/lane-g-work/anytime-valid/target/package/anytime-valid-0.1.1/README.md:12` is the same line. [measured]

The previously recorded sentence is still all those README lines print for the 400-trial type-I simulation: `Ville type-I simulation (peek every obs, stop on reject, alpha=0.05, 400 trials) within bound in tests.` [measured]

The same README files, line 14:

```
Tests: type-I under peek-every-observation-and-stop stays ≤α (Ville) in simulation; power at p=0.65 vs p0=0.5; CS coverage/shrinkage.
```

`/home/proart/scout-b/anytime-valid/README.md:14`; `/home/proart/lane-g-work/anytime-valid/README.md:14`. That line states a bound. It prints no reject count and no FAR. [measured]

The `t=400 e=2.81e6` cell on README line 12 is the seeded alternative-path e-value at observation 400. The power test walks 400 observations at `p=0.65` and asserts one rejection at `alpha=0.01` (`src/lib.rs:122-127`). Those 400s are observation horizons. They are not the 400-trial type-I denominator’s companion numerator. [measured]

### 3.2 Test source computes a rate and does not print it

Both trees, `src/lib.rs:106-119` (identical; packaged copy `/home/proart/lane-g-work/anytime-valid/target/package/anytime-valid-0.1.1/src/lib.rs:106-119` matches):

```
    fn ville_type_i_under_peeking() {
        // Peek after every obs, stop at first rejection: type-I must stay ≤ α
        // (plus sim error). A fixed-horizon p-value would inflate badly here.
        let (alpha, trials, horizon) = (0.05, 400, 500);
        let mut rejects = 0;
        for s in 0..trials {
            let mut rng = Rng(0x9e3779b97f4a7c15 ^ (s as u64).wrapping_mul(0x2545F491));
            let mut ep = BernoulliBetting::new(0.5);
            for _ in 0..horizon {
                if ep.observe(rng.bernoulli(0.5)).rejects_at(alpha) { rejects += 1; break; }
            }
        }
        let rate = rejects as f64 / trials as f64;
        assert!(rate <= alpha + 0.035, "type-I {rate} exceeds Ville bound");
    }
```

[measured]

The source names the denominator `trials = 400` (`src/lib.rs:109`) and a local counter `rejects` (`src/lib.rs:110,115`). It computes `rate = rejects / trials` (`src/lib.rs:118`). The only print of `rate` is the assertion message, and that message is emitted when `rate > alpha + 0.035` (`src/lib.rs:119`). No landed stdout, JSON, or table records the `rejects` value from a passing or failing run. [measured]

`alpha + 0.035` at `alpha = 0.05` is the test threshold `0.085`. [inferred] That threshold is a source constant. It is not a measured FAR.

CI in both trees runs `cargo test --all-features` (`.github/workflows/ci.yml:9`) and stores no log in the tree. [measured]

### 3.3 Demo print is one alternative path

`examples/demo.rs:4-6` prints `t`, `phat`, `e`, and `rejects@0.01` every 100 observations on one seeded `p=0.65` path of length 400. That is one trajectory. It is not a 400-trial FAR census. [measured]

## 4. Prior G11 notes, re-read against the trees

- `VACUITY-ANNEX.md:121`: `anytime-valid numeric FAR: GAP. anytime-valid-quantized alarm vacuity: GAP.` [measured]
- `VACUITY-FOLLOW.md:128`: local copies `/home/proart/lane-g-work/anytime-valid/README.md:12` and `/home/proart/scout-b/anytime-valid/README.md:12` carry `Ville type-I simulation (peek every obs, stop on reject, alpha=0.05, 400 trials) within bound in tests`. `No numeric FAR, rejection count, or denominator beside 400 trials is printed.` [measured]
- `VACUITY-FOLLOWTHROUGH-r2.md:29`: G11 restated GAP; missing artifact `numeric FAR count over the 400 trials`. [measured]
- `VACUITY-FOLLOWTHROUGH-r2.md:116-117`: cites lane-g `README.md:12` and names the missing numeric FAR count. [measured]
- `VACUITY-R2-CHECK.md:83-85`: `RESULTS.md` is absent in both trees; both `README.md:12` lines carry the same Ville sentence. [measured]

Those citations still match the files read this session. [measured]

e-process is a separate crate. Local `/home/proart/enqueue-guard-20261228/e-process/README.md:381-384` prints FAR `0.0303 (303/10000)`, `0.0365 (365/10000)`, `0.0260 (260/10000)`, and `0.0276 (276/10000)` at α=0.05 over 10,000 runs. `VACUITY-FOLLOW.md:130` already recorded that those cells do not close the anytime-valid GAP. This pass re-read the same four lines. They stay on the e-process crate. [measured]

## 5. Verdict

| GAP id | status | count if closed | missing artifact if restated |
|---|---|---|---|
| G11 | restated GAP | — | numeric FAR count over the 400 trials: a printed `rejects` numerator beside denominator 400, or a printed type-I rate, with path and line |

Closed this pass: none. Restated GAP: G11.

The README still prints `400 trials` and `within bound in tests`. The test source still computes `rejects` and `rate` and still prints neither on a landed artifact. No results JSON, test output, or table in either unquantized tree prints alarm counts, false alarms, or a FAR numerator/denominator.

Missing numeric count: the integer `rejects` (or the printed rate `rejects/400`) from `ville_type_i_under_peeking` over those 400 trials. [unverified]

This file writes no FAR percentage.

## 6. Honest limits

No crate was re-run. The compiled test binary was inspected only for the assertion-format strings. Counts and sentences are from files read this session. crates.io and GitHub were not re-fetched. G12 anytime-valid-quantized was left as a different row. This file is one-lens evidence, not a final fleet verdict. A later blind re-run is expected.
