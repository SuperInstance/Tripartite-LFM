# DSP-BODIES-AUDIT-CHECK — parent re-read of saved DSP bodies

Access date: 2026-12-30. Parent re-read of `DSP-BODIES-AUDIT.md` against saved bodies in `sources/converge-20261230/parent-recheck-dsp/`. Fetch window on disk: `fetch-start.txt` `2026-12-31T05:22:46Z`, `fetch-end.txt` `2026-12-31T05:25:56Z`. Original left unchanged. No git. No clone. No cargo test. HTTP 403 is not 404. One-lens evidence, not a Clay verdict.

## Cites that matched

- `lsp__lib.rs` is 469 bytes. Lines 3-11 declare the nine modules named in the audit.
- `lsp__filters.rs:19-31` is `design_windowed`. The highpass branch uses `sin(2π f_c n)`.
- `lsp__convolution.rs:109` comments that the input must be power-of-2 length. Line 151 is `let bits = (n as f64).log2() as usize`.
- `lsp__README.md:56-57` says other lengths are not rejected and produce wrong results. Line 86 names LPC-residual anomaly flags. Line 129 says the FFT length restriction is unenforced.
- `lsp__telemetry.rs:82` is `prediction_error[i] = (values[i] - predicted).abs()`.
- `fftrs__lib.rs` is 17525 bytes. Lines 100 and 132 assert power-of-two length. `idct_ii` is lines 231-241 and writes the unnormalised DCT-III sum. `test_idct_roundtrip` is lines 512-518 and expects `a * input.len() / 2`.
- `fftcore__cooley_tukey.rs:6-8` asserts power of 2. `fftcore__bluestein.rs:9-16` falls through to radix-2 on a power-of-two length. `fftcore__real_fft.rs:16-19` pads to `n.next_power_of_two()`. Lines 24-25 return `n/2+1` bins.
- `ha__dft.rs:34` comments that input length must be a power of 2. `fft` starts at line 36. No `assert` appears in lines 34-64. `bit_reverse_copy` uses `(n as f64).log2() as usize` at line 78.
- `lha__dft.rs:16-28` is the naive DFT. `fft` starts at line 43. Line 51 names Bluestein.
- `se__lib.rs:48` is `MAX_LEN = 1 << 16`. `dft` is lines 105-131, returns `TooLong` above `MAX_LEN`, and emits `n/2+1` bins. `se__periodogram.rs:6-10` calls that DFT.
- `ps__alert_dft.rs:21-38` is the manual DFT. `ps__health_spectral.rs:68-69` comments residual = original − trend − seasonal. `ps__conservation.rs:6-18` checks `|Σ incoming − Σ outgoing| ≤ tolerance`.
- `lspa__fourier.rs:6-20` is the naive DFT. Line 51 asserts power-of-two length. `lspa__compressed_sensing.rs:28-30` sets `residual: r = y - A * x`.
- Saved HTML oids and default branches match the audit table for the eight live names.
- crates.io `fft-rs` JSON `id` is `fft_rs`, `max_version` 0.1.0, repository `https://github.com/pranav-avn/fft_rs`. `signal-processing` resolves to `signal_processing` 0.3.0, repository `sigurd4/signal_processing`. `dsp-rs` max 0.1.0, repository `rikushoney/dsp-rs`.
- crates.io `fft-core`, `lau-signal-processing-agents`, `lau-fft`, and `spectral-fft` bodies are `does not exist` JSON. `status.tsv` records those crate fetches as 404.
- GitHub HTML 404 titles for `lau-fft`, `signal-processing`, `dsp-rs`, `spectral-fft`, and `lau-spectral` are `Page not found · GitHub · GitHub`. `status.tsv` records those five HTML fetches as 404.
- Case-sensitive grep of the saved `.rs`, README, and Cargo bodies for `Navier`, `Stokes`, `Leray`, `incompressible`, `certificate`, `enclosure`, `i128`, `Interval`, `no_std`, and `Grid3` returned no hits.

## Limits

- This check re-read the parent-recheck bodies. It did not re-fetch GitHub.
- Tests were not re-run. The `n/2` DCT factor is the landed test expectation, not a measured transform.
- The audit gaps still stand: several `lau-signal-processing` modules, README-linked non-DSP repos, and crates.io tarball READMEs were not re-fetched.
- `ESTATE-AUDIT.md` was left unchanged.

## Verdict

The parent-fetched DSP bodies are finite 1-D transforms, filters, and slice checks. None of those saved bodies certifies a continuum operator or an NS residual. The spot-checked line cites matched. Commit-safe: yes, as one-lens evidence beside the unchanged audit.
