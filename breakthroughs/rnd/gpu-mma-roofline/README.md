# gpu-mma-roofline -- E1..E4 for the RTX 4050 (sm_89)

Four pre-registered experiments on the integer/float tensor-core roofline and
on the integer determinism island, staged and compiled for sm_89 while the
WSL2 <-> Windows GPU bridge is down.

**Status: STAGED, NOT FIRED.** Every device number is [pending]. The offline
compile status is [measured] -- see `RUNBOOK.md` section 6.

| file | what |
|---|---|
| `RUNBOOK.md` | **the pre-registration**: bridge gate, exact commands, frozen measurement method, the four kills, what a negative means, how to record the run |
| `roofline_int.cu` | E1: integer roofline (memory roof / compute roof / intensity sweep / INT8 GEMM anchor) |
| `roofline_float.cu` | E2: float roofline, identical structure with `mma.m16n8k16.f32.f16.f16.f32` |
| `determinism_int.cu` | E3: integer determinism island -- 100 launches + cross-check against the CPU oracle |
| `determinism_float.cu` | E4: float non-determinism control -- D1..D4 divergence metrics |
| `cpu_oracle.c` | the CPU reference for E3/E4: same seeds, same documented order, pure C11 |
| `roofline_common.h` | shared kernels, the generator, the MMA wrappers and the fragment layouts |
| `compile_offline.sh` | offline compile verification (no device needed) |
| `fire.sh` | one-shot fire script: bridge gate -> build -> clocks -> run -> verdict |
| `analyze.py` | applies the pre-registered E1/E2 decision rules |
| `check_determinism.py` | applies the pre-registered E3/E4 decision rules |
| `RESULTS.md` | the results file -- [pending] until the bridge recovers |
| `readiness.cu`, `readiness.sm89.cubin` | the earlier staged readiness probe (kept) |

Fire it:

```bash
bash fire.sh          # gates on the bridge, then runs everything and prints the verdicts
bash compile_offline.sh   # build only; works with no GPU present
```

The idea behind the lane is in
`.research-cache/algebraic-ai/GPU-DEEP-INSIGHT.md` (the integer-MMA determinism
thesis) and the summary is in `research/nightshift/GPU-EXPERIMENT-DESIGNS.md`.
