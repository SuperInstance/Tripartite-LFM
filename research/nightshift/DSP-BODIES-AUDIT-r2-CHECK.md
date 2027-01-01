# DSP-BODIES-AUDIT-r2-CHECK — parent re-read of r2 against saved DSP bodies

Access date: 2026-12-30. Parent re-read of `DSP-BODIES-AUDIT-r2.md` against saved bodies in `sources/converge-20261230/dsp-bodies/` and, where the same file was landed, `sources/converge-20261230/parent-recheck-dsp/`. `DSP-BODIES-AUDIT.md`, `DSP-BODIES-AUDIT-CHECK.md`, `DSP-BODIES-AUDIT-r2.md`, and `ESTATE-AUDIT.md` were left unchanged. No git. No clone. No cargo test. No new HTTP fetch. HTTP 403 is not HTTP 404. One-lens evidence, not a Clay verdict.

## Continuum verdict `[verified-by-fetch]`

r2 verdict: no saved DSP body read this pass certifies a continuum operator; no saved DSP body read this pass is a Navier–Stokes residual certificate.

This re-read matches that verdict. Landed `raw/` `*.rs` / `*.md` / `*.toml` grep for `navier|stokes|incompressible|viscosity|Leray|continuum|certificate|enclosure|interval arith|Grid3|3D`: **0**. Case-sensitive grep for `no_std|i128|Interval`: **0**. Case-insensitive grep for `navier|stokes|leray|incompressible|viscosity|enclosure`: **0**. The same three greps on parent-recheck `.rs` / README / Cargo bodies: **0**.

Closest residual language, none of it NS, matches r2:

- `raw/lau-signal-processing/README.md:86`: “LPC-residual anomaly flags”.
- `raw/lau-signal-processing/src_telemetry.rs:82`: `prediction_error[i] = (values[i] - predicted).abs()`.
- `raw/lau-signal-processing-agents/src_compressed_sensing.rs:28-30`: comment `residual: r = y - A * x`; assignment on `:30`.
- `raw/plato-spectral/src_health_spectral.rs:68-69`: comment `Residual = original - trend - seasonal`; `let residual` starts `:69`.
- `raw/plato-spectral/src_conservation.rs:6-18`: `|Σ incoming − Σ outgoing| ≤ tolerance` on caller `f64` slices.

## Named spot-checks `[verified-by-fetch]`

Parent-recheck copies of the named bodies are byte-identical to the `dsp-bodies/raw/` copies.

| Cite | Saved body | Match |
|---|---|---|
| `lau-signal-processing/src_lib.rs` | 469 bytes. Nine `pub mod` lines at `:3-11`. | yes |
| `src_filters.rs:19-42` | `design_windowed`. Highpass tap `:30-31` is `-((2.0 * cutoff * std::f64::consts::PI * nm).sin() / (std::f64::consts::PI * nm))`. | yes |
| `src_convolution.rs:109` | Comment: `Input must be power-of-2 length.` | yes |
| `src_convolution.rs:151` | `let bits = (n as f64).log2() as usize;` No power-of-two reject in `bit_reverse_copy`. | yes |
| README `:56-57` | “other lengths are not rejected and produce wrong results”. | yes |
| README `:86` | “LPC-residual anomaly flags”. | yes |
| README `:129` | “FFT length restriction is unenforced (see Theory).” | yes |
| `fft-rs/src_lib.rs` | 17525 bytes. Recursive assert `:100`. Iterative assert `:132`. `idct_ii` `:231-241` writes the unnormalised DCT-III sum. `test_idct_roundtrip` `:516-518` expects `a * input.len() / 2`. | yes |
| `harmonic-analysis/src_dft.rs:34` | Comment: `Input length must be a power of 2.` No `assert` in `:34-64`. First `assert` in that file is `:138`, inside tests. | yes |
| `spectral-est/src_lib.rs` | `MAX_LEN = 1 << 16` at `:48`. Direct `dft` `:105-131` with empty / non-finite / too-long errors. | yes |
| crates.io `fft-rs` | Saved JSON `id` is `fft_rs`, `max_version` `0.1.0`, repository `https://github.com/pranav-avn/fft_rs`. Status sidecar HTTP 200. SuperInstance/`fft-rs` Cargo `name = "fft-rs"`. | yes |
| `meta/fetch-log.tsv` | 133 data rows. HTTP 200: **88**. HTTP 404: **45**. HTTP 403: **0**. Unique codes: 200 and 404 only. | yes |

Highpass wording: SUMMARY line 90 says highpass uses `sin(2π f_c n)` (`:30-31`). The saved tap is a negated sinc, as r2 recorded. `DSP-BODIES-AUDIT.md` and `DSP-BODIES-AUDIT-CHECK.md` repeat the SUMMARY `sin(2π f_c n)` wording. Those two files were left unchanged.

## Other r2 cites re-read this pass

The 28 saved bodies in the r2 table all have status sidecar HTTP 200. URL sidecars for the named implementing files are `https://raw.githubusercontent.com/SuperInstance/<repo>/HEAD/<path>`.

Also matched: `lau-signal-processing` Cargo `0.1.1`; correlation `:5-20`; resampling `:6-13` and `:36-42`; adaptive `:43`; timefreq `:21-24`; Levinson–Durbin `:20`; FIR DTFT `:7-18`; telemetry `:10-12`; `fft-rs` Cargo `fft-rs` 0.1.0 with SuperInstance repository; `fft-core` cooley `:6-8`, bluestein `:9-16`, real FFT pad `:16-19` and `n/2+1` bins `:24-25`; `lau-harmonic-analysis` naive DFT `:16-28` and `fft` `:43-51`; `spectral-est` periodogram `:6-10`; `plato-spectral` alert DFT `:21-38`; agents Fourier naive DFT `:6-20` and FFT assert `:51`; approximation-theory `src_lib.rs` error enum; chaos README `:21`.

HTML: twelve GitHub-200 pages carry `octolytics-dimension-user_login` `SuperInstance`. Default branch and `currentOid` match the SUMMARY name table. Seven GitHub HTML 404 titles are `Page not found · GitHub · GitHub`. Saved HTML statuses are 200 or 404. Saved crates.io statuses are 200 or 404. Query `signal-processing` returns foreign `signal_processing` 0.3.0. Query `dsp-rs` returns foreign `dsp-rs` 0.1.0. `fft-core` and `lau-signal-processing-agents` crates.io bodies are `does not exist` JSON with status 404.

Case-insensitive `interval` hits README prose only: `raw/lau-approximation-theory/README.md:68,83,167`, `raw/flux-census/README.md:18,117`, `raw/lau-chaos-theory/README.md:21,82`. Those hits are not interval arithmetic.

`pyproject.toml` rows in the tsv: 36, all HTTP 404. The tsv covers README / Cargo.toml / pyproject.toml / `src/*` for the twelve live repos only.

## Fetch window versus last tsv row

`meta/fetch-window.txt`: `fetch_start=2026-12-31T05:12:00Z`, `fetch_end=2026-12-31T05:21:54Z`. SUMMARY line 3 records the same window.

Last `meta/fetch-log.tsv` data row: `2026-12-31T05:21:05Z` for `lau-signal-processing-agents` `src/windowing.rs` HEAD HTTP 200.

First tsv data row: `2026-12-31T05:13:42Z` for `lau-signal-processing` `README.md` HEAD HTTP 200.

r2 recorded the end mismatch: window end `05:21:54Z` versus last tsv row `05:21:05Z`. That disagreement with SUMMARY is real. r2 quoted the window file start `05:12:00Z` and did not claim the tsv starts at that instant.

## Disagreements, unsmoothed

1. r2 versus saved bodies on the continuum verdict and the named spot-checks: none found this pass.

2. r2 versus SUMMARY, confirmed: SUMMARY line 90 highpass `sin(2π f_c n)` wording is wrong. Saved `src_filters.rs:30-31` is the negated sinc quoted above.

3. r2 versus SUMMARY, confirmed: SUMMARY / `fetch-window.txt` end `2026-12-31T05:21:54Z`. Last tsv row is `2026-12-31T05:21:05Z`.

4. SUMMARY sharpest finding 3 cites README lines 56-57 and **128** for the unenforced FFT length. Saved README line 128 is “Whole-buffer, zero-state filtering; no streaming state.” Line 129 is “FFT length restriction is unenforced (see Theory).” r2 cites `:129` and does not list this SUMMARY mismatch. r2 also wrote: “No other SUMMARY line cite checked this pass disagreed with the saved body text.”

5. Fetch-window start `2026-12-31T05:12:00Z` is 102 seconds before the first tsv row `2026-12-31T05:13:42Z`. r2 did not record that start gap.

## Limits

- This check re-read saved bodies. It did not re-fetch live URLs.
- Tests were not re-run.
- Not every landed `raw/` file was opened. The 28 r2 table bodies were opened, plus HTML/crates sidecars and the named greps.
- `fft-core` `rfft` slice arithmetic was read from source and not executed.

## Verdict

The saved DSP bodies are finite 1-D transforms, filters, and slice checks. None of those saved bodies certifies a continuum operator or an NS residual. The continuum verdict and the named spot-checked cites match r2. Commit-safe: yes, as one-lens evidence beside the unchanged r2 file. The unsmoothed SUMMARY mismatches in items 4 and 5 stand beside that yes.
