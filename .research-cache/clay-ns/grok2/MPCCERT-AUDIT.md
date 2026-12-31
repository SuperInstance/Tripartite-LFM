# MPCCERT-AUDIT — mpc-certified 0.1.0

Access date: 2026-12-31 UTC. Lane: grok2. Bounded D1–D5 read of the live crate. One-lens evidence, not a fleet verdict and not a Clay verdict.

The frontier note ranked `mpc-certified` first because `certified` is set inside the solver at `kkt < 1e-6`. This audit re-read the published tarball and GitHub HEAD, then ran the crate. `[measured]` means that read or that run. No vacuous fraction is invented. `ESTATE-AUDIT.md` and `NEXT-ESTATE-AUDIT-FRONTIER.md` were not edited.

## Verdict

**The flag is a self-graded threshold, not an independent certificate.** `[measured]`

`solve_warm` computes a gradient-mapping residual and a box violation, then writes `certified: kkt < 1e-6 && violation <= 1e-12` in the same function. The crate has no `fn verify`. A caller who receives `certified = true` is reading the solver’s own grade of the residual the solver just computed. That is D2.

The residual numbers themselves can be recomputed. The boolean is the part that is circular. A real certificate would recompute the residual from the problem and the returned inputs, outside the solve, and would refuse a flag that disagrees.

## Live sources

| source | identity | result |
|---|---|---|
| crates.io API | `mpc-certified` max `0.1.0`, not yanked, published 2026-12-27T23:30:06Z | `[measured]` |
| tarball | `https://static.crates.io/crates/mpc-certified/mpc-certified-0.1.0.crate` sha256 `21702a308263e0cf21b5f1bdf0b5b257f19a94bbc178ac2e0e6655cd6fbb3109` | matches the registry checksum `[measured]` |
| tarball vcs | `98adc7aa9cf0470e5f9ede0d26417c6f4d75cedd` | `[measured]` |
| GitHub HEAD | `SuperInstance/mpc-certified` default branch `main`, same commit, pushed 2026-12-27T16:11:27Z | `[measured]` |
| body match | tarball `README.md`, `src/lib.rs`, `CONTRACT.md`, `docs/PROVING-GROUND.md`, `examples/proving.rs` byte-identical to that commit | `[measured]` |
| manifest | tarball `Cargo.toml.orig` matches GitHub `Cargo.toml`; packaged `Cargo.toml` is the cargo-normalized copy | `[measured]` |
| `RESULTS.md` | GitHub raw URL returned HTTP 404 | `[measured]` |

Default features: none. Dependencies: none. `rust-version = 1.70`. `[measured]`

README lines 5–7 still say the crate is not yet on crates.io. The registry version is live. That status sentence is stale. `[measured]`

## Where the flag is written

Tarball and GitHub `src/lib.rs:250-281`. The comment at line 250 says `certificate: gradient mapping norm at u`. Lines 251–260 recompute the adjoint gradient at the returned `u`, take one projected step, and set `kkt` to the Euclidean norm of the gradient mapping. Lines 261–269 measure max box violation on that same `u`. Line 280 is:

```rust
certified: kkt < 1e-6 && violation <= 1e-12,
```

`[measured]`

`rg` over the published `src/lib.rs` finds no `fn verify`. The public surface is `solve`, `solve_warm`, and `step`. Each returns a `Solution` whose `certificate.certified` was filled in by `solve_warm`. `[measured]`

Crate docs lines 6–7: `` `certified` is a checkable claim, not a hope. `` README line 3: `` `certified` is checkable. `` Nothing in the crate checks a certificate that the solver did not just write. `[measured]`

`Certificate` fields are public. This audit constructed `Certificate { kkt_residual: 1.0, max_violation: 1.0, certified: true, ... }`. The type accepts it. No function rejects it. `[measured]`

## Run

`cargo test` on the extracted tarball: 3 unit tests passed, 1 doctest passed. `[measured]`

`cargo run --example proving` printed `first_u=-2.000000 kkt=1.580e-7 violation=0.000e0 objective=150.892496 iters=4585`. `docs/PROVING-GROUND.md:5` records KKT residual `1.6e-7`, violation `0`, objective `150.892496`, about 4.6k iterations. The re-run matches that printed precision. The proving-ground note does not print `certified`, and it prints no uncertified companion. `[measured]`

A separate probe linked the same tarball and printed the flag:

| fixture | certified | kkt | violation | iterations |
|---|---|---|---|---|
| README doctest, horizon 20, `x0=[1,0]` | true | 3.670503e-9 | 0 | 2067 |
| unit-test far state, horizon 30, `x0=[5,0]` | true | 1.579990e-7 | 0 | 4585 |
| unit-test unconstrained, horizon 50, bounds `±1e9` | true | 8.218515e-7 | 0 | 20000 |
| ill-conditioned, horizon 80, `R=1e-8`, `x0=[8,2]`, bounds `±2` | false | 1.885123e-5 | 0 | 20000 |

`[measured]`

Two-number companion for this probe, cold solves only: certified **3/4**, uncertified **1/4**, violation above `1e-12` **0/4**. The published crate prints no such pair. `[measured]`

The unconstrained fixture exhausted the 20,000-iteration cap and still set `certified = true`, because its KKT residual `8.218515e-7` is below `1e-6`. The stop rule at `src/lib.rs:246` is iterate change `< 1e-8`, not the certified threshold. `[measured]`

`Mpc::step` on the ill-conditioned state returned `certified=false`, `kkt=1.885123e-5`, `first_u=-2`, and next state `[8.19, 1.8]`. The closed-loop step applied the input. `[measured]`

## D1 — constructible failure, missing campaign count

The flag’s failure mode is constructible: KKT residual at or above `1e-6`, or box violation above `1e-12`. The ill-conditioned solve produced `certified=false` with KKT `1.885123e-5`. `[measured]`

The published README, CONTRACT, and proving-ground note name no campaign that tried that failure. PROVING-GROUND line 5 reports one successful residual. README line 20 says the certificate tells you when the solve has not converged, and prints no uncertified count beside a certified count. `RESULTS.md` is absent. The published companion stays **GAP**. `[measured]`

The unit test `certificate_holds_and_bounds_respected` does not assert `certified`. It asserts `kkt_residual < 1e-5` at `src/lib.rs:313`, a weaker bar than the flag’s `1e-6`. The only assertion of `certified` is the unconstrained fixture at line 340. `[measured]`

## D2 — circular grounding

Confirmed. The right `certified = true` is derived from `kkt` and `violation`, and both quantities are computed inside `solve_warm` from the same `u` that function just produced. The threshold `1e-6` and `1e-12` are fixed in that function. No second routine re-derives the residual from `(problem, inputs)` and compares it with the stored certificate. `[measured]`

The crate test at line 340 asserts `sol.certificate.certified` on the solver’s own return value. That assertion checks that the solver agreed with itself. `[measured]`

The gradient-mapping formula is a standard stationarity residual for a box-constrained step. Whether the printed KKT number equals an independent recomputation was not checked by a second implementation in this audit. That equality stays `[unverified]`. The circular part does not depend on it: even a correct residual becomes a self-grade when the same solve writes the boolean.

The step length is `1.0 / lipschitz`, and `lipschitz` is a 200-step power-iteration estimate at `src/lib.rs:132-148`, floored at `1e-12`. The certificate divides by that same step at line 257. The residual’s scale is the solver’s own estimate. `[measured]` for the code path. Whether the estimate is an upper bound on the Hessian eigenvalue is `[unverified]` here.

## D3 — refusal that the default path does not honor

CONTRACT line 11: `certified=false` is the refusal, and the caller must check it. `solve` returns `Solution` in every case. There is no error variant. `[measured]`

`step` at `src/lib.rs:288-292` calls `solve`, applies `first_input`, and does not read `certified`. On the ill-conditioned fixture, `step` returned a next state while `certified` was false. The named refusal does not stop the closed-loop path. `[measured]`

## D4 — published permission stronger than the body check

README line 1 says the crate “certifies its own solve.” Line 3 says `certified` is checkable. The body check is the solver writing the boolean. “Checkable” grants a permission the crate does not implement: a reader cannot hand the crate a solution and ask it to verify the flag. `[measured]`

The default closed-loop entry `step` grants a usable next state without consulting the flag. CONTRACT line 11 puts the check on the caller. The README API guide at line 13 lists `step` and does not say that `step` ignores `certified`. `[measured]`

## D5 — violation prohibition unreachable on the returned vector

Every FISTA update ends in `project`, and the returned `u` is the last projected iterate (`src/lib.rs:231`, `:244`, `:270-271`). The violation at lines 261–269 is then measured on a vector the solver has already clamped into the box. `[measured]`

On all four probe solves, including the uncertified one, `max_violation` was `0`. `[measured]` The violation half of `certified` did not decide any of those four flags. That the conjunct cannot fail for finite bounds on the default solve path is `[inferred]` from the projection order. A NaN input was not tried. `[unverified]`

README line 20 and CONTRACT line 9 say bounds are never violated. On the returned inputs, that sentence is a property of the clamp, not a check that can refuse a solve. `[inferred]`

## Two-number law

| published sentence | certified / success | companion | status |
|---|---|---|---|
| README line 3, certificate on every solution | no count | no refused or uncertified count | GAP |
| PROVING-GROUND line 5, KKT `1.6e-7`, violation `0` | one fixture | no uncertified fixture | GAP |
| CONTRACT line 9, unconstrained solve certified | one invariant | no count of solves that failed the flag | GAP |
| crate description, KKT certificate on every solve | no count | no count | GAP |

This audit’s probe pair, which the crate does not publish: certified 3/4, uncertified 1/4, violation failures 0/4. `[measured]`

## Minimal fix

Do not publish from this note. The crate change, if root wants one, is small:

1. Keep returning `kkt_residual`, `max_violation`, `objective`, and `iterations`. Stop letting `solve_warm` mint `certified`.
2. Add `verify(mpc, x0, inputs, certificate)` that recomputes the gradient mapping and the box violation from the problem and the returned inputs, and sets the flag only when the recomputed residual meets the published thresholds and matches the stored residual.
3. Make `step` return the verify result, and do not apply an input whose certificate fails verify.
4. Add the ill-conditioned fixture as a test that expects `certified = false`, and a planted input sequence whose stored flag is true while the residual is not. `verify` must reject that plant.
5. Print the proving-ground pair: certified count beside uncertified count, same campaign.
6. Either assert the published `1e-6` bar in `certificate_holds_and_bounds_respected`, or stop naming that weaker `1e-5` test as the certificate holding.

Until that split exists, a `certified = true` from this crate is the solver’s threshold on its own residual.

## Limits

- One architecture, one re-run of the published tests and the proving example, plus four probe solves.
- No independent second implementation of the KKT residual.
- No sweep of horizons, weights, or plants.
- GitHub `RESULTS.md` was 404. No other result file was opened beyond `docs/PROVING-GROUND.md`.
- The crate was not modified.
