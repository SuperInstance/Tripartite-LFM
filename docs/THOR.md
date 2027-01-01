# This Thor, measured 2026-12-30

Host `thor`. These are measurements from this machine on the day the reference harness first ran.
They replace the design notes that quoted a different JetPack and a round 128 GB.

| Fact | Measurement |
|---|---|
| Board software | JetPack 7.2.2-b56, L4T R39 revision 2.2 |
| CUDA compiler | 13.5, V13.5.79 |
| GPU | NVIDIA Thor, driver 595.113, compute capability 11.0 |
| Memory | 125686 MB reported by `/proc/meminfo` and tegrastats |
| Power mode | MAXN |
| `nvcc -arch=sm_110` and `sm_110a` | both compiled a trivial kernel; a tiny `sm_110` integer checksum later launched with mismatches 0 |
| NVFP4 grouped-GEMM rate | not measured |

## Occupancy rechecked 2026-12-30T18:48:03-0900

Ports 8001, 8002, 8099, 8791, and 8792 were down. Ports 11434 and 8188 were listening. `nvidia-smi` reported GPU util 98%, 57 C, 23.61 W, graphics clock 1575 MHz, driver 595.113. Compute apps were `thor_math_queue.py` pid 2578 at 6223 MiB, ComfyUI pid 2170 at 102 MiB, Godot pid 122602 at 593 MiB, and an ollama `llama-server` pid 527016 at 6898 MiB serving `qwen3.5:9b`. The GPU was contended. The harness therefore defaults to `LFM2-350M-Q4_K_M` on CPU, port 8792, and does not place another model on the GPU unless the caller sets `allow_gpu`.

`python3 -m tripartite doctor --idle` still requires ports 8001, 8002, and 8099 to be listening, along with 8791 and 8792 down, weights present, and a verifying witness. At this recheck those three GPU ports were down, so idle exited 1 with reason `a resident GPU server is not listening`. Those servers were not started to make idle pass.

The only LFM weights present were that 219 MB GGUF. `LFM2-1.2B` and `LFM3-Audio-2B` were empty stubs. LFM2-8B-A1B was not on the machine.

## First harness run

A CPU decode of LFM2-350M answered. The first cost pass charged whole-box input power, about 99 W, to a CPU request and reported about 748 J for one call. That number was system energy during the window. The harness now debits the CPU+SoC rail for a CPU trunk and records the system window beside it. After that change, six CPU requests debited 109.35 J of rail energy.

On the same prompt, later latency forecasts used the median of recent requests. Four scored requests forecast 1216–1234 ms. Observed latencies were 1562, 1252, 1389, and 2864 ms. Mean negative log likelihood on those four was 8.47, with predictive spread near 1.1 s. Ten scored requests had an on-time rate of 0.9. This is a small sample on a contended box.

## What the trunk did

LFM2-350M followed a constrained sentence prompt and included `Thor`. Asked for `2+2`, it returned `24` on one run and `14` on another. Logos, checking for an exact `4`, returned FAIL both times. A substring check would have passed `24` because it contains `4`. The checker now requires a token boundary.

The console at `http://127.0.0.1:8791/` was driven in Firefox. The default prompt asked the model to name the machine, with Logos requiring the token `Thor`. The trunk answered that it was running on a vintage Model T Ford. The console showed FAIL, the witness count advanced, and a Used click advanced the witness again. Under that browser load, two requests took 14.7 s and 16.0 s. The earlier quiet-CPU sample was about 0.7–1.6 s.

## What was not run

The private-state ablation is pre-registered in `prereg/private-state-ablation.md` and has not been run. The NVFP4 throughput spike was not run. No triad was trained.
