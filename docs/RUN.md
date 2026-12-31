# Running the harness on this Thor

The reference harness is standard-library Python. It talks to a trunk that is already serving.

## Start the CPU trunk

```bash
/home/caseydigennaro/llama.cpp/build/bin/llama-server \
  -m /home/caseydigennaro/models/LFM2-350M/LFM2-350M-Q4_K_M.gguf \
  -ngl 0 -c 2048 --parallel 1 --port 8792 --host 127.0.0.1 \
  --alias lfm2-350m --jinja
```

CPU only, so the resident GPU servers stay undisturbed.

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
python3 -m tripartite verify
python3 -m unittest tests.test_harness -v
```

A verdict of `OPEN` means a mind had no priors or no check. It is not a low-confidence `PASS`.

The harness keeps a dianoia mind at `var/dianoia.dmnd`. After each answered request it counts the outcome. The next request may spend a smaller token budget when that mind has earned a preference. Until it has lived three outcomes, the choice stays `OPEN`. Build the learner with:

```bash
cd /home/caseydigennaro/groksetup/dianoia
cargo build --release -p dianoia-host
```
