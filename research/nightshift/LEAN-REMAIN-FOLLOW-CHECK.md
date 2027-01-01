# LEAN-REMAIN-FOLLOW-CHECK — parent re-read of saved remain-follow bodies

Access time UTC: `2026-12-31T05:32:46Z`. Parent re-read of `LEAN-REMAIN-FOLLOW.md` against saved bodies under `raw/lean-remain-follow-20261231/`, `raw/lean-fork-remain-186-20261231/`, `raw/lean-estate-remain-20261231/`, and `raw/rerun-pins-cert-20261230/`. `LEAN-REMAIN-FOLLOW.md` was left unchanged (sha256 `f4b35481672cd6d36cae47078f10af2ed881cebb88fdecee85e9cef92f072141`, 16861 bytes, 191 lines). `LEAN-FORK-REMAIN-186.md`, `RERUN-ECOSYSTEM.md`, and `RERUN-ECOSYSTEM-FINAL.md` were left unchanged. No git, clone, lake build, README edit, file delete, or stop of any elan/lean process. Blind lens: claim-binder design files were not read.

Labels used here: `[measured]` = local file, listing, size, hash, status, or timestamp observed this check. `[inferred]` = arithmetic or a reading of those observations.

This is one-lens evidence, not a Clay decision.

Original fetch window on the saved clock: `2026-12-31T05:21:07Z`–`2026-12-31T05:22:51Z`.

HTTP 403 is a distinct status from HTTP 404. README identity is not tree identity.

## Counts that matched

### 1. Twenty-three fetches, all HTTP 200

Saved dir inventory this check: 97 files. Of those, 23 `.body`, 23 `.status`, 23 `.headers`, 23 `.err`. [measured]

Saved `.status` files: 23 files, each `200` plus newline. HTTP 200: **23**. HTTP 403: **0**. HTTP 404: **0**. HTTP 406: **0**. Other status values: **0**. [measured]

Saved `.err` files: 23 files, each 0 bytes. [measured]

`fetch-log.tsv` has 23 data rows plus header. All 23 `http` values are `200`. All 23 URLs are `raw.githubusercontent.com`. No row uses `api.github.com`. First row `2026-12-31T05:21:09Z`; last row `2026-12-31T05:22:51Z`. Both sit inside the window named on `LEAN-REMAIN-FOLLOW.md` line 9 and in `fetch-window.txt`. [measured]

`fetch-window.txt`: `fetch_start_utc=2026-12-31T05:21:07Z`, `fetch_end_utc=2026-12-31T05:22:51Z`, `fetches=23`. `fetch-window-start.txt` is `2026-12-31T05:21:07Z`. [measured]

Each fetch-log row’s bytes and md5 match the saved `.body`. `Content-Length` on every saved header equals the saved body size. Note live-fetch table lines 140–162 match `fetch-log.tsv` on index, UTC second, HTTP, bytes, and URL. Matches note lines 9–11 and 136. [measured]

### 2. OpenAI `lean-toolchain`

Saved `openai-lean-toolchain.body`: HTTP status `200`, **29** bytes, md5 `ab383bc4528cc950b0ed43e564411d4a`. Body is `leanprover/lean4:v4.34.0-rc2` plus one trailing newline. Matches note line 34. [measured]

The same 29-byte body is byte-identical to `raw/lean-estate-remain-20261231/openai-lean-toolchain.body` (05:03Z window) and `raw/rerun-pins-cert-20261230/openai-lean-toolchain.body` (04:46Z window), and to the local clone file `ns-rerun/NavierStokesAndEuler/lean-toolchain`. [measured]

### 3. OpenAI lakefile, manifest, and yaml md5s

| File | HTTP | bytes | md5 | Matches note |
| --- | --- | --- | --- | --- |
| `openai-lakefile-toml.body` | 200 | 662 | `308280c50b5d6a8e20c6c2eabcf1c487` | line 35 |
| `openai-formalization-yaml.body` | 200 | 4555 | `0bd47c67539de6be3b07988c17cbf700` | line 36 |
| `openai-lake-manifest.body` | 200 | 3810 | `3920a9188f468adf531bbfd28e753ffd` | line 37 |

[measured]

Lakefile body names package `NavierStokesAndEuler`, default targets `NavierStokes`, `Euler`, and `ComparatorChallenges`, mathlib `rev = "v4.34.0-rc2"`, Comparator `rev = "v4.34.0-rc2"`, and Euler options `autoImplicit = false`, `warningAsError = true`. Matches note lines 35 and 41. [measured]

Manifest body names package `fluidEquations`. mathlib `inputRev` `v4.34.0-rc2` rev `85e3a25e006c35636f0e53b0e9296caca2685bc0`. Comparator `inputRev` `v4.34.0-rc2` rev `19e111e2141cf333c7daff0f64c5f24acc91dd2e`. Cli `inputRev` `v4.34.0-rc2`. Matches note line 37. [measured]

Yaml body records project `sorry_count: 0` and four `main_results` each `sorry_count: 0`, and `review.status: "self-assessed"`. The yaml body does not contain `leanprover/lean4` or `v4.34.0-rc2`. Matches note lines 36 and 41. Those yaml sentences remain repository self-reports. [measured]

Live pin bodies match the saved estate-remain copies (toolchain, lakefile, yaml), the saved pins-cert copies (toolchain, lakefile, yaml, manifest), and the clone files `lean-toolchain`, `lakefile.toml`, `formalization.yaml`, and `lake-manifest.json` byte for byte. The 05:03Z estate-remain dir has no `openai-lake-manifest.body`. Matches note lines 34–39. [measured]

Historical yaml: `openai-formalization-yaml-8937a8f.body` HTTP 200, 4379 bytes, md5 `399af9ba064a2bbd2f6fcd82d7accb67`. `openai-formalization-yaml-f9e8bc5.body` HTTP 200, 4555 bytes, md5 `0bd47c67539de6be3b07988c17cbf700`, byte-identical to current HEAD yaml. The unified diff of those two OpenAI yaml bodies is two added source `id` PDF URL lines on current HEAD / `f9e8bc5`. Matches note lines 47–52. [measured]

`raw/rerun-pins-cert-20261230/openai-lakefile-lean.status` is `404`. Pins-cert window `2026-12-31T04:46:08Z`–`04:46:56Z`. Matches note line 176. [measured]

### 4. Remain-186 README md5 groups

This check re-hashed the saved bodies under `raw/lean-fork-remain-186-20261231/` and did not re-fetch the 186 READMEs. [measured]

| Check | Result |
| --- | --- |
| Names in `names-186.tsv` | 186 |
| Saved fork `*-README.body` files | 186 |
| Saved fork status `200` | 186 |
| md5 `2b67ccc10175c10c71e0462ea8bd8f91` (2018 bytes) | **120** |
| md5 `d5575afa657ac8dc36a358bd43f16282` (2470 bytes) | **66** |
| Other md5 | **0** |

120 + 66 = 186. Matches note lines 62–67. [measured]

The 120 bodies in the first group are byte-identical to each other and to estate-remain `fork-0xErgod-README.body` (2018 bytes, same md5). The 66 bodies in the second group are byte-identical to each other and to estate-remain `fork-AdaWorldAPI-README.body` (2470 bytes, same md5). The two group bodies are not equal. Matches note line 70. [measured]

`raw/lean-remain-follow-20261231/remain-186-md5-reconfirm.tsv` has 186 data rows. Recomputed status, bytes, and md5 match every row. Remain-186 `readme-analysis.tsv` has 186 rows and `openai_match=True` on every row. Matches note line 70. [measured]

Saved remain-186 `.status` files including Buckmaster `lean/README.md`: 187 files, each `200`. HTTP 403: **0**. HTTP 404: **0**. [measured]

Because no README md5 differed, the outlier-tree sample named by `LEAN-FORK-REMAIN-186.md` line 278 still has an empty candidate set. Trees of these 186 forks were not walked this check. README identity is not tree identity. [inferred] from the md5 groups; tree contents [unverified] this check.

### 5. Eight-fork yaml sample and Comparator README

Eight of the 186 were yaml-fetched and Comparator-README-fetched. The seven renamed slugs in `names-186.tsv` plus first index name `5ky9uy/NavierStokesAndEuler` are exactly those eight. `names-186.tsv` `pushed_at` values match note lines 82–89. Saved README md5 prefixes on those eight match the note table. All 16 fork URLs have saved status `200`. Matches note lines 76–78. [measured]

| Repo | yaml HTTP | yaml bytes | yaml md5 | vs OpenAI `8937a8f` | vs current HEAD | Comparator HTTP | Comparator bytes | Comparator md5 | Comparator vs OpenAI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `KETI-Andy/NS-exp` | 200 | 4379 | `399af9ba064a2bbd2f6fcd82d7accb67` | byte match | differs | 200 | 665 | `b40f2073e1ae82632b77c4c756bd8bd7` | byte match |
| `Millennialinformaticist/NavierStokesAndEuler-tracktrend` | 200 | 4379 | `399af9ba064a2bbd2f6fcd82d7accb67` | byte match | differs | 200 | 665 | `b40f2073e1ae82632b77c4c756bd8bd7` | byte match |
| `5ky9uy/NavierStokesAndEuler` | 200 | 4379 | `399af9ba064a2bbd2f6fcd82d7accb67` | byte match | differs | 200 | 665 | `b40f2073e1ae82632b77c4c756bd8bd7` | byte match |
| `cos4comp/nse2` | 200 | 4555 | `0bd47c67539de6be3b07988c17cbf700` | differs | byte match | 200 | 665 | `b40f2073e1ae82632b77c4c756bd8bd7` | byte match |
| `v5ph/navier-study` | 200 | 4555 | `0bd47c67539de6be3b07988c17cbf700` | differs | byte match | 200 | 665 | `b40f2073e1ae82632b77c4c756bd8bd7` | byte match |
| `swxrob/fork_navierstokesandeuler` | 200 | 4555 | `0bd47c67539de6be3b07988c17cbf700` | differs | byte match | 200 | 665 | `b40f2073e1ae82632b77c4c756bd8bd7` | byte match |
| `andyrandriamiarisoa-web/OpenAi_NavierStokesAndEuler` | 200 | 4555 | `0bd47c67539de6be3b07988c17cbf700` | differs | byte match | 200 | 665 | `b40f2073e1ae82632b77c4c756bd8bd7` | byte match |
| `joshjvmes/NavierStokesAndEuler-openai` | 200 | 4555 | `0bd47c67539de6be3b07988c17cbf700` | differs | byte match | 200 | 665 | `b40f2073e1ae82632b77c4c756bd8bd7` | byte match |

Three yaml bodies are 4379 bytes and byte-identical to OpenAI `formalization.yaml` at `8937a8f`. Five yaml bodies are 4555 bytes and byte-identical to current OpenAI HEAD. Matches note lines 82–91. [measured]

OpenAI `ComparatorChallenges/README.md`: HTTP 200, **665** bytes, md5 `b40f2073e1ae82632b77c4c756bd8bd7`. Matches note lines 43 and 140. The saved body is byte-identical to `raw/refresh/ComparatorChallenges_README.md` and to the clone copy `ns-rerun/NavierStokesAndEuler/ComparatorChallenges/README.md`. All eight fork Comparator README bodies are byte-identical to that OpenAI body. [measured]

That is a two-file identity fact on this sample. It is not a tree identity fact. The other 178 of the 186 forks were not yaml-fetched or Comparator-README-fetched this check. [inferred]

### 6. Buckmaster tree listing

Saved listing re-read: `raw/lean-estate-remain-20261231/buckmaster-tree-recursive.body`, status `200`, 620538 bytes. Byte-identical to `raw/rerun-pins-cert-20261230/buckmaster-tree-recursive.body` and `raw/lean-fork-sweep-20261231/trees/tristanbuckmaster_navier-stokes.json`. Estate fetch-log row 4 UTC `2026-12-31T05:03:19Z`. Matches note line 101. [measured]

Tree sha `ad53419de079eb8f95f60313473374624a348546`. `"truncated": false`. **2305** entries, 2285 blobs, 20 trees, 2271 `.lean` blobs. Matches note line 101. [measured]

Case-insensitive path needles on that saved listing: [measured]

| Needle | Hits |
| --- | --- |
| `numerical` | 0 |
| `hash` | 0 |
| `sha256` | 0 |
| `flint` | 0 |
| `certificate` | 11 |

The 11 `certificate` paths match note line 113: `lean/Breakdown/CertCell/Certificate.lean`, `lean/Breakdown/CertCell/CertificateEnclosureStatements.lean`, `lean/Breakdown/CertCell/CertificateStatements.lean`, `lean/Breakdown/CertTorus/CertificateCorollary.lean`, `lean/Breakdown/FracCell/CertificateOfCell.lean`, `lean/Breakdown/FracCert/CertificateWeakProfile.lean`, `lean/CertificateChallenge.lean`, `lean/ExtendedCertificateChallenge.lean`, `lean/FractionalCertificateChallenge.lean`, `lean/comparator-certificate.json`, `lean/comparator-fractional-certificate.json`. [measured]

Saved Buckmaster `lean/README.md` from the remain-186 window: status `200`, 9236 bytes, md5 `236812d2938ec7b8cc1271e2c6fa5f96`. Sentence `The formalization contains no data.` is present. Matches note line 117. That sentence is a repository self-report. Certificate bytes were not fetched this check. [measured]

### 7. elan at the recorded snapshot

Saved `raw/lean-remain-follow-20261231/elan-toolchain-list.txt`: [measured]

```
utc=2026-12-31T05:23:11Z
=== elan toolchain list ===
no installed toolchains
=== elan show ===
no active toolchain
```

Matches note lines 123–130 for the recorded snapshot clock, `elan toolchain list`, and `elan show`. [measured]

## Disagreements

None. Every required recompute matched the note and the saved bodies: 23 fetches all HTTP 200; OpenAI `lean-toolchain` md5 `ab383bc4528cc950b0ed43e564411d4a` and body `leanprover/lean4:v4.34.0-rc2`; lakefile md5 `308280c50b5d6a8e20c6c2eabcf1c487`; manifest md5 `3920a9188f468adf531bbfd28e753ffd`; yaml md5 `0bd47c67539de6be3b07988c17cbf700`; 186 README md5 groups 120 × `2b67ccc10175c10c71e0462ea8bd8f91` and 66 × `d5575afa657ac8dc36a358bd43f16282`; eight-fork yaml sample with three 4379-byte bodies matching OpenAI `8937a8f` and five 4555-byte bodies matching current HEAD; Comparator README 665 bytes md5 `b40f2073e1ae82632b77c4c756bd8bd7`; Buckmaster tree sha `ad53419de079eb8f95f60313473374624a348546`, truncated false, 2305 entries, `numerical` / `hash` / `sha256` / `flint` hits 0, `certificate` hits 11; elan `no installed toolchains` at the recorded snapshot `2026-12-31T05:23:11Z`.

## Limits of this check

- Request `User-Agent: grok-desk-research/1.0` (note line 10) is not stored in the saved remain-follow response headers, bodies, or `fetch-window.txt`. This check cannot confirm that string from the raw dir.
- GitHub `Date` headers are a second clock. On 15 of 23 rows, header `Date` equals the fetch-log UTC second. On 8 of 23 rows, header `Date` is 1 second earlier than fetch-log UTC: rows 3, 4, 10, 14, 15, 18, 19, and 23. No header `Date` is later than its fetch-log UTC. The note table follows `fetch-log.tsv`.
- Needle counts on the Buckmaster tree that recover the 11 listed paths are case-insensitive. Case-sensitive `certificate` hits 2.
- Saved `elan-toolchain-list.txt` records the toolchain list and `elan show` at `2026-12-31T05:23:11Z`. It does not record pid lines. Note line 130 names pid 2076970, pid 2572303, pid 2572305, and the absence of pid 2076974 at that snapshot. This check did not treat those pid sentences as saved-body facts.
- Later observation at `2026-12-31T05:32:27Z`, without stopping any process: `elan toolchain list` still `no installed toolchains`; `elan show` still `no active toolchain`; `~/.elan/toolchains/` still holds only `leanprover--lean4---v4.34.lock`; pid 2076970, pid 2572303, and pid 2572305 still present; pid 2076974 absent. That later listing sits beside the recorded snapshot and is not a rewrite of it.
- Trees of the 186 forks were not walked. This check did not live-fetch GitHub and did not rebuild Lean.
- Identical README, yaml, or Comparator README bytes are file-identity facts. They are not tree identity facts. [inferred]

## Verdict

Counts matched. The original may be committed as one-lens evidence. Commit-safe: **yes**. The 23 / HTTP 200 / toolchain / lakefile / manifest / yaml / 186 md5 / eight-fork yaml / Comparator README / Buckmaster tree / elan snapshot checks match the saved files. Not a Clay decision. A later blind re-run is expected.
