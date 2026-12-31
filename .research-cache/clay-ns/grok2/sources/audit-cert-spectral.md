# Certificate-family audit: spectral / lattice / mixing / GGUF

Access date: **2026-12-30** (host local). Live fetch window: **2026-12-31T04:15:10Z** through **2026-12-31T04:19:59Z**.

Method: live `gh api repos/SuperInstance/<name>`, `commits/HEAD`, recursive git trees, `contents/RESULTS.md`, raw source bodies, crates.io API `https://crates.io/api/v1/crates/<name>`, and crates.io tarballs `https://static.crates.io/crates/<name>/<name>-<ver>.crate`. No clone. No git. No cargo test re-run. README numbers were not re-measured.

This note is one-lens file evidence, not a final conclusion. Tests were not executed here.

Labels: `[measured]` for live HTTP/API and file bytes; `[design]` for crate-stated numeric models; `[inferred]` only where a checker implication is drawn from those files.

---

## Compact table

| Repo | GitHub | HEAD | GitHub Cargo | crates.io | RESULTS.md | What is certified | Numeric split (file:line) |
|---|---|---|---|---|---|---|---|
| `certified-spectral-gap` | exists | `aff5d6c8934748bb4471d860d570952cc3f08b9c` | 0.1.1 | 0.1.1 HTTP 200, not yanked | absent (404) | residual enclosure of *an* eigenvalue of a dense symmetric matrix; graph path encloses normalized-Laplacian λ₂ and Cheeger bounds; `certified_connected` when `lo > 0` | all `f64`; `verify` unit-norm slack `1e-6`, residual slack `r*(1+1e-9)+1e-12` (`src/lib.rs:46-52`); no exact path |
| `spectral-gap` | exists | `50e74c8f214c9d2733b688deb5bd4ea3ee5a4c1b` | 0.1.2 | 0.1.2 HTTP 200, not yanked | absent (404) | Lanczos Ritz residual interval for graph λ₂; disconnected short-circuit `theta=0`; Cheeger from normalized λ₂; Fiedler sweep | all `f64`; no public `verify`; residual from Lanczos (`src/lib.rs:319-347`); tests pad enclosure by `1e-9` (`src/lib.rs:583`); Lanczos stop `beta < 1e-13` (`src/lib.rs:293`) |
| `lll-certified` | exists | `9c99a665b57e164cb0954acada6fa6cfa77394c7` | 0.1.0 | 0.1.0 HTTP 200, not yanked | absent (404) | unimodular transform `U * B_in = B_out` and `det U = ±1`; size-reduction and Lovász reducedness | **split:** identity exact `i128` (`src/lib.rs:129-140`); reducedness `f64` with `1e-6` (`src/lib.rs:142-154`); GS in `f64` (`src/lib.rs:40-61`) |
| `mpc-certified` | exists | `98adc7aa9cf0470e5f9ede0d26417c6f4d75cedd` | 0.1.0 | 0.1.0 HTTP 200, not yanked | absent (404); `docs/PROVING-GROUND.md` present | KKT gradient-mapping residual, max box violation, objective, `certified` flag on each FISTA solve | all `f64`; `certified: kkt < 1e-6 && violation <= 1e-12` (`src/lib.rs:280`); no independent `verify` |
| `mixing-certificates` | exists | `10c4358ab2f465410cd7528f25618fab11162c00` | 0.1.1 | 0.1.1 HTTP 200, not yanked | absent (404) | Doeblin / Dobrushin mixing-time upper bound, or `CannotCertify`; `exact_tv` / `exact_t_mix` as small-chain ground truth | all `f64`; row-sum and `verify` tolerance `1e-9` (`src/lib.rs:87`, `111`, `382-394`); docs say Doeblin “computed exactly” (`src/lib.rs:17-18`) while the sums are `f64` |
| `info-geometry-cert` | exists | `944a13880e55d60bdf3bb1d273b13ac0c1fa15f9` | 0.1.0 | 0.1.0 HTTP 200, not yanked | absent (404) | projection constraint/simplex residuals; Pythagorean residual; geodesic/divergence numerics on the simplex | all `f64`; simplex gate `1e-9` (`src/lib.rs:65-68`); Newton stop `1e-13` (`src/lib.rs:353`, `433`); `ProjectionCert::ok(tol)` (`src/lib.rs:310-311`); README: “numeric residuals (f64), not formal proofs” (`README.md:51`) |
| `root-lattices` | exists | `bc4175ca714cfab433a1b44a2e3288d362793da5` | 0.1.3 | 0.1.3 HTTP 200, not yanked | absent (404) | CVP certificate for A_n / D_n / E8: membership, distance, covering radius, root-neighbour local optimality | **split:** `contains` rounds with `1e-9` then exact `i128` sum/parity (`src/lib.rs:117-137`); `contains_exact` / `contains_exact_half` exact `i128` (`src/lib.rs:161-197`); `verify` `f64` `1e-9` plus fail-closed at `2^53` (`src/lib.rs:317-353`) |
| `fleet-cert` | exists | `e7dbe1fe7223705a680d10f9923649b9b071bdf2` | 0.1.0 | 0.1.0 HTTP 200, not yanked | absent (404) | per-element quantization-error enclosure for Q4_0/Q4_1/Q5_0/Q5_1/Q8_0 blocks; SHA-256 digest; GGUF file certificate under default `gguf` feature | **exact path:** bound arithmetic has no floating-point ops (`src/lib.rs:26-41`); `verify_certificate` requires exact interval equality (`src/cert.rs:121-157`); decoder slack is half-ulp carried as rationals (`src/block.rs:351-374`) |
| `weight-audit-kit` | exists | `ba59eed8d9db767c6a88b188a08a3168aa6245a0` | 0.1.0 | 0.1.0 HTTP 200, not yanked | **present** (`RESULTS.md` HTTP 200) | fixture pipeline: journal chain, merge provenance, `fidelity-cert` block enclosures vs scaled budget, verdict record, MAV2 tree digest | certify stage uses `fidelity-cert` + `interval-core` (`src/pipeline.rs:406-458`); budget `i128` (`src/pipeline.rs:53`); RESULTS fixture: 2 certified blocks, 64 element intervals, accumulated error `7568623616` vs budget `1099511627776` (`RESULTS.md:24-25`) |

None of the nine GitHub lookups returned 404. None of the nine crates.io lookups returned 403 or 404 on this pass.

Published tarball `src/lib.rs` (and the other compared bodies listed below) matched GitHub HEAD bytes for all nine crates. `.cargo_vcs_info.json` git sha matched HEAD for the seven crates that ship that file. `root-lattices` 0.1.3 and `weight-audit-kit` 0.1.0 tarballs have no `.cargo_vcs_info.json`; their compared source files still matched HEAD.

---

## Fetch ledger [measured]

GitHub repo metadata and HEAD, fetched 2026-12-31T04:15:10Z–04:15:53Z:

| Repo | default | pushed_at | HEAD date | HEAD message |
|---|---|---|---|---|
| certified-spectral-gap | main | 2026-12-27T11:01:54Z | 2026-12-27T10:56:11Z | docs: agent-facing routing … + patch bump |
| spectral-gap | main | 2026-12-27T15:14:28Z | 2026-12-27T15:14:26Z | docs: CONTRACT.md complete … patch bump 0.1.2 |
| lll-certified | main | 2026-12-27T11:23:37Z | 2026-12-27T11:23:32Z | lll-certified 0.1.0: certificates-and-honesty family |
| mpc-certified | main | 2026-12-27T16:11:27Z | 2026-12-27T16:11:22Z | mpc-certified 0.1.0: zero-dep MIT … |
| mixing-certificates | main | 2026-12-27T11:02:09Z | 2026-12-27T11:02:06Z | docs: agent-facing routing … + patch bump |
| info-geometry-cert | main | 2026-12-27T12:55:55Z | 2026-12-27T12:55:37Z | feat: info-geometry-cert 0.1.0 … |
| root-lattices | main | 2026-12-31T00:41:12Z | 2026-12-31T00:41:11Z | root-lattices 0.1.3: exact i128 membership … |
| fleet-cert | main | 2026-12-30T23:16:03Z | 2026-12-30T23:15:18Z | fleet-cert 0.1.0: fidelity-cert interval core + gguf-mmap … |
| weight-audit-kit | main | 2026-12-30T18:03:23Z | 2026-12-30T18:03:18Z | weight-audit-kit v0.1.0 (crates.io release snapshot) |

crates.io API, first pass during this audit, then reconfirmed HTTP 200 at 2026-12-31T04:19:43Z:

| Crate | max_version | versions | yanked | created_at of max |
|---|---|---|---|---|
| certified-spectral-gap | 0.1.1 | 0.1.1 | false | 2026-12-27T12:54:03.120745Z |
| spectral-gap | 0.1.2 | 0.1.0, 0.1.1, 0.1.2 | false | 2026-12-27T16:04:39.990732Z |
| lll-certified | 0.1.0 | 0.1.0 | false | 2026-12-27T17:23:44.824193Z |
| mpc-certified | 0.1.0 | 0.1.0 | false | 2026-12-27T23:30:06.313767Z |
| mixing-certificates | 0.1.1 | 0.1.1 | false | 2026-12-27T14:44:50.361013Z |
| info-geometry-cert | 0.1.0 | 0.1.0 | false | 2026-12-27T19:48:13.504379Z |
| root-lattices | 0.1.3 | 0.1.0–0.1.3 | false | 2026-12-31T00:40:52.712014Z |
| fleet-cert | 0.1.0 | 0.1.0 | false | 2026-12-30T23:21:37.379162Z |
| weight-audit-kit | 0.1.0 | 0.1.0 | false | 2026-12-30T18:02:50.364491Z |

`RESULTS.md` contents API at HEAD, 2026-12-31T04:19:34Z: eight repos HTTP 404; `weight-audit-kit` HTTP 200.

---

## 1. certified-spectral-gap

- GitHub: exists, public, Rust, `main`. HEAD `aff5d6c8934748bb4471d860d570952cc3f08b9c`. [measured]
- Tree (11 blobs): `.github/workflows/ci.yml`, `Cargo.toml`, `README.md`, `examples/demo.rs`, `src/lib.rs`. No `RESULTS.md`. [measured]
- Cargo: `version = "0.1.1"`, empty `[dependencies]`. crates.io 0.1.1. Tarball `src/lib.rs` MATCH HEAD. vcs sha MATCH HEAD. [measured]
- Certified object: `EigenCertificate { theta, vector, residual }` with interval `[theta-residual, theta+residual]`; `GapCertificate` adds Cheeger endpoints and `certified_connected`. README: residual theorem guarantees *an* eigenvalue in the interval; λ₂ identification is “documented, not hidden” (`README.md:17`). [measured]
- Independent check: `EigenCertificate::verify` recomputes residual from matvec. [measured]

```46:52:src/lib.rs
    pub fn verify(&self, m: &SymMatrix) -> bool {
        let av = m.matvec(&self.vector);
        let norm_v: f64 = self.vector.iter().map(|x| x * x).sum::<f64>().sqrt();
        if (norm_v - 1.0).abs() > 1e-6 { return false; }
        let r: f64 = av.iter().zip(&self.vector)
            .map(|(a, v)| (a - self.theta * v).powi(2)).sum::<f64>().sqrt();
        r <= self.residual * (1.0 + 1e-9) + 1e-12
```

- Numeric model: dense `Vec<f64>` (`src/lib.rs:18`). No `i128` / rational / interval path in the tree. [measured]
- Tests pad K8 enclosure by `1e-9` (`src/lib.rs:161`); disconnected test uses `lo <= 1e-6` (`src/lib.rs:150`). C20 enclosure test has no pad (`src/lib.rs:140`). [measured]
- `certified_connected: lo > 0.0` (`src/lib.rs:107`). [measured]

---

## 2. spectral-gap

- GitHub: exists. HEAD `50e74c8f214c9d2733b688deb5bd4ea3ee5a4c1b`. [measured]
- Tree: `CONTRACT.md`, `Cargo.toml`, `README.md`, three examples, `src/lib.rs`. No `RESULTS.md`. [measured]
- Cargo 0.1.2, empty deps. crates.io 0.1.2. Tarball `src/lib.rs` MATCH HEAD. [measured]
- Certified object: `GapEstimate { theta, residual, lower, upper, next_theta, separated, … }`. Crate docs: a true eigenvalue lies in `[theta - residual, theta + residual]` (`src/lib.rs:11-12`). Disconnected graphs return `theta = 0`, `residual = 0` with component count (`src/lib.rs:209-233`). [measured]
- No public `verify` in `src/lib.rs`. Residual is the Lanczos formula `|beta_k * last Ritz component|` (`src/lib.rs:319-322`), not an independent matvec recompute. [measured]
- Numeric model: all `f64`. Lanczos stops at `beta < 1e-13` (`src/lib.rs:293`). Jacobi off-diagonal stop `1e-14` (`src/lib.rs:497`). Tests: `certificate_interval_contains_truth` accepts `lower - 1e-9` / `upper + 1e-9` (`src/lib.rs:583`). README worked asserts use `1e-9` (`README.md` cycle example; `src/lib.rs:38-39`). [measured]
- Exact claim in docs: disconnected `lambda2 = 0` exactly (`src/lib.rs:23-24`; `README.md:13-14`). That path writes the zeros; it does not run a residual check. [measured]

---

## 3. lll-certified

- GitHub: exists. HEAD `9c99a665b57e164cb0954acada6fa6cfa77394c7`. [measured]
- Tree: `CONTRACT.md`, `Cargo.toml`, `README.md`, `examples/demo.rs`, `src/lib.rs`. No `RESULTS.md`. [measured]
- Cargo 0.1.0. crates.io 0.1.0. Tarball MATCH HEAD. [measured]
- Certified object: `LllCertificate` with reduced basis, transform `U`, `delta`, Hermite factor, orthogonality defect, swap count. `verify` returns `Err(reason)` naming the first failed check (`src/lib.rs:124`). [measured]

Exact half:

```129:140:src/lib.rs
    // Exact: U * B_in == B_out.
    for i in 0..n {
        for c in 0..basis_in[0].len() {
            let s: i128 = (0..n).map(|j| cert.transform[i][j] * basis_in[j][c]).sum();
            if s != cert.basis[i][c] {
                return Err(format!("transform mismatch at ({i},{c}): {s} != {}", cert.basis[i][c]));
            }
        }
    }
    // Exact: det U = ±1 (Bareiss fraction-free elimination).
    if bareiss_det(&cert.transform).abs() != 1 {
```

Tolerance half:

```142:154:src/lib.rs
    // Reducedness (float, tol 1e-6 relative).
    let (mu, bs) = gram_schmidt(&cert.basis);
    for i in 0..n {
        for j in 0..i {
            if mu[i][j].abs() > 0.5 + 1e-6 {
                return Err(format!("not size-reduced: mu[{i}][{j}]={}", mu[i][j]));
            }
        }
    }
    for i in 1..n {
        let bk: f64 = bs[i].iter().map(|x| x * x).sum();
        let bk1: f64 = bs[i - 1].iter().map(|x| x * x).sum();
        if bk < (cert.delta - mu[i][i - 1] * mu[i][i - 1]) * bk1 * (1.0 - 1e-6) {
```

- CONTRACT: “U * B_in = B_out exactly (i128), det U = +-1 exactly; size-reduction and Lovasz verified in f64 with 1e-6 tolerance.” (`CONTRACT.md:3`). [measured]
- Gram–Schmidt and Hermite/defect numbers are `f64` (`src/lib.rs:13-16`, `40-66`, `105-113`). [measured]

---

## 4. mpc-certified

- GitHub: exists. HEAD `98adc7aa9cf0470e5f9ede0d26417c6f4d75cedd`. [measured]
- Tree: `CONTRACT.md`, `Cargo.toml`, `README.md`, `docs/PROVING-GROUND.md`, `examples/proving.rs`, `src/lib.rs`. No `RESULTS.md`. [measured]
- Cargo 0.1.0. crates.io 0.1.0. Tarball MATCH HEAD. README still says “Not yet on crates.io at first push” (`README.md:5-6`); live crates.io is 0.1.0. [measured]
- Certified object: `Certificate { kkt_residual, max_violation, objective, iterations, certified }` on every `Solution`. CONTRACT: `certified=false` is the refusal (`CONTRACT.md:11`). [measured]
- No `fn verify` in `src/lib.rs`. The `certified` bit is written by the solver. [measured]

```274:281:src/lib.rs
            certificate: Certificate {
                kkt_residual: kkt,
                max_violation: violation,
                objective: cost,
                iterations,
                certified: kkt < 1e-6 && violation <= 1e-12,
            },
```

- Numeric model: `System` matrices and all residuals are `f64` (`src/lib.rs:28-39`). FISTA stop `change < 1e-8` (`src/lib.rs:246`). No exact/rational path. [measured]
- `docs/PROVING-GROUND.md:5` records a double-integrator run (KKT residual `1.6e-7`, violation 0). Not re-measured here. [measured] file present; numbers `[unverified]` by re-run.

---

## 5. mixing-certificates

- GitHub: exists. HEAD `10c4358ab2f465410cd7528f25618fab11162c00`. [measured]
- Tree: `CHANGELOG.md`, `Cargo.toml`, `README.md`, `docs/SYNERGY.md`, `examples/gossip.rs`, `src/lib.rs`, `tests/certificates.rs`. No `RESULTS.md`. [measured]
- Cargo 0.1.1. crates.io 0.1.1. Tarball MATCH HEAD. [measured]
- Certified object: `MixingCertificate` with method (Doeblin lag `m` or Dobrushin), constant, `eps`, `t_mix_bound`. Failure is `CannotCertify`. `verify(chain, cert)` recomputes the constant. [measured]
- README: “constants are computed in `f64` with validation tolerance `1e-9`; certificates verify to the same tolerance. This is numerical certification, not interval-arithmetic proof.” (`README.md:78-80`). [measured]

```87:87:src/lib.rs
const TOL: f64 = 1e-9;
```

```111:112:src/lib.rs
            if (sum - 1.0).abs() > 1e-9 {
                return Err(ChainError::RowNotStochastic { i, sum });
```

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

- Docs name `exact_tv` / `exact_t_mix` and say Doeblin ε is “computed exactly” (`src/lib.rs:17-18`, `21-24`, `185-203`). Implementation is `f64` matrix powers, `f64` TV, and `f64` min-sums (`src/lib.rs:188-215`). There is no integer/rational chain type. [measured]
- Stationary iteration rejects `pi` entries `< -1e-7` (`src/lib.rs:179`). Linear solve pivot `< 1e-12` (`src/lib.rs:435`). [measured]

---

## 6. info-geometry-cert

- GitHub: exists. HEAD `944a13880e55d60bdf3bb1d273b13ac0c1fa15f9`. [measured]
- Tree: `CONTRACT.md`, `Cargo.toml`, `README.md`, `examples/proving_ground.rs`, `src/lib.rs`. No `RESULTS.md`. [measured]
- Cargo 0.1.0. crates.io 0.1.0. Tarball MATCH HEAD. [measured]
- Certified object: `ProjectionCert { constraint_residual, simplex_residual, iterations }` plus callable `pythagorean_residual`. No crate-level `verify` that re-derives a stored certificate from inputs alone; `ok(tol)` is a caller-chosen residual gate. [measured]

```65:68:src/lib.rs
fn check_simplex(p: &[f64], name: &str) -> Result<()> {
    if p.is_empty()
        || p.iter().any(|v| !v.is_finite() || *v < 0.0)
        || (p.iter().sum::<f64>() - 1.0).abs() > 1e-9
```

```310:311:src/lib.rs
    pub fn ok(&self, tol: f64) -> bool {
        self.constraint_residual < tol && self.simplex_residual < tol
```

- Newton success threshold `res < 1e-13` (`src/lib.rs:353` m-flat, `src/lib.rs:433` e-flat). Linear solve pivot `< 1e-14` (`src/lib.rs:249`). Tests call `cert.ok(1e-12)` (`src/lib.rs:620`, `636`). [measured]
- README Limits: “Certificates are numeric residuals (f64), not formal proofs.” (`README.md:51`). CONTRACT Non-guarantees: “f64 residuals, not exact proofs.” (`CONTRACT.md:15`). CONTRACT invariant: returned distributions sum to 1 within `1e-12` (`CONTRACT.md:18`). [measured]
- No exact/rational path in the tree. [measured]

---

## 7. root-lattices

### Live GitHub / crates.io

- GitHub: exists. HEAD `bc4175ca714cfab433a1b44a2e3288d362793da5`, pushed 2026-12-31T00:41:12Z. [measured]
- Tree: `CHANGELOG.md`, `CONTRACT.md`, generated `Cargo.toml`, `Cargo.toml.orig`, `README.md`, `examples/demo.rs`, `src/lib.rs`, `tests/ob05_findings.rs`, `tests/p253_cert_soundness.rs`. No `RESULTS.md`. [measured]
- GitHub `Cargo.toml` is cargo-normalized, `version = "0.1.3"`. crates.io max 0.1.3, published 2026-12-31T00:40:52Z. Tarball MATCH HEAD for `src/lib.rs`, `README.md`, `CONTRACT.md`, both tests, `Cargo.toml.orig`. [measured]
- Certified object: `CvpCertificate { lattice, point, dist2, covering_radius }`. `verify` re-checks membership, stored vs recomputed `dist2`, covering-radius bound, and root-neighbour local optimality (`src/lib.rs:37-44`, `317-353`). [measured]

Live 0.1.3 split:

```117:137:src/lib.rs
    pub fn contains(&self, x: &[f64]) -> bool {
        if x.len() != self.dim() {
            return false;
        }
        let int = |v: f64| (v - v.round()).abs() < 1e-9;
        let half = |v: f64| ((v - 0.5) - (v - 0.5).round()).abs() < 1e-9;
        match self {
            // The zero-sum and parity tests run on the EXACT integer sum of
            // the rounded coordinates (i128), never on an f64 running sum:
            ...
            Lattice::A(_) => x.iter().all(|&v| int(v)) && exact_int_sum(x) == Some(0),
            Lattice::D(_) => x.iter().all(|&v| int(v)) && exact_int_parity(x) == Some(0),
            Lattice::E8 => {
                let d8 = Lattice::D(8).contains(x);
                let coset = x.iter().all(|&v| half(v))
                    && exact_int_parity(&x.iter().map(|v| v - 0.5).collect::<Vec<f64>>()[..])
                        == Some(0);
```

```161:168:src/lib.rs
    pub fn contains_exact(&self, x: &[i128]) -> bool {
        if x.len() != self.dim() {
            return false;
        }
        match self {
            // A sum that overflows i128 is nonzero, so it is not in A_n.
            Lattice::A(_) => x.iter().try_fold(0i128, |a, &b| a.checked_add(b)) == Some(0),
            Lattice::D(_) | Lattice::E8 => sum_parity(x) == 0,
```

```317:353:src/lib.rs
    pub fn verify(&self, query: &[f64]) -> bool {
        if !self.lattice.contains(&self.point) {
            return false;
        }
        // Scale guard: at coordinate magnitudes at or above 2^53 an f64
        // cannot represent +-1 steps ...
        let too_big = |v: &f64| v.abs() >= 9_007_199_254_740_992.0;
        if self.point.iter().any(too_big) || query.iter().any(too_big) {
            return false;
        }
        ...
        if (d2 - self.dist2).abs() > 1e-9 {
            return false;
        }
        if d2.sqrt() > self.covering_radius + 1e-9 {
            return false;
        }
        ...
            if dist2(query, &cand) < d2 - 1e-9 {
                return false;
            }
```

- CONTRACT numeric model still states `contains` / `verify` use `1e-9`, and `contains_exact*` are exact (`CONTRACT.md:7`). It does not mention the 2^53 guard. Live crate docs and CHANGELOG 0.1.3 do (`src/lib.rs:25-31`; `CHANGELOG.md:7-23`). [measured]
- Coordinates, covering radius, `dist2`, and `verify` arithmetic remain `f64`. [measured]

### Local tree `/home/proart/repofix2/sync/repos/root-lattices`

Present. [measured]

| Path | Local | Live HEAD 0.1.3 |
|---|---|---|
| `Cargo.toml` version | **0.1.0** | **0.1.3** |
| `src/lib.rs` | 18302 bytes, sha256 prefix `b0a5a05cb171` | 21872 bytes, `5bf2dfe402f1` DIFF |
| `README.md` | DIFF | live |
| `CHANGELOG.md` | stops at 0.1.1 | includes 0.1.3 |
| `CONTRACT.md` | MATCH | MATCH |
| `tests/ob05_findings.rs` | MATCH live | MATCH |
| `tests/p253_cert_soundness.rs` | **absent** | present |
| `RESULTS.md` | absent | absent |

Local `src/lib.rs` crate docs: “Coordinates are `f64`; membership and certificate checks use a `1e-9` tolerance.” (`/home/proart/repofix2/sync/repos/root-lattices/src/lib.rs:1-3`). Local `contains` uses an `f64` running sum (`local src/lib.rs:119-121`). Local `verify` has the `1e-9` checks (`local src/lib.rs:307-316`) and **no** 2^53 scale guard. Local tree is the 0.1.0/0.1.1-era source, not live 0.1.3. [measured]

Local split still present: `contains` / `verify` at `1e-9` (`local src/lib.rs:112-121`, `292-316`); `contains_exact` / `contains_exact_half` exact `i128` (`local src/lib.rs:152-188`). [measured]

---

## 8. fleet-cert

- GitHub: exists. HEAD `e7dbe1fe7223705a680d10f9923649b9b071bdf2`. [measured]
- Tree: interval core modules `block`, `bound`, `cert`, `error`, `float`, `format`, `rational`, `sha256`; GGUF/CLI `gguf`, `schema`, `main`; schema JSON; tests including `mvp_enclosure.rs`, `certificate_verify.rs`, `gguf_cert.rs`. No `RESULTS.md`. [measured]
- Cargo 0.1.0. deps `interval-core = "0.1"`, optional `gguf-mmap = "0.2"`. Default features `["gguf"]`. crates.io 0.1.0. Compared core sources MATCH HEAD. [measured]
- Certified object: per-element error interval `[low, high]` as exact dyadic `Bound`, plus block SHA-256, scale bits, `max_bound`. File layer issues `fleet-cert/v1` JSON. README: K-quant super-blocks are outside 0.1.0 certified scope (`README.md:54-56`, `78`). [measured]
- `#![cfg_attr(not(feature = "gguf"), no_std)]` (`src/lib.rs:74`). [measured]

Exact vs float:

```26:41:src/lib.rs
//! The bound path contains no floating-point arithmetic at all.
//!
//! 1. The scale and the minimum are read from the block as binary16 bit
//!    patterns and expanded to exact rationals. ...
//! 3. The decoder's own arithmetic is allowed to round. Each step ...
//!    is bounded by half a unit in the last place of the format the values
//!    are materialised in. That slack is what widens the certified interval.
//! 4. The interval itself is computed with outward rounding, in a scaled
//!    integer domain whose unit is `2^-32` of the block scale, using the
//!    interval arithmetic of `interval-core`.
```

```121:157:src/cert.rs
/// The check is complete: the digest must match the block, and every
/// certified interval must be exactly the interval the crate recomputes
/// from the same block and the same values.
pub fn verify_certificate(
    ...
        if stored.index != fresh.index || stored.low != fresh.low || stored.high != fresh.high {
            return Err(CertError::BoundMismatch { index });
        }
    }
    if recomputed.max_bound != certificate.max_bound {
        return Err(CertError::MaxBoundMismatch);
    }
```

- `src/float.rs:1-6`: floating-point values enter as bit patterns and leave as exact rationals; the bound never evaluates a floating-point expression. [measured]
- Decoder slack is half-ulp of binary32, plus binary16 headroom when `dest == F16` (`src/block.rs:351-374`). That slack is a rational enclosure of rounding, not an `f64` `1e-9` acceptance band. [measured]
- README inherits fidelity-cert claim “0 enclosure escapes over 3.2M elements” (`README.md:21-22`). Not re-measured here. [unverified] by re-run.

---

## 9. weight-audit-kit

- GitHub: exists. HEAD `ba59eed8d9db767c6a88b188a08a3168aa6245a0`. [measured]
- Tree includes `RESULTS.md`, `kit-demo/` artifacts, pipeline sources, two integration tests. [measured]
- Cargo 0.1.0. Exact pins: `fidelity-cert = "=0.1.1"`, `interval-core = "=0.1.2"`, `manifest-audit-verifier = "=0.1.1"`, `tensor-region-merge = "=0.1.1"`, `verdict-weight = "=0.1.1"`, `weight-journal = "=0.1.2"`; optional `gguf-mmap = "0.1"`. crates.io 0.1.0. Compared sources and `RESULTS.md` MATCH HEAD. [measured]
- Certified object: composition of journal hash-chain, merge provenance, per-block `fidelity-cert` enclosures accumulated into an `interval-core` interval against a scaled budget, `verdict-log/run/v1`, MAV2 manifest. `verify_demo_tree` re-checks the written tree (`src/verify.rs:41`). [measured]

```406:458:src/pipeline.rs
    // Stage 4: certify the surviving edits.
    ...
        let certificate =
            fidelity_cert::certify_block(fixture.kind, &edit.bytes, &edit.values, fixture.dest)
        ...
        let verification = fidelity_cert::verify_certificate(
            &certificate,
            fixture.kind,
            &edit.bytes,
            &edit.values,
            fixture.dest,
        )
        ...
        accumulated = accumulated
            .add(
                Interval::new(0, scaled)
        ...
        if accumulated.high > budget {
            return Err(PipelineError::CertOutOfBound {
```

- Budget domain is `i128` (`src/pipeline.rs:53`, `DEFAULT_BUDGET_SCALED = 1 << 40`). `bound_to_scaled` rounds outward (`src/pipeline.rs:220-238`). No `f64` tolerance gate on the certify stage. [measured]
- RESULTS present. Header `RESULTS — weight-audit-kit 0.1.0`, date 2026-12-30 AKST (`RESULTS.md:1-3`). Clean-run measured line: “certified blocks: 2”, “accumulated certified error: 7568623616 (budget 1099511627776)” (`RESULTS.md:24-25`). Tamper exits 1 and names `artifacts/merge-report.json` (`RESULTS.md:50-59`). Limits: fixture-level only; Q4_0; live-gguf pending (`RESULTS.md:154-161`). Numbers in RESULTS were not re-run here. [measured] file; figures `[unverified]` by re-run.
- `src/lib.rs:33-36`: composition proven at fixture level; tensor synthetic. [measured]

---

## Cross-cuts [measured] / [inferred]

1. **RESULTS.md** is present only on `weight-audit-kit`. The other eight trees have no `RESULTS.md` at HEAD. `mpc-certified` has `docs/PROVING-GROUND.md`; that is not `RESULTS.md`.
2. **Exact vs tolerance split is crate-local:**
   - exact-leaning: `fleet-cert` (rational + outward intervals + exact recompute), `weight-audit-kit` certify stage (via `fidelity-cert` / `interval-core`).
   - explicit split: `lll-certified` (exact `i128` identity, `f64` `1e-6` reducedness); `root-lattices` 0.1.3 (tolerance round + exact `i128` sum/parity + exact integer APIs; `verify` still `f64` `1e-9` below `2^53`).
   - `f64` residual / tolerance only: `certified-spectral-gap`, `spectral-gap`, `mpc-certified`, `mixing-certificates`, `info-geometry-cert`.
3. **Independent checkers:** present as public `verify` / `verify_certificate` on certified-spectral-gap, lll-certified, mixing-certificates, root-lattices, fleet-cert, weight-audit-kit. `spectral-gap` emits a residual interval with no public recompute. `mpc-certified` writes `certified` inside the solver. `info-geometry-cert` returns residuals; `ok(tol)` is caller-thresholded.
4. **Local `root-lattices` must not be read as live 0.1.3.** Live membership sums are exact `i128`; local 0.1.0 still sums in `f64`.
5. Graph λ₂ certificates here are discrete Laplacian residuals. They are not continuum operator certificates. [inferred] from crate scope statements and source types.

---

## Byte-match notes [measured]

Compared GitHub HEAD vs crates.io max tarball:

- certified-spectral-gap 0.1.1: `src/lib.rs`, `README.md` MATCH; vcs `aff5d6c8…`
- spectral-gap 0.1.2: `src/lib.rs`, `README.md`, `CONTRACT.md` MATCH; vcs `50e74c8f…`
- lll-certified 0.1.0: `src/lib.rs`, `README.md`, `CONTRACT.md` MATCH; vcs `9c99a665…`
- mpc-certified 0.1.0: `src/lib.rs`, `README.md`, `CONTRACT.md` MATCH; vcs `98adc7aa…`
- mixing-certificates 0.1.1: `src/lib.rs`, `README.md`, `tests/certificates.rs` MATCH; vcs `10c4358a…`
- info-geometry-cert 0.1.0: `src/lib.rs`, `README.md`, `CONTRACT.md` MATCH; vcs `944a1388…`
- root-lattices 0.1.3: `src/lib.rs`, `README.md`, `CONTRACT.md`, both tests, `Cargo.toml.orig` MATCH; no vcs json
- fleet-cert 0.1.0: `src/lib.rs`, `block.rs`, `bound.rs`, `cert.rs`, `float.rs`, `rational.rs`, `README.md` MATCH; vcs `e7dbe1fe…`
- weight-audit-kit 0.1.0: `src/lib.rs`, `pipeline.rs`, `verify.rs`, `README.md`, `RESULTS.md` MATCH; no vcs json

Line citations above are from those matched bodies.
