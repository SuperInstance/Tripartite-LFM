# Estate audit: SuperInstance/lau-tensor-analysis

- Access date: 2026-12-30
- Repo: https://github.com/SuperInstance/lau-tensor-analysis
- Default branch: `master` [verified-by-fetch]
- HEAD: `67f44b5383f4041efc609faacb1557228a1bf066` (`chore: crates.io metadata + proving-ground note`, 2026-12-28T09:18:47Z) [verified-by-fetch]
- Crate: `lau-tensor-analysis` 0.1.0, edition 2021, MIT [verified-by-fetch]
- Method: already-fetched bodies under `sources/audit/src/lau-tensor-analysis/`. No network. No clone. No git.
- `.py` files in the fetched tree: none
- This pass did **not** re-run `cargo test` or `cargo clippy`. CI job logs already on disk are quoted as fetched records.

One-lens evidence, not a final conclusion. `[verified-by-fetch]` marks bodies actually read on this pass.

## Source paths read

Fetched and read in full [verified-by-fetch]:

- `README.md` (315 lines)
- `Cargo.toml` (19 lines)
- `src/lib.rs` (24)
- `src/tensor.rs` (399)
- `src/metric.rs` (275)
- `src/christoffel.rs` (178)
- `src/covariant.rs` (240)
- `src/riemann.rs` (282)
- `src/ricci.rs` (148)
- `src/lie.rs` (249)
- `src/agent_field.rs` (234)
- `tests/integration.rs` (245)

Also read for packaging and CI context [verified-by-fetch]: `AGENT.md`, `memory/JOURNAL.md`, `.github/workflows/ci.yml`, `fetch-manifest.json`, `meta.json`, `head.json`, `ci-jobs.json`, `ci-job-logs.txt`.

`.rs` files: **10**. `.py` files: **none**.

## (a) README vs code, verbatim quotes

The named tensor, metric, Christoffel, Riemann, Ricci, and Lie entry points exist. The README still over-claims completeness, finite-difference numerics, agent influence, geodesic deviation, and a clean clippy record.

### Strongest mismatches

**1. Finite-difference claim has no implementation.**

README.md:21  
`All computations are exact for known metrics and numerical (finite difference) for arbitrary ones.`

Code: no fetched `.rs` file contains a finite-difference derivative of `g` or `Γ`. Christoffel symbols take a caller-supplied `dg` closure or tensor (`src/christoffel.rs:21`, `src/christoffel.rs:60-70`). Riemann takes a caller-supplied `dgamma` (`src/riemann.rs:24`, `src/riemann.rs:59-79`). Sphere tests hard-code the analytic derivatives (`src/christoffel.rs:139-147`, `src/riemann.rs:231-242`). [verified-by-fetch]

**2. Agent influence ignores the second agent.**

README.md:19  
`**Agent field theory** — modeling agent interactions as tensor fields on curved manifolds`

README.md:213  
`| \`influence(a, b)\` | Metric interaction strength |`

Code:

```76:82:src/agent_field.rs
        for i in 0..self.config.dim {
            for j in 0..self.config.dim {
                let diff_i = agent_a.get1(i) - agent_b.get1(i);
                let diff_j = agent_b.get1(j) - agent_b.get1(j);
                dist += self.metric.get(i, j) * diff_i * diff_j;
            }
        }
        (-self.config.coupling * dist).exp()
```

`diff_j` is `agent_b - agent_b`, identically 0. `dist` is always 0, so `influence` always returns `1.0`. The unit test only checks `inf > 0.0` and `inf <= 1.0` (`src/agent_field.rs:171-172`), which `1.0` satisfies for every pair. [verified-by-fetch]

**3. “Geodesic deviation” is geodesic acceleration.**

README.md:215  
`| \`geodesic_deviation(vel)\` | How nearby agents diverge |`

Code:

```110:113:src/agent_field.rs
    /// Compute geodesic deviation — how nearby agents diverge.
    pub fn geodesic_deviation(&self, velocity: &Tensor) -> Tensor {
        geodesic_acceleration(&self.gamma, velocity)
    }
```

That is the geodesic acceleration `d²x^i/dλ² = -Γ^i_{jk} ẋ^j ẋ^k` (`src/covariant.rs:140-159`). The Jacobi / geodesic-deviation equation is absent. The flat test only checks that acceleration of a constant velocity is ~0 (`src/agent_field.rs:184-189`). [verified-by-fetch]

**4. Complete toolkit / general Lie dispatch.**

README.md:9  
`This crate provides the complete tensor calculus toolkit for **general relativity and differential geometry**:`

README.md:205  
`| \`lie_derivative(v, T, dT, dv)\` | General dispatch by rank |`

Code:

```117:139:src/lie.rs
    match tensor.rank() {
        0 => {
            // Scalar: L_V f = V^i ∂f/∂x^i
            let result = lie_derivative_scalar(v, tensor);
            Tensor::scalar_with_dim(result, v.dim)
        }
        ...
                unimplemented!("Lie derivative for mixed rank-2 tensors")
            }
        }
        _ => unimplemented!("Lie derivative for tensors of rank > 2"),
    }
```

Rank-0 dispatch passes the scalar tensor into `lie_derivative_scalar`, which asserts both arguments are rank 1 (`src/lie.rs:13-14`). A scalar call panics. Mixed rank-2 and rank > 2 call `unimplemented!`. There is no geodesic integrator, no chart atlas, and no Einstein tensor. [verified-by-fetch]

**5. Clippy proving-ground line vs CI.**

README.md:314  
`- cargo clippy --all-targets: rc=0, 17 warning lines.`

Fetched CI workflow:

```15:15:.github/workflows/ci.yml
      - run: cargo clippy -- -D warnings
```

Fetched job record: clippy step `conclusion: failure`; job `conclusion: failure` (`ci-jobs.json`). Fetched log: unused import `crate::metric::MetricTensor` at `src/covariant.rs:4`, unused serde imports at `src/covariant.rs:6` and `src/lie.rs:4`, unused `covariant_derivative` at `src/agent_field.rs:10`, then `-D unused-imports`. [verified-by-fetch]

README.md:313 `- cargo test on ProArt (CARGO_BUILD_JOBS=2): 63 passed, 0 failed.` matches the fetched CI test counts: 49 lib + 14 integration + 0 doctest (`ci-job-logs.txt`). The 63 `#[test]` count in source also matches. [verified-by-fetch]

### Other README claims vs code

**Claim.** README.md:3 `**Tensor analysis on manifolds in pure Rust**`

**Code.** Core arithmetic is Rust `f64`. Inverse metric uses `nalgebra` `try_inverse` (`src/metric.rs:34`). `Cargo.toml:15` is `nalgebra = "0.33"`. [verified-by-fetch]

**Claim.** README.md:12 `- **Metric tensors** — flat (Euclidean), Minkowski (Lorentzian), 2-sphere, Schwarzschild`

**Code.** Constructors exist: `flat` (`src/metric.rs:55-57`), `minkowski` (`src/metric.rs:62-65`), `sphere_2_at_theta` (`src/metric.rs:80-86`), `schwarzschild` (`src/metric.rs:91-99`). Extra constructor `sphere_2` builds `g_φφ = sin²(1)` (`src/metric.rs:69-76`), an unnamed angle, and is omitted from the API table. Signature is a caller-supplied enum (`src/metric.rs:32-36`); eigenvalues are never inspected. `from_matrix` comment says “symmetric matrix” (`src/metric.rs:31`) and does not check symmetry. [verified-by-fetch]

**Claim.** README.md:13-16 Christoffel from metric derivatives; covariant derivatives for vectors, covectors, rank-2; geodesic acceleration and verification.

**Code.** Those functions exist (`src/christoffel.rs:21-73`, `src/covariant.rs:42-90`, `src/covariant.rs:94-134`, `src/covariant.rs:140-171`). Sphere Christoffel test checks `Γ^θ_φφ = -sinθ cosθ` and `Γ^φ_θφ = cotθ` at `θ = π/4` within `1e-10` (`src/christoffel.rs:149-158`). README.md:258 matches that sphere formula. Public `covariant_derivative_vector` is not in the README table and is broken: it calls `dt.get1(j)` on a rank-2 derivative tensor (`src/covariant.rs:26`), and `get1` asserts rank 1 (`src/tensor.rs:111`). Comments in the same function admit the call is wrong (`src/covariant.rs:26-29`). [verified-by-fetch]

**Claim.** README.md:16-17 Riemann with symmetry checks and Bianchi; Ricci and scalar curvature.

**Code.** Formula at `src/riemann.rs:9-10` matches README.md:262. Checks exist (`src/riemann.rs:114-176`). Ricci contraction `R_{ij} = R^k_{ikj}` (`src/ricci.rs:18-28`) matches README.md:231. Sphere scalar-curvature tests assert `R = 2` within `1e-6` at several `θ` (`src/ricci.rs:139-140`, `tests/integration.rs:177-193`). Those tests supply analytic `dΓ`; they do not compute derivatives from the metric. [verified-by-fetch]

**Claim.** README.md:225-226 inverse via nalgebra; README.md:233 Ricci/scalar “Verified on the 2-sphere: R = 2.”

**Code.** Inverse path is `try_inverse().expect("Metric must be invertible")` (`src/metric.rs:34`). Sphere `R = 2` is tested only after the caller provides `dgamma_fn`. [verified-by-fetch]

**Claim.** README.md:237 `Curvature = inherent conflict. Geodesics = optimal influence paths.`

**Code.** `analyze` sets `is_flat` from scalar curvature only (`src/agent_field.rs:126`). Ricci-flat curvature with nonzero Weyl would be labeled flat. `ricci_eigenvalues` are the Ricci diagonal (`src/agent_field.rs:121-124`), not eigenvalues. `analyze` writes `field_energy: 0.0` (`src/agent_field.rs:133`). `self_interaction` is stored and unused. [verified-by-fetch]

**Claim.** README.md:48 `lau-tensor-analysis = "0.1.0"`

**Code.** `Cargo.toml:3` is `version = "0.1.0"`. crates.io publication was not checked on this pass. [unverified]

**Claim.** README.md:56 `use lau_tensor_analysis::*;` then `MetricTensor::flat(3)`.

**Code.** `src/lib.rs:17-24` re-exports `Tensor`, `IndexType`, `MetricTensor`, `MetricSignature`, `ChristoffelSymbols`, `covariant_derivative`, `RiemannTensor`, `RicciTensor`, `ScalarCurvature`, `lie_derivative`, `AgentFieldTheory`. `covariant::geodesic_acceleration` is reachable because `pub mod covariant` (`src/lib.rs:11`). Quick-start methods used in README.md:61-113 exist. [verified-by-fetch]

**Claim.** README.md:284-295 test list: tensor arithmetic, matrix roundtrip, metrics, raise/lower, Christoffel, geodesics, Riemann symmetries, `R = 2`, Lie, Schwarzschild det/inverse, agent influence/transport/curvature.

**Code.** Those test names exist. Several assertions are weak; see (c). Agent influence does not test a numeric interaction strength. Metric-compatibility integration test comments through the identity and then asserts only Christoffel lower-index symmetry (`tests/integration.rs:108-134`). Flat and Minkowski “zero curvature” tests construct `RiemannTensor::zero` rather than computing Riemann from Christoffel (`tests/integration.rs:85-103`). [verified-by-fetch]

### Singular-metric panics

Every metric constructor ends in `from_matrix`, which panics when the matrix is not invertible:

```32:35:src/metric.rs
    pub fn from_matrix(dim: usize, matrix: DMatrix<f64>, signature: MetricSignature) -> Self {
        let g = Tensor::from_matrix(dim, [IndexType::Covariant, IndexType::Covariant], &matrix);
        let inv = matrix.clone().try_inverse().expect("Metric must be invertible");
        let g_inv = Tensor::from_matrix(dim, [IndexType::Contravariant, IndexType::Contravariant], &inv);
```

Coordinate singularities that hit this path, with no README warning and no test:

| Call | Why `g` is singular | Location |
|---|---|---|
| `MetricTensor::sphere_2_at_theta(0.0)` | `g_φφ = sin²θ = 0` | `src/metric.rs:80-86` then `:34` |
| `MetricTensor::sphere_2_at_theta(π)` | same | same |
| `MetricTensor::schwarzschild(rs, rs, θ)` | `f = 1 - rs/r = 0`, `g_tt = 0`, `g_rr = 1/f` overflows | `src/metric.rs:91-99` then `:34` |
| `MetricTensor::schwarzschild(rs, r, 0.0)` | `g_φφ = r² sin²θ = 0` | same |
| `MetricTensor::from_matrix` on a zero or otherwise noninvertible matrix | `try_inverse` returns `None` | `src/metric.rs:34` |

README quick start uses `schwarzschild(2.0, 10.0, π/2)` (`README.md:89`) and sphere `θ = π/4` (`README.md:95`), both invertible. Tests use the same safe points (`src/metric.rs:238`, `src/metric.rs:262`, `tests/integration.rs:28`). No test calls `sphere_2_at_theta(0.0)` or Schwarzschild at `r = rs`. The panic message is the `expect` string at `src/metric.rs:34`. [verified-by-fetch]

## (b) Hazard inventory

No `sorry`, `TODO`, `FIXME`, `panic!`, or `todo!` in fetched `.rs` files. [verified-by-fetch]

### `unimplemented!`

| Location | Source line |
|---|---|
| `src/lie.rs:135` | `unimplemented!("Lie derivative for mixed rank-2 tensors")` |
| `src/lie.rs:138` | `unimplemented!("Lie derivative for tensors of rank > 2")` |

### `expect` / `unwrap`

| Location | Source line |
|---|---|
| `src/metric.rs:34` | `let inv = matrix.clone().try_inverse().expect("Metric must be invertible");` |
| `src/agent_field.rs:229` | `let json = serde_json::to_string(&config).unwrap();` (test) |
| `src/agent_field.rs:230` | `let config2: AgentFieldConfig = serde_json::from_str(&json).unwrap();` (test) |

### Panicking asserts in non-test code

| Location | Source line |
|---|---|
| `src/tensor.rs:66` | `assert_eq!(data.len(), dim);` |
| `src/tensor.rs:76` | `assert_eq!(data.len(), dim * dim);` |
| `src/tensor.rs:101` | `assert_eq!(data.len(), dim.pow(4));` |
| `src/tensor.rs:111` | `assert_eq!(self.rank(), 1);` |
| `src/tensor.rs:123` | `assert_eq!(self.rank(), 2);` |
| `src/tensor.rs:147` | `assert_eq!(self.rank(), 4);` |
| `src/tensor.rs:195-199` | contraction index / type asserts |
| `src/metric.rs:114-116` | raise-index dim / rank / covariant asserts |
| `src/metric.rs:161-163` | lower-index dim / rank / contravariant asserts |
| `src/covariant.rs:17-18` | `covariant_derivative_vector` rank/dim asserts |
| `src/covariant.rs:48-51` | vector covariant-derivative asserts |
| `src/lie.rs:13-15` | scalar Lie rank/dim asserts |
| `src/agent_field.rs:71-72` | influence rank asserts |

Indexing `self.data[i]` in `get1`/`get2`/`get3`/`get4` has no bounds check beyond the rank assert (`src/tensor.rs:110-154`). Out-of-range indices panic.

`dim.pow(rank as u32)` (`src/tensor.rs:33`) can overflow for large rank.

`lie_derivative` on rank 0 panics via `src/lie.rs:13-14`. `covariant_derivative_vector` panics via `src/tensor.rs:111` when it calls `dt.get1`.

## (c) Test inventory and assertions

**Count: 63 `#[test]`. 0 `def test_`.** Matches README.md:284 and README.md:313. Fetched CI: 49 + 14 passed. [verified-by-fetch]

WEAK = assertion can pass without checking the property in the test name, or the bound is too loose.

### `src/tensor.rs` (9)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 321 | `test_scalar_tensor` | rank 0, value 42 | |
| 328 | `test_vector_tensor` | rank 1, components 1 and 3 | |
| 336 | `test_rank2_tensor` | `get2(0,1)=5`, `get2(1,0)=0` | |
| 344 | `test_tensor_addition` | components 4 and 6 | |
| 353 | `test_scalar_mult` | components 3 and 6 | |
| 361 | `test_outer_product` | rank 2 and four products | |
| 373 | `test_contraction` | Kronecker trace ≈ 3 within `1e-10` | |
| 385 | `test_approx_eq` | `1e-12` perturbation accepted at tol `1e-9` | |
| 392 | `test_from_matrix_roundtrip` | two diagonal entries within `1e-10`; off-diagonals unchecked | WEAK |

### `src/metric.rs` (7)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 221 | `test_flat_metric` | symmetric, `g_00=1`, `g_01=0` | |
| 229 | `test_minkowski_metric` | `g_00=-1`, `g_11=1`, Lorentzian tag | |
| 237 | `test_sphere_metric` | at `θ=π/2`, `g_00≈1`, `g_11≈1` | |
| 244 | `test_inverse_metric` | flat inverse diagonal ≈ 1, off-diagonal ≈ 0 | |
| 252 | `test_raise_lower_roundtrip` | flat lower then raise recovers `v` within `1e-10` | |
| 261 | `test_schwarzschild_metric` | symmetric, `g_tt<0`, `g_rr>0` at `r=10` | WEAK |
| 269 | `test_metric_signature` | stored enum tags only | WEAK |

No singular-metric test. No inverse check on Minkowski, sphere, or Schwarzschild except the later integration product `g^{tt} g_{tt}`.

### `src/christoffel.rs` (4)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 115 | `test_flat_christoffel_zero` | `zero(3)` has `Γ^0_00=0` and lower symmetry | WEAK |
| 122 | `test_flat_metric_christoffel` | two components 0 given zero `dg` | |
| 131 | `test_sphere_christoffel` | `Γ^θ_φφ`, `Γ^φ_θφ`, `Γ^φ_φθ` within `1e-10`; lower symmetry | |
| 164 | `test_christoffel_first_kind_symmetry` | first-kind lower symmetry within `1e-10` | |

### `src/covariant.rs` (5)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 189 | `test_flat_covariant_derivative` | zero `Γ` and zero `dv` give ~0 | WEAK |
| 204 | `test_geodesic_flat_space` | `is_geodesic` true for constant velocity, zero `Γ` | |
| 212 | `test_geodesic_acceleration_flat` | acceleration ~0 | |
| 220 | `test_covariant_derivative_covector_flat` | two diagonal partials recovered | |
| 234 | `test_parallel_transport_flat` | zero `Γ` and zero `dv` | WEAK |

No curved-space covariant-derivative test. `covariant_derivative_rank2` is untested. `covariant_derivative_vector` is untested.

### `src/riemann.rs` (5)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 199 | `test_flat_riemann_zero` | constructed zero tensor is zero | WEAK |
| 213 | `test_flat_riemann_symmetries` | zero tensor is antisymmetric and Bianchi | WEAK |
| 220 | `test_sphere_riemann_nonzero` | `R_θφθφ ≈ sin²θ` within `1e-8` at `π/4` | |
| 255 | `test_sphere_riemann_symmetries` | four symmetry/Bianchi checks at `1e-8` | |
| 277 | `test_bianchi_identity` | zero 4D tensor satisfies Bianchi | WEAK |

### `src/ricci.rs` (4)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 94 | `test_flat_ricci_zero` | constructed zero Ricci | WEAK |
| 104 | `test_flat_scalar_curvature_zero` | scalar of zero Ricci ≈ 0 | |
| 112 | `test_sphere_ricci_and_scalar` | Ricci symmetry `1e-8`; scalar ≈ 2 within `1e-6` | |
| 144 | `test_ricci_symmetry` | zero 4D Ricci is symmetric | WEAK |

### `src/lie.rs` (7)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 147 | `test_lie_derivative_scalar` | `V=(1,0)`, `∇f=(2,3)` gives 2 | |
| 155 | `test_lie_derivative_scalar_general` | `(1,2,3)·(1,1,1)=6` | |
| 163 | `test_lie_derivative_vector_zero` | `[V,V]=0` with zero derivatives | WEAK |
| 172 | `test_lie_derivative_vector_nontrivial` | both components ≈ 0 | |
| 194 | `test_lie_derivative_covector` | all components ~0 with zero derivatives | WEAK |
| 212 | `test_lie_derivative_rank2` | zero `dT` and zero `dV` give ~0 | WEAK |
| 229 | `test_lie_derivative_antisymmetry_bracket` | `[V,W]=-[W,V]` with zero derivatives, so both sides 0 | WEAK |

No test calls `lie_derivative` dispatch.

### `src/agent_field.rs` (8)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 150 | `test_flat_agent_space` | dim 3, `self_interaction` true | WEAK |
| 157 | `test_flat_agent_curvature` | `is_flat`, curvature ~0 on zero Riemann | |
| 166 | `test_agent_influence` | `0 < inf <= 1` for points `(0,0)` and `(1,1)` | WEAK |
| 176 | `test_belief_transport` | rate ≈ 0.5 | |
| 185 | `test_geodesic_deviation_flat` | acceleration ~0 | WEAK |
| 193 | `test_field_energy` | energy ≈ 1.5 | |
| 203 | `test_sphere_agent_analysis` | not flat; curvature ≈ 2 within `1e-6` | |
| 227 | `test_agent_config_serialization` | dim and coupling round-trip | |

`test_agent_influence` cannot fail while `influence` returns 1.0 for every input.

### `tests/integration.rs` (14)

| Line | Test | What is actually asserted | Flag |
|---|---|---|---|
| 8 | `test_tensor_type_notation` | ranks and index-type tags | |
| 27 | `test_schwarzschild_metric_determinant` | `det(g) ≈ -10000` within `1e-6` at `r=10` | |
| 38 | `test_schwarzschild_inverse` | `g^{tt} g_{tt} ≈ 1` | |
| 48 | `test_geodesic_on_sphere` | equator `φ`-velocity acceleration ~0 | |
| 67 | `test_geodesic_sphere_meridian` | `θ`-velocity acceleration ~0 | |
| 85 | `test_flat_space_zero_curvature` | scalar of constructed zero Riemann ~0 | WEAK |
| 97 | `test_minkowski_zero_curvature` | same, Minkowski metric unused except as scalar input | WEAK |
| 108 | `test_metric_compatibility_sphere` | Christoffel lower symmetry only | WEAK |
| 139 | `test_sphere_bianchi_identity_detailed` | Bianchi, kl-antisymmetry, pair symmetry at `θ=π/3` | |
| 161 | `test_tensor_product_associativity` | `(A⊗B)⊗C ≈ A⊗(B⊗C)` | |
| 175 | `test_sphere_scalar_curvature_invariant` | `R≈2` within `1e-6` at `θ ∈ {0.5, 1.0, π/4, π/2}` | |
| 200 | `test_lie_derivative_scalar_zero_vector` | zero vector gives 0 | |
| 210 | `test_christoffel_symmetry_general_metric` | lower symmetry on a 2×2 SPD metric with invented `dg` | |
| 240 | `test_tensor_display` | display contains `rank=1` and `↑` | |

## (d) Honesty grade

**Grade: C**

Reason: the README presents a complete GR toolkit, finite-difference numerics for arbitrary metrics, metric interaction strength, geodesic deviation, general Lie dispatch, and clippy `rc=0`. Fetched code has no finite-difference engine, panics on singular metrics at `src/metric.rs:34`, returns constant `1.0` from `influence`, names geodesic acceleration as deviation, `unimplemented!`s part of Lie dispatch, and fails CI clippy `-D warnings`. Several advertised tests pass without checking the named identity. The 63-test count and the named constructors/formulas that do exist are the parts that survive contact with the code.

What the code actually is: an `f64` pointwise tensor-calculus sketch with nalgebra inversion, caller-supplied derivatives, sphere checks that use hard-coded analytic `∂g` and `∂Γ`, and an agent layer whose influence kernel is algebraically zero. [verified-by-fetch]
