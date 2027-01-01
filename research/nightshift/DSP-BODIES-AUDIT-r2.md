# DSP-BODIES-AUDIT-r2 — landed DSP / FFT bodies versus SUMMARY

Access date: 2026-12-30. Lane: grok2. Source cache: `sources/converge-20261230/dsp-bodies/`. This pass read the landed `SUMMARY.md`, `meta/fetch-window.txt`, `meta/fetch-log.tsv`, HTML/crates status files, and saved bodies under `raw/`. No new HTTP fetch. No clone. No git. No `cargo test`. `DSP-BODIES-AUDIT.md` already existed, so this file is the r2 write. `ESTATE-AUDIT.md` is unchanged. One-lens evidence, not a Clay verdict.

HTTP 403 is not HTTP 404. Saved HTML statuses are 200 or 404. Saved crates.io statuses are 200 or 404. `meta/fetch-log.tsv` has 88 rows of HTTP 200 and 45 rows of HTTP 404. HTTP 403 count in that log: **0**.

## Verdict `[verified-by-fetch]`

No saved DSP body read this pass certifies a continuum operator. No saved DSP body read this pass is a Navier–Stokes residual certificate.

Grep of landed `raw/` for `navier|stokes|incompressible|viscosity|Leray|continuum|certificate|enclosure|interval arith|Grid3|3D` on `*.rs` / `*.md` / `*.toml`: **0**. Case-sensitive grep for `no_std|i128|Interval`: **0**. Case-insensitive grep for `navier|stokes|leray|incompressible|viscosity|enclosure`: **0**.

Closest residual language, none of it NS:

- `raw/lau-signal-processing/README.md:86`: “LPC-residual anomaly flags”.
- `raw/lau-signal-processing/src_telemetry.rs:82`: `prediction_error[i] = (values[i] - predicted).abs()`.
- `raw/lau-signal-processing-agents/src_compressed_sensing.rs:28-30`: `residual: r = y - A * x`.
- `raw/plato-spectral/src_health_spectral.rs:68-69`: residual = original − trend − seasonal.
- `raw/plato-spectral/src_conservation.rs:6-18`: `|Σ incoming − Σ outgoing| ≤ tolerance` on caller `f64` slices.

## Spot-check of saved bodies `[verified-by-fetch]`

Saved paths flatten `src/foo.rs` to `src_foo.rs`. Status sidecars for the implementing files below are HTTP 200. URLs are `https://raw.githubusercontent.com/SuperInstance/<repo>/HEAD/<path>`.

| Saved body | What this pass read |
|---|---|
| `raw/lau-signal-processing/src_lib.rs` | 469 bytes. Nine `pub mod` lines at `:3-11`. |
| `raw/lau-signal-processing/Cargo.toml` | `name = "lau-signal-processing"`, `version = "0.1.1"`. |
| `raw/lau-signal-processing/README.md` | `:56-57` non-power-of-two FFT lengths “are not rejected and produce wrong results”. `:86` LPC-residual flags. `:129` FFT length restriction unenforced. |
| `raw/lau-signal-processing/src_convolution.rs` | Direct convolution `:6-16`. Radix-2 `fft` comment `:109`. `bit_reverse_copy` `:151` uses `(n as f64).log2() as usize` with no power-of-two reject. |
| `raw/lau-signal-processing/src_filters.rs` | Windowed FIR `design_windowed` `:19-42`. Highpass tap at `:30-31` is the sinc form below. Butterworth SOS starts `:93`. |
| `raw/lau-signal-processing/src_correlation.rs` | Biased autocorrelation normalised by `n * r0` at `:5-20`. |
| `raw/lau-signal-processing/src_resampling.rs` | `decimate` `:6-13` is 4th-order Butterworth then every M-th sample. `resample_polyphase` `:36-42` interpolates then decimates. |
| `raw/lau-signal-processing/src_adaptive.rs` | LMS update `:43`: `self.weights[j] += 2.0 * self.mu * error[i] * input[i - j]`. |
| `raw/lau-signal-processing/src_timefreq.rs` | `stft` `:21-24` takes `fft_size.next_power_of_two()`. |
| `raw/lau-signal-processing/src_linear_prediction.rs` | `levinson_durbin` at `:20`. |
| `raw/lau-signal-processing/src_frequency_response.rs` | FIR DTFT at caller frequencies `:7-18`. |
| `raw/lau-signal-processing/src_telemetry.rs` | `TelemetrySample { timestamp: f64, value: f64 }` `:10-12`. LPC leftover `:82`. |
| `raw/fft-rs/Cargo.toml` | `name = "fft-rs"`, `version = "0.1.0"`, repository SuperInstance/`fft-rs`. |
| `raw/fft-rs/src_lib.rs` | 17525 bytes. Recursive `fft` asserts power of two `:100`. Iterative assert `:132`. `inverse_fft` `:162-172`. Circular convolution `:179-187`. Linear convolution pads `:194-208`. `dct_ii` `:217-227`. Unnormalised `idct_ii` `:231-241`. `naive_dft` `:246-258`. Tests compare FFT to naive DFT at `1e-8` (`:331-338`, `:523-532`). `test_idct_roundtrip` expects `a * n / 2` (`:516-518`). Tests were not re-run. |
| `raw/fft-core/src_cooley_tukey.rs` | Radix-2; asserts power of 2 at `:6-8`. |
| `raw/fft-core/src_bluestein.rs` | Arbitrary length; power-of-two falls through to radix-2 at `:9-16`. |
| `raw/fft-core/src_real_fft.rs` | Pads to `n.next_power_of_two()` at `:16-19`, then returns `n/2+1` bins of that padded FFT at `:24-25`. |
| `raw/harmonic-analysis/src_dft.rs` | Naive DFT `:12-23`. `fft` comment `:34` requires power of two and has no assert (`:36-64`). `bit_reverse_copy` `:78` uses `(n as f64).log2() as usize`. |
| `raw/lau-harmonic-analysis/src_dft.rs` | Naive DFT `:16-28` with `k*j % n` via `u128`. `fft` `:43-51` is radix-2 if power of two, else Bluestein. |
| `raw/spectral-est/src_lib.rs` | `MAX_LEN = 1 << 16` at `:48`. Direct DFT `:105-131` with empty / non-finite / too-long errors. |
| `raw/spectral-est/src_periodogram.rs` | `:6-10` calls that DFT. |
| `raw/plato-spectral/src_alert_dft.rs` | Manual O(n²) DFT `:21-38`. |
| `raw/plato-spectral/src_health_spectral.rs` | Health residual `:68-69`. |
| `raw/plato-spectral/src_conservation.rs` | Finite-sum tile-flow check `:6-18`. Energy-chain check `:33-60`. |
| `raw/lau-signal-processing-agents/src_fourier.rs` | Naive DFT `:6-20`. `fft` asserts power of two `:51`. |
| `raw/lau-signal-processing-agents/src_compressed_sensing.rs` | Compressed-sensing residual `:28-30`. |
| `raw/lau-approximation-theory/src_lib.rs` | Approximation error enum, not a DSP transform. |
| `raw/lau-chaos-theory/README.md` | `:21` says the crate has no rigorous/interval-validated dynamics. |

Live HTML pages for the twelve GitHub-200 names carry `octolytics-dimension-user_login` `SuperInstance`. Default branch and `currentOid` on those pages match the SUMMARY name table. GitHub HTML 404 titles for `lau-fft`, `signal-processing`, `dsp-rs`, `spectral-fft`, `lau-spectral`, `lau-fft-rs`, and `rustfft` are `Page not found · GitHub · GitHub`. Those 404s are recorded as 404.

crates.io JSON: query `fft-rs` returns crate `fft_rs` 0.1.0, repository `https://github.com/pranav-avn/fft_rs`. Query `signal-processing` returns foreign `signal_processing` 0.3.0. Query `dsp-rs` returns foreign `dsp-rs` 0.1.0. `fft-core` crates.io status is 404. `lau-signal-processing-agents` crates.io status is 404.

`pyproject.toml` rows in `meta/fetch-log.tsv`: 36, all HTTP 404. Fetch window file: `2026-12-31T05:12:00Z`–`2026-12-31T05:21:54Z`.

## Disagreements with SUMMARY, unsmoothed

1. SUMMARY line 90: `src/filters.rs:19-42` “windowed FIR sinc; highpass uses `sin(2π f_c n)` (`:30-31`)”. Saved `raw/lau-signal-processing/src_filters.rs:30-31` is:
   `-((2.0 * cutoff * std::f64::consts::PI * nm).sin() / (std::f64::consts::PI * nm))`.
   That is a negated sinc, not a bare `sin(2π f_c n)`.

2. SUMMARY fetch window ends `2026-12-31T05:21:54Z`. Last `meta/fetch-log.tsv` data row is `2026-12-31T05:21:05Z` for `lau-signal-processing-agents` `src/windowing.rs`. The tsv covers README / Cargo.toml / pyproject.toml / `src/*` for the twelve live repos only. HTML and crates.io statuses sit in sidecar files, not in that tsv.

SUMMARY line 17 grep for `Interval` is case-sensitive and matches 0 in `raw/`. Case-insensitive `interval` hits README prose only: `raw/lau-approximation-theory/README.md:68,83,167`, `raw/flux-census/README.md:18,117`, `raw/lau-chaos-theory/README.md:21,82`. Those hits are not interval arithmetic.

No other SUMMARY line cite checked this pass disagreed with the saved body text.

## Gaps

- This pass read saved bodies. It did not re-fetch live URLs.
- Tests were not re-run.
- Not every landed `raw/` file was opened. Spot-check count this pass: 28 saved bodies listed above, plus HTML/crates status and JSON sidecars.
- README-linked implementing modules besides `src/lib.rs` were not in this cache for `lau-information-theory`, `lau-chaos-theory`, `lau-approximation-theory`, and `flux-census`.
- crates.io tarball READMEs were not compared to GitHub HEAD.
- `fft-core` `rfft` slice arithmetic was read from source and not executed.

One-lens evidence. A later blind re-run is expected.
