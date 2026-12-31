# Estate audit: SuperInstance/lau-stochastic-processes

- Access date: 2026-12-30
- Repo: https://github.com/SuperInstance/lau-stochastic-processes
- Default branch: `master` [verified-by-fetch]
- HEAD: `590d94067af349ed62bd182cb7a72caebb3cb973` (`docs: textbook README, invariant tests, claim corrections (0.1.1)`, 2026-12-27T16:18:42Z) [verified-by-fetch]
- Crate: `lau-stochastic-processes` 0.1.1, edition 2021, MIT [verified-by-fetch]
- Method: already-fetched bodies under `sources/audit/src/lau-stochastic-processes/`. No network. No clone. No git.
- `.py` files in the fetched tree: none
- This pass did **not** re-run `cargo test` or `cargo clippy`. CI job logs already on disk are quoted as fetched records.

One-lens evidence, not a final conclusion. `[verified-by-fetch]` marks bodies actually read on this pass.

## Source paths read

Fetched and read in full [verified-by-fetch]:

- `README.md` (131 lines)
- `Cargo.toml` (18 lines)
- `src/lib.rs` (23)
- `src/random_walk.rs` (220)
- `src/brownian.rs` (227)
- `src/poisson.rs` (247)
- `src/markov_chain.rs` (285)
- `src/martingale.rs` (201)
- `src/ornstein_uhlenbeck.rs` (200)
- `src/ito.rs` (279)
- `src/agent.rs` (412)
- `tests/textbook_invariants.rs` (34)

Also read for packaging and CI context [verified-by-fetch]: `AGENT.md`, `memory/JOURNAL.md`, `.github/workflows/ci.yml`, `Cargo.lock` (`rand_distr` 0.4.3), `fetch-manifest.json`, `meta.json`, `head.json`, `ci-jobs.json`, `ci-job-logs.txt`. Local `rand_distr` 0.4.3 `Exp::new` source was read only to interpret `jump_intensity = 0.0`.

`.rs` files: **10**. `.py` files: **none**.

## (a) README vs code, verbatim quotes

The 0.1.1 README labels simulators versus closed forms and records several earlier formula bugs. Several remaining API sentences still over-claim what the code checks.

### Strongest mismatches

**1. Martingale check is an approximate single-path mean, not the martingale property.**

README.md:59-61  
`` `ito`: left-point Riemann approximation of ∫f dW and an isometry check `E[I²] = E∫f²dt` estimated by simulation — a numerical check, not a proof. `martingale` verifies martingale properties on supplied paths similarly. ``

Code comment and checker:

```16:24:src/martingale.rs
    /// Check if the process is approximately a martingale by testing that
    /// the average increment is close to zero.
    pub fn is_martingale(&self, tolerance: f64) -> bool {
        if self.values.len() < 2 {
            return true;
        }
        let increments: Vec<f64> = self.values.windows(2).map(|w| w[1] - w[0]).collect();
        let mean = increments.iter().sum::<f64>() / increments.len() as f64;
        mean.abs() < tolerance
    }
```

The struct comment states the textbook condition `E[X_{n+1} | F_n] = X_n` and then says the code checks “conditional increments” (`src/martingale.rs:3-5`). The implementation averages unconditional successive differences on one path. Length `< 2` returns `true` (`src/martingale.rs:19-20`). A path with mean increment near 0 can pass without any conditional-expectation check. [verified-by-fetch]

The unit test is approximate and loose:

```114:128:src/martingale.rs
    fn test_symmetric_walk_is_martingale() {
        // Symmetric random walk is a martingale
        let mut rng = StdRng::seed_from_u64(42);
        let mut values = vec![0.0];
        let mut pos = 0.0;
        for _ in 0..10000 {
            ...
        }
        let verifier = MartingaleVerifier::new(values);
        assert!(verifier.is_martingale(1.0));
    }
```

Tolerance `1.0` on a 10000-step ±1 walk only requires the average increment to lie in `(-1, 1)`. After 10000 steps the mean increment equals `S_N / N`, so this is `|S_N| < 10000`. The transform test uses tolerance `5.0` (`src/martingale.rs:193`). Optional stopping uses tolerance `1.0` against barriers ±10 (`src/martingale.rs:159-163`). README.md:61’s “similarly” points at a numerical check; the function name and “verifies martingale properties” still overstate the predicate. [verified-by-fetch]

**2. 2D walk is a random-direction step, not a simple symmetric walk.**

README.md:56-57  
`` **Random walks** (`random_walk`): simple symmetric 1D/2D, optional barriers; expected hitting time for ±b from 0 is b² steps. ``

1D code is a ±`step_size` walk (`src/random_walk.rs:33-39`). 2D code is:

```122:127:src/random_walk.rs
    pub fn step(&mut self, rng: &mut impl Rng) -> (f64, f64) {
        let direction: f64 = rng.gen_range(0.0..2.0 * std::f64::consts::PI);
        self.x += self.step_size * direction.cos();
        self.y += self.step_size * direction.sin();
        self.history.push((self.x, self.y));
        (self.x, self.y)
    }
```

Barriers exist only on `RandomWalk1D` (`src/random_walk.rs:10-11`, `src/random_walk.rs:40-49`). `expected_hitting_time` is the closed form `(barrier/step_size)²` (`src/random_walk.rs:63-66`). `estimate_hitting_time` stops only when `pos >= target` (`src/random_walk.rs:88`), a one-sided hit, and averages over successful trials only (`src/random_walk.rs:95-99`). The estimator test accepts any average in `(5, 2000)` for a barrier-5 walk whose two-sided formula is 25 (`src/random_walk.rs:194-199`). [verified-by-fetch]

**3. Panic / Result disclosure is incomplete.**

README.md:86-87  
`Panics: indexing on out-of-range Markov states. No \`Result\` except \`stationary_distribution -> Option\` (None only for the empty chain).`

Code: `MarkovChain::step` indexes `self.transition_matrix[self.current_state]` with no range check (`src/markov_chain.rs:37`). `stationary_distribution_matrix` also returns `Option` and just calls `stationary_distribution` (`src/markov_chain.rs:94-96`). `PoissonProcess::new` panics unless `rate > 0.0` (`src/poisson.rs:16`). Many simulators `unwrap` `Normal`/`Exp` constructors. `verify_optional_stopping` divides by `stopped_values.len()` with no empty check (`src/martingale.rs:34`). README.md:86 names only Markov indexing. [verified-by-fetch]

**4. `nalgebra` is listed and unused.**

README.md:131  
`MIT. Dependencies: \`nalgebra\`, \`rand\`, \`rand_distr\`, \`serde\`.`

`Cargo.toml:16` is `nalgebra = "0.33"`. The only `.rs` mention is a comment on `stationary_distribution_matrix` (`src/markov_chain.rs:92`), which does not use nalgebra. Fetched CI clippy log: `unused dependency nalgebra` at `Cargo.toml:16`. [verified-by-fetch]

**5. Doob decomposition is a running-mean rewrite, not conditional expectation.**

Not named in the README body, but the module is advertised as martingale checks. Code comment:

```39:40:src/martingale.rs
/// Doob's decomposition: any adapted process X can be decomposed as X = M + A,
/// where M is a martingale and A is a predictable process.
```

Implementation uses a running mean of past values (`src/martingale.rs:64-73`). The test only checks `M + A = X` on the deterministic path `1,2,3,4,5` (`src/martingale.rs:168-178`). It does not call `verify_martingale_property`. [verified-by-fetch]

### Claims that match the fetched code

**Simulators vs closed forms.** README.md:3-8. Closed forms are pure functions (`hitting_time_cdf`, `exact_mean`, `stationary_variance`, `expected_count`). Path methods take `&mut impl Rng`. [verified-by-fetch]

**Hitting CDF uses `|a|`.** README.md:23-24 and README.md:41-42. Code:

```79:85:src/brownian.rs
    pub fn hitting_time_cdf(t: f64, a: f64) -> f64 {
        if t <= 0.0 {
            return 0.0;
        }
        let z = a.abs() / t.sqrt();
        2.0 * (1.0 - phi(z))
    }
```

`tests/textbook_invariants.rs:6-9` checks the CDF stays in `[0,1]` for negative and positive levels. The README worked example also asserts `hitting_time_cdf(1.0, -1.0) == hitting_time_cdf(1.0, 1.0)` (`README.md:77`). Fetched CI doctest `src/lib.rs - (line 68)` passed. [verified-by-fetch]

**Expected hitting time with drift.** README.md:43-44. Code returns `0` at `a = 0`, `a/μ` when signs agree, else `∞` (`src/brownian.rs:89-97`). Integration test checks `(-2, -1) -> 2` and `(2, -1) -> ∞` (`tests/textbook_invariants.rs:10-16`). [verified-by-fetch]

**OU corrections.** README.md:24-26 and README.md:47-51. `exact_variance` returns `σ² t` at `θ = 0` (`src/ornstein_uhlenbeck.rs:58-62`). `stationary_variance` returns `∞` for `θ <= 0` (`src/ornstein_uhlenbeck.rs:77-81`). `tests/textbook_invariants.rs:20-25` asserts those two facts. Exact mean matches `μ + (x0-μ)e^{-θt}` (`src/ornstein_uhlenbeck.rs:53-55`). Simulation itself is Euler–Maruyama (`src/ornstein_uhlenbeck.rs:33-42`), which README.md:20-21 already excludes from strong-convergence claims. [verified-by-fetch]

**Markov power iteration caveats.** README.md:31-36. Uniform start, 10_000 steps, tol `1e-12`, returns the last iterate with no convergence flag (`src/markov_chain.rs:63-89`). Validity is checkable, not enforced (`src/markov_chain.rs:13-18`, `src/markov_chain.rs:22-32`). `estimate_mixing_time` always starts at state 0 (`src/markov_chain.rs:152`). `n_step_probability` is vector-matrix iteration (`src/markov_chain.rs:171-186`). Hitting iteration matches the README description (`src/markov_chain.rs:100-131`). [verified-by-fetch]

**GBM exact lognormal step.** README.md:45. Code: `s *= ((μ - σ²/2) dt + σ dW).exp()` (`src/brownian.rs:113`). Test only checks positivity (`src/brownian.rs:208`). [verified-by-fetch]

**Abramowitz–Stegun erf.** README.md:44-45 and README.md:94. `erf` is the 7.1.26 polynomial (`src/brownian.rs:126-136`). [verified-by-fetch]

**Itô left-point sum and Monte Carlo isometry.** README.md:58-60. `approximate` evaluates `f(t)` then adds `f_val * dw` (`src/ito.rs:44-47`). `verify_ito_isometry` returns empirical mean square and a left Riemann `∫ f² dt` (`src/ito.rs:58-80`). Test allows 15% relative error (`src/ito.rs:213`). [verified-by-fetch]

**Prelude and modules.** README.md:82-83. `src/lib.rs:5-22` declares the eight modules and a prelude that re-exports them. [verified-by-fetch]

**Version pin.** README.md:12 `lau-stochastic-processes = "0.1.1"`. `Cargo.toml:3` is `version = "0.1.1"`. [verified-by-fetch]

**Agent toy.** README.md:95. `Agent::simulate` is a jump-diffusion Euler step (`src/agent.rs:78-133`). Population simulate drops jumps (`src/agent.rs:242`). README already calls the layer a behavioural toy. [verified-by-fetch]

### Other code/README mismatches worth recording

- `BrownianMotion::reflection_probability` comment states the reflection principle (`src/brownian.rs:70-71`) and then returns `1 - Φ(a/√t)`, the one-sided tail, without the factor 2 and without `|a|` (`src/brownian.rs:72-75`). The unit test only checks `0 < p < 1` (`src/brownian.rs:187-188`). README hitting-CDF text uses the factor 2; this helper is a separate function.
- README.md:54 `counts are Poisson with mean λt in distribution.` Homogeneous simulation uses exponential inter-arrivals (`src/poisson.rs:34-44`). The rate test allows 10% relative error after `T=100` (`src/poisson.rs:169-173`). Non-homogeneous thinning never checks `λ(t) ≤ max_rate` (`src/poisson.rs:98`). Compound Poisson `simulate_until` does not require `rate > 0` (`src/poisson.rs:118-123`).
- `half_life` is `ln2/θ` with no `θ > 0` guard (`src/ornstein_uhlenbeck.rs:85-87`).
- `verify_mean_reversion` uses `thread_rng` (`src/ornstein_uhlenbeck.rs:100`), so that helper is not seedable, unlike README.md:84-85 “seedable by the caller”.
- `Agent::simulate` builds `Exp::new(self.jump_intensity)` even when intensity is 0 (`src/agent.rs:89`). In `rand_distr` 0.4.3, `Exp::new(0.0)` succeeds and samples infinity; the later branch sets `next_jump_time = ∞` when intensity is not positive (`src/agent.rs:93-97`), so the zero-jump tests can still pass.
- CI on this HEAD: `cargo test` 56 lib + 3 integration + 1 doctest passed; clippy `-D warnings` succeeded (`ci-jobs.json`, `ci-job-logs.txt`). [verified-by-fetch]

## (b) Hazard inventory

No `sorry`, `TODO`, `FIXME`, `panic!`, `unimplemented!`, or `todo!` in fetched `.rs` files. [verified-by-fetch]

### `unwrap` in library code

| Location | Source line |
|---|---|
| `src/brownian.rs:24` | `let normal = Normal::new(0.0, 1.0).unwrap();` |
| `src/brownian.rs:26` | `let new_val = self.path.last().unwrap() + dw;` |
| `src/brownian.rs:27` | `let new_time = self.times.last().unwrap() + self.dt;` |
| `src/brownian.rs:49` | `let normal = Normal::new(0.0, 1.0).unwrap();` |
| `src/brownian.rs:57` | `let _w_t = *bm.last().unwrap();` |
| `src/brownian.rs:108` | `let normal = Normal::new(0.0, 1.0).unwrap();` |
| `src/poisson.rs:26` | `let exp = Exp::new(self.rate).unwrap();` |
| `src/poisson.rs:35` | `let exp = Exp::new(self.rate).unwrap();` |
| `src/poisson.rs:87` | `let exp = Exp::new(self.max_rate).unwrap();` |
| `src/poisson.rs:128` | `let exp = Exp::new(self.rate).unwrap();` |
| `src/poisson.rs:129` | `let normal = rand_distr::Normal::new(self.jump_mean, self.jump_std).unwrap();` |
| `src/ornstein_uhlenbeck.rs:34` | `let normal = Normal::new(0.0, 1.0).unwrap();` |
| `src/ornstein_uhlenbeck.rs:35` | `let x = *self.path.last().unwrap();` |
| `src/ornstein_uhlenbeck.rs:39` | `let new_t = self.times.last().unwrap() + self.dt;` |
| `src/ito.rs:37` | `let normal = Normal::new(0.0, 1.0).unwrap();` |
| `src/ito.rs:76` | `let final_val = *result.integral_values.last().unwrap();` |
| `src/ito.rs:114` | `let normal = Normal::new(0.0, 1.0).unwrap();` |
| `src/ito.rs:159` | `let normal = Normal::new(0.0, 1.0).unwrap();` |
| `src/agent.rs:87` | `let normal = rand_distr::Normal::new(0.0, 1.0).unwrap();` |
| `src/agent.rs:88` | `let jump_normal = rand_distr::Normal::new(self.jump_mean, self.jump_volatility).unwrap();` |
| `src/agent.rs:89` | `let exp = rand_distr::Exp::new(self.jump_intensity).unwrap();` |
| `src/agent.rs:141-144` | `history.first/last().unwrap()` in `empirical_drift` after a length check |
| `src/agent.rs:211` | `let normal = rand_distr::Normal::new(0.0, 1.0).unwrap();` |

`Normal::new(0.0, 1.0)` is valid. `Exp::new` fails for negative or NaN rate. `CompoundPoisson` and non-homogeneous constructors do not assert a positive rate, so a negative rate panics at `unwrap`. `Agent::simulate` panics if `jump_intensity < 0` or if `jump_volatility` is non-finite.

### Panicking asserts and unchecked indexing

| Location | Source line |
|---|---|
| `src/poisson.rs:16` | `assert!(rate > 0.0, "Rate must be positive");` |
| `src/markov_chain.rs:37` | `let row = &self.transition_matrix[self.current_state];` |
| `src/markov_chain.rs:75` | `self.transition_matrix[i][j]` with no square-shape check |
| `src/markov_chain.rs:104` | `probs[target] = 1.0` with no bounds check |
| `src/markov_chain.rs:131` | `probs[source]` with no bounds check |
| `src/markov_chain.rs:186` | `probs[to]` with no bounds check |
| `src/martingale.rs:34` | divide by `stopped_values.len()` |
| `src/agent.rs:256` | `self.agents[0].history.len()` after empty check; unequal history lengths can skip or, if a later agent is longer, still only average the first length |

`is_martingale` on an empty slice returns `true` rather than panicking (`src/martingale.rs:19-20`).

## (c) Test inventory and assertions

**Count: 59 `#[test]`** (56 in `src/`, 3 in `tests/textbook_invariants.rs`). Plus 1 README doctest recorded by CI. README.md does not print a test count. Fetched CI: 56 + 3 + 1 passed. [verified-by-fetch]

WEAK = assertion can pass without checking the named property, or the bound is too loose.

### `src/random_walk.rs` (7)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 150 | `test_symmetric_walk_zero_mean` | after 10000 steps, `\|position\| < 200` | WEAK |
| 163 | `test_biased_walk_drifts` | `p=0.7`, final position `> 500` | |
| 176 | `test_barriers_clamp` | all history in `[-5, 5]` | |
| 184 | `test_expected_hitting_time_symmetric` | formula returns 100 for barrier 10, step 1 | |
| 193 | `test_estimate_hitting_time` | one-sided estimate in `(5, 2000)` | WEAK |
| 204 | `test_walk_2d_stays_reasonable` | distance after 1000 steps `< 100` | WEAK |
| 214 | `test_walk_history_length` | history length 101 | |

### `src/brownian.rs` (8)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 145 | `test_brownian_motion_starts_at_zero` | `path[0] == 0` | |
| 151 | `test_brownian_motion_scaling` | 2000 trials, `t=10`: `\|mean\|<0.5`, variance within 30% of 10 | WEAK |
| 177 | `test_brownian_bridge_ends_at_target` | start 0, end 5 within `1e-10` | |
| 185 | `test_reflection_probability` | `0 < p < 1` at `t=1,a=1` | WEAK |
| 192 | `test_hitting_time_cdf_increasing` | CDF at `t=2` > CDF at `t=1` for level 1 | WEAK |
| 199 | `test_hitting_time_drift` | `E[T]=10/2=5` | |
| 205 | `test_gbm_positive` | all GBM samples `> 0` | |
| 212 | `test_bm_increments_independent` | increment second-moment within 20% of `dt`; independence not tested | WEAK |

No unit test asserts `hitting_time_cdf(1,1) ≈ 0.3173`. That check lives in the README doctest (`README.md:76`).

### `src/poisson.rs` (8)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 163 | `test_poisson_rate` | count within 10% of 500 | WEAK |
| 178 | `test_poisson_expected_count` | `3*10=30` | |
| 184 | `test_poisson_inter_arrival_exponential` | mean interval within 0.05 of 0.5 | |
| 200 | `test_non_homogeneous_poisson` | some events, fewer than `10*100+500` | WEAK |
| 211 | `test_compound_poisson_expected_value` | closed form `1000`, path unused | WEAK |
| 220 | `test_compound_poisson_cumulative` | event times increase | WEAK |
| 231 | `test_compound_poisson_variance` | closed form 650 | |
| 239 | `test_poisson_events_ordered` | event times increase | |

### `src/markov_chain.rs` (9)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 200 | `test_valid_transition_matrix` | two-state chain valid | |
| 206 | `test_invalid_transition_matrix` | row sum 0.8 rejected | |
| 212 | `test_stationary_distribution` | `π ≈ (4/7, 3/7)` within 0.01 | |
| 221 | `test_stationary_distribution_sums_to_one` | sum ≈ 1 within `1e-10` | |
| 229 | `test_hitting_probability` | `h(0,1) ≈ 1` within 0.01 | |
| 237 | `test_hitting_same_state` | `h(0,0)=1` | |
| 243 | `test_n_step_probability_converges_to_stationary` | `P^100(0,0)` within 0.01 of `π[0]` | |
| 256 | `test_simulation_history` | history length 101 | |
| 264 | `test_empirical_distribution_converges` | frequency of state 0 within 0.05 of `π[0]` | |

No periodic-chain or reducible-chain test, despite README.md:33-36.

### `src/ornstein_uhlenbeck.rs` (7)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 118 | `test_ou_mean_reversion` | 2000 unseeded trials, mean within 1 of 10 | WEAK |
| 129 | `test_ou_exact_mean` | mean 0 at `t=0`; within `1e-6` of 5 at `t=100` | |
| 138 | `test_ou_exact_variance` | variance 0 at `t=0`; within `1e-4` of 2 at `t=100` | |
| 147 | `test_ou_stationary_variance` | `σ=1, θ=2` gives 0.25 | |
| 153 | `test_ou_half_life` | `ln2 / 2` | |
| 160 | `test_ou_autocorrelation` | `ρ(0)=1`, `ρ(1)∈(0,1)` | WEAK |
| 168 | `test_ou_simulation_variance` | mean within 0.2 of 5; variance within 30% of 0.25 | WEAK |

### `src/ito.rs` (5)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 191 | `test_ito_integral_zero_mean` | 1000 trials, `\|mean\|<0.3` | WEAK |
| 208 | `test_ito_isometry` | relative error `< 0.15` | WEAK |
| 223 | `test_ito_lemma_w_squared` | one path, relative error `< 0.05` | |
| 251 | `test_ito_lemma_verification` | RMS error `< 0.5` over 500 seeded trials | WEAK |
| 258 | `test_ito_lemma_exp_w` | one path, relative error `< 0.05` | |

### `src/martingale.rs` (6)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 114 | `test_symmetric_walk_is_martingale` | 10000-step walk, `is_martingale(1.0)` | WEAK / approximate |
| 132 | `test_non_martingale_detected` | path `0, 0.1, …, 9.9` fails tol `0.01` | |
| 140 | `test_optional_stopping_theorem` | 5000 walks stopped at ±10, mean within 1.0 of 0 | WEAK / approximate |
| 167 | `test_doob_decomposition` | `M+A=X` within `1e-10` on `1..5` | WEAK |
| 182 | `test_martingale_transform` | `S_n²-n` passes `is_martingale(5.0)` | WEAK / approximate |
| 197 | `test_empty_martingale` | empty path is declared a martingale at tol `0.001` | WEAK |

**Martingale test is approximate: yes.** `is_martingale` is a single-path mean-increment threshold (`src/martingale.rs:16-24`). The named martingale test uses tolerance `1.0` (`src/martingale.rs:128`). Optional stopping and the quadratic transform tests are likewise Monte Carlo thresholds, not identities.

### `src/agent.rs` (6)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 279 | `test_agent_mean_reversion` | start 10, final `\|sentiment\|<3` | WEAK |
| 295 | `test_agent_drift` | drift 2, 10 time units, final `> 10` | WEAK |
| 315 | `test_agent_population_correlation` | first two agents, corr `> 0.3` | WEAK |
| 355 | `test_agent_empirical_volatility` | increment std within 30% of `σ√dt` | WEAK |
| 375 | `test_agent_mean_reverting_detection` | final `\|sentiment\|<2`; does **not** call `is_mean_reverting` | WEAK |
| 393 | `test_agent_jumps` | more than 10 steps with `\|jump\|>0.01` | WEAK |

### `tests/textbook_invariants.rs` (3)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 5 | `hitting_cdf_is_a_probability` | CDF in `[0,1]` for five levels; two drift hitting times exact | |
| 20 | `ou_degenerate_theta` | `θ=0` variance `σ²t`; stationary variance `∞` for `θ=0` and `θ=-1` | |
| 28 | `markov_stationary_and_hitting` | `π=(5/6,1/6)` within `1e-9`; hitting ≈ 1; `P^0(0,0)=1` | |

## (d) Honesty grade

**Grade: B**

Reason: the 0.1.1 README separates samples from closed forms, discloses Markov non-convergence, missing Monte Carlo error bars, erf error, and the agent toy, and the advertised hitting/OU corrections are in the fetched code and in `tests/textbook_invariants.rs`. The remaining over-claims are material but narrower: `is_martingale` is an approximate single-path mean-increment test, the named martingale unit test uses tolerance `1.0`, the 2D walk is not simple symmetric, panic/Result disclosure is incomplete, and `nalgebra` is unused. Those keep the grade below A.

What the code actually is: a seedable `f64` process sampler plus a handful of closed forms, with Monte Carlo tests at loose tolerances and a martingale helper that does not check conditional expectation. [verified-by-fetch]
