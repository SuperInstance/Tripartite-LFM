# DYADIC-EXACT-AUDIT — SuperInstance/dyadic-exact body audit

Access date: 2026-12-30 local. Lane: grok2. Fetch window: `2026-12-31T06:41:05Z`–`06:42:00Z`. Cache: `sources/converge-20261230/dyadic-exact/`. Method: `GET https://api.github.com/search/repositories`, `GET https://api.github.com/repos/SuperInstance/<name>`, recursive `git/trees/<sha>?recursive=1`, `raw.githubusercontent.com` bodies at the HEAD SHA, and `GET https://crates.io/api/v1/crates/dyadic-exact`. User-Agent `grok-desk-research/1.0`. Narrow searches used 0 AND/OR/NOT operators. No clones. No git. No `cargo test`. `ESTATE-AUDIT.md` left unchanged. No README edited. Claim-binder design files were not read. HTTP 403 is recorded as 403. Status 000 is recorded as 000. HTTP 409 is recorded as 409. One-lens evidence, not a Clay verdict.

`DYADIC-EXACT-AUDIT.md` was absent at write time.

Prior grok2 named notes were scanned for a body audit of `dyadic-exact`. Top-level grok2 markdown files: 110. Named-note hits for `dyadic-exact`: 0. Prior grok2 notes mention dyadic as a deterministic-transcendental rotation boundary (`readme-fixes/deterministic-transcendental.md:104-106`) and as continued-fractions float forensics. Those notes are not a body audit of `SuperInstance/dyadic-exact`.

The saved 5600-name listing `sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json` contains `dyadic-exact` (`pushed_at` `2026-12-31T00:28:46Z`, language `Rust`, description `null`). That listing is inventory evidence. This pass did a live lookup.

`FLUID-ESTATE-REMAIN-AUDIT.md:64` already records `SuperInstance/vorticity` HTTP 404. Live searches this pass did not return `vorticity`. This pass did not re-probe `vorticity`.

## Verdict `[verified-by-fetch]`

`repos/SuperInstance/dyadic-exact` is live HTTP 200. crates.io `dyadic-exact` is live HTTP 200 at version `0.1.0`.

Fetched source computes exact dyadic-rational arithmetic: values `mant · 2^exp` as `i128`/`i32` pairs, bit-decomposition of low-precision neural-net formats into that type, exact add/sub/mul and power-of-two division, correctly rounded downcasts with an `inexact` flag, exact dots, and an NVFP4 GEMM recompute that emits FP16 bits plus a SHA-256 digest.

That certificate path certifies a device GEMM digest. Exact dyadic arithmetic is a continuum NS residual certificate only when a fetched body says so. No fetched body says so.

Case-insensitive scan of the 15 opened bodies:

| Token | Line hits | Files |
|---|---:|---:|
| navier | 0 | 0 |
| stokes | 0 | 0 |
| leray | 0 | 0 |
| incompressible | 0 | 0 |
| continuum | 0 | 0 |
| residual | 0 | 0 |

Continuum NS residual certificate: **no**.

## Narrow searches `[verified-by-fetch]`

Each query has 0 AND/OR/NOT operators. Window `2026-12-31T06:41:06Z`–`06:41:09Z`. Both returned HTTP 200.

| Query | total_count | Names |
|---|---:|---|
| `user:SuperInstance dyadic` | 2 | `SuperInstance/dyadic-exact`, `SuperInstance/continued-fractions` |
| `user:SuperInstance dyadic in:name` | 1 | `SuperInstance/dyadic-exact` |

`continued-fractions` is a search hit because its description contains `dyadic float forensics`. It was already audited in earlier grok2 notes. This pass did not re-open that tree.

Neither search returned `vorticity`, `dyadic`, `dyadic-ns`, or `ns-dyadic`.

## Live lookup `[verified-by-fetch]`

`GET https://api.github.com/repos/SuperInstance/dyadic-exact` at `2026-12-31T06:41:09Z`: HTTP 200.

| Field | Value |
|---|---|
| `full_name` | `SuperInstance/dyadic-exact` |
| `description` | `null` |
| `language` | `Rust` |
| `default_branch` | `main` |
| `fork` | `false` |
| `archived` | `false` |
| `private` | `false` |
| `stargazers_count` | 0 |
| `created_at` | `2026-12-31T00:28:40Z` |
| `pushed_at` | `2026-12-31T00:28:46Z` |
| `updated_at` | `2026-12-31T00:28:49Z` |
| `size` | 69 |
| GitHub license SPDX | `Apache-2.0` |

HEAD `GET repos/SuperInstance/dyadic-exact/commits/main` at `06:41:36Z`: HTTP 200. SHA `c6d7d8ef9708bbfb134216d00cbe5693244fdbff`. Commit date `2026-12-31T00:28:39Z`. Message: `dyadic-exact 0.1.0: exact dyadic-rational arithmetic for bit-exact low-precision NN recompute`.

Recursive tree `git/trees/c6d7d8ef9708bbfb134216d00cbe5693244fdbff?recursive=1` at `06:41:38Z`: HTTP 200, `truncated: false`, 23 entries, 20 blobs. `src/` blobs: 8.

## crates.io `[verified-by-fetch]`

`GET https://crates.io/api/v1/crates/dyadic-exact` at `2026-12-31T06:41:10Z`: HTTP 200. `max_version` `0.1.0`. `max_stable_version` `0.1.0`. Version `0.1.0` `yanked: false`. License `MIT OR Apache-2.0`. Repository `https://github.com/SuperInstance/dyadic-exact`. crates.io description matches `Cargo.toml:7`. This window did not return HTTP 403.

## Dead-name probes `[verified-by-fetch]`

`FLUID-ESTATE-REMAIN-AUDIT.md` does not record probes for `dyadic`, `dyadic-ns`, or `ns-dyadic`. This pass fetched them. Window `2026-12-31T06:41:10Z`–`06:41:12Z`. Dead JSON bodies are `"message":"Not Found"` / `"status":"404"`.

| Name | HTTP |
|---|---|
| `dyadic` | 404 |
| `dyadic-ns` | 404 |
| `ns-dyadic` | 404 |

The 5600-name listing contains none of those three names.

## Opened bodies `[measured]`

Opened bodies: **15**. Cap: 20. All 15 raw fetches HTTP 200. Window `2026-12-31T06:41:48Z`–`06:42:00Z`. Bodies were fetched at SHA `c6d7d8ef9708bbfb134216d00cbe5693244fdbff`.

Opened: `README.md`, `Cargo.toml`, `CHANGELOG.md`, `PROVENANCE.md`, `src/lib.rs`, `src/dyadic.rs`, `src/format.rs`, `src/downcast.rs`, `src/gemm.rs`, `src/json.rs`, `src/main.rs`, `src/sha256.rs`, `tests/exhaustive.rs`, `tests/kat_real.rs`, `tests/rounding_oracle.rs`.

Tree blobs listed and not opened: `.gitignore`, `Cargo.lock`, `LICENSE-APACHE`, `LICENSE-MIT`, `tests/data/f16_oracle.txt`.

## What the fetched source computes `[verified-by-fetch]`

`README.md:3-12`: exact dyadic-rational arithmetic, integer fixed-point over powers of two, for bit-exact recomputation of low-precision neural-net math. Finite FP16, BF16, FP32, FP64, FP8-E4M3, FP8-E5M2, NVFP4-E2M1, and FP6-E2M3/E3M2 values are carried as `i128`/`i32` pairs through a correctly rounded downcast. The digest is used to certify what a device produced.

`Cargo.toml:2-7`: package `dyadic-exact` version `0.1.0`. Description names FP16/BF16/FP8/NVFP4/FP6 conversions, exact dots, NVFP4 GEMM recompute with SHA-256 digests, and correctly rounded downcasts.

`src/lib.rs:3-13`: same crate purpose. Digest `296de0d0...` is named as the Thor / UNO Q witness. Modules listed at `src/lib.rs:15-26`: `Dyadic`, `format`, `downcast`, `gemm`, `sha256`, and `std`-gated `json`.

`src/dyadic.rs:1-12`: core type `mant · 2^exp`, `mant: i128`, `exp: i32`, normalized odd mantissa. Overflow is a loud `Error`. `src/dyadic.rs:136-140` `div_pow2` is the only division. `src/dyadic.rs:144-169` implements exact `add` and `mul`, with overflow refused and no rounding path.

`src/format.rs:1-4`: finite values of the named formats decode into `Dyadic` by bit decomposition. `src/format.rs:42-54` `from_f16` rejects Inf/NaN and maps denorm `m * 2^-24` and normal `(1+M/1024)*2^(E-15)`.

`src/downcast.rs:1-8`: downcasts `Dyadic -> target format` use round-to-nearest, ties-to-even, computed on integers, with an `inexact` flag. Exact-only FP8 encoders refuse to round. `src/downcast.rs:91-106` `to_f16` returns the FP16 bit pattern plus `inexact` and `overflow`.

`src/gemm.rs:1-9`: exact dots and NVFP4 GEMM recompute are named as the certificate path for the fleet cross-hardware exactness witness. `src/gemm.rs:55-69` `exact_dot` computes `sum_i a[i] * b[i]` with exact mul/add. `src/gemm.rs:111-124` `scales_from_le_bytes` accepts `count*4` bytes, or `count*4 + 4080` with the 4080-byte tail skipped. `src/gemm.rs:171-209` `recompute_f16` decodes NVFP4 rows, applies the exact dot and global scale, and writes column-major FP16 bits. `src/gemm.rs:241-249` `digest_f16` SHA-256s the little-endian FP16 stream.

`src/json.rs:70-98`: `RecomputeReport` fields include `sha256_d_exact`, optional GPU digest, bit mismatches, and max FP16 ULP distance.

`src/main.rs:1-4` and `:14-17`: CLI subcommands `convert`, `dot`, `recompute`, `law`. `src/main.rs:392-395` `cmd_law` computes `k* ~= (P - b) / log2(5)` in `f64` and labels that division a reporting boundary.

`CHANGELOG.md:7-17`: 0.1.0 lists the `Dyadic` type, exact decoders, RNE downcasts, `exact_dot`, `recompute_f16`, SHA-256 digest, and FP16 ULP distance.

`PROVENANCE.md:10-22`: the crate productizes the dory2-4B NVFP4 GEMM witness (`M=8`, `N=512`, `K=3072`). Named exact digest `296de0d00a2a55dc05d673c07d312da007ce1756a2b716ff556dfd35dff222a7`. Named GPU digest `5a0fa4040a4f96b4e2db98839f73c28f2b7cfcbc801160b5382fb4aaac0f838f`. GPU within 1 FP16 ULP on 4095/4096 outputs, one mismatch at `m=1, n=99`.

`tests/kat_real.rs:26-40`: real-data KAT expects dump dims `(8, 512, 3072)` and `alpha_bits` `0x38d86186`, and skips when the dump path is absent. `tests/kat_real.rs:84-103` asserts the exact digest, max ULP 1, and mismatch `(1, 99)`. This pass did not run the test and did not fetch the dump.

The computed objects are dyadic integers, format conversions, exact dots, an NVFP4 GEMM FP16 recompute, and a SHA-256 of those FP16 bits. No opened body writes a Navier–Stokes equation, a Leray projection, or a continuum residual.

## Token scan `[measured]`

Scan of the 15 opened bodies, case-insensitive substring:

| Token | Line hits | Files |
|---|---:|---:|
| navier | 0 | 0 |
| stokes | 0 | 0 |
| leray | 0 | 0 |
| incompressible | 0 | 0 |
| continuum | 0 | 0 |
| residual | 0 | 0 |

No opened body certifies a continuum NS residual.

## HTTP counts `[measured]`

Status files: **24**. First line of each status file is the HTTP code. `status.tsv`: 25 lines including header, 24 data rows.

| Status | Count |
|---|---:|
| 200 | 21 |
| 404 | 3 |
| 403 | 0 |
| 000 | 0 |
| 409 | 0 |

The 21 HTTP 200 rows are 2 searches, 1 repo lookup, 1 HEAD, 1 recursive tree, 1 crates.io lookup, and 15 raw bodies. The 3 HTTP 404 rows are the dead-name probes `dyadic`, `dyadic-ns`, and `ns-dyadic`.

## Sharp cites `[verified-by-fetch]`

| Cite | What the re-opened body shows |
|---|---|
| `lookups/dyadic-exact.repo.json` | HTTP 200; `pushed_at` `2026-12-31T00:28:46Z`; description `null`; GitHub license `Apache-2.0`. |
| `search/user_SuperInstance_dyadic.json` | `total_count: 2`; names `dyadic-exact`, `continued-fractions`. |
| `search/user_SuperInstance_dyadic_in_name.json` | `total_count: 1`; name `dyadic-exact`. |
| `crates/dyadic-exact.json` | HTTP 200; version `0.1.0`; license `MIT OR Apache-2.0`. |
| `probes/dyadic.repo.json` | HTTP 404 `"Not Found"`. |
| `probes/dyadic-ns.repo.json` | HTTP 404 `"Not Found"`. |
| `probes/ns-dyadic.repo.json` | HTTP 404 `"Not Found"`. |
| `bodies/README.md:3-12` | Exact dyadic arithmetic for neural-net recompute; digest certifies a device result. |
| `bodies/Cargo.toml:3` | `version = "0.1.0"`. |
| `bodies/Cargo.toml:7` | Crate description: exact dots and NVFP4 GEMM recompute. |
| `bodies/src__lib.rs:15-23` | `Dyadic`, format decode, RNE downcast, `exact_dot`, `recompute_f16`. |
| `bodies/src__dyadic.rs:3-4` | `mant: i128`, `exp: i32`, value `mant · 2^exp`. |
| `bodies/src__dyadic.rs:144-157` | Exact aligned add; overflow refused. |
| `bodies/src__format.rs:42-52` | FP16 bit decode into `Dyadic`. |
| `bodies/src__downcast.rs:95-105` | `to_f16` RNE with `inexact` and `overflow`. |
| `bodies/src__gemm.rs:58-69` | `exact_dot` mul/add loop. |
| `bodies/src__gemm.rs:177-205` | NVFP4 GEMM recompute to FP16 bits. |
| `bodies/src__gemm.rs:242-249` | SHA-256 of recomputed FP16 bits. |
| `bodies/src__main.rs:395` | `law` uses `f64` division. |
| `bodies/PROVENANCE.md:17-22` | Named GEMM digests and 4095/4096 GPU ULP claim. |
| `bodies/tests__kat_real.rs:85` | Expected exact digest constant. |
| `FLUID-ESTATE-REMAIN-AUDIT.md:64` | Prior `vorticity` HTTP 404; not re-probed. |

## Disagreements, left unsmoothed

- GitHub repo license SPDX is `Apache-2.0`. `Cargo.toml:6` and crates.io version license are `MIT OR Apache-2.0`.
- GitHub description is `null`. crates.io and `Cargo.toml:7` carry a description.
- `src/lib.rs:28` says no floats appear anywhere in the arithmetic path. `src/main.rs:392-395` uses `f64` for the `law` reporting formula. `src/format.rs:89-90` and `:109-110` accept `f32`/`f64` values at the decode boundary. `src/downcast.rs:137-139` and `:157-159` emit `f32`/`f64` at the typed output boundary.
- `CHANGELOG.md:20` and `PROVENANCE.md:82` say 200k native-cast / LCG `f64` samples. `tests/rounding_oracle.rs:5` says 1e6 samples.
- HEAD commit date `2026-12-31T00:28:39Z` sits beside repo `created_at` `2026-12-31T00:28:40Z` and `pushed_at` `2026-12-31T00:28:46Z`.
- `src/main.rs:210-211` JSON `dot` report fills `a_bits` / `b_bits` from decoded mantissas. The CLI usage at `src/main.rs:15` asks for hex format codes.

## Gaps

- `.gitignore`, `Cargo.lock`, `LICENSE-APACHE`, `LICENSE-MIT`, and `tests/data/f16_oracle.txt` were listed on the tree and not opened.
- crates.io tarball bytes were not fetched. crates.io API JSON was fetched.
- The xhw dump named by `tests/kat_real.rs:11` was not fetched. The KAT was not run.
- This pass did not compile or execute `dyadic-exact`.
- `continued-fractions` appeared in `user:SuperInstance dyadic` and was not re-opened.
- `vorticity` was not re-probed. Prior 404 remains the fluid-remain record.
- Listing `all-names.json` is a 5600-name snapshot. This pass did not re-list `users/SuperInstance/repos`.

## Closing `[verified-by-fetch]`

`SuperInstance/dyadic-exact` is a live Rust crate whose fetched source computes exact dyadic arithmetic, low-precision format decode/downcast, exact dots, and an NVFP4 GEMM FP16 recompute with a SHA-256 digest. Case-insensitive `navier` / `stokes` / `leray` / `incompressible` / `continuum` / `residual` hits in the 15 opened bodies: **0**. Continuum NS residual certificate: **no**.
