# Running the harness on this Thor

The reference harness is standard-library Python. It talks to a trunk that is already serving.

Between tasks, leave the console on port 8791 and the CPU trunk on port 8792 down.
Leave other GPU work as found. Check idle state without starting anything:

```bash
cd /home/caseydigennaro/groksetup/Tripartite-LFM
python3 -m tripartite doctor --idle
```

`doctor --idle` succeeds when ports 8791 and 8792 are down, the LFM2-350M
weights are present, the witness verifies, and a default ask would select no
trunk. GPU listen state for 8001, 8002, and 8099 stays a published fact in the
receipt. Idle does not require those GPU servers to be listening. Do not start
8791, 8792, or the GPU servers to make doctor pass.

`python3 -m tripartite doctor` requires the default CPU trunk on 8792 and exits
nonzero while that port is down. Doctor does not bind 8791 or 8792, and it does
not generate on a GPU trunk.

A default ask stays on the CPU trunk. A GPU trunk requires an explicit trunk id
and `--allow-gpu`:

```bash
python3 -m tripartite ask "hello" --trunk qwen3-coder-30b --allow-gpu
```

Do not use that path while the GPU is already serving other work.

## Start the CPU trunk

```bash
/home/caseydigennaro/llama.cpp/build/bin/llama-server \
  -m /home/caseydigennaro/models/LFM2-350M/LFM2-350M-Q4_K_M.gguf \
  -ngl 0 -c 2048 --parallel 1 --port 8792 --host 127.0.0.1 \
  --alias lfm2-350m --jinja
```

CPU only, so this harness does not place another model on the GPU.

## Start the console

```bash
cd /home/caseydigennaro/groksetup/Tripartite-LFM
python3 -m tripartite serve --host 127.0.0.1 --port 8791
```

Open `http://127.0.0.1:8791/`.

## One request from the shell

```bash
python3 -m tripartite ask "Reply with exactly this sentence and nothing else: Thor is the host." \
  --must-include Thor --audience human
python3 -m tripartite ask "2+2" --exact 4 --audience human
python3 -m tripartite verify
python3 -m unittest tests.test_harness -v
python3 -m pytest -q tests/test_harness.py
python3 -m tripartite ablate --out /tmp/ablation-receipt-skeleton.json
```

The ablation runner reads `prereg/private-state-ablation.md`, writes a receipt
skeleton, and exits. With the current status it reports that the ablation was
not run.

Logos checks the runtime already implements are `--exact`, `--must-include`,
`--must-not-include`, and `--json`. `--veto` is the external veto path.
The default max tokens for the CLI, `Runtime.ask`, the console, and `/v1/ask`
is 96.

The console sends those same Logos checks and the veto. After a refresh it
lists recent request ids from the witness so Used still works.

A verdict of `OPEN` means a mind had no priors or no check. It is not a low-confidence `PASS`.

The harness keeps a dianoia mind at `var/dianoia.dmnd`. After each answered request it counts the outcome. The next request may spend a smaller token budget when that mind has earned a preference. Until it has lived three outcomes, the choice stays `OPEN`. If `learner.json` is absent, the counted step is read from the outcomes already stored in that mind. Build the learner with:

```bash
cd /home/caseydigennaro/groksetup/dianoia
cargo build --release -p dianoia-host
```
