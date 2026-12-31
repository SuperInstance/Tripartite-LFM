# RERUN-PINS-CERT — live pins, Buckmaster listing, Papex result JSON

Access date: 2026-12-30 local / 2026-12-31 UTC. Lane: grok3 rerun-lane. One-lens evidence. Not a Clay decision.
This write live-fetched the rows that the committed 50-line `RERUN-ECOSYSTEM.md` still labels `[reported-from-lane-notes]`. `RERUN-ECOSYSTEM.md` was left unchanged.
This lane did not clone, run `lake build`, Comparator, nanoda, or any kernel checker.
README text, `formalization.yaml`, `AUDIT_REPORT.md`, `RESULTS.md`, and the Papex `result.json` table fields are published claims. They are not builds by this lane.

Fetch window UTC: `2026-12-31T04:46:08Z`–`2026-12-31T04:46:56Z`.
Raw status, headers, and bodies: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/rerun-pins-cert-20261230/`.
Method: unauthenticated `curl`. No HTTP 403 occurred. Retry budget unused.
`gh` was not used: the local `gh` token was invalid.

`[verified-by-fetch]` = HTTP body saved in the window above.

## Fetch table

| URL | HTTP | exact quoted sentence or field |
| --- | --- | --- |
| https://api.github.com/repos/openai/NavierStokesAndEuler | 200 | `"stargazers_count": 2173`; `"pushed_at": "2026-09-10T15:14:13Z"`; `"default_branch": "main"`; `"description": "Lean certificates accompanying Navier-Stokes and Euler results"` `[verified-by-fetch]` |
| https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/lean-toolchain | 200 | `leanprover/lean4:v4.34.0-rc2` `[verified-by-fetch]` |
| https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/lakefile.toml | 200 | `rev = "v4.34.0-rc2"` on both `mathlib` and `Comparator`; `defaultTargets = ["NavierStokes", "Euler", "ComparatorChallenges"]` `[verified-by-fetch]` |
| https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/lakefile.lean | 404 | body `404: Not Found` `[verified-by-fetch]` |
| https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/formalization.yaml | 200 | `sorry_count: 0`; `review:` / `status: "self-assessed"`; declaration `NavierStokes.Comparator.navier_stokes_breakdown_R3` with axioms `propext`, `Classical.choice`, `Quot.sound` `[verified-by-fetch]` |
| https://raw.githubusercontent.com/openai/NavierStokesAndEuler/main/lake-manifest.json | 200 | mathlib `"rev": "85e3a25e006c35636f0e53b0e9296caca2685bc0"`, `"inputRev": "v4.34.0-rc2"`; Comparator `"rev": "19e111e2141cf333c7daff0f64c5f24acc91dd2e"`, `"inputRev": "v4.34.0-rc2"` `[verified-by-fetch]` |
| https://api.github.com/repos/openai/NavierStokesAndEuler/actions/runs?per_page=1 | 200 | `{"total_count":0,"workflow_runs":[]}` `[verified-by-fetch]` |
| https://api.github.com/repos/openai/NavierStokesAndEuler/contents/?ref=main | 200 | root names include `formalization.yaml`, `lake-manifest.json`, `lakefile.toml`, `lean-toolchain` `[verified-by-fetch]` |
| https://api.github.com/repos/tristanbuckmaster/navier-stokes | 200 | `"stargazers_count": 503`; `"pushed_at": "2026-11-20T13:33:18Z"`; `"default_branch": "main"` `[verified-by-fetch]` |
| https://raw.githubusercontent.com/tristanbuckmaster/navier-stokes/HEAD/README.md | 200 | `The certificate whose hash the paper gives is not in this repository; the paper says that it will be released.` Also: `which is not part of the formalization and is not in this repository either.` Also: `The patched package was not rebuilt when this repository was assembled.` `[verified-by-fetch]` |
| https://api.github.com/repos/tristanbuckmaster/navier-stokes/contents/?ref=HEAD | 200 | root listing: `.gitignore`, `README.md`, `lean/`, `paper/` `[verified-by-fetch]` |
| https://api.github.com/repos/tristanbuckmaster/navier-stokes/contents/paper?ref=HEAD | 200 | `paper/finite-time-blow-up-navier-stokes.pdf` size `1615293` `[verified-by-fetch]` |
| https://api.github.com/repos/tristanbuckmaster/navier-stokes/contents/lean?ref=HEAD | 200 | `lean/` names include `CertificateChallenge.lean`, `comparator-certificate.json`, `lean-toolchain`, `lakefile.toml` `[verified-by-fetch]` |
| https://api.github.com/repos/tristanbuckmaster/navier-stokes/git/trees/HEAD?recursive=1 | 200 | `"truncated": false`; 2305 entries; 2285 blobs. Path search `numerical`: 0 hits. Path search `certificate`: 11 Lean/JSON paths, all under `lean/`. Path search `residual`: 15 Lean paths under `lean/Breakdown/`. Non-Lean blobs: `.gitignore`, `README.md`, `lean/NOTICE`, `lean/README.md`, six `comparator*.json`, `lean/lake-manifest.json`, `lean/lakefile.toml`, `lean/lean-toolchain`, `paper/finite-time-blow-up-navier-stokes.pdf` `[verified-by-fetch]` |
| https://raw.githubusercontent.com/papexlabs/checks/main/batch1/out/2d93eaa1.a1/result.json | 200 | `"commit_requested": "f9e8bc5b38b6e212696e8a30e3e91517af887bbd"`; `"commit_checked_out": "f9e8bc5b38b6e212696e8a30e3e91517af887bbd"`; `"build": { "outcome": "built", ... }`; pass-1 kernels `"nanoda kernel accepts the solution"` and `"Lean default kernel accepts the solution"` `[verified-by-fetch]` |
| https://api.github.com/repos/papexlabs/checks/contents/batch1/out/2d93eaa1.a1/?ref=main | 302 then 200 | directory names: `DONE`, `progress.log`, `result.json`, `steps/` `[verified-by-fetch]` |
| https://api.github.com/repos/papexlabs/checks/contents/batch1/out/2d93eaa1.a1/result.json?ref=main | 200 | contents API size `19358`; download matches the raw `result.json` byte count `[verified-by-fetch]` |
| https://raw.githubusercontent.com/sunnyspot114514/NavierStokesAndEuler-audit/HEAD/AUDIT_REPORT.md | 200 | `Independent Comparator + Lean kernel + nanoda replay of upstream` verdict cell `**PASS**`; frozen commit `` `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538` ``; `Clay Institute still lists Navier–Stokes as **Unsolved** officially; this note does **not** assert official Clay recognition.` `[verified-by-fetch]` |
| https://api.github.com/repos/sunnyspot114514/NavierStokesAndEuler-audit | 200 | `"stargazers_count": 0`; `"pushed_at": "2026-12-23T16:57:07Z"`; `"default_branch": "main"` `[verified-by-fetch]` |
| https://raw.githubusercontent.com/rayman813/navierstokes-lean-independent-rebuild/HEAD/RESULTS.md | 200 | `Commit verified: f9e8bc5b38b6e212696e8a30e3e91517af887bbd (main, pushed 2026-09-10 11:51 UTC).`; `Exit 0. 11,424 jobs. 0 errors.`; `NavierStokes.json  exit 0  10m08s  nanoda accepts, Lean kernel accepts, "Your solution is okay!"` `[verified-by-fetch]` |
| https://api.github.com/repos/rayman813/navierstokes-lean-independent-rebuild | 200 | `"stargazers_count": 1`; `"pushed_at": "2026-09-11T14:51:47Z"`; `"default_branch": "main"` `[verified-by-fetch]` |

OpenAI repo API `Date` header is `Thu, 31 Dec 2026 04:45:53 GMT` with `cache-control: public, max-age=60`. Local fetch clock for that URL was `2026-12-31T04:46:08Z`. Body fields above are from the saved 200 body.

## OpenAI pins (live)

Recorded from the 200 bodies: stars 2173, `pushed_at` `2026-09-10T15:14:13Z`, default branch `main`.
Toolchain pin: `leanprover/lean4:v4.34.0-rc2`.
Lakefile pin: `lakefile.toml` requires mathlib and Comparator at `v4.34.0-rc2`. Public raw `lakefile.lean` returned 404.
`formalization.yaml` is present, `sorry_count: 0`, review `self-assessed`.
Actions API exposes `total_count` 0.
These yaml and README sentences are repository claims. This lane did not rebuild the package.

## Buckmaster numerical certificate search

Saved README search:

- `certificate`: two hits, both in the “What is and is not here” paragraph quoted above.
- `numerical`: zero hits.
- `residual`: zero hits.

Saved listing / recursive tree search:

- `certificate`: 11 paths, all Lean sources or Comparator JSON under `lean/` (`CertificateChallenge.lean`, `comparator-certificate.json`, and related `Cert*` modules). Those names are formalization files.
- `numerical`: 0 paths.
- `residual`: 15 Lean paths under `lean/Breakdown/`. Those names are formalization files.

Root listing is `.gitignore`, `README.md`, `lean/`, `paper/`. `paper/` holds the PDF only. The recursive tree is not truncated. No numerical certificate data file (hash payload, Arb/FLINT output, or other non-Lean certificate blob) is in the listing.

The README sentence that the certificate is not in the repository is an author claim. The listing is the file-presence check by this lane. Numerical certificate file found: no.

## Papex `f9e8bc5`

The named raw URL returned HTTP 200, so the contents-API fallback was confirmatory. Directory listing includes `result.json`.
Substring `f9e8bc5` appears 3 times in the saved raw body, each time as the full hash `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` (`commit_requested`, clone command, `commit_checked_out`).
`f9e8bc5` found in the Papex result body: yes.

The JSON fields `built`, `pass`, and `accepts` are Papex published-table claims. This lane did not rerun that Comparator job.

## Audit and rebuild notes (claims only)

`sunnyspot114514/NavierStokesAndEuler-audit` `AUDIT_REPORT.md` is a published audit note. It claims Comparator + Lean kernel + nanoda replay PASS on frozen commit `8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538`. This lane did not treat that note as a machine check.

`rayman813/navierstokes-lean-independent-rebuild` `RESULTS.md` is a published rebuild log summary. It claims lake build exit 0 on `f9e8bc5` and Comparator/nanoda accepts. This lane did not treat those logs as machine-checked.

## Disagreements versus committed `RERUN-ECOSYSTEM.md`

Committed file: `/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/RERUN-ECOSYSTEM.md` (50 lines). That file was not edited.

### openai pins

Committed row: live stars 2173 and `pushed_at` `2026-09-10T15:14:13Z` `[verified-by-fetch]`; toolchain `leanprover/lean4:v4.34.0-rc2`, `formalization.yaml` self-assessed, and Actions 0 labeled `[reported-from-lane-notes]`.

This fetch: stars 2173, `pushed_at` `2026-09-10T15:14:13Z`, default branch `main`. Live `lean-toolchain` is `leanprover/lean4:v4.34.0-rc2`. Live `lakefile.toml` pins mathlib and Comparator at `v4.34.0-rc2`. Live `formalization.yaml` has `status: "self-assessed"` and `sorry_count: 0`. Live Actions `total_count` is 0.

Value disagreement on those pin fields: none. Label disagreement: the committed row still marks the pins, yaml, and Actions count as `[reported-from-lane-notes]`. This file records them as live-fetched.

### Buckmaster numerical certificate

Committed row: live stars 503 and `pushed_at` `2026-11-20T13:33:18Z` `[verified-by-fetch]`; “Numerical certificate file still reported absent in sweep-C `[reported-from-lane-notes]`”. Status paragraph: “The November unforced claim still has no public numerical certificate file in `tristanbuckmaster/navier-stokes`.”

This fetch: stars 503, `pushed_at` `2026-11-20T13:33:18Z`. Live README says the hash certificate is not in the repository and the Arb/FLINT computation is not in the repository. Live tree has no path containing `numerical` and no numerical certificate data file.

Value disagreement on absence: none. Label disagreement: the committed row still marks absence as `[reported-from-lane-notes]`. This file records absence from the live README and listing. Lean filenames containing `Certificate` are present and are not a numerical certificate file.

### Papex `f9e8bc5`

Committed row: live Papex `pushed_at` `2026-12-30T21:04:45Z`, stars 0 `[verified-by-fetch]`; “Landed `batch1/summary.md` records OpenAI Comparator pass on `f9e8bc5` `[reported-from-lane-notes]` sweep-C.”

This fetch did not re-read `batch1/summary.md`. It fetched `batch1/out/2d93eaa1.a1/result.json`. That body contains `f9e8bc5b38b6e212696e8a30e3e91517af887bbd` in `commit_requested` and `commit_checked_out`, with published pass-1 kernel lines `nanoda kernel accepts the solution` and `Lean default kernel accepts the solution`.

Disagreement: the committed row attributes the `f9e8bc5` record to `batch1/summary.md` and labels it `[reported-from-lane-notes]`. The live result JSON named by earlier notes does carry `f9e8bc5`. Whether `batch1/summary.md` itself contains that short hash is outside this fetch set.

## Limits

- HTTP 403 did not occur.
- `lakefile.lean` 404 is the missing alternate lakefile; `lakefile.toml` is the public pin file.
- Papex contents URL with a trailing slash returned 302, then 200 after redirect.
- README, yaml, audit notes, rebuild notes, and Papex JSON remain claims. This lane did not rebuild Lean or rerun a kernel.
- Not a Clay decision.
