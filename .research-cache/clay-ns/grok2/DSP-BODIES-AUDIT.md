# DSP-BODIES-AUDIT — parent re-fetch of DSP / FFT bodies

Access date: 2026-12-30. Lane: grok2. Parent recheck window: 2026-12-31T05:22:46Z–05:25:56Z. Method: GitHub HTML, `raw.githubusercontent.com` HEAD bodies, and crates.io API with User-Agent `grok-desk-research/1.0`. No clones. No `cargo test`. Every row is `[verified-by-fetch]`. One-lens evidence, not a Clay verdict.

The DSP worker SUMMARY recorded module cites from its own cache. This file records the parent re-fetch of the live/dead names, crates.io splits, and the implementing files behind the sharpest claims. `ESTATE-AUDIT.md` is unchanged.

## Verdict `[verified-by-fetch]`

Fetched DSP bodies compute finite 1-D `f64` / complex slice transforms. None of the parent-fetched `.rs`, README, or Cargo bodies contains `Navier`, `Stokes`, `Leray`, `incompressible`, `certificate`, `enclosure`, `i128`, `Interval`, `no_std`, or `Grid3`. None certifies a continuum operator or an NS residual.

## Name table `[verified-by-fetch]`

| Name | GitHub HTML | Default / oid | Cargo | crates.io |
|---|---|---|---|---|
| `lau-signal-processing` | 200 | `master` `91c0a1b43db6f2756843806a48fa8fa79d5ef21c` | 0.1.1 | 200, `lau-signal-processing` 0.1.1, repo SuperInstance |
| `fft-rs` | 200 | `main` `be01c7649808d046e66420701003f81e6355364a` | `fft-rs` 0.1.0 | 200 as **foreign** crate `fft_rs` 0.1.0, repo `https://github.com/pranav-avn/fft_rs` |
| `fft-core` | 200 | `master` `f0da51d021a648a6d85745296c4048710dea2ecd` | 0.1.0 | 404 |
| `harmonic-analysis` | 200 | `main` `d1c399fc4637363b94aad1fd7e24c3581c62bd53` | 0.1.0 | 200, SuperInstance 0.1.0 |
| `lau-harmonic-analysis` | 200 | `main` `df9ae1a5cb940af6fe304067a9f41f8f51a86c6f` | 0.2.3 | 200, SuperInstance 0.2.3 |
| `spectral-est` | 200 | `master` `7cc0bb6be31b27d3f6b9c7a0ff8df783e116cc54` | 0.2.2 | 200, SuperInstance 0.2.2 |
| `plato-spectral` | 200 | `main` `a8a21991b8078945d3c51ec8056a917e8a6d06b6` | 0.1.0 | 200, SuperInstance 0.1.0 |
| `lau-signal-processing-agents` | 200 | `main` `7bce4b34d03aa2f5e170b4a679783f46feff9ce2` | 0.1.0 | 404 |
| `lau-fft` | 404 | — | — | 404 |
| `signal-processing` | 404 | — | — | 200 as **foreign** crate `signal_processing` 0.3.0, repo `https://github.com/sigurd4/signal_processing` |
| `dsp-rs` | 404 | — | — | 200 as **foreign** crate `dsp-rs` 0.1.0, repo `https://github.com/rikushoney/dsp-rs` |
| `spectral-fft` | 404 | — | — | 404 |
| `lau-spectral` | 404 | — | — | 404 |

GitHub 404 pages have title `Page not found · GitHub · GitHub`. Live pages carry `octolytics-dimension-user_login` `SuperInstance`. Query `fft_rs` resolves to the same foreign crate as `fft-rs`.

## What the parent-fetched bodies compute `[verified-by-fetch]`

**`lau-signal-processing`.** `src/lib.rs` is 469 bytes and declares nine modules (`:3-11`). `src/filters.rs:19-31` designs a windowed FIR; highpass uses `sin(2π f_c n)`. `src/convolution.rs:109` comments “Input must be power-of-2 length.” `bit_reverse_copy` takes `bits = (n as f64).log2() as usize` (`:151`) with no power-of-two reject. README `:56-57` says other lengths “are not rejected and produce wrong results.” README `:129` says the FFT length restriction is unenforced. README `:86` names “LPC-residual anomaly flags.” `src/telemetry.rs:82` sets `prediction_error[i] = (values[i] - predicted).abs()`.

**`fft-rs`.** All implementing code fetched is `src/lib.rs`, 17525 bytes. Recursive `fft` asserts `n.is_power_of_two()` (`:100`). Iterative `fft_iterative` asserts the same (`:132`). `idct_ii` (`:231-241`) writes the unnormalised DCT-III sum. `test_idct_roundtrip` (`:512-518`) expects `recovered ≈ input * n / 2`. Tests were not re-run.

**`fft-core`.** `src/cooley_tukey.rs:6-8` asserts power of 2. `src/bluestein.rs:9-16` falls through to radix-2 when the length is a power of two. `src/real_fft.rs:16-19` zero-pads to `n.next_power_of_two()`; `:24-25` then returns `n/2+1` bins of that padded transform.

**`harmonic-analysis`.** `src/dft.rs:34` comments “Input length must be a power of 2.” `fft` (`:36-64`) has no assert. `bit_reverse_copy` uses `(n as f64).log2() as usize` (`:78`).

**`lau-harmonic-analysis`.** `src/dft.rs:16-28` is a naive DFT with `k*j % n`. `fft` (`:43-51`) uses radix-2 when the length is a power of two, otherwise Bluestein.

**`spectral-est`.** `src/lib.rs:48` sets `MAX_LEN = 1 << 16`. `dft` (`:105-131`) is a direct DFT returning `N/2+1` bins and errors on `TooLong`. `src/periodogram.rs:6-10` calls that DFT.

**`plato-spectral`.** `src/alert_dft.rs:21-38` is a manual O(n²) DFT of alert counts. `src/health_spectral.rs:68-69` comments residual = original − trend − seasonal. `src/conservation.rs:6-18` checks `|Σ incoming − Σ outgoing| ≤ tolerance` on caller `f64` slices.

**`lau-signal-processing-agents`.** `src/fourier.rs:6-20` is a naive DFT. `fft` asserts power of two (`:51`). `src/compressed_sensing.rs:28-30` sets `residual: r = y - A * x`.

## Sharpest findings `[verified-by-fetch]`

1. **No NS residual certificate** in the parent-fetched DSP bodies. Residuals that do appear are LPC leftover, compressed-sensing `y−Ax`, and health-series leftover.
2. **crates.io `fft-rs` is foreign.** SuperInstance/`fft-rs` Cargo name is `fft-rs` 0.1.0. crates.io query `fft-rs` returns `fft_rs` 0.1.0 from `pranav-avn/fft_rs`.
3. **`lau-signal-processing` FFT length is unenforced.** Comment `:109`; `log2` bit width `:151`; README `:56-57` and `:129`.
4. **`harmonic-analysis` FFT has the same unenforced length.** Comment `:34`; `log2` bit width `:78`; `fft` has no assert.
5. **`fft-rs` `idct_ii` is not a unit inverse.** The roundtrip test expects a factor of `n/2`.
6. **`fft-core` real FFT pads.** A non-power-of-two real input is transformed at the next power-of-two length.
7. **Required dead names.** GitHub HTML 404: `lau-fft`, `signal-processing`, `dsp-rs`, `spectral-fft`, `lau-spectral`. crates.io still serves foreign crates for `signal-processing` and `dsp-rs`.
8. **`plato-spectral` conservation is a finite-sum check**, not a continuum conservation certificate.

## Gaps

- Tests were not re-run.
- Parent re-fetch covered the sharpest implementing files, not every `lau-signal-processing` module the worker listed (`correlation.rs`, `resampling.rs`, `adaptive.rs`, `timefreq.rs`, `linear_prediction.rs`, `frequency_response.rs`).
- README-linked non-DSP repos (`lau-information-theory`, `lau-chaos-theory`, `lau-approximation-theory`, `flux-census`) were not re-fetched in this parent pass.
- crates.io tarball READMEs were not compared to GitHub HEAD.
- `fft-core` `rfft` returning `n/2+1` bins of a padded transform was read from source; the numerical consequence was not executed.
