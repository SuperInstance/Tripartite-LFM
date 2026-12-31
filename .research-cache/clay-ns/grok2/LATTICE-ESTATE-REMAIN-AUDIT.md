# LATTICE-ESTATE-REMAIN-AUDIT — unread SuperInstance lattice / covering / phi / weight-lattice names

Access date: 2026-12-30 local. Lane: grok2. Fetch window: `2026-12-31T06:20:24Z`–`06:26:22Z`. Cache: `sources/converge-20261230/lattice-estate-remain/`. Method: `gh api repos/SuperInstance/<name>`, recursive `git/trees`, `raw.githubusercontent.com` README and implementing source, crates.io API. User-Agent `grok-desk-research/1.0` on crates.io and raw fetches. Narrow searches used 0 AND/OR/NOT operators. No clones. No git. No `cargo test`. `ESTATE-AUDIT.md` left unchanged. No README edited. Claim-binder design files were not read. HTTP 403 is recorded as 403. Status 000 is recorded as 000. HTTP 409 is recorded as 409. One-lens evidence, not a Clay verdict.

`LATTICE-ESTATE-REMAIN-AUDIT.md` was absent at write time.

Prior notes read so this pass does not repeat a closed census: `ESTATE-AUDIT.md`, `ESTATE-AUDIT-FOLD-r2.md`, `LATTICE-SEARCH40-AUDIT.md`, `LATTICE40-RECHECK-AUDIT.md`, and `METAL-LATTICE-AUDIT.md`. Also consulted for closed lattice names: `sources/audit-lattice-leftover.md`, `sources/audit-lattice-remaining-r4.md`, `LATTICE-REMAIN-AUDIT.md`, `LATTICE-METAL-AUDIT.md`, `METAL-LATTICE-SIBLING-AUDIT.md`.

## Verdict `[verified-by-fetch]`

This remain pass looked up **22** names that prior grok2 notes had left unread, or that were dead-name probes for lattice / covering / phi / weight-lattice.

Live repo lookup HTTP 200: **5**. Dead repo lookup HTTP 404: **17**.

The five live unread names are `quilt-id`, `plato-room-phi`, `fleet-consciousness`, `failure-detector`, and `privox`. Four of those five have implementing source. `privox` is a live empty repository: repo lookup HTTP 200, HEAD and recursive tree HTTP 409 (`Git Repository is empty.`), raw README / Cargo / `src/lib.rs` HTTP 404.

What the fetched source actually computes:

- `quilt-id` hashes bytes onto the sum-zero lattice `L = {n in Z^5 : sum(n)=0}`, projects to a 3-float internal coordinate, and assigns a 3-color. The word `residual` is the integer remainder after dividing the coordinate sum by 5.
- `plato-room-phi` computes a PLATO Room Integration Index from log tile count, word-overlap pair density, and confidence entropy. README and source both say this is not literal IIT Phi.
- `fleet-consciousness` estimates IIT-style Phi as binned mutual information of a bipartition minus the same quantity after a deterministic shuffle, then takes the maximum over bipartitions. It also builds Pearson causal density and lag-1 attention.
- `failure-detector` implements Hayashibara phi-accrual suspicion from heartbeat intervals, using a logistic approximation to the normal CDF.
- `privox` GitHub description is `PII/PHI redaction library for LLM pipelines (Rust)`. No source body exists to read.

None of the fetched remain bodies is a continuum Navier–Stokes residual certificate. A lattice crate is not a continuum NS residual certificate unless a fetched body says so. No fetched remain body says so.

Case-insensitive scan of the 29 fetched body files (17 HTTP 200 source/docs bodies plus 12 HTTP 404 `404: Not Found` bodies):

| Token | Line hits | Files |
|---|---:|---:|
| Navier | 0 | 0 |
| Stokes | 0 | 0 |
| Leray | 0 | 0 |
| incompressible | 0 | 0 |
| continuum | 0 | 0 |
| residual | 8 | 1 |

The eight `residual` hits are all in `bodies/quilt-id/quilt_id.py:69-79`. They name the integer remainder used to force `sum(result) == 0`. They are not a continuum fluid residual.

## Closed census skipped `[measured]`

These families were already looked up or source-audited in prior grok2 notes. This pass re-ran the searches and the owner listing. It did not re-open closed source trees.

| Family | Prior status |
|---|---|
| `user:SuperInstance lattice` 60 hits | leftover 20 + remaining 40 closed by `audit-lattice-leftover.md`, `LATTICE-SEARCH40-AUDIT.md`, `LATTICE40-RECHECK-AUDIT.md`, `audit-lattice-remaining-r4.md` |
| `phi-lattice`, `phi-address`, `weight-lattice`, `root-lattices`, `bare-lattice` | live; host lattice / CRDT / CVP (`ESTATE-AUDIT.md`, `METAL-LATTICE-AUDIT.md`, `LATTICE-REMAIN-AUDIT.md`) |
| `lattice-phase`, `aperiodic-kernel` | HTTP 404 in earlier parent windows |
| `context-lattice` | live Cloudflare context worker (`METAL-LATTICE-SIBLING-AUDIT.md`) |
| `cfd-rs`, `lau-fluid-dynamics` | already-audited 1D/2D teaching solvers; they appear in the lattice search JSON and were not re-opened |

`ESTATE-AUDIT.md` remains 256 lines. Line 173 still says no audited crate in the landed notes certifies a Navier–Stokes residual, a 3D Leray projection, or a continuum regularity statement. This remain pass does not rewrite that file.

## Narrow searches `[verified-by-fetch]`

Each query has 0 AND/OR/NOT operators. Search window from cache mtimes: `2026-12-31T06:20:29Z`–`06:21:19Z`. All 14 search status files are `200`. Search JSON files have no saved Date headers.

| Query | Page | total_count | Names |
|---|---:|---:|---|
| `user:SuperInstance lattice` | 1 | 60 | 20 names matching leftover page 1 |
| `user:SuperInstance lattice` | 2 | 60 | 20 remaining names |
| `user:SuperInstance lattice` | 3 | 60 | 20 remaining names |
| `user:SuperInstance lattice in:name` | 1 | 21 | 20 names |
| `user:SuperInstance lattice in:name` | 2 | 21 | `recovered-copy-20260824-base60-lattice` |
| `user:SuperInstance covering` | 1 | 1 | `root-lattices` |
| `user:SuperInstance covering in:name` | 1 | 0 | — |
| `user:SuperInstance covering-radius` | 1 | 1 | `root-lattices` |
| `user:SuperInstance phi` | 1 | 7 | `quilt-id`, `phi-address`, `phi-lattice`, `privox`, `plato-room-phi`, `fleet-consciousness`, `failure-detector` |
| `user:SuperInstance phi in:name` | 1 | 3 | `phi-address`, `phi-lattice`, `plato-room-phi` |
| `user:SuperInstance weight-lattice` | 1 | 1 | `weight-lattice` |
| `user:SuperInstance weight-lattice in:name` | 1 | 1 | `weight-lattice` |
| `user:SuperInstance weight` | 1 | 29 | 20 weight-family names; only `weight-lattice` is a lattice name |
| `user:SuperInstance weight` | 2 | 29 | 9 remaining weight-family names; none is a lattice name |

`user:SuperInstance phi` is the search that surfaced the five unread live names. `phi-address` and `phi-lattice` in that hit list were already closed.

Disagreements left unsmoothed:

- This pass `lattice-p2.json` order is `eisenstein`, `constraint-synth`, `recovered-copy-20260824-base60-lattice`, `eisenstein-quantize`, `slackwater-quilt`, `ternary-gauge-theory`, `cfd-rs`, `ternary-crystal`, … `audit-lattice-remaining-r4.md` line 25 lists page 2 as `… recovered-copy-20260824-base60-lattice`, `ternary-gauge-theory`, `eisenstein-quantize`, `slackwater-quilt`, `ternary-crystal`, `cfd-rs`, …. The 20 names match. The order does not.
- Owner listing `repo-list/all-names.json` contains `context-lattice`. `user:SuperInstance lattice in:name` `total_count` is 21 and does not include `context-lattice`. That listing name was already source-audited as a Cloudflare worker. The search miss is recorded, not treated as a 404.
- `lattice-p2.json` and `lattice-p3.json` contain the tokens Navier and Stokes because those pages include `cfd-rs` and `lau-fluid-dynamics`. Those tokens are search-metadata hits on closed fluid names. They are not remain-body hits.

## Owner listing `[verified-by-fetch]`

`GET users/SuperInstance/repos?per_page=100&page=N&type=owner`. Window `2026-12-31T06:21:47Z`–`06:24:09Z`. Pages 1–57 all HTTP 200. Pages 1–56 each returned 100 names. Page 57 returned `[]`. `all-names.json` length: **5600**.

Page 1 `Link` header: `rel="last"` is page 56. Page 57 was still fetched and is empty.

Substring filter of those 5600 names for `lattice`, `covering`, `phi`, or `weight-lattice` produced `name-hits.json` with 34 names. That filter also matches `fleet-holographic`, `Graphite`, `graphite-geometric-algebra`, `holographic-storage`, `homomorphic-hash`, `lau-computer-graphics`, `lau-teleomorphic`, `morphic-canvas`, `opcode-philosophy`, and `spectral-graphing-calculator`, because those names contain the letters `phi`. Those ten names are listing false positives. They were not opened as lattice / covering / phi crates.

No listing name contains `covering`. The only listing description that contains `covering` as a lattice term is `root-lattices`: covering-radius bounds. Other description hits are the substring inside `discovering`.

Earlier memory recorded 5567 public repos on 2026-12-30. This listing is 5600. Those two counts sit beside each other.

## Live / dead table this pass `[verified-by-fetch]`

`GET https://api.github.com/repos/SuperInstance/<name>`. Live window `2026-12-31T06:24:39Z`–`06:24:54Z`. Dead window `2026-12-31T06:24:58Z`–`06:25:16Z`. Dead JSON bodies are `"message":"Not Found"` / `"status":"404"`.

| Name | HTTP | Why checked |
|---|---|---|
| `quilt-id` | 200 | `phi` search hit; unread |
| `plato-room-phi` | 200 | `phi` / `phi in:name` hit; unread |
| `fleet-consciousness` | 200 | `phi` search hit; unread |
| `failure-detector` | 200 | `phi` search hit; unread |
| `privox` | 200 | `phi` search hit; unread; description uses PHI |
| `lattice-phase` | 404 | prior dead name; reconfirm |
| `aperiodic-kernel` | 404 | prior dead name; reconfirm |
| `covering` | 404 | covering probe |
| `covering-radius` | 404 | covering probe |
| `lattice-covering` | 404 | covering probe |
| `covering-lattice` | 404 | covering probe |
| `covering-radius-cert` | 404 | covering probe |
| `phi` | 404 | phi probe |
| `phi-core` | 404 | phi probe |
| `phi-lattice-rs` | 404 | phi probe; earlier metal 404 list |
| `phi-address-rs` | 404 | phi probe |
| `weight-lattice-rs` | 404 | weight-lattice probe; earlier metal 404 list |
| `weight-lattice-core` | 404 | weight-lattice probe |
| `lattice-core` | 404 | lattice probe |
| `hamiltonian-lattice` | 404 | lattice probe; earlier metal 404 list |
| `bcc-lattice` | 404 | lattice probe |
| `fcc-lattice` | 404 | lattice probe |

Live metadata:

| Name | Default | Language | pushed_at | HEAD | crates.io |
|---|---|---|---|---|---|
| `quilt-id` | master | Python | 2026-12-21T22:09:31Z | `3a13c1f4c69c2aad9b07cf329cce17cc4040131b` | 404 |
| `plato-room-phi` | master | Python | 2026-12-26T08:28:05Z | `3bc3b65fbeb665838c343879c33a5b56d8814767` | 404 |
| `fleet-consciousness` | master | Rust | 2026-12-29T09:27:07Z | `4f86299eb2ad4baf9eacc138197d181a2651fd49` | 200, 0.1.0 |
| `failure-detector` | master | Rust | 2026-07-12T04:01:40Z | `dfb9e7ed7b2e2f209ffc803126af0c87faa8e7d2` | 404 |
| `privox` | main | null | 2026-09-22T06:31:13Z | HTTP 409 empty | 404 |

Recursive trees: four live trees HTTP 200, `truncated: false`. `quilt-id` 3 blobs. `plato-room-phi` 7 blobs. `fleet-consciousness` 6 blobs. `failure-detector` 8 blobs. `privox` tree HTTP 409.

## What fetched source actually computes `[verified-by-fetch]`

### `quilt-id`

README.md:3: `The φ-address library: Penrose content addressing for Quilt cells.` README.md:9: the 5D address is in the sum-zero lattice `L`, not `Z^5`. README.md:37: `no collision`.

`quilt_id.py:8-13` repeats the sum-zero lattice statement. `content_to_5d_address` (`:51-83`) hashes 20 BLAKE2b bytes into five signed 32-bit integers, subtracts `s // 5`, then repairs the leftover so the five coordinates sum to 0:

```67:83:sources/converge-20261230/lattice-estate-remain/bodies/quilt-id/quilt_id.py
    # Project to sum-zero lattice: subtract (sum/5) from each
    # Note: sum may not be exactly divisible by 5. We adjust by computing
    # the integer division, then fix the residual.
    s = sum(coords)
    # The residual after division: r = s - 5*floor(s/5)
    # We distribute this residual to balance the result
    adj = s // 5
    result = [c - adj for c in coords]
    # Fix the residual so the sum is exactly 0
    residual = -sum(result)  # = s - 5*adj
    # Distribute residual: add 1 to first |residual| coords
    for i in range(abs(residual)):
        if residual > 0:
            result[i] += 1
        else:
            result[i] -= 1
    return tuple(result)
```

`address_to_3d_internal` (`:86-102`) is a 3-float trigonometric projection. `internal_to_3color` (`:105-119`) labels WITNESS / CREATION / ENTROPY from radius and coordinate sum. `neighbors_in_l` (`:168-182`) emits four generators `e_i - e_0`. `phi_hash` (`:30-48`) BLAKE2b-hashes to 64 bits, then multiplies by `2654435769` and shifts. The comment at `:42-44` says the code computes `floor(n * phi)`; the constant `2654435769` is the usual `2^32 * (sqrt(5)-1)/2` Fibonacci multiplier. Those two descriptions sit beside each other.

`make_phi_address` docstring `:150-151` says uniqueness holds `with probability 1 - 2^-64 due to 64-bit hash`. README.md:37 says `no collision`. Those two prints sit beside each other.

This is Penrose / golden-ratio content addressing on an integer sum-zero lattice. It is not a covering-radius certificate and not a continuum NS residual.

### `plato-room-phi`

README.md:3-14 names PRII from size, word-overlap integration, and confidence entropy, then says `This is NOT literal IIT Phi.` `pyproject.toml:6-8` still describes the package as `Integrated Information (Phi) computation for PLATO rooms`. Those two prints sit beside each other.

`plato_room_phi/__init__.py:14-16` repeats the not-literal-IIT note. `_compute_cross_refs` (`:35-55`) counts undirected tile pairs that share at least three words of length >= 3. `_compute_confidence_entropy` (`:58-75`) returns normalized Shannon entropy of the confidence values. `compute_prii` (`:106-140`):

```127:140:sources/converge-20261230/lattice-estate-remain/bodies/plato-room-phi/plato_room_phi____init__.py
        size_component = math.log(n) / math.log(1000)
        size_component = min(size_component, 1.0)

        # 2. Integration component (cross-ref density)
        integration = _compute_cross_refs(tiles)

        # 3. Confidence entropy component
        confidence_factor = _compute_confidence_entropy(tiles)

        # PRII = size-weighted blend of components
        # Size is primary limiter for small rooms
        prii = size_component * (0.4 + 0.3 * integration + 0.3 * confidence_factor)

        return round(min(prii, 1.0), 4)
```

`n < 2` returns `0.0` (`:121-122`). `get_room_tiles` (`:96-103`) GETs `{plato_url}/room/{room}` and returns `[]` on any failure. `tests/test_phi.py:1-4` records the rename from Phi to PRII. LICENSE is the two-line file `MIT License` / `Copyright (c) 2026 SuperInstance Contributors`. README.md:107 says MIT.

This is a knowledge-tile heuristic. It is not a lattice covering constant and not a continuum NS residual.

### `fleet-consciousness`

README.md:3: `Integrated Information Theory (IIT) applied to fleet dynamics.` README.md:111: `Phi estimation uses simplified binning; not suitable for rigorous academic IIT`. Cargo.toml:2-3 version `0.1.0`. crates.io max `0.1.0`.

`src/lib.rs:145-148` defines `Φ = MI(together) - MI(independent)`. `PhiMeasure::compute` (`:165-201`) extracts the two halves, computes binned mutual information, shuffles the right half with a deterministic LCG swap, recomputes MI, and subtracts:

```177:194:sources/converge-20261230/lattice-estate-remain/bodies/fleet-consciousness/src__lib.rs
        // MI(together): mutual info between left and right halves
        let mi_together = Self::mutual_information_between_halves(&left_states, &right_states, state_len);

        // MI(independent): compute MI under the assumption that halves are independent.
        // We shuffle the time dimension of one half to break coupling.
        let mut right_shuffled = right_states.clone();
        for agent_state in right_shuffled.iter_mut() {
            // Fisher-Yates shuffle of the time steps
            let n = state_len;
            for t in (1..n).rev() {
                // Simple deterministic pseudo-random swap based on index
                let j = (t * 1103515245 + 12345) % n;
                agent_state.swap(t, j);
            }
        }
        let mi_independent = Self::mutual_information_between_halves(&left_states, &right_shuffled, state_len);

        let value = mi_together - mi_independent;
```

`mutual_information_between_halves` (`:205-214`) discretizes into 4 bins. `find_max_phi` (`:520-528`) enumerates bipartitions with `total = 1 << (agents - 1)`. `ConsciousnessReport::analyze` (`:466-498`) takes that maximum Phi, a Pearson causal-density vector (`:502-517`), and lag-1 attention. `is_integrated` is `phi > 0.0` (`:491`). Fetched `src/lib.rs` has 39 `#[test]` attributes. README.md:123 says `39 passed, 0 failed` on 2026-12-29. Tests were not re-run.

This is a fleet-statistics crate. It is not a lattice crate and not a continuum NS residual.

### `failure-detector`

README.md:3: phi accrual failure detection for distributed systems. README.md:13 cites Hayashibara et al. (2004). `src/lib.rs:3-6` matches. Cargo.toml:2-3 version `0.1.0`. crates.io 404.

`PhiAccrualDetector::phi` (`:251-284`) returns 0.0 without enough samples, clamps `std_dev` to `min_std_dev` (default `0.1` at `:217`), then:

```266:284:sources/converge-20261230/lattice-estate-remain/bodies/failure-detector/src__lib.rs
        let mean = window.mean_interval();
        let std_dev = window.std_dev().max(self.min_std_dev);

        // Time since last heartbeat
        let elapsed = now - last;

        // Estimate P(arrival ≤ elapsed) using the normal CDF
        // φ = -log₁₀(1 - CDF(elapsed))
        // where CDF(x) = Φ((x - mean) / std_dev)
        let y = (elapsed - mean) / std_dev;

        // Approximation of normal CDF using logistic function
        // Φ(y) ≈ 1 / (1 + exp(-1.6 * y))  (logistic approximation)
        let cdf = 1.0 / (1.0 + (-1.6 * y).exp());

        // P(next heartbeat > elapsed) = 1 - CDF
        let p = (1.0 - cdf).max(1e-10); // clamp to avoid log(0)

        -p.log10()
```

README.md:34-38 writes `P(X ≤ t) ≈ Φ((t-μ)/σ)` and README.md:99 writes `φ(t) = -log₁₀(1 - F(t - t_last))`. The source computes `-log10(1 - CDF)`. Those two README probability prints sit beside the source survival print. Suspicion bands are in README.md:47-52. Fetched `src/lib.rs` has 14 `#[test]` attributes. Tests were not re-run. `AGENT.md` is a fleet-role note, not a detector.

This is a heartbeat suspicion score. It is not a lattice crate and not a continuum NS residual.

### `privox`

Repo JSON description: `PII/PHI redaction library for LLM pipelines (Rust)`. Size 0. Language null. HEAD `repos/privox.head.json`: `"message":"Git Repository is empty.","status":"409"`. Tree the same 409. Raw `HEAD`/`main`/`master` README, readme, Cargo.toml, and `src/lib.rs` all HTTP 404 with body `404: Not Found`. crates.io `crate \`privox\` does not exist`.

PHI here is Protected Health Information in the GitHub description. There is no fetched implementing source. An empty repository is not a lattice crate and not a continuum NS residual certificate.

## Token scan `[measured]`

Scan set: every file under `bodies/` that is not a `.status`, `.headers`, or `.url` sidecar. 29 files. Case-insensitive.

| Token | Remain-body line hits | Notes |
|---|---:|---|
| Navier | 0 | closed `cfd-rs` / `lau-fluid-dynamics` search JSON still contain the token |
| Stokes | 0 | same search-JSON caveat |
| Leray | 0 | |
| incompressible | 0 | |
| continuum | 0 | |
| residual | 8 | `quilt_id.py:69,71,72,75,76,77,78,79` integer sum-zero remainder |

No fetched remain body certifies a continuum NS residual.

## HTTP counts `[measured]`

Closed cache after source fetch. Status files: **137**.

| Status | Count |
|---|---:|
| 200 | 102 |
| 404 | 33 |
| 409 | 2 |
| 403 | 0 |
| 000 | 0 |

Breakdown:

| Directory | 200 | 404 | 409 |
|---|---:|---:|---:|
| `search/` | 14 | 0 | 0 |
| `repo-list/` | 57 | 0 | 0 |
| `repos/` | 9 | 0 | 1 |
| `trees/` | 4 | 0 | 1 |
| `crates/` | 1 | 4 | 0 |
| `dead/` | 0 | 17 | 0 |
| `bodies/` | 17 | 12 | 0 |

The 33 HTTP 404 rows are 17 dead repo lookups, 12 `privox` raw-path misses, and 4 crates.io misses (`quilt-id`, `plato-room-phi`, `failure-detector`, `privox`). The two HTTP 409 rows are `privox` HEAD and `privox` tree. HTTP 409 is an empty repository. It is not 403 and not 404.

HTTP 403 count this window: **0**. Status 000 count this window: **0**.

Search status 200 was inferred from `gh api` exit code 0. Those 14 search rows have no saved response headers.

## Sharp cites `[verified-by-fetch]`

| Cite | What the fetched body shows |
|---|---|
| `search/phi-p1.json` | `total_count` 7; unread names `quilt-id`, `privox`, `plato-room-phi`, `fleet-consciousness`, `failure-detector` |
| `search/covering-in-name-p1.json` | `total_count` 0 |
| `search/covering-p1.json` | only `root-lattices` |
| `search/weight-lattice-p1.json` | only `weight-lattice` |
| `repos/quilt-id.repo.json` | HTTP 200; description `phi-Address Penrose content addressing` |
| `bodies/quilt-id/quilt_id.py:76-82` | integer `residual` repair so the 5-tuple sums to 0 |
| `bodies/quilt-id/README.md:37` | `no collision` |
| `bodies/quilt-id/quilt_id.py:151` | uniqueness `1 - 2^-64` |
| `repos/plato-room-phi.repo.json` | HTTP 200; Phi computation for tile quality |
| `bodies/plato-room-phi/README.md:12` | `This is NOT literal IIT Phi.` |
| `bodies/plato-room-phi/pyproject.toml:8` | description still `Integrated Information (Phi)` |
| `bodies/plato-room-phi/plato_room_phi/__init__.py:138` | `prii = size * (0.4 + 0.3 * integration + 0.3 * confidence)` |
| `repos/fleet-consciousness.repo.json` | HTTP 200; measures phi, causal density, integration |
| `bodies/fleet-consciousness/src/lib.rs:178-194` | MI together minus shuffled MI |
| `bodies/fleet-consciousness/src/lib.rs:528` | `1 << (agents - 1)` bipartition loop |
| `crates/fleet-consciousness.json` | crates.io 0.1.0 |
| `repos/failure-detector.repo.json` | HTTP 200; Phi accrual failure detector |
| `bodies/failure-detector/src/lib.rs:279-284` | logistic CDF; `-p.log10()` |
| `bodies/failure-detector/src/lib.rs:217` | `min_std_dev: 0.1` |
| `repos/privox.repo.json` | HTTP 200; PII/PHI redaction; size 0 |
| `repos/privox.head.json` | HTTP 409 empty repository |
| `trees/privox.tree.json` | HTTP 409 empty repository |
| `bodies/privox/HEAD__README.md` | HTTP 404 `404: Not Found` |
| `dead/covering.repo.json` | HTTP 404 `Not Found` |
| `dead/lattice-phase.repo.json` | HTTP 404 `Not Found` |
| `repo-list/all-names.json` | 5600 owner names |
| `repo-list/name-hits.json` | 34 substring hits, including `context-lattice` and ten `phi`-letter false positives |

## Gaps

- Tests were not re-run. `#[test]` counts are source attributes. README proving-ground numbers stay crate self-reports.
- `privox` has no tree and no source. Whether a later push would add a redaction library is unread.
- `failure-detector` tree lists `memory/JOURNAL.md`. That file was not fetched.
- `plato-room-phi` `.github/workflows/python-ci.yml` was listed and not fetched.
- `fleet-consciousness` `Cargo.lock` was listed and not fetched.
- Search JSON files have status sidecars and no Date headers.
- crates.io was queried for the five live unread names only.
- Closed lattice / covering / weight-lattice source trees were not re-opened.
- Listing 5600 versus the earlier 5567 public-repo print stays unsmoothed.
- `context-lattice` is on the owner listing and absent from `lattice in:name` `total_count` 21. That search miss stays unsmoothed.
- This remain set is the unread lattice / covering / phi / weight-lattice names found by the searches and probes above. It is not a census of the other ~5500 SuperInstance repos.

## Closing

Live unread names opened here compute Penrose addressing, a PLATO tile heuristic, fleet Phi statistics, heartbeat suspicion, or nothing (`privox` empty). The only `residual` token in the fetched remain bodies is the integer remainder in `quilt_id.py`. No fetched remain body certifies a continuum NS residual.

One-lens evidence, not a Clay verdict.
