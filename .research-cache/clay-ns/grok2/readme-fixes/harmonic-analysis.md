# harmonic-analysis

Version: **0.1.0** (`Cargo.toml`). Edition 2021.

Harmonic analysis in Rust: Fourier series from samples, DFT/FFT, convolution, windows, numerical Laplace and Z transforms, Haar wavelets, and spectral estimates.

This crate is a collection of numerical helpers. Several advertised transforms have length, padding, or algorithm limits listed below. Callers should read those limits before treating a result as a textbook transform.

## Features

- **Fourier series** from uniformly spaced samples over one period, with a Parseval residual helper
- **DFT / IDFT** (direct O(n²) sum) and **radix-2 FFT / IFFT**
- **Convolution** (direct sum and FFT after zero-padding)
- **Windowing** (Hamming, Hann, Blackman, Gaussian, rectangular) plus coherent gain, ENBW, and scalloping loss
- **Laplace transform**: trapezoidal forward integral, closed-form pairs, and a numerical inverse
- **Z-transform** of a finite sequence, DTFT on the unit circle, magnitude/phase, group delay, first-order transfer function, and companion-matrix zeros
- **Haar wavelets**: DWT, IDWT, per-level detail energy, soft-threshold denoise, and a multi-resolution reconstruction helper
- **Spectral estimation**: periodogram and Welch PSD, peak picking, band power, centroid, bandwidth
- **Signal analysis**: autocorrelation, period from autocorrelation, and a peak-based periodicity summary

## Modules

`src/lib.rs` declares 9 of 9 `pub mod` entries in that file and re-exports one type from each:

| Module | Re-export | Role |
|---|---|---|
| `fourier_series` | `FourierSeries` | Sample-based Fourier coefficients, evaluation, MSE, Parseval helpers |
| `dft` | `Dft` | DFT, IDFT, FFT, IFFT, power spectrum, frequency bins, power-of-two pad |
| `fourier_transform` | `FourierTransform` | Convolution, FFT convolution, Plancherel, uncertainty widths, cross-correlation |
| `windowing` | `Windowing` | Window construction and window metrics |
| `laplace` | `LaplaceTransform` | Numerical forward Laplace, inverse, closed forms, second-order `H(s)` |
| `ztransform` | `ZTransform` | Finite Z-transform, DTFT, responses, zeros, group delay |
| `wavelet` | `Wavelet` | Haar functions, DWT/IDWT, energy, denoise, multi-resolution helper |
| `spectral` | `SpectralEstimation` | Periodogram, Welch, peaks, band power, centroid, bandwidth |
| `signal_analysis` | `SignalAnalysis` | Periodicity summary, synthetic tone, autocorrelation |

## Dependencies

Runtime (`Cargo.toml`):

- `serde` 1 with `derive`
- `nalgebra` 0.33
- `num-complex` 0.4

Dev-dependency: `serde_json` 1.

`ZTransform::zeros` builds a companion matrix with `nalgebra`. FFT callers need `num_complex::Complex64`. Several result types derive `serde`.

## Install

```toml
[dependencies]
harmonic-analysis = "0.1.0"
num-complex = "0.4"
```

## Quick start

`Dft::fft` and `Wavelet::denoise` require a power-of-two length. The FFT example uses length 64. The denoise example uses length 8. `SpectralEstimation::welch` pads each segment to the next power of two when `segment_length` is not already a power of two.

```rust
use harmonic_analysis::*;
use num_complex::Complex64;

// FFT (length 64 is a power of two)
let signal: Vec<Complex64> = (0..64).map(|j| {
    Complex64::new((2.0 * std::f64::consts::PI * 4.0 * j as f64 / 64.0).cos(), 0.0)
}).collect();
let spectrum = Dft::fft(&signal);

// Welch PSD
let signal: Vec<f64> = (0..1024).map(|i| {
    (2.0 * std::f64::consts::PI * 50.0 * i as f64 / 44100.0).sin()
}).collect();
let (freqs, psd) = SpectralEstimation::welch(&signal, 44100.0, 256, 128);

// Haar denoise (length 8 is a power of two)
let denoised = Wavelet::denoise(&vec![4.0, 6.0, 8.0, 10.0, 2.0, 4.0, 6.0, 8.0], 1.0);
```

If the FFT length is not a power of two, pad first:

```rust
let padded = Dft::zero_pad_to_power_of_2(&signal);
let spectrum = Dft::fft(&padded);
```

## What the code computes

### Fourier series

`FourierSeries::from_samples` estimates

- `a0 = 2/N * Σ x_j`
- `a_k = 2/N * Σ x_j cos(2π k t_j / T)`
- `b_k = 2/N * Σ x_j sin(2π k t_j / T)`

for `k = 1..=n_harmonics`. Evaluation uses `a0/2 + Σ (a_k cos + b_k sin)`. `verify_parseval` returns the absolute difference between the truncated coefficient power and the sample mean square. That residual is small only when the retained harmonics capture the sample energy.

### DFT and FFT

`Dft::dft` is the direct sum `X_k = Σ_j x_j exp(-2π i k j / n)`. `Dft::idft` conjugates, applies the forward DFT, conjugates, and divides by `n`.

`Dft::fft` is an iterative radix-2 Cooley–Tukey transform: bit-reversal, then butterflies. The source comment says the length must be a power of two. The function itself only special-cases lengths 1 and 2. It does not call `is_power_of_2`, does not pad, and does not return an error for other lengths. `bit_reverse_copy` sets the bit width with `(n as f64).log2() as usize`.

`Dft::ifft` uses `conj(FFT(conj(X))) / N`, so it has the same length requirement as `fft`.

`Dft::zero_pad_to_power_of_2` and `Dft::is_power_of_2` are available. `Dft::power_spectrum` runs `fft` and returns `|X_k|²`.

### Convolution and related helpers

`FourierTransform::convolve` is the direct linear convolution of length `len(a)+len(b)-1`. Empty inputs underflow that length.

`FourierTransform::convolve_fft` zero-pads both inputs to the next power of two at least `len(a)+len(b)-1`, multiplies FFTs, inverse-FFTs, and returns the first `len(a)+len(b)-1` real parts.

`plancherel` runs `Dft::fft` on the input as given. It compares `Σ |x_j|²` with `Σ |X_k|² / n`. That comparison assumes an FFT length that `fft` can handle.

`uncertainty` estimates time and frequency standard deviations from `|x|²` and `|X|²`. Frequency bins run from `0` to `(n-1) fs / n` with no fold of the upper half to negative frequencies. The helper returns the product `Δt · Δf`. It does not check the `1/(4π)` bound.

`cross_correlate` is FFT correlation after the same power-of-two pad as `convolve_fft`.

The module comment says “Continuous Fourier transform properties”. The implemented functions are discrete.

### Windows

Implemented windows: Hamming, Hann, Blackman, Gaussian (`sigma` argument), rectangular. `apply` multiplies sample-wise and stops at the shorter slice. `coherent_gain` is the mean window value. `enbw = N Σ w² / (Σ w)²`. `scalloping_loss` evaluates a half-bin DTFT ratio.

Hann, Blackman, Hamming, and Gaussian divide by `n - 1`. Length 0 or 1 is not guarded.

### Laplace transform

`LaplaceTransform::transform` is a trapezoidal integral of `f(t) e^{-s t}` from `0` to `t_max` with `n_steps` intervals.

Closed forms: `1/s`, `1/(s+a)`, `s/(s²+ω²)`, `ω/(s²+ω²)`, and `K / (s² + 2ζω_n s + ω_n²)`.

`inverse_transform` first accumulates a Talbot-style contour sum, then discards that sum and returns `stehfest(..., n_terms.min(20))`. `stehfest` is private. The public inverse therefore evaluates the real-axis Gaver–Stehfest series, with at most 20 terms. No unit test calls `inverse_transform` or `stehfest`.

### Z-transform

`ZTransform::transform` sums `x[n] z^{-n}` over the finite input. `dtft` evaluates that sum at `z = e^{jω}`. Magnitude is `20 log10 |H|`. Phase is `arg(H)`. Group delay is a centered finite difference of phase with step `d_omega`; phase is not unwrapped.

`first_order_transfer` computes `(b0 + b1 z^{-1}) / (1 + a1 z^{-1})`.

`zeros` reverses the coefficient list and finds companion-matrix eigenvalues with `nalgebra`. The source comment describes an FIR zero check. There is no pole analysis and no unit test for `zeros`.

### Haar wavelets

`haar_dwt` requires length at least 2 and a power of two. Otherwise it returns an empty level list. Each level stores orthonormal averages and differences scaled by `1/√2`.

`haar_idwt` reconstructs from the final approximation and the detail vectors, finest last in the input order used by `denoise` (details are applied in reverse). It indexes `detail[i]` with no length check.

`denoise` soft-thresholds detail coefficients. If the DWT returns no levels, `denoise` returns the input unchanged.

`wavelet_energy` returns the sum of squared details at each DWT level.

`multiresolution` calls `haar_dwt` and then `levels.last().unwrap()`. A non-power-of-two or length-0/1 input panics. No unit test covers `multiresolution`.

### Spectral estimation

`periodogram` zero-pads to the next power of two, runs `fft`, and returns ` |X_k|² / (fs · n) ` with `n` the original length. Frequency bins use the padded FFT length.

`welch` splits the signal into segments of `segment_length` with hop `segment_length - overlap`, applies a Hann window of length `segment_length`, pads each windowed segment to a power-of-two FFT length, averages `|X|²`, and divides by `fs · Σ w² · n_segments`. If `overlap >= segment_length`, the hop underflows. If the signal is shorter than one segment, the segment loop can skip every segment and leave a zero PSD.

`find_peaks` looks only at the first half of the PSD. `spectral_centroid` and `spectral_bandwidth` also use the first half.

### Signal analysis

`SignalAnalysis::analyze` builds a periodogram, keeps peaks above 5% of the maximum PSD bin, estimates a period as `round(sample_rate / freq)`, and sets a periodicity score from peak power over total PSD power, capped at 1.

Phase for each peak is `arg` of an FFT bin. That FFT is `Dft::fft` on the raw complexified signal, with no pad. If `signal.len()` is not a power of two, that phase path uses the unrestricted FFT.

Wavelet energies in `analyze` are computed after padding the signal to the next power of two.

`autocorrelation` is a mean-centered, lag-truncated correlation normalized by the zero-lag energy. `detect_period_autocorrelation` returns the first lag `≥ 2` that is a local peak above `threshold`.

## Limits

- Radix-2 `fft` / `ifft` / `power_spectrum` / Plancherel / uncertainty / unpadded peak phase assume a power-of-two length. The FFT does not enforce that.
- Direct `dft` / `idft` accept any positive length. Length 0 divides by `n` in `idft`.
- Haar DWT, IDWT callers, denoise, and energy need a power-of-two length. `multiresolution` panics otherwise.
- Inverse Laplace is untested. The public inverse ignores the Talbot sum it computes and returns Stehfest with at most 20 terms.
- `ZTransform::zeros` is untested.
- Welch smoothness is not tested. The Welch test named for smoothness only checks that periodogram and Welch bins are nonnegative.
- The uncertainty test checks that the product is positive. It does not check `Δt · Δf ≥ 1/(4π)`.
- Cross-correlation is tested only for output length.
- Window constructors are unsafe at length 0 or 1.
- `src/lib.rs` crate docs say “discrete/coroutine Fourier transforms”. The modules implement discrete and sample-based transforms, not a coroutine API.

## Tests

The crate source contains **76** `#[test]` functions in **8 of 9** library modules (`src/lib.rs` has 0 of 76):

| File | `#[test]` count |
|---|---:|
| `src/dft.rs` | 11 of 76 |
| `src/fourier_series.rs` | 7 of 76 |
| `src/fourier_transform.rs` | 7 of 76 |
| `src/laplace.rs` | 5 of 76 |
| `src/ztransform.rs` | 9 of 76 |
| `src/wavelet.rs` | 9 of 76 |
| `src/windowing.rs` | 13 of 76 |
| `src/spectral.rs` | 8 of 76 |
| `src/signal_analysis.rs` | 7 of 76 |
| `src/lib.rs` | 0 of 76 |

There is no `tests/` directory. Inverse Laplace, `ZTransform::zeros`, and `Wavelet::multiresolution` have 0 of 76 tests.

## License

MIT OR Apache-2.0, matching `Cargo.toml`.
