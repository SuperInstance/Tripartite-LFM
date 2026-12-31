# Deep estate audit: SuperInstance/e-process

Access date: **2026-12-30**. No network this turn. No git. No `cargo test` re-run.

Fetched tree: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok2/sources/audit/src/e-process/`

HEAD recorded in the fetch: `1bf16d02d1a81bd4719993ab5d93293f46231bc1` on `main`, commit date 2026-12-28T19:12:37Z, message `e-process 0.1.3: bet cap for outside e-values`. [verified-by-fetch] `head.json`

This note is one-lens evidence, not a final conclusion. `[verified-by-fetch]` is used only for bodies read this turn.

---

## Tree, Cargo version, CI

Walk and recursive tree agree: 23 files, `truncated: false`, `.py` list empty. [verified-by-fetch] `walk.json`, `git-tree-recursive.json`, `fetch-manifest.json`

Fetched source bodies present: `README.md`, `Cargo.toml`, `AGENTS.md`, `CONTRACT.md`, `docs/PREREG.md`, `docs/CLAIM-AUDIT.md`, every `.rs` under `src/`, `tests/`, and `examples/`. Zero `.py` files in the tree or the fetch. [verified-by-fetch]

`LICENSE` and `.gitignore` are listed in the walk and the git tree. Their bodies are not in this fetch directory. README:725 `MIT. See [LICENSE](LICENSE).` cannot be checked against a LICENSE body here.

**Cargo version on the fetched `main` tree: `0.1.3`.** [verified-by-fetch] `Cargo.toml:3`

```1:5:Cargo.toml
[package]
name = "e-process"
version = "0.1.3"
edition = "2021"
rust-version = "1.70"
```

README install snippet matches that manifest: `e-process = "0.1.3"` (`README.md:38`). Empty `[dependencies]` (`Cargo.toml:16-17`). `exclude = [".github/"]` (`Cargo.toml:14`).

Sidecar, not `main`: fetched `pr1-Cargo.toml` is `version = "0.1.4"`. Open draft PR #1 title `e-process 0.1.4 + docs: explain the math, add figures`, base `main` at the same SHA as this fetch. [verified-by-fetch] `pr1-Cargo.toml`, `pr-1.json`, `open-prs.json`. This audit grades the fetched `main` tree at 0.1.3.

**Actions/CI files in this fetch: none.** The git tree and contents walk have no `.github`, no `.github/workflows`, and no `ci.yml`. [verified-by-fetch] `git-tree-recursive.json`, `walk.json`, `contents-walk/_root.json`

Fetched Actions listings: `{"total_count":0,"workflows":[]}` and `{"total_count":0,"workflow_runs":[]}`. [verified-by-fetch] `actions-workflows.json`, `actions-runs.json`

`docs/CLAIM-AUDIT.md:35` says `the full test suite is green`. That sentence is a crate claim. This turn did not re-run tests, and the fetch records zero workflow runs.

---

## (a) README vs code

### Claims that match source

README:34 `It has no dependencies.` Matches empty `[dependencies]`. [verified-by-fetch]

README:38 install pin `e-process = "0.1.3"` matches `Cargo.toml:3`. `tests/readme.rs:24-31` asserts the README contains `e-process = "{CARGO_PKG_VERSION}"`. [verified-by-fetch]

README:13-15 bet cap formula:

> `EValue::guarded(eps)` replaces each factor `e` by `(1 − ε)·e + ε ≥ ε`

`src/evalue.rs:152-158` computes that mixture in log space. `tests/prereg_guard.rs:167-176` checks `(0.99 * e + 0.01)` on `{0.0, 0.25, 1.0, 1.5, 20.0, 1e6}`. [verified-by-fetch]

README:23-24 `The cap is opt-in and not default-on: EValue::product is unchanged`. `src/evalue.rs:107-116` still sums raw logs. `tests/prereg_guard.rs:150-152` asserts a zero factor still drives the plain product to `0.0` / `-inf`. [verified-by-fetch]

README:133-141 product absorbing zero, and betting factors truncated at `1 − c > 0`. `src/evalue.rs:105-106` documents the zero. `src/betting.rs:258-259` caps bets at `c/m` and `c/(1-m)`. [verified-by-fetch]

README:149-150 `DEFAULT_GUARD_EPS = 0.0089`. `src/evalue.rs:14` is that constant. Local evaluation of `−log10(0.0089)` is `2.05061`, matching the README `≈ 2.05` dex line. [verified-by-fetch] bodies; arithmetic is a local check of the written constant, not a crate run.

README:209-218 two-sided wealth is the mean of the one-sided wealths. `src/betting.rs:298-305` uses `log_sum_exp` minus `LN_2`. [verified-by-fetch]

README:230-241 aGRAPA, plug-in, and fixed bets, with regularised moments. `src/betting.rs:94-114` and `:241-259` implement those formulas, including `t.ln_1p()` for `ln(1+t)`. [verified-by-fetch]

README:270 `Each end is found by 60 steps of bisection`. `src/cs.rs:50` `BISECTION_STEPS: u32 = 60`. Outward rounding is the `lo`/`hi` return at `src/cs.rs:239` and `:255`. [verified-by-fetch]

README:554-556:

> Every fallible operation returns `Result<_, e_process::Error>`. No library path panics on bad input, and there is no `unwrap`/`expect` in library code.

Production `src/` uses `unwrap_or` (`src/betting.rs:311,317,323,347`, `src/monitor.rs:104`). Remaining `unwrap` calls in `src/` sit inside `#[cfg(test)]` modules. `src/lib.rs:41` is `#![forbid(unsafe_code)]`. [verified-by-fetch]

README:307 and README:423 quote `examples/basic.rs` and `examples/guarded.rs` as verbatim. Local containment check: both trimmed example bodies occur in the fetched README. `tests/readme.rs:5-21` asserts the same. [verified-by-fetch]

README:531-534 printed guard numbers `2.256`, `2.00 dex`, `110.8`, `0.82%`, `12` vs `12`. Local evaluation of the documented fixture (`50` factors of `10^2.26`, then `1e-50`, `eps = 0.01`, then `200` factors of `1.5`) reproduces those printed values. That check is arithmetic on the README/example formulas, not `cargo run`. [verified-by-fetch] of the quoted example and test sources.

README:640-642 type-I range `0.026–0.037` matches the §3.2 table rows `0.0260` … `0.0365`. README:633-634 CS/Wald width ratios at `n = 100…10000` from the printed table are `1.542`, `1.913`, `2.453`, inside `1.5–2.5`. Those table cells were not re-measured this turn. [verified-by-fetch] of the README text only.

README:649-652 MSRV `1.70` is declared, and the README itself says it `has only been built and tested with rustc 1.93.1 (0.1.2) and 1.99.1 (0.1.3)`. `docs/CLAIM-AUDIT.md:39-40` repeats that MSRV 1.70 is declared, not verified. [verified-by-fetch]

### README vs code mismatches

**1. §2.6 pins a martingale-identity test that never calls the crate.**

README:287:

> Expected wealth factor is 1 under `H0(m)` and ≤ 1 under `H0≤(m)` | proved (§2.4); checked exactly on a 19 × 21 grid of `m × λ` | `expected_factor_is_one_under_null_and_at_most_one_under_composite_null`

The named test rebuilds the factor in the test body:

```25:28:tests/invariants.rs
            let lambda = (c / m) * li as f64 / 20.0;
            let factor = |x: f64| 1.0 + lambda * (x - m);
            let at = |p: f64| p * factor(1.0) + (1.0 - p) * factor(0.0);
            assert!(close(at(m), 1.0, 1e-14), "m={m} lambda={lambda}");
```

It does not construct `MeanTest`, call `observe`, or call `ln_factor`. The 19 × 21 count assertion (`tests/invariants.rs:37`) can pass while `src/betting.rs` is wrong. [verified-by-fetch]

**2. §2.6 says Ville type-I was simulated for all three bets; only the Uniform test does that.**

README:291:

> Ville type-I control under peeking | theorem; simulated (≤ α + 3σ Monte Carlo slack) for Bernoulli, Uniform, non-i.i.d. martingale, composite null, all three bets | `tests/simulation.rs` `type_one_error_*`, `one_sided_*`

`tests/simulation.rs:55-66` runs Grapa, PlugIn, and Fixed on Uniform. Bernoulli (`:45-51`), non-i.i.d. (`:70-86`), and composite one-sided (`:90-97`) use `MeanTest::new`, which is Grapa only (`src/betting.rs:170-171`). [verified-by-fetch]

**3. Opening and §2.6 attribute exact fixture numbers to `tests/prereg_guard.rs`; that file asserts bounds, not those cells.**

README:17-22:

> The cost, measured by the pre-registered verdict rule in `tests/prereg_guard.rs` on the exact sequence that killed the naive process: the guarded process ends at `log10 E = 110.8` with a worst single-step drop of 2.00 dex at `ε = 0.01`, an in-distribution cost of 0.82% of final evidence, and no extra steps to threshold on the fixture stream

README:300 repeats `all four hold (2.256, 2.00 dex, 0.82%, 0%)` and pins `tests/prereg_guard.rs`.

The test asserts:

```89:90:tests/prereg_guard.rs
    assert!(min_log10 > -300.0, "(a) guarded min log10 E = {min_log10}");
    assert!(worst <= 2.05, "(b) guarded worst drop = {worst} dex");
```

plus `final_log10 > 100.0` (`:94-97`), `cost <= 0.02` (`:106`), and `inflation <= 0.25` (`:123-126`). None of `2.256`, `110.8`, `0.82%`, or `12 vs 12` is an assertion. Those cells live in the README output block (`README.md:531-534`) and in `docs/CLAIM-AUDIT.md:16`. Local arithmetic agrees with the printed cells; the named test would still pass if the printed cells drifted inside the bounds. [verified-by-fetch]

**4. Opening citation conflates paper 13 with this crate’s §3.3.**

README:8-10:

> In the run this crate's guard is tested against (paper 13, §3.3), the naive process had climbed to `log10 E ≈ 113` before the bad sample arrived.

The shipped test is a 51-factor synthetic fixture (`tests/prereg_guard.rs:33-52`). README:547-549 later says paper 13’s `0.299` / step-7 numbers `are that experiment's numbers, not this crate's`. The opening line still cites `paper 13, §3.3` for the run the crate is tested against. [verified-by-fetch]

**5. Crate docs claim CI; the fetched tree has no CI.**

README itself does not mention GitHub Actions. `AGENTS.md:5`:

> Everything here is backed by a doc-test or an example that runs in CI

`AGENTS.md:72` `examples/basic.rs` `(runs in CI; quoted verbatim in README §3.1)`. `AGENTS.md:89` the same for `examples/guarded.rs`. The fetched `main` tree has no workflow file, `actions-workflows.json` has `total_count: 0`, and `actions-runs.json` has `total_count: 0`. [verified-by-fetch]

**6. CONTRACT names a generator and a type that are not in the tree.**

`CONTRACT.md:3` `generated by scripts/generate_contract.py`. Walk files contain no `scripts/` and no `.py`. `CONTRACT.md:123` `BettingEProcess`/`ConfidenceSequence`. Public re-exports are `MeanTest` and `ConfidenceSequence` (`src/lib.rs:50-54`). [verified-by-fetch]

**7. Fetched `main` is 0.1.3; the open PR sidecar is 0.1.4.**

`Cargo.toml:3` and README:38 are 0.1.3. `pr1-Cargo.toml:3` is 0.1.4. PR #1 body says GitHub `main` did not yet have the 0.1.4 release. [verified-by-fetch] This is a tree-vs-PR mismatch, not a README-vs-`Cargo.toml` mismatch on `main`.

---

## (b) Hazard inventory

1. **Plain product still absorbs zero.** `src/evalue.rs:105-116`. One `EValue` of `0` makes every later product zero. Documented; guard is opt-in. `Monitor` will stay latched or stay silent according to the zeroed stream (`src/monitor.rs:72-80`).

2. **`Monitor` accepts any `EValue` stream.** `src/monitor.rs:72-80`. Validity is the caller’s problem. README:605-607 says it implements first-crossing for any stream. A dependent product can be fed in; `tests/simulation.rs:225-241` shows that product inflating type-I.

3. **Pinned identity test does not exercise `MeanTest`.** `tests/invariants.rs:19-37` vs README:287. See (a).1.

4. **Type-I simulation coverage is thinner than README:291.** Only Uniform crosses all three bets. Bernoulli / non-i.i.d. / composite are Grapa-only. Simulation uses `REPS = 2000` (`tests/simulation.rs:11`), not the README §3.2 `10,000` example runs.

5. **PREREG numbers are bound-checked, not pin-checked.** `tests/prereg_guard.rs:89-126`. A regression that still sits inside `> -300`, `≤ 2.05`, `≤ 2%`, `≤ 25%` would not fail the named test, while README:17-22 and README:300 publish tighter cells.

6. **No CI on the fetched `main` tree.** No `.github/workflows`. Zero workflows, zero runs. `AGENTS.md:5,72,89` still say examples run in CI. `Cargo.toml:14` excludes `.github/` even though that directory is absent.

7. **`CLAIM-AUDIT.md:35` “full test suite is green” is unverified here.** No test log in the fetch. No Actions run.

8. **MSRV 1.70 is declared, not shown.** `Cargo.toml:5`, README:650-652, `docs/CLAIM-AUDIT.md:39-40`.

9. **LICENSE body missing from the fetch.** Walk lists `LICENSE` (1088 bytes). README:725 points at it. Body not read.

10. **CONTRACT generator and `BettingEProcess`.** `CONTRACT.md:3`, `:123`. Missing script; wrong type name.

11. **GitHub `main` 0.1.3 vs PR 0.1.4.** Consumers of this fetch see 0.1.3. The open PR claims a later published tree.

12. **CS `interval()` / `update()` cost.** README:636-638 states O(t) memory and O(n²) if `update` is called every step. `src/cs.rs:84-85` stores every observation. Documented, still a runtime hazard for long streams.

13. **Constant-mean model.** README:623-627. `tests/invariants.rs:341-352` shows 40 ones then 360 zeros exclude overall mean 0.1. Misuse hazard if callers treat the CS as an unconditional interval for a drifting mean.

14. **`EValue::value()` saturates to `inf`.** `src/evalue.rs:68-71`. README:646-647 documents it. Callers who threshold on `.value()` rather than `.ln()` can mis-handle long runs. `tests/invariants.rs:70-71` asserts saturation after 10^6 steps.

15. **Library `unwrap_or(EValue::ONE)` fallbacks.** `src/betting.rs:311,317,323,347`, `src/monitor.rs:104`. If `from_ln` ever failed, wealth would silently reset to 1. Current `from_ln` rejects only NaN and `+inf` (`src/evalue.rs:55-60`); betting logs are documented finite. Residual footgun, not a demonstrated bad-input panic.

16. **Simulation slack is 3σ Monte Carlo, not a proof.** `tests/common/mod.rs:66-68`. README:291 labels the tests as simulated with that slack. Theorem status remains a README proof sketch (`README.md:161-173`), not a machine-checked proof.

17. **Neighbour search and `seqe-guard` 0.1.2 cap claim are not in this tree.** README:77-90, README:24-25. Not re-checked this turn (no network). Treat as `[unverified]`.

18. **Paper 13 external numbers.** README:544-549. Attributed as not this crate’s. Not re-checked.

---

## (c) Test inventory and assertions

`cargo test` was not re-run. Inventory is from the fetched `.rs` bodies. Count: 6 unit tests in `src/`, 18 in `tests/invariants.rs`, 11 in `tests/simulation.rs`, 5 in `tests/prereg_guard.rs`, 3 in `tests/readme.rs`. `tests/common/mod.rs` is helpers only. Examples contain runtime `assert!`s, not `#[test]`.

### `src/` unit tests

| Test | File:line | Assertions |
|---|---|---|
| `construction_rejects_bad_values` | `src/evalue.rs:295-303` | `new` rejects `-1e-300`, NaN, `+inf`; `from_ln` rejects NaN, `+inf`; `new(0)` stores `-inf`; `from_ln(1e6).value()` is `+inf` |
| `log_sum_exp_handles_extremes` | `src/evalue.rs:306-316` | empty and two `-inf` → `-inf`; two `1000` → `1000+ln 2` within `1e-12`; `-inf` with `3` → `3` |
| `empty_sequence_is_unit` | `src/cs.rs:267-271` | empty CS interval is `UNIT`; `is_empty` |
| `interval_agrees_with_excludes` | `src/cs.rs:274-292` | after 400 steps, 1001-grid: excluded `m` not strictly inside interval; kept `m` contained |
| `moments_are_regularised_and_positive` | `src/betting.rs:360-369` | start mean `0.5`, var `0.25`; after 1000 ones, var `> 0`, mean in `(0.99, 1)` |
| `bets_respect_truncation` | `src/betting.rs:372-384` | five null means × three bets × 50 steps: `λ+ ∈ [0, 0.5/m]`, `λ- ∈ [0, 0.5/(1-m)]` with `1e-12` slack |

### `tests/invariants.rs`

| Test | Line | Assertions |
|---|---|---|
| `expected_factor_is_one_under_null_and_at_most_one_under_composite_null` | 19 | local formula only: `at(m)≈1` at `1e-14`; `at(p)≤1+1e-14` for `p≤m`; factors `≥ 1-c`; `cases == 19*21`. Does not call `MeanTest`. |
| `hand_checkable_fixed_bet` | 43 | wealth `1.6875`, max `2.25`, not reject at `0.05`, anytime p `1/2.25` |
| `fixed_bet_is_truncated_to_c_over_m` | 54 | `Fixed(5)` at `m=0.8` truncates to `0.5/0.8` and `0.5/0.2` |
| `million_step_run_stays_finite_in_log_space` | 64 | `ln` finite and `> 1e5`; `.value()` is `+inf`; rejects at `1e-300`; 1e6 steps |
| `wealth_never_drops_more_than_one_minus_c_per_step` | 77 | `c ∈ {0.1,0.5,0.9}` × 3 bets × Greater/Less × 2000 steps: drop `≥ ln(1-c) - 1e-12`, `ln` finite |
| `two_sided_is_mean_of_one_sided_wealths` | 103 | 300 steps: mean of one-sided logs matches two-sided within `1e-12` |
| `anytime_p_value_is_non_increasing` | 113 | 500 steps: p non-increasing and in `[0,1]` |
| `cs_wealths_are_monotone_in_m` | 135 | 3 data sets × 1001 grid: `K+` non-increasing, `K-` non-decreasing, both finite, slack `1e-9` |
| `cs_interval_is_inside_unit_and_covers_balanced_sequences` | 159 | balanced 0/1 sequences for `p ∈ {0,0.1,0.5,0.9,1}`: interval in `[0,1]` and contains `p` |
| `cs_excludes_out_of_range_candidates` | 178 | excludes `-0.1`, `1.1`, NaN |
| `interval_helpers` | 184 | empty intersection width 0; width `0.4`; `UNIT ∩ a = a` |
| `product_and_mean_algebra` | 202 | product `4*0.25=1`; empty product `ONE`; zero factor → 0; means `2.125` and `4/3`; empty mean `NoEValues`; weighted mean; huge logs stay finite |
| `product_of_dependent_e_values_exact_counterexample` | 224 | `E[E]=1`, `E[E·E]=2`, mean of two copies `=1` |
| `rejection_and_p_value_conventions` | 240 | threshold `20`; `20` rejects at `0.05`; `19.999` does not; p-values; order vs `ONE` |
| `monitor_latches_first_crossing` | 251 | reject latches at look 3; 5 looks; max e-value `50` |
| `invalid_inputs_return_errors_not_panics` | 268 | observation / alpha / null mean / `c` / plug-in alpha / fixed bet / weight errors; zero weights → `ZeroTotalWeight`; display contains `'2'`. Does not cover `GuardEpsOutOfRange` (that sits in `prereg_guard.rs:182-185`). |
| `observe_all_is_atomic_on_error` | 332 | bad batch leaves e-value and step count unchanged |
| `sorted_data_violates_model_and_cs_excludes_overall_mean` | 342 | 40 ones then 360 zeros: interval excludes `0.1`; ends within `0.005` of `0.30` and `0.39` |

### `tests/simulation.rs`

Helpers: `REPS=2000`, `N=1000`, `ALPHA=0.05`. Slack is `3 sqrt(p(1-p)/reps)` (`tests/common/mod.rs:66-68`). Each peeking helper also asserts `Monitor` rejection agrees with `MeanTest::has_crossed` (`tests/simulation.rs:33-35`).

| Test | Line | Assertions |
|---|---|---|
| `type_one_error_under_peeking_bernoulli_null` | 45 | Grapa, Bernoulli(0.5): rate `≤ α + slack` |
| `type_one_error_under_peeking_uniform_null_every_bet` | 55 | Uniform; Grapa, PlugIn, Fixed(0.3): each rate `≤ α + slack` |
| `type_one_error_under_peeking_non_iid_martingale_null` | 70 | Grapa, conditional mean 0.3: rate `≤ α + slack` |
| `one_sided_test_controls_composite_null` | 90 | Greater, Bernoulli(0.4) vs null 0.5: rate `≤ α + slack` |
| `naive_peeking_inflates_type_one_error` | 101 | peeked z-test rate `> 4α` |
| `power_under_alternative` | 117 | 500 runs, Bernoulli(0.6), horizon 1000: power `≥ 0.95` |
| `confidence_sequence_time_uniform_coverage` | 135 | α=0.1, 300 reps, n=300, Bernoulli(0.3): miscoverage `≤ α + slack` |
| `confidence_sequence_shrinks_and_running_intersection_nests` | 161 | 2000 updates nest; width at 2000 `<` half width at 100; running contains 0.7 |
| `mean_of_dependent_e_processes_stays_valid` | 179 | mean of Grapa and PlugIn on the same stream: rate `≤ α + slack` |
| `product_of_independent_e_processes_stays_valid` | 207 | product on independent Bernoulli(0.5) and (0.2): rate `≤ α + slack` |
| `product_of_dependent_e_processes_is_invalid` | 226 | square of one process: rate `> α + slack` |

These tests do not pin the README §3.2 cells `0.0303`, `0.5311`, `0.5095`, CS widths, or composition rates `0.0310` / `0.0372` / `0.1343`. Those cells are example output (`examples/proving_ground.rs`), labelled measured in README:298.

### `tests/prereg_guard.rs`

| Test | Line | Assertions |
|---|---|---|
| `naive_fixture_climbs_to_113_then_crashes_to_exactly_zero` | 72 | f32 climb within `0.5` of `113`; product `== 0.0`; `1e-50f64 as f32 == 0` |
| `prereg_verdict_rule_paper13_eps` | 82 | min log10 `> -300`; worst drop `≤ 2.05`; final log10 `> 100`; cost `≤ 0.02`; steps inflation `≤ 0.25` |
| `suggested_default_eps_survives_the_fixture` | 130 | `DEFAULT_GUARD_EPS == 0.0089`; bound within `0.001` of `2.05`; min `> -300`; worst drop `≤ 2.06` |
| `guarded_zero_factor_is_exactly_eps_and_product_is_unchanged` | 147 | plain product of `100` and `0` is 0 / `-inf`; guarded zero is `0.01`; guarded product `> 0` and finite ln |
| `guarded_matches_the_mixture_formula_and_validates_eps` | 168 | formula on six e values; bad eps rejected; `from_ln(1000).guarded(0.01)` finite and `ln > 999` |

### `tests/readme.rs`

| Test | Line | Assertions |
|---|---|---|
| `readme_quotes_basic_example_verbatim` | 5 | README contains trimmed `examples/basic.rs` |
| `readme_quotes_guarded_example_verbatim` | 15 | README contains trimmed `examples/guarded.rs` |
| `readme_install_snippet_matches_manifest_version` | 25 | README contains `e-process = "{CARGO_PKG_VERSION}"` |

### Example asserts (not `#[test]`)

`examples/basic.rs:9` wealth within `1e-12` of `1.6875`. `:34` monitor rejected. `examples/contract_example.rs:10-11` e-value `> 1` and running CS contains `0.8`. `examples/guarded.rs` prints the fixture; it does not assert the printed cells. `examples/proving_ground.rs` prints tables; it does not assert them.

Doctests: `src/lib.rs:56-59` includes README.md. Library doctests in `src/lib.rs:24-37`, `src/monitor.rs:33-40`, `src/evalue.rs:143-150` and `:178-192`, `src/betting.rs:138-146`.

No test re-measures §3.2. No test pins `2.256` / `110.8` / `0.82%`. No test runs MSRV 1.70. No CI log is in the fetch.

---

## (d) Honesty grade: **B**

The fetched `main` crate is a std, zero-dependency betting e-process library at **0.1.3**. README theory, API tables, bet-cap construction, opt-in guard, product-vs-mean dependence rules, and §5 limitations largely match the `.rs` bodies. The README labels §3.2 figures as measured example output, labels MSRV as declared, and separates paper 13’s run from the crate fixture later in §3.3. Guard arithmetic on the documented fixture matches the printed `2.256` / `2.00` / `110.8` / `0.82%` / `12` cells.

Grade is **B**, not A, because load-bearing README pins overstate the tests: the 19 × 21 identity test never calls `MeanTest`; type-I simulation is not crossed with all three bets; `tests/prereg_guard.rs` does not assert the exact cells README:17-22 and README:300 attribute to it; the opening cites `paper 13, §3.3` for the run the crate is tested against. Crate docs claim CI while the fetched tree has no Actions files and the Actions listings are empty. `main` is 0.1.3 while the open PR sidecar is 0.1.4.

Grade is not C: the betting, CS, monitor, product/mean, and guard implementations are present; the README does not claim a machine-checked Ville proof; limitations and the opt-in zero-product hole are stated in the same document as the headline.

**Strongest mismatch:** README:287 pins `expected_factor_is_one_under_null_and_at_most_one_under_composite_null` as the exact 19 × 21 check of the crate’s martingale identity, but `tests/invariants.rs:25-28` recomputes `1 + λ(x − m)` inside the test and never calls library code.

---

## Source paths read

Required bodies, all read:

- `README.md`
- `Cargo.toml`
- `src/lib.rs`
- `src/betting.rs`
- `src/cs.rs`
- `src/error.rs`
- `src/evalue.rs`
- `src/monitor.rs`
- `tests/common/mod.rs`
- `tests/invariants.rs`
- `tests/prereg_guard.rs`
- `tests/readme.rs`
- `tests/simulation.rs`
- `examples/basic.rs`
- `examples/contract_example.rs`
- `examples/guarded.rs`
- `examples/proving_ground.rs`

`.py` files: none in the fetched tree.

Additional bodies read:

- `AGENTS.md`
- `CONTRACT.md`
- `docs/PREREG.md`
- `docs/CLAIM-AUDIT.md`
- `walk.json`
- `git-tree-recursive.json`
- `fetch-manifest.json`
- `contents-walk/_root.json`
- `actions-workflows.json`
- `actions-runs.json`
- `head.json`
- `meta.json`
- `open-prs.json`
- `pr-1.json`
- `pr1-Cargo.toml`

Not read: `LICENSE` body and `.gitignore` body (listed in the walk, absent from this fetch directory).
