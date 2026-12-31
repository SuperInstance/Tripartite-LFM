# Estate audit: SuperInstance conservation-spectral family (r2)

Access date: **2026-12-30** (host local). Live fetch window: **2026-12-31T04:25:44Z** through **2026-12-31T04:34:02Z**. The named output `audit-conservation-spectral.md` was absent at the start of this pass and present at write time, so this note is the r2 path. Raw bodies from this pass sit under `sources/converge-20261230/conservation/live-audit-20261230/`. Prior raw under `conservation/raw/` and `sources/audit/src/conservation-spectral-core/` was readable; every HEAD, version, HTTP status, and file:line below comes from this live re-fetch.

Method: `gh api repos/SuperInstance/<name>`, `commits/<default>`, recursive `git/trees/<branch>?recursive=1`, `contents/RESULTS.md`, `contents/Cargo.toml`, and source bodies. crates.io API with `User-Agent: grok-desk-research/1.0`. Search: `gh api -X GET search/repositories -f q='user:SuperInstance conservation' -F per_page=20`. No clone. No git. No `cargo test`.

This is one-lens file evidence, not a Clay verdict and not an NS certification. Labels: **[verified-by-fetch]** for HTTP, metadata, and source bytes read on this pass; **[unverified]** where a claim is only in prose or was not re-executed.

---

## Verdict

None of the fetched conservation crates certifies a continuum conservation law or a Navier–Stokes residual. [verified-by-fetch] Across the eight named live repos and the twenty search hits, `src/` (or the Python experiment body) checks discrete graph quantities: Laplacian eigenvalues, a spectral gap or λ₂, an attribute smoothness / conservation-ratio score, a 1-D upwind finite-volume mass total, a sheaf-Laplacian flux residual, a wave-energy ratio, a one-sided budget, or a Markov mixing-time bound. `lau-conservation-laws` compares two discrete states of a 1-D scheme and a linear Noether charge in `f64`; `conservation-sheaf-flow` tests `|(L q)_v| < 1e-9` on a graph sheaf; `mixing-certificates` is the only named crate whose `src` emits a certificate with an explicit refusal type (`CannotCertify`), and that certificate is a Markov mixing-time upper bound, not a conservation law. A grep of every fetched source body in this pass found no `Navier`, `Stokes`, `continuum`, or `incompressible`. `conservation-docs` and `conservation-reproducibility/RESULTS.md` state continuum or PDE conservation in prose; those files are documentation, not a checker.

---

## Named lookups

All eight named `gh api repos/SuperInstance/<name>` calls returned HTTP 200. **GitHub 404 count for named lookups: 0.** [verified-by-fetch]

| Name | HTTP | Default | pushed_at (UTC) | HEAD | Manifest | crates.io | RESULTS.md |
|---|---|---|---|---|---|---|---|
| conservation-spectral-core | 200 | main | 2026-12-27T08:22:58Z | `28c326a18e31e568f849ebcfe4e9fcaa96fe1b14` | Cargo `0.2.1` | 0.2.1 HTTP 200, not yanked | 404 |
| conservation-spectral-topology-rs | 200 | master | 2026-06-13T21:12:04Z | `99081a2d361bbcc2dca9e04ef5048948c504fdc0` | Cargo name `conservation-spectral-topology` `0.1.0` | repo-name 404; package `conservation-spectral-topology` 0.1.0 HTTP 200 | 404 |
| conservation-spectral-v2 | 200 | main | 2026-07-12T03:53:15Z | `ef86131a22bd718c200b3e0c82a09a4d84f2f991` | Cargo `0.2.0` | 0.2.0 HTTP 200, not yanked | 404 |
| lau-conservation-spectral | 200 | master | 2026-12-28T20:58:10Z | `054931b9974a3b2620ff419a0cb2ef82490f62e3` | Cargo `0.1.0` | 0.1.0 HTTP 200, not yanked | 404 |
| lau-conservation-laws | 200 | master | 2026-12-26T09:54:42Z | `1c0d89b95d41d833674754dcfe713d594d744735` | Cargo `0.2.0` | 0.2.0 HTTP 200, not yanked | 404 |
| conservation-sheaf-flow-rs | 200 | master | 2026-12-27T11:07:09Z | `8c3acf35d7e5e924e89633582b3f30d14a6bbad9` | Cargo name `conservation-sheaf-flow` `0.2.3` | repo-name 404; package `conservation-sheaf-flow` 0.2.3 HTTP 200 | 404 |
| wave-conservation | 200 | main | 2026-12-27T15:22:53Z | `4bd1584c63c129088fe1015bde99c7b45dbea1a6` | Cargo `0.1.2` | 0.1.2 HTTP 200, not yanked | 404 |
| mixing-certificates | 200 | main | 2026-12-27T11:02:09Z | `10c4358ab2f465410cd7528f25618fab11162c00` | Cargo `0.1.1` | 0.1.1 HTTP 200, not yanked | 404 |

HEAD commit dates (UTC) [verified-by-fetch]: conservation-spectral-core 2026-12-27T08:22:56Z; conservation-spectral-topology-rs 2026-06-13T21:12:04Z; conservation-spectral-v2 2026-07-12T03:53:13Z; lau-conservation-spectral 2026-12-28T20:58:07Z; lau-conservation-laws 2026-12-26T09:54:42Z; conservation-sheaf-flow-rs 2026-12-27T11:07:09Z; wave-conservation 2026-12-27T15:22:52Z; mixing-certificates 2026-12-27T11:02:06Z.

crates.io `conservation-spectral-v2` `updated_at` is 2026-12-26T19:31:56.895846Z while GitHub `pushed_at` is 2026-07-12T03:53:15Z. [verified-by-fetch] That mismatch is recorded; this pass did not download tarballs to compare bytes.

Sibling lookup prompted by the crates.io repository field: `SuperInstance/conservation-spectral-topology` HTTP 200, default `master`, pushed_at 2026-07-12T03:53:09Z, HEAD `9739655315b6f11c567300c6ddeb71709e3f17d7`, Cargo `0.1.0`, RESULTS.md 404. [verified-by-fetch] This is a different tree from `conservation-spectral-topology-rs`.

---

## Search

`gh api -X GET search/repositories -f q='user:SuperInstance conservation' -F per_page=20` returned HTTP 200, `total_count: 204`, `incomplete_results: false`, 20 items. [verified-by-fetch] The query uses zero AND/OR/NOT operators.

Items in API order: `px4-conservation-poc`, `kernel-conservation`, `climate-conservation`, `protein-conservation`, `neural-conservation`, `mud-arena`, `conservation-docs`, `conservation-art`, `conservation-regime`, `conservation-tomography`, `conservation-music`, `wave-conservation`, `conservation-reproducibility`, `conservation-action`, `financial-conservation`, `conservation-checker`, `conservation-guardian`, `entropy-conservation`, `oxide-conservation`, `ecosystem-conservation`.

`wave-conservation` is already in the named set. The other 19 were fetched the same way; all 19 returned HTTP 200. Search 404 record for the 20 returned names: empty. The remaining 184 hits were not paged. Named family crates other than `wave-conservation` did not appear in this first page; they were still fetched by name.

---

## Classification used below

- **Conservation residual**: a numeric leftover of a discrete conserved total, flux, or charge (mass drift, `L q`, Noether charge difference, before/after quantity).
- **Spectral gap**: an eigenvalue difference or λ₂ of a graph / sheaf Laplacian, sometimes labeled “gap” even when the code computes a different difference.
- **Demo**: an experiment, plot, README theorem, or score with no independent certificate object.
- **Certificate with a refusal path**: a typed success object plus a typed refusal when the bound does not follow.

All numeric paths quoted below are `f64` (or Python `float` / NumPy float64). None of the named crates uses interval arithmetic or exact rationals for the conservation or spectral check.

---

## 1. conservation-spectral-core

- GitHub live, public, Rust, `main`. HEAD `28c326a18e31e568f849ebcfe4e9fcaa96fe1b14`. Cargo `version = "0.2.1"`. crates.io 0.2.1. RESULTS.md HTTP 404. Tree has no `RESULTS.md`. [verified-by-fetch]
- Kind: **spectral gap + conservation-ratio demo**. No certificate type. Refusal is `SpectralError::{InvalidInput, NotKnown, NoConvergence}` for bad input or a repeated eigenvalue, not a conservation-certificate refusal. [verified-by-fetch]

What `src` checks:

```56:75:src/conservation.rs
pub fn conservation_ratio(
    lap: &Laplacian,
    eigen: &EigenDecomposition,
    attribute: &[f64],
    k: usize,
) -> Result<f64, SpectralError> {
    check_attribute(lap, attribute)?;
    ...
    if repeated(eigen, k) {
        return Err(SpectralError::NotKnown("repeated eigenvalue"));
    }
    let f: Vec<f64> = phi.iter().zip(attribute).map(|(p, a)| p * a).collect();
    edge_variation(lap, &f).ok_or(SpectralError::NotKnown("mode-weighted attribute is zero"))
}
```

The ratio is edge variation `sum w_ij (f_i - f_j)^2 / sum f_i^2` (`src/conservation.rs:18-34`). Repeated eigenvalues use relative gap `1e-8 * scale` (`src/conservation.rs:10-11`). [verified-by-fetch]

```331:336:src/conservation.rs
    Ok(ConservationReport {
        ratios,
        anomalies,
        spectral_gap: eigen.eigenvalues.get(1).copied(),
        cheeger_lower_bound: cheeger_lower_bound(&eigen),
        fingerprint,
    })
```

`spectral_gap` is λ₂ of the unnormalized Laplacian, not a residual enclosure. Cheeger lower bound is `lambda_2 / 2` (`src/conservation.rs:243-244`). Tracker drop test: `increase > self.threshold * historical_mean.abs().max(1e-10)` (`src/tracker.rs:96`). Eigen symmetry gate `1e-9 * scale` (`src/eigen.rs:17`). Anomaly std skip `1e-10` (`src/conservation.rs:144`). [verified-by-fetch]

This crate does not compute a continuum residual or an NS residual. [verified-by-fetch]

---

## 2. conservation-spectral-topology-rs

- GitHub live, `master`. HEAD `99081a2d361bbcc2dca9e04ef5048948c504fdc0`. Cargo package name `conservation-spectral-topology` version `0.1.0`. crates.io lookup of the **repo** name returned HTTP 404. RESULTS.md 404. Last push 2026-06-13. [verified-by-fetch]
- Kind: **demo / mixed graph scores**. `src/conservation.rs` is a game-theory scaling fit, not a conservation residual. [verified-by-fetch]

```63:73:src/ecosystem.rs
    // Conservation: L·f should be ~0 (flow is in kernel)
    let residual = &laplacian * flow;
    let leakage = residual.norm();
    ...
    let spectral_gap = spectral.eigenvalues[n - 1] - lambda2;
    ...
    let conservation = if leakage < 1e-10 { 1.0 } else { (1.0 - leakage).max(0.0) };
```

Here `residual` is the graph Laplacian applied to a flow vector; `leakage` is its Euclidean norm; the gate is `1e-10`. The local `spectral_gap` is `λ_max - λ₂`, not λ₂. [verified-by-fetch]

`src/conservation.rs:46-109` fits `σ ~ N^α` by least squares and records an R² residual of that fit (`1e-15` guards). `src/cycles.rs:1-7` states that cycle metrics, not spectral eigenvalues, are the “REAL invariant”. `src/holographic.rs:9-14` stores TTT tile-count constants. `src/lib.rs:38-80` computes a Fiedler sweep Cheeger number with edge test `laplacian[(vi, j)] < -1e-12`. [verified-by-fetch]

No certificate type and no refusal path for a conservation claim. [verified-by-fetch]

---

## 3. conservation-spectral-v2

- GitHub live, `main`. HEAD `ef86131a22bd718c200b3e0c82a09a4d84f2f991`. Cargo `0.2.0`. crates.io 0.2.0. RESULTS.md 404. Last push 2026-07-12. [verified-by-fetch]
- Kind: **spectral gap + alignment-coefficient demo**. [verified-by-fetch]

```64:69:src/eigen.rs
    /// Spectral gap: λ₃ - λ₂.
    pub fn spectral_gap(&self) -> f64 {
        if self.k < 3 {
            return 0.0;
        }
        self.eigenvalues[2] - self.eigenvalues[1]
    }
```

This `spectral_gap` is λ₃−λ₂. The report also stores that value (`src/conservation.rs:113-114`) and sets `cheeger_constant` to `eigenvalues[1] / 2.0` (`src/conservation.rs:117-118`). Alignment uses Rayleigh-style `a^T L a / ||a||²` with zero guards `1e-15` (`src/conservation.rs:176-181`). Entropy floor `1e-15` (`src/conservation.rs:126`). [verified-by-fetch]

No conservation residual of a PDE, no certificate, no refusal type. [verified-by-fetch]

---

## 4. lau-conservation-spectral

- GitHub live, `master`. HEAD `054931b9974a3b2620ff419a0cb2ef82490f62e3`. Cargo `0.1.0`. crates.io 0.1.0. RESULTS.md 404. [verified-by-fetch]
- Kind: **spectral-gap / conservation-ratio demo** with graph-identity checks labeled T1–T5. [verified-by-fetch]

```72:77:src/eigen.rs
        let spectral_gap = if eigenvalues.len() > 1 { eigenvalues[1] } else { 0.0 };
        let spectral_radius = eigenvalues.last().copied().unwrap_or(0.0).abs();
        let conservation_ratio = if spectral_radius.abs() > 1e-10 {
            spectral_gap / spectral_radius
        } else {
            0.0
        };
```

Near-zero eigenvalues are snapped at `1e-10` (`src/eigen.rs:69`). Default verifier tolerance is `1e-6` (`src/conservation.rs:52-54`). T1 checks `|sum λ_i - 2|E|| < tolerance` (`src/conservation.rs:82-90`). T2 only checks that CR lies in `[0,1]` within tolerance (`src/conservation.rs:101-111`); it does not apply a similarity transform. T4 zeros eigenvalues at `1e-8` and uses `tolerance * 100` on complete graphs (`src/conservation.rs:145-162`). T5 matches product eigenvalues within `tolerance * 10` (`src/conservation.rs:233`). Conformance tests use `approx` epsilons `1e-8` / `1e-6` (`src/conformance.rs:24-25`). [verified-by-fetch]

`verify` returns a `ConservationReport` with `all_satisfied`; there is no `CannotCertify`-style refusal. Failed theorems set `satisfied: false`. [verified-by-fetch]

---

## 5. lau-conservation-laws

- GitHub live, `master`. HEAD `1c0d89b95d41d833674754dcfe713d594d744735`. Cargo `0.2.0`. crates.io 0.2.0. RESULTS.md 404. [verified-by-fetch]
- Kind: **discrete conservation residual**. Closest named crate to a conservation-law checker. Still a 1-D / finite-state check, not a continuum law and not an NS residual. [verified-by-fetch]

README, fetched this pass: “Finite volume is first-order upwind in one dimension with a constant velocity.” (`README.md:5`). `src/lib.rs:1-5` says the crate “Proves that CUDAclaw's cell agents execute a finite-volume scheme”; the implementing files compare discrete totals. [verified-by-fetch] The “Proves” wording is crate prose. [unverified] as a proof.

Discrete mass residual:

```261:271:src/finite_volume.rs
    pub fn check_conservation(&self, velocity: f64) -> bool {
        let new_state = self.step(velocity);
        let total_after: f64 = new_state.iter().sum();
        let scale: f64 = self
            .state
            .iter()
            .chain(new_state.iter())
            .map(|x| x.abs())
            .sum();
        scale.is_finite() && (self.total() - total_after).abs() <= 1e-12 * scale
    }
```

`verify_fv_scheme` records initial, worst, and final totals and passes when `max_deviation() < self.tolerance` (`src/verification.rs:77-101`, `71-72`). Tests use tolerance `1e-6` over 50 periodic steps (`src/verification.rs:213`) and `1e-8` on synthetic histories (`src/verification.rs:140`). Relative-error floor `1e-15` (`src/verification.rs:59`). One reading fails (`src/verification.rs:44-52`). [verified-by-fetch]

Charge comparison:

```181:192:src/conservation.rs
    pub fn verify(
        &self,
        before: &ConservedQuantity,
        after: &ConservedQuantity,
        tolerance: f64,
    ) -> bool {
        let diff = before.sub(after);
        match diff {
            Some(d) => d.norm() < tolerance,
            None => false,
        }
    }
```

`PartialEq` uses `1e-10` (`src/conservation.rs:149-154`). The comment at `src/conservation.rs:161` writes `dQ/dt = -∇·F(Q)`; the implemented check is a two-state norm. [verified-by-fetch]

Noether charge `J = p^T G q` (`src/noether.rs:40-56`). The source says the crate does not check Lagrangian invariance (`src/noether.rs:46-47`). `verify_conservation` is `|J_before - J_after| < tolerance` (`src/noether.rs:87-95`). Tests use `1e-8` / `1e-10` / `1e-12`. [verified-by-fetch]

Parseval / L2 tracker: `|physical - spectral| < tolerance` and `|n - first| < tolerance` (`src/spectral.rs:41-61`). Agent fleet: `|total - initial| < tolerance` (`src/agent.rs:83-84`). CRDT merge: `|before - after| < tolerance` (`src/crdt.rs:133-140`). Cell grid: `(self.total() - initial_total).abs() < tolerance` (`src/cudaclaw.rs:87-89`). Entropy non-decrease uses a caller tolerance (`src/entropy.rs:50-59`). [verified-by-fetch]

No typed certificate and no refusal path beyond `passed: false` / `bool`. [verified-by-fetch]

---

## 6. conservation-sheaf-flow-rs

- GitHub live, `master`. HEAD `8c3acf35d7e5e924e89633582b3f30d14a6bbad9`. Cargo package `conservation-sheaf-flow` `0.2.3`. crates.io repo-name 404; package name HTTP 200 at 0.2.3. RESULTS.md 404. [verified-by-fetch]
- Kind: **conservation residual + spectral gap**. Input refusal via `SheafError`. Not a continuum certificate. [verified-by-fetch]

```294:308:src/lib.rs
    /// Whether every component of `L q` at `vertex` is zero (within 1e-9).
    /// Wrong length, unknown vertex or NaN give `false`.
    pub fn verify_conservation_at_vertex(&self, quantities: &[f64], vertex: usize) -> bool {
        ...
            flux.abs() < 1e-9
```

Global check: `|sum_v (L q)_{v,c}| <= 1e-9 * scale.max(1.0)` (`src/lib.rs:316-330`). The source says that with one restriction per edge this “holds for every finite state, so it is a check of the arithmetic more than of the data” (`src/lib.rs:311-314`). [verified-by-fetch]

```518:521:src/lib.rs
/// Compute the spectral gap (smallest non-zero eigenvalue) of the sheaf Laplacian.
pub fn spectral_gap(sheaf: &ConservationSheaf) -> f64 {
    eigenvalue_min(&sheaf.laplacian, 200, 1e-10)
}
```

Zero threshold `tol.max(1e-10) * largest.max(1.0)` (`src/lib.rs:497`). Symmetry gate `1e-12 * scale` (`src/lib.rs:476`). Flow step refuses growth beyond `norm * (1.0 + 1e-12)` with `SheafError::Unstable` (`src/lib.rs:379-380`). Gap track: a drop larger than `1e-9 * |gap|` is a violation (`src/lib.rs:629-633`). Static track copies one gap every step and states “the gap is constant by construction” (`src/lib.rs:655-657`). `verify_non_decreasing_gap` requires a complete finite non-decreasing record (`src/lib.rs:713-717`). [verified-by-fetch]

`SheafError` refuses bad shape, non-finite values, and unstable `dt`. That is an input/stability refusal, not a conservation-certificate refusal. [verified-by-fetch]

---

## 7. wave-conservation

- GitHub live, `main`. HEAD `4bd1584c63c129088fe1015bde99c7b45dbea1a6`. Cargo `0.1.2`. crates.io 0.1.2. RESULTS.md 404. [verified-by-fetch]
- Kind: **demo** of a discrete graph wave equation, plus a spectral conservation ratio λ₂/λₙ and an energy ratio. [verified-by-fetch]

```134:138:src/wave.rs
    /// Conservation ratio: E_now / E_initial
    pub fn conservation_ratio(&self, initial_energy: f64) -> f64 {
        if initial_energy <= 0.0 { return 0.0; }
        self.energy() / initial_energy
    }
```

Energy is kinetic plus `0.5 * u^T L u` (`src/wave.rs:94-106`). Spectral CR is `λ₂ / λₙ` with floor `1e-10` (`src/spectral.rs:153-161`). Power-iteration stop `1e-8` (`src/spectral.rs:24`); Fiedler stop `1e-10` (`src/spectral.rs:105`). `verify_wave_speed` measures midpoint arrival versus `sqrt(λ₂)` (`src/experiments.rs:67-76`); the in-file test allows `speed_error < 0.5 * predicted_speed` (`src/spectral.rs:268-270`). CONTRACT example accepts `conservation_ratio(e0) <= 1.01` after one damped step (`CONTRACT.md:13`). Integration tests use `1e-10` on displacements (`tests/integration.rs:10-11`). [verified-by-fetch]

No certificate and no refusal path. The wave equation is `d²u/dt² = -L u - γ du/dt` on a graph (`src/lib.rs:6`), not Navier–Stokes. [verified-by-fetch]

---

## 8. mixing-certificates

- GitHub live, `main`. HEAD `10c4358ab2f465410cd7528f25618fab11162c00`. Cargo `0.1.1`. crates.io 0.1.1. RESULTS.md 404. Description field on the GitHub repo object is null. [verified-by-fetch]
- Kind: **certificate with a refusal path**. Object certified: Markov-chain mixing time. Not a conservation residual and not a spectral-gap certificate. [verified-by-fetch]

```313:317:src/lib.rs
pub fn certify(
    chain: &Chain,
    eps: f64,
    max_lag: usize,
) -> Result<MixingCertificate, CannotCertify> {
```

Refusal:

```368:376:src/lib.rs
    best.ok_or_else(|| CannotCertify {
        reason: format!(
            "no minorization at lags 1..={max_lag} (best Doeblin eps {best_eps:.3e}) \
             and Dobrushin delta {delta:.4}; chain may be periodic or reducible — \
             consider certifying the lazy chain, which is a different chain"
        ),
        best_doeblin_epsilon: best_eps,
        dobrushin: delta,
    })
```

Independent re-check:

```382:394:src/lib.rs
pub fn verify(chain: &Chain, cert: &MixingCertificate) -> bool {
    match cert.method {
        Method::Dobrushin => {
            let d = chain.dobrushin();
            (d - cert.constant).abs() < 1e-9
                && (d == 0.0 || d.powi(cert.t_mix_bound as i32) <= cert.eps * (1.0 + 1e-9))
        }
        Method::Doeblin { m } => {
            let e = chain.doeblin_epsilon(m);
            (e - cert.constant).abs() < 1e-9
                && e > 0.0
                && (1.0 - e).powi((cert.t_mix_bound / m) as i32) <= cert.eps * (1.0 + 1e-9)
        }
    }
}
```

Row-stochastic gate `1e-9` (`src/lib.rs:87`, `111`). README: “f64 with 1e-9 tolerance — numerical certification, not interval proof” (`README.md:85`). Tests refuse a periodic chain and a reducible chain (`tests/certificates.rs:30-42`). [verified-by-fetch]

This is the only named crate whose fetched `src` implements certify-or-refuse. The certified statement is a mixing-time upper bound on a finite dense transition matrix. [verified-by-fetch]

---

## Additional live hits (search page 1, excluding wave-conservation)

All 19 returned GitHub HTTP 200. [verified-by-fetch]

| Name | Default | pushed_at | HEAD | Manifest | RESULTS.md | What src / body checks |
|---|---|---|---|---|---|---|
| px4-conservation-poc | main | 2026-07-12T05:03:47Z | `17376ba859190bda94a7a5b1d7bda62eb4048e92` | no Cargo.toml (404); Python | 404 | sliding-window conservation ratios via a hard-coded `conservation_spectral` path (`detector.py:16-22`, `75`); demo |
| kernel-conservation | main | 2026-07-12T04:28:32Z | `524938ce3d01035bf11c442b729e7c0f63b4c001` | no Cargo.toml | 404 | heat-kernel trace `Σ exp(-β λ_i)` (`experiment.py:38-58`); demo |
| climate-conservation | main | 2026-07-12T03:39:39Z | `b8a445518114b4c2b2361042c6c998968ab3b255` | no Cargo.toml | 404 | neighbor-variance score `1 - local_var/total_var` (`climate_conservation.py:143-169`); demo |
| protein-conservation | main | 2026-07-12T05:03:33Z | `0ab3c59eb5961f8645ef970e1f4fddffce4de5f5` | no Cargo.toml | 404 | imports `conservation_ratio` / `spectral_gap` from a hard-coded SDK path (`protein_conservation.py:21-32`); demo |
| neural-conservation | main | 2026-07-12T04:51:04Z | `2e9803fb1885f5335ea86883ce216f794ec86a61` | no Cargo.toml | 404 | `CR = 1 - Var(L f)/Var(f)` (`experiment.py:135-152`); demo |
| mud-arena | main | 2026-08-21T23:05:31Z | `d8eace10ebb074053ce22352dd95df9f239b0552` | pyproject `mud-arena` `0.1.0` | 404 | prediction-vs-measurement tolerance tracker (`src/tolerance.py:1-16`); not a conservation residual |
| conservation-docs | main | 2026-07-12T03:51:29Z | `e14ad2e659ce34b856e5d00050d07715d4358ab2` | no Cargo.toml | 404 | prose papers; `UNIVERSAL-CONSERVATION-LAW.md:11` states a “Conservation Universal Theorem”; no checker in the fetched files |
| conservation-art | main | 2026-07-13T05:09:28Z | `c9d9e826d20ce44fdaae22e352087c82197876ca` | pyproject has ruff config, no `[project] version` | 404 | normalized Laplacian `L = I - D^{-1/2} A D^{-1/2}` (`src/graph_utils.py:13-27`); art demo |
| conservation-regime | main | 2026-07-12T03:52:01Z | `1d4446d14833b077f2900f4d8b5dc85ef2703c59` | no Cargo.toml; tree is `.gitignore`, `LICENSE`, `README.md` | 404 | README only: CR = λ₂/λ_max (`README.md:7`); no `src` |
| conservation-tomography | main | 2026-07-12T03:53:31Z | `8bd377aefd235445e46876dc98ba8c0d8738e2f1` | no Cargo.toml | 404 | inverse fit of a graph from eigenvalues and CRs (`tomography.py:3-4`, `55`); demo |
| conservation-music | main | 2026-07-12T03:51:55Z | `98ea75492f924fc9c33d67c5ebef8836de3304bb` | Cargo `conservation-music` `0.1.0` | 404 | weighted music CR from pitch/timing scores (`src/lib.rs:40-48`); demo |
| conservation-reproducibility | main | 2026-07-12T03:52:04Z | `82a88bfc2b3575aa956a643cbd4d4c3756f7f2dd` | no Cargo.toml | **200** | `RESULTS.md` prose claims; scripts named there are not in this tree |
| conservation-action | main | 2026-12-26T08:55:07Z | `806b603308373465fe830dfb74b2349c2ad83474` | no Cargo.toml | 404 | CI action calls `conservation_check` with γ, η (`action.yml:26-35`); no local residual |
| financial-conservation | main | 2026-07-12T04:02:25Z | `b88932e24488fa2aebdb1756188e1f08d0456a17` | no Cargo.toml | 404 | correlation CR (`financial_conservation.py:69-92`); local `spectral_gap = λ_max - λ_{n-1}` (`:120`) |
| conservation-checker | main | 2026-12-26T01:33:54Z | `83fefdc887d43013670270e2ccead4c00d1c2592` | Cargo `0.2.1` | 404 | one-sided `current >= initial - tolerance` (`src/lib.rs:61-62`, `171-176`) |
| conservation-guardian | main | 2026-07-13T05:23:12Z | `ae8ddee4fec6c1a620daee2e3c516f8ae37b2d76` | pyproject `0.2.0` | 404 | token/cost budget (`budget.py:38-47`); workflow demo |
| entropy-conservation | master | 2026-06-11T21:53:24Z | `c2af98d01ef6c745844ec1d564970565c362fb74` | Cargo `0.1.1` | 404 | Shannon entropy increase `d > 1e-12` flagged (`src/conservation.rs:56-62`) |
| oxide-conservation | master | 2026-12-27T08:34:00Z | `5324d4551f511171282cfa3f19098db1c018c998` | Cargo `0.2.1` | 404 | `|after-before|` vs caller `epsilon` (`src/lib.rs:97-105`); ternary Conserved/Approximate/Violated |
| ecosystem-conservation | main | 2026-07-12T03:58:56Z | `bd66315b8a433d090f46e138544c096dac870d5b` | no Cargo.toml | 404 | Rayleigh score `1 - (b^T L b)/(b^T b)/λ_max` (`ecosystem_conservation.py:228-253`); demo |

crates.io for the extra Rust names, HTTP 200, not yanked: `conservation-music` 0.1.0, `conservation-checker` 0.2.1, `entropy-conservation` 0.1.1, `oxide-conservation` 0.2.1, `conservation-spectral-topology` 0.1.0. [verified-by-fetch]

### Extra-hit quotes

conservation-checker one-sided budget residual:

```60:63:src/lib.rs
    fn conserved(&self) -> bool {
        self.current >= self.initial - self.tolerance
            || (self.tolerance == f64::INFINITY && !self.current.is_nan())
    }
```

oxide-conservation before/after residual:

```97:105:src/lib.rs
    pub fn check(law: ConservationLaw, before: f64, after: f64, epsilon: f64) -> Self {
        let delta = (after - before).abs();
        let verdict = if delta == 0.0 {
            Ternary::Conserved
        } else if delta.is_finite() && delta <= epsilon {
            Ternary::Approximate
        } else {
            Ternary::Violated
        };
```

entropy-conservation:

```56:62:src/conservation.rs
            let d = h_after - h_before;
            if d > 1e-12 {
                violations.push(EntropyViolation {
                    description: format!("entropy increased by {:.6} bits", d),
                    h_before,
                    h_after,
                    delta: d,
                });
            }
```

conservation-spectral-topology (sibling of the `-rs` repo) defines `spectral_gap` as the largest consecutive eigenvalue difference (`src/lib.rs:404-416`) and `conservation_ratio` as the variance of consecutive projected-attribute differences (`src/lib.rs:377-401`). [verified-by-fetch]

conservation-reproducibility `RESULTS.md:1-11` claims a tension-graph PC5 conservation ratio `0.0089` and `p < 0.001`. The tree fetched this pass contains `RESULTS.md`, `README.md`, `run_all.sh`, `Dockerfile`, `requirements.txt`, `LICENSE`, `.gitignore` — not the named experiment scripts. Those numeric claims are **[unverified]** as measurements; the file’s presence and text are **[verified-by-fetch]**. Line 36 says “Conservation laws hold in continuous dynamical extension.” That sentence is documentation. No fetched checker in this family implements that continuum claim.

protein-conservation and px4-conservation-poc import `conservation_spectral` from `/home/phoenix/.openclaw/workspace/conservation-spectral-python/src` (`protein_conservation.py:21`, `detector.py:16`). That path was not fetched. [verified-by-fetch] of the import line; the external SDK body is **[unverified]** here.

---

## Compact distinction table (named family)

| Repo | Conservation residual | Spectral gap | Demo | Certificate with refusal |
|---|---|---|---|---|
| conservation-spectral-core | edge-variation score, not a conserved-total residual | λ₂ (`src/conservation.rs:334`) | yes | no; `NotKnown` on repeated eigenvalue |
| conservation-spectral-topology-rs | `‖L f‖` leakage gate `1e-10` (`src/ecosystem.rs:64-73`) | coded as `λ_max - λ₂` (`src/ecosystem.rs:68`) | yes | no |
| conservation-spectral-v2 | alignment / Rayleigh score | coded as `λ₃ - λ₂` (`src/eigen.rs:64-69`) | yes | no |
| lau-conservation-spectral | T1/T3 eigenvalue-sum vs degree/`2|E|` (`src/conservation.rs:82-90`, `121-128`) | λ₂ (`src/eigen.rs:72`) | yes | no; `satisfied: false` |
| lau-conservation-laws | 1-D FV total drift `1e-12 * scale` (`src/finite_volume.rs:261-271`); two-state charge norm | Parseval L2 tracker, not a Laplacian gap | FV / Noether / CRDT checks | no typed refusal |
| conservation-sheaf-flow-rs | `|(L q)_v| < 1e-9` (`src/lib.rs:294-308`) | smallest non-zero sheaf eigenvalue (`src/lib.rs:518-521`) | flow / gap track | `SheafError` on input/stability only |
| wave-conservation | energy ratio `E_now/E_initial` (`src/wave.rs:135-138`) | uses λ₂ for speed; CR = λ₂/λₙ (`src/spectral.rs:153-161`) | yes | no |
| mixing-certificates | none | none (README points elsewhere for λ₂) | exact-TV helpers | **yes**: `certify` → `MixingCertificate` or `CannotCertify` (`src/lib.rs:313-376`) |

---

## 404 list

GitHub named lookups: **none**. [verified-by-fetch]

GitHub search-hit lookups (20 names): **none**. [verified-by-fetch]

GitHub `conservation-spectral-topology`: **none** (HTTP 200). [verified-by-fetch]

`RESULTS.md` HTTP 404 [verified-by-fetch]:
- conservation-spectral-core
- conservation-spectral-topology-rs
- conservation-spectral-v2
- lau-conservation-spectral
- lau-conservation-laws
- conservation-sheaf-flow-rs
- wave-conservation
- mixing-certificates
- conservation-spectral-topology
- px4-conservation-poc, kernel-conservation, climate-conservation, protein-conservation, neural-conservation, mud-arena, conservation-docs, conservation-art, conservation-regime, conservation-tomography, conservation-music, conservation-action, financial-conservation, conservation-checker, conservation-guardian, entropy-conservation, oxide-conservation, ecosystem-conservation

`RESULTS.md` HTTP 200: conservation-reproducibility only.

`Cargo.toml` HTTP 404 [verified-by-fetch]: px4-conservation-poc, kernel-conservation, climate-conservation, protein-conservation, neural-conservation, mud-arena, conservation-docs, conservation-art, conservation-regime, conservation-tomography, conservation-reproducibility, conservation-action, financial-conservation, conservation-guardian, ecosystem-conservation.

crates.io HTTP 404 [verified-by-fetch]:
- `conservation-spectral-topology-rs`
- `conservation_spectral_topology_rs`
- `conservation-sheaf-flow-rs`
- `conservation_sheaf_flow_rs`

crates.io package names that do exist: `conservation-spectral-topology` 0.1.0 (repository field points at `SuperInstance/conservation-spectral-topology`, not the `-rs` repo) and `conservation-sheaf-flow` 0.2.3 (repository field points at `SuperInstance/conservation-sheaf-flow-rs`). [verified-by-fetch]

No crates.io HTTP 403 on this pass. [verified-by-fetch]

---

## Limits of this lens

- Tests were not executed. Quoted tolerances are source literals.
- crates.io tarball bytes were not compared to GitHub HEAD on this pass.
- Search stopped at the first 20 of 204 hits.
- `conservation-docs` papers were sampled (`README.md`, `UNIVERSAL-CONSERVATION-LAW.md`, `PAPER-CONSERVATION-SPECTRAL.md`), not read cover to cover.
- Python experiment numbers in `results_summary.json` and plot titles were not re-run.
- This note does not certify a continuum conservation law, a discrete scheme as a continuum limit, or any Navier–Stokes residual.
