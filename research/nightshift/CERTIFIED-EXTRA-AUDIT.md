# CERTIFIED-EXTRA-AUDIT — LLL, MPC, information geometry

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T04:33:47Z–04:35:29Z. Method: `gh api` metadata and contents; crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

## Verdict `[verified-by-fetch]`

Three live crates return numeric receipts. `lll-certified` proves lattice identity in `i128` and checks reducedness in `f64`. `mpc-certified` and `info-geometry-cert` return `f64` residuals. None is a Navier–Stokes residual certificate. `RESULTS.md` returned HTTP 404 on all three.

## Family table `[verified-by-fetch]`

| Crate | GitHub / crates.io | What source certifies | Arithmetic | Limit named in source |
|---|---|---|---|---|
| `lll-certified` | 0.1.0 / 0.1.0 | `verify` rechecks `U * B_in = B_out`, `det U = ±1`, size-reduction, Lovász (`src/lib.rs:124-157`) | identity exact `i128`; reducedness `f64` tol `1e-6` (`src/lib.rs:142-154`) | small/medium bases; docs say use fplll for cryptographic size (`src/lib.rs:18-20`) |
| `mpc-certified` | 0.1.0 / 0.1.0 | KKT residual, max violation, `certified: kkt < 1e-6 && violation <= 1e-12` (`src/lib.rs:280`) | f64 | linear dynamics, box input constraints (`README.md:19-20`) |
| `info-geometry-cert` | 0.1.0 / 0.1.0 | projection / KKT residuals on the probability simplex (`src/lib.rs:6-8`) | f64; simplex sum tol `1e-9` (`src/lib.rs:68`) | README line 51: certificates are numeric residuals, not formal proofs |

## Drift `[verified-by-fetch]`

- `mpc-certified` README lines 5-6 still say `Not yet on crates.io at first push`. crates.io 0.1.0 is live, repository `https://github.com/SuperInstance/mpc-certified`.
- `lll-certified` docs state the honesty split: lattice identity exact, reducedness floating-point.

## Gaps

- Tests were not re-run.
- No crate in this set emits an NS residual band.

## Seams

1. `lll-certified` is the exact-identity pattern a later residual pipeline can copy: prove the discrete identity in integers, then name the float check separately.
2. `mpc-certified` and `info-geometry-cert` receipts have to keep the “numeric residual, not a formal proof” language.
