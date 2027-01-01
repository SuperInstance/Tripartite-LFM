# DSP-ESTATE-REMAIN-AUDIT — unread SuperInstance DSP / FFT / signal names

Access date: 2026-12-30 local. Lane: grok2. Fetch window UTC: `2026-12-31T06:57:31Z`–`06:58:20Z`. First GitHub `Date` header: `Thu, 31 Dec 2026 06:57:31 GMT`. Cache: `sources/converge-20261230/dsp-estate-remain/`. Method: `GET https://api.github.com/repos/SuperInstance/<name>`, recursive `git/trees/<branch>?recursive=1`, `raw.githubusercontent.com` README and implementing bodies, crates.io `/api/v1/crates/<name>`. GitHub calls used `gh api`. User-Agent `grok-desk-research/1.0`. Status, headers, body, err, and url saved for every request. No clone. No git. No `cargo test`. No README edit. Claim-binder design files were not read. `ESTATE-AUDIT.md` left unchanged. HTTP 403 is recorded as 403. Status 000 is recorded as 000. Labels: `[verified-by-fetch]`, `[measured]`. One-lens evidence, not a Clay verdict.

`DSP-ESTATE-REMAIN-AUDIT.md` was absent at write time. Cache `dsp-estate-remain/` was absent at fetch start, so this pass fetched live. `fetch-end.txt` is `2026-12-31T06:58:20Z`.

Prior notes read so this pass does not re-open a closed DSP census: `DSP-BODIES-AUDIT.md`, `DSP-BODIES-AUDIT-r2.md`, `DSP-BODIES-AUDIT-CHECK.md`, `DSP-BODIES-AUDIT-r2-CHECK.md`. Those notes opened implementing bodies for `lau-signal-processing`, `fft-rs`, `fft-core`, `harmonic-analysis`, `lau-harmonic-analysis`, `spectral-est`, `plato-spectral`, and `lau-signal-processing-agents`. This remain pass selected eight listing names those notes did not open as implementing bodies.

## Verdict `[verified-by-fetch]`

No opened body certifies a continuum Navier–Stokes residual.

The eight live names compute finite 1-D `f64` or ternary slice maps: windowed-sinc FIR design, IIR biquad cascades, Haar / D4 / Morlet wavelet maps, a naive 1-D DFT plus a real cosine diffraction sum, scalar and 2×2 Kalman updates, a Q16.16 ternary DFT, a Z₃ Hadamard-like butterfly, and a ternary majority-vote wavelet with an integer conservation check. Residuals that do appear are ternary wavelet detail leftovers. None of those maps is a continuum fluid residual, a Leray projection, or an enclosure of an NS operator.

Case-insensitive scan of the 42 opened raw bodies (8 README + 34 implementing):

| Token | Line hits | Files |
|---|---:|---:|
| Navier | 0 | 0 |
| Stokes | 0 | 0 |
| Leray | 0 | 0 |
| incompressible | 0 | 0 |
| viscosity | 0 | 0 |
| continuum | 0 | 0 |
| certificate | 0 | 0 |
| enclosure | 0 | 0 |
| residual | 19 | 2 |

The 19 `residual` hits are all in `superinstance-ternary-wavelet` README and `src/lib.rs`. They name leftover ternary detail after majority-vote coarsening. They are not an NS residual.

| Name | Continuum NS residual certificate |
|---|---|
| `fir-filter` | no |
| `iir-filter` | no |
| `wavelet-core` | no |
| `fourier-optics` | no |
| `kalman-filter` | no |
| `ternary-signals` | no |
| `ternary-signal-flow` | no |
| `superinstance-ternary-wavelet` | no |

## Why these eight names `[measured]`

Saved listing `sources/converge-20261230/lattice-estate-remain/repo-list/all-names.json` holds **5600** SuperInstance names. Each selected name is present in that listing. Listing `pushed_at`, language, and default branch match the live repo lookups below.

Selection rule: DSP / FFT / signal names from that listing that `DSP-BODIES-AUDIT.md` and `DSP-BODIES-AUDIT-r2.md` did not open as implementing bodies. The eight chosen names are the closest unread FIR, IIR, wavelet, Fourier, Kalman, and ternary-signal crates.

| Name | Listing description |
|---|---|
| `fir-filter` | `fir-filter` |
| `iir-filter` | IIR filter design in pure Rust — Butterworth, Chebyshev Type I/II, biquad cascade, frequency response analysis |
| `wavelet-core` | Wavelet transform core library for SuperInstance signal processing |
| `fourier-optics` | A Rust library for Fourier Optics |
| `kalman-filter` | A Rust library for Kalman Filter |
| `ternary-signals` | Ternary signal processing: convolution, filtering, spectral analysis on {-1, 0, +1} signals |
| `ternary-signal-flow` | Experiment: ternary signal flow through GPU processing pipeline. Tests quantization, filtering, FFT-like transforms, and |
| `superinstance-ternary-wavelet` | Multi-scale Haar wavelet decomposition for ternary {-1, 0, +1} signals with fidelity-controlled reconstruction and conservation proofs |

## Live / dead HTTP `[verified-by-fetch]`

`GET https://api.github.com/repos/SuperInstance/<name>`. All eight returned HTTP 200. Dead HTTP 404: **0**. HTTP 403: **0**. Status 000: **0**. Hosts stayed open.

| Name | GitHub | default branch | language | `pushed_at` | tree HTTP | tree SHA | blobs | crates.io |
|---|---|---|---|---|---|---|---:|---|
| `fir-filter` | 200 | `master` | Rust | 2026-12-27T15:22:33Z | 200 | `d0df990ddbfcbdd5b7db516eac3ba47e3cfbd682` | 19 | **200** `fir-filter` 0.2.1, repo SuperInstance |
| `iir-filter` | 200 | `master` | Rust | 2026-07-12T04:26:44Z | 200 | `9762b8d1e717d7d870ffad7774a9dffa26cd2a7a` | 14 | **404** |
| `wavelet-core` | 200 | `master` | Rust | 2026-07-12T04:53:44Z | 200 | `ccca0a3df0c1f097236909b1ef2d4717eb9baad4` | 14 | **404** |
| `fourier-optics` | 200 | `master` | Rust | 2026-12-27T05:41:49Z | 200 | `876dae51ab9e00f7d8c14fa6a4ec23e5b06b5f49` | 9 | **200** `fourier-optics` 0.1.0, repo SuperInstance |
| `kalman-filter` | 200 | `master` | Rust | 2026-12-26T09:49:12Z | 200 | `371789b60f99e034227048bc8ff26bc8ae013926` | 9 | **200** as **foreign** crate `kalman_filter` 0.1.2, repository `null` |
| `ternary-signals` | 200 | `master` | Rust | 2026-12-29T15:43:20Z | 200 | `f1931f9134b67f6afecf47083aa5a6c8b283b141` | 15 | **200** `ternary-signals` 0.1.0, repo SuperInstance |
| `ternary-signal-flow` | 200 | `master` | Rust | 2026-07-12T04:51:02Z | 200 | `0dd2a96cac3ec6a5b1708cf6213960dd27b4e131` | 9 | **404** |
| `superinstance-ternary-wavelet` | 200 | `master` | Rust | 2026-07-12T04:44:09Z | 200 | `ccdf47cb66b2305400407b0fa8e5c928e7476f1c` | 7 | **404** |

All eight recursive trees returned `truncated: false`. crates.io 404 bodies are `{"errors":[{"detail":"crate \`<name>\` does not exist"}]}`. crates.io query `kalman-filter` returns crate `kalman_filter` 0.1.2, description `An OpenCV-like kalman filter`, `created_at` `2018-03-21T10:56:54.354396Z`, repository `null`, `exact_match: false`. SuperInstance/`kalman-filter` Cargo name is `kalman-filter` 0.1.0.

GitHub `fork` is `false` on all eight live lookups. `kalman-filter` Cargo.toml `:6` still names repository `https://github.com/casey-digennaro/kalman-filter`.

## HTTP counts `[measured]`

Recount of every `*.status` sidecar under this cache. First line of each status file is the code. Saved: `meta/http-counts.json`. Every request also has `.headers`, `.body`, `.err`, and `.url`. Missing sidecars: **0**.

| Surface | Files | 200 | 404 | 403 | 000 | Other |
|---|---:|---:|---:|---:|---:|---:|
| `repos/*.status` | 8 | 8 | 0 | 0 | 0 | 0 |
| `trees/*.status` | 8 | 8 | 0 | 0 | 0 | 0 |
| `raw/**/*.status` | 42 | 42 | 0 | 0 | 0 | 0 |
| `crates/*.status` | 8 | 4 | 4 | 0 | 0 | 0 |
| **Total** | **66** | **62** | **4** | **0** | **0** | **0** |

`meta/fetch-log.jsonl` has 66 rows. First row `2026-12-31T06:57:31Z` for `repos/SuperInstance/fir-filter`. Last row `2026-12-31T06:58:20Z` for `superinstance-ternary-wavelet` `Cargo.toml`. Log codes: 200 **62**, 404 **4**.

Opened raw bodies: **42** (8 README + 34 implementing). Implementing cap this pass: **8**. Only `fir-filter` exceeded the cap.

## What each fetched body actually computes `[verified-by-fetch]`

### `fir-filter`

README.md:3: “Finite impulse response (FIR) filter design in pure Rust.” README.md:32 install line `fir-filter = "0.2"`. Cargo.toml:2-3 name `fir-filter`, version `0.2.1`. crates.io max version `0.2.1` matches HEAD Cargo.

`src/lib.rs:11` `#![forbid(unsafe_code)]`. Modules at `:12-17`. `filter` (`:28-42`) is direct convolution of `f64` taps against an `f64` signal. `frequency_response` (`:45-53`) sums `c * cos(omega n)` and `-c * sin(omega n)`.

`src/sinc.rs:5-12` is `sin(π x)/(π x)` with a 1e-15 zero guard. `ideal_lowpass_impulse` (`:36-39`) is `cutoff * sinc(cutoff * n)`. `ideal_highpass_impulse` (`:43-50`) is spectral inversion of that lowpass.

`src/window.rs:18-44` builds Rectangular / Hamming / Hann / Blackman windows. `apply_window` (`:48-57`) returns NaN taps when lengths differ.

`src/error.rs:4` `MAX_ORDER = 1_000_000`. `check` (`:26-35`) refuses odd order, order above `MAX_ORDER`, cutoffs outside `(0, 1)`, and reversed band edges.

`src/lowpass.rs:16-25` designs a windowed-sinc lowpass after that check. `compute_3db_frequency` (`:30-47`) walks 1000 magnitude samples.

`src/highpass.rs:13-22` windows the highpass impulse. `src/bandpass.rs:16-34` subtracts two ideal lowpasses. `design_bandstop` (`:43-57`) is spectral inversion of that bandpass.

These bodies design and apply finite FIR taps. They do not assemble a continuum operator.

### `iir-filter`

README.md:3: “Infinite impulse response (IIR) filter design in pure Rust.” Cargo.toml:2-3 name `iir-filter`, version `0.1.0`. crates.io HTTP 404.

`src/lib.rs:7-11` declares butterworth, chebyshev, biquad, cascade, response. `IirCoeffs::filter` (`:41-64`) is a direct-form recurrence on `f64` samples.

`src/biquad.rs:22-27` is Direct Form II Transposed. `is_stable` (`:64-66`) tests `|a2| < 1` and `|a1| < 1 + a2`.

`src/butterworth.rs:13-21` places analog poles. `lowpass` order 1 (`:35-46`) is a first-order bilinear section. For order > 1 (`:47-83`) the loop computes analog pole parts `p_re` / `p_im` at `:52-53`, then binds them to unused `_re`, `_im_sq`, `_denom` at `:56-58`. Every higher-order section then receives the same `b0,b1,b2,a1,a2` from cutoff alone (`:66-78`). `highpass` (`:90-127`) likewise repeats one biquad `n_sections` times and sets `has_first_order: false`.

`src/chebyshev.rs:16-47` Type I and `:59-90` Type II build cascades whose section count is `order / 2`. Type I stores `_theta` at `:29` and does not use that angle in the biquad.

`src/cascade.rs:21-28` runs sections in series. `src/response.rs:5-26` is `freqz` by summing complex taps. `group_delay` (`:51-61`) is a finite difference of unwrapped-looking `atan2` phases.

These bodies design and apply finite IIR sections. The repeated higher-order Butterworth taps are still finite `f64` filters.

### `wavelet-core`

README.md:3: “Wavelet transforms and signal denoising in pure Rust.” README.md:26 imports `haar_transform_multilevel`. `src/lib.rs:12-15` re-exports `haar_transform`, `haar_inverse`, `daubechies4_transform`, `daubechies4_inverse`, `soft_threshold`, `hard_threshold`, and `wavelet_denoise`. `haar_transform_multilevel` is absent from those re-exports. Cargo.toml:2-3 name `wavelet-core`, version `0.1.0`. crates.io HTTP 404.

`src/lib.rs:18-27` `pad_to_power_of_2` zero-pads to the next power of two.

`src/haar.rs:9-11` asserts power-of-two length. Forward Haar (`:19-22`) writes `(a+b)/√2` and `(a-b)/√2`. Inverse (`:73-77`) reconstructs pairs. Tests were not re-run.

`src/daubechies.rs:6-35` stores D4 taps. `daubechies4_transform` (`:50-72`) is a single-level circular convolution of those taps. Inverse (`:107-127`) uses the decomposition taps again, with comment `:115` “Reconstruction: x[n] = W^T @ coeffs”.

`src/cwt.rs:9-16` is a real/imag Morlet sample. `cwt_at_scale` (`:20-47`) correlates a finite support of `5 * scale` samples.

`src/threshold.rs:4-12` soft threshold; `:15-21` hard threshold. `estimate_noise_std` (`:43-52`) is MAD / 0.6745 and sorts with `partial_cmp().unwrap()`.

`src/denoise.rs:10-40` pads, Haar-transforms, VisuShrink-thresholds the finest detail half, and inverse-transforms. `compute_mse` (`:53-59`) is mean squared error of two finite slices.

These bodies are finite wavelet and denoise maps on `f64` vectors.

### `fourier-optics`

README.md:1: “DFT, Inverse DFT, and Fresnel Diffraction in Rust.” README.md:3 names a 1-D naive DFT. README.md:26: “For production use, replace with FFT.” README.md:62 table row `dft` says “Naive, no FFT”. Cargo.toml:2-3 name `fourier-optics`, version `0.1.0`. crates.io max version `0.1.0`, repository SuperInstance.

`src/lib.rs:2-16` `dft` is the O(n²) sum with `angle = -2π k t / n`. README.md:23 writes `Im(X[k]) = Σ x[t] · sin(2πkt/N)`. The source imaginary part uses `sin(-2πkt/N)`, which is the conjugate sign of that README line. `idft` (`:19-31`) divides by `n`. `fresnel_propagate` (`:34-50`) sums `field[j] * cos(k r) / r * dx` on a 1-D real field. `power_spectrum` (`:53-55`) is `|X[k]|²`. `fnv1a64` (`:76-82`) and `canary_holds` (`:85-87`) are the fleet FNV digest. `tests/canary.rs` asserts that digest. Tests were not re-run.

This body is a finite 1-D DFT and a real cosine diffraction sum. README.md:26 already says the transform is the naive DFT.

### `kalman-filter`

README.md:3: scalar and 2D Kalman filters for linear state estimation. Cargo.toml:2-3 name `kalman-filter`, version `0.1.0`. crates.io query `kalman-filter` is the foreign 2018 crate recorded above.

`src/lib.rs:4-17` scalar state `x,p,q,r,f,h`. `predict` (`:25-28`) is `x = f x`, `p = f p f + q`. `update` (`:31-37`) is the scalar innovation / gain / covariance step. `KalmanFilter2D::predict` (`:67-78`) is constant-velocity on `[pos, vel]`. `update` (`:81-94`) observes position only. `src/main.rs:1-3` prints `Hello, world!`.

These bodies are finite Kalman updates on `f64` scalars and 2-vectors.

### `ternary-signals`

README.md:3: fixed-point DSP for ternary data, no floating point, `no_std` compatible. Cargo.toml:2-3 name `ternary-signals`, version `0.1.0`. crates.io max version `0.1.0`, repository SuperInstance.

`src/lib.rs:8` is `#![no_std]`. `Ternary` (`:17-21`) is `Neg/Zero/Pos`. `FixedComplex` (`:41-44`) stores Q16.16 `i64` parts. `SCALE` (`:49`) is `1 << 16`. `ternary_dft` (`:175-193`) is an O(N²) DFT using `cos_sin_fixed`. `ternary_idft` (`:196-219`) thresholds the inverse real part back to a trit. `spectral_density` (`:245-248`) is `|DFT[k]|²`. `autocorrelation` (`:225-234`) is an integer lag sum.

`cos_sin_fixed` (`:107-133`) uses a 9-entry sine table. Table entry `:126` is `21475` with comment `sin(π/2) ≈ 21475*4 = 85899 ≈ SCALE (65536)`. `SCALE` is 65536. README.md:94 lists “FFT for ternary signals” as an open question and states the crate uses the O(N²) DFT.

This body is a finite fixed-point ternary DFT and correlation suite.

### `ternary-signal-flow`

GitHub description names a GPU pipeline and FFT-like transforms. Cargo.toml:5 repeats that GPU / FFT-like sentence. README.md:3: “Signal processing where every sample is {-1, 0, +1}.” README.md:45 names a “Hadamard-like spectral transform”. crates.io HTTP 404.

`src/lib.rs` has no GPU launch, no CUDA, and no FFT. `quantize` (`:10-14`) thresholds at ±0.33. `ternary_convolve` (`:31-45`) multiplies `i8` taps, saturating-adds, then clamps to `{-1,0,+1}`. The index test is `i + j < signal.len()` (`:36-37`), so the kernel reads later samples. README.md:113 says “The convolution is causal (no future samples).” `ternary_transform` (`:49-66`) is a pairwise Z₃ butterfly using `tadd` / `tsub` (`:68-77`). `SignalPipeline::process` (`:103-121`) chains Filter / Transform / Threshold / Delay / Quantize. `Stage::Quantize` (`:116`) is a passthrough.

This body is a finite ternary pipeline on `i8` slices. The transform is the Hadamard-like butterfly named in the README.

### `superinstance-ternary-wavelet`

README.md:3: multi-scale ternary Haar decomposition. README.md:7 names residual detail. README.md:26-28 writes the integer conservation identity `3 Σ γ_i + Σ δ_j = Σ t_k`. Cargo.toml:2-3 name `superinstance-ternary-wavelet`, version `0.1.0`. crates.io HTTP 404. Dependencies: serde, serde_json, thiserror.

`src/lib.rs:25-29` `Trit::majority` is the sign of the triple sum. `decompose` (`:141-192`) pads to the next power of 3, writes coarse majority and detail `t - γ`, and stores `residual` as the leftover coarse signal (`:187-191`). `recompose` (`:196-230`) walks levels with optional detail. `conservation_audit` (`:262-293`) checks `coarse_sum * 3 + detail_sum == conservation` at each stored level. The branch at `:279-282` notes that different levels may have different sums and still continues. README.md:89 says C is invariant across all levels. The audit function checks the per-level identity.

The `residual` field is leftover ternary coarse/detail state. `conservation_audit` is an integer trit-sum check. That check is a finite conservation identity on a ternary wavelet, and it is not a continuum NS residual certificate.

## Sharpest findings `[verified-by-fetch]`

1. **No opened body certifies a continuum NS residual.** Token scan of 42 opened bodies: Navier / Stokes / Leray / incompressible / continuum / certificate / enclosure all **0**.
2. **crates.io `kalman-filter` is foreign.** SuperInstance Cargo name is `kalman-filter` 0.1.0. crates.io query `kalman-filter` returns `kalman_filter` 0.1.2 from 2018, repository `null`.
3. **`iir-filter` higher-order Butterworth sections ignore the analog poles they compute.** `src/butterworth.rs:52-58` binds unused pole parts; `:66-78` writes the same biquad into every section.
4. **`fourier-optics` is a naive 1-D DFT.** README.md:26 and `:62`. Source `src/lib.rs:2-16`. README Im sign at `:23` disagrees with the source `sin(-2πkt/N)` convention.
5. **`wavelet-core` README quick start imports a name `lib.rs` does not re-export.** README.md:26 `haar_transform_multilevel`; `src/lib.rs:12` re-exports `haar_transform` and `haar_inverse` only.
6. **`ternary-signal-flow` opened source has no GPU path and no FFT.** Transform is the Z₃ butterfly at `src/lib.rs:49-66`. Convolution index `i+j` at `:36-37` reads later samples; README.md:113 calls the convolution causal.
7. **`superinstance-ternary-wavelet` residual language is leftover trits.** `src/lib.rs:48,61,189`. `conservation_audit` (`:262-277`) checks the per-level integer identity.
8. **Four live names are unpublished on crates.io.** HTTP 404: `iir-filter`, `wavelet-core`, `ternary-signal-flow`, `superinstance-ternary-wavelet`.

## Unread paths

Implementing paths left unread because of the 8-body cap:

- `fir-filter`: `tests/response.rs`, `examples/contract_example.rs`

Non-implementing blobs left unread:

- `fir-filter`: `.github/workflows/ci.yml`, `.gitignore`, `AGENT.md`, `CHANGELOG.md`, `CONTRACT.md`, `Cargo.lock`, `LICENSE`, `memory/JOURNAL.md`
- `iir-filter`: `.github/workflows/ci.yml`, `.gitignore`, `AGENT.md`, `Cargo.lock`, `LICENSE`, `memory/JOURNAL.md`
- `wavelet-core`: `.github/workflows/ci.yml`, `.gitignore`, `AGENT.md`, `Cargo.lock`, `LICENSE`, `memory/JOURNAL.md`
- `fourier-optics`: `.github/workflows/ci.yml`, `.gitignore`, `Cargo.lock`, `LICENSE-APACHE`, `LICENSE-MIT`
- `kalman-filter`: `.github/workflows/ci.yml`, `.github/workflows/publish.yml`, `.gitignore`, `Cargo.lock`, `LICENSE`
- `ternary-signals`: `.github/workflows/ci.yml`, `.gitignore`, `AGENT.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `Cargo.lock`, `GETTING_STARTED.md`, `LICENSE`, `PLUG_AND_PLAY.md`, `docs/FUTURE-INTEGRATION.md`, `docs/MIGRATION.md`, `memory/JOURNAL.md`
- `ternary-signal-flow`: `.github/workflows/ci.yml`, `.gitignore`, `CONTRIBUTING.md`, `Cargo.lock`, `INSIGHT.md`, `LICENSE`
- `superinstance-ternary-wavelet`: `.gitignore`, `Cargo.lock`, `LICENSE`, `SPEC.md`

Listing DSP / FFT / signal names this pass did not select, still unopened as implementing bodies by the DSP-BODIES notes and by this remain pass:

`token-wavelet`, `ternary-kalman`, `lau-kalman-hodge`, `plato-signal-chain`, `signal-chain`, `signal-chain-integration`, `signal-router`, `a2a-signal-chain`, `analog-spectral`, `heat-spectral`, `graph-spectral`, `spline-spectral`, `sheaf-spectral`, `spectral-conservation`, `lau-conservation-spectral`, `conservation-spectral-core`, and the remaining `conservation-spectral-*` language ports.

Prior DSP-BODIES gaps that this remain pass also left closed: crates.io tarball README comparison; live re-fetch of the eight already-opened DSP names.

## Gaps

- Tests were not re-run.
- `iir-filter` Butterworth numerical response was read from source and not executed.
- `fourier-optics` DFT / IDFT round-trip was read from source and not executed.
- crates.io tarball READMEs were not compared to GitHub HEAD.
- `fir-filter` `tests/response.rs` and `examples/contract_example.rs` stayed unread under the 8-body cap.
- Other listing DSP / signal names named above stayed unopened this pass.

One-lens evidence. A later blind re-run is expected.
