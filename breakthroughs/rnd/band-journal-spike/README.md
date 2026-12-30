# band-journal spike

FUSE rank-1 prototype: band-gated journaling vs naive per-revision snapshots on
real parametric-CAD revision histories. publish=false; no git; all artifacts
under this directory.

- `src/` — stdlib-only extractor + journal modes + runner (see SPIKE-RESULTS.md §9)
- `corpus/clones/` — bare clones of the three corpus repos (licenses in SPIKE-RESULTS.md §2)
- `results/spike_results.json` — full measurement output
- `SPIKE-RESULTS.md` — the deliverable: corpus table, ratios, replay counts, verdict, findings

Run: `cd src && python3 run_spike.py`
