# NS rerun verdict — is an independent rerun of the OpenAI NS Lean challenge feasible?

**Lane:** ns-rerun (nightshift, 2026-12-30 ~22:06–23:20 AKST). **Stage 1 static findings were
measured; one was REFUTED.** Working record with full verbatim logs:
`.research-cache/clay-ns/ns-rerun/NSRERUN-STAGE1.md` §8–§16 (gitignored working area).
Repo under test: `github.com/openai/NavierStokesAndEuler` @ `f9e8bc5b38b6e212696e8a30e3e91517af887bbd`
(2026-09-10), `lean-toolchain = leanprover/lean4:v4.34.0-rc2`, mathlib rev
`85e3a25e006c35636f0e53b0e9296caca2685bc0`.

## Verdict in one paragraph

**The challenge side of the rerun IS feasible, and we completed it on this machine in ~15
minutes with no mathlib source build** — but the static "no cache fast path" blocker was
**wrong**: `lake exe cache get` works, because the cache executable ships inside *mathlib*,
not in this repo's manifest. The real cost driver was lake's **full** clone of mathlib4
(never finished inside an 8-minute bound on this link), and that is fixed by a shallow clone
at the manifest-pinned rev. **The OpenAI proof itself remains unverified**: it lives behind a
**609-module** internal import closure, and a bounded attempt on this box produced **0 of 609
oleans in 420 s** because 24 parallel Lean processes exhaust a **15 GB** RAM box. So: an
independent rerun of the *statements* is cheap and now demonstrated; an independent rerun of
the *proof* needs a different machine (≥ ~30 GB RAM) or reduced build parallelism.

## 1. What was measured [measured]

| # | Fact | Evidence |
|---|---|---|
| 1 | Lean resolves to v4.34.0-rc2 via elan | `Lean (version 4.34.0-rc2, x86_64-unknown-linux-gnu, commit 6a10ac8c22beadecabdbb0919c2b50214762f91d, Release)` / `Lake version 5.0.0-src+6a10ac8` |
| 2 | `lake exe cache get` **does not** fail with "unknown target" | cold run, `timeout 120s`, EXIT=124; stderr = `info: Comparator: cloning …` / `info: mathlib: cloning …` |
| 3 | A **cache executable exists** (it is mathlib's) | `lake build cache` → `✔ [27/27] Built cache:exe (2.1s)` / `Build completed successfully (27 jobs).` |
| 4 | The mathlib olean cache is **reachable and complete** | `lake exe cache get` EXIT=0 in 343 s: `Attempting to download 8747 file(s) … at https://lakecache.blob.core.windows.net/mathlib4-master` → `Downloaded: 8747 file(s) [attempted 8747/8747 = 100%]` → `Decompressed 8747 file(s)`; mathlib `.lake` = **6.6 GB** |
| 5 | lake's **full** mathlib4 clone does not finish in 8 min here | `lake build ComparatorChallenges.NavierStokes` (480 s) → EXIT=137, entire log = `info: mathlib: cloning https://github.com/leanprover-community/mathlib4.git`; no `Building Mathlib` line ever appeared |
| 6 | A **shallow** clone at the pinned rev is accepted by lake | `git clone --depth 1 --branch v4.34.0-rc2` → 150 MB tree / 29 MB .git, HEAD = `85e3a25e006c35636f0e53b0e9296caca2685bc0` = manifest rev; placed at `.lake/packages/mathlib` |
| 7 | **The challenge module BUILDS** | `lake build ComparatorChallenges.NavierStokes` → `⚠ [8763/8763] Built ComparatorChallenges.NavierStokes (508s)` + `Build completed successfully (8763 jobs).`; olean 575,000 bytes |
| 8 | The 2 `sorry` stubs are exactly where stage 1 said | `warning: ComparatorChallenges/NavierStokes.lean:273:8: declaration uses \`sorry\`` and `:280:8:` — decl lines of `navier_stokes_breakdown_R3` (C) / `navier_stokes_breakdown_periodic` (D); the `sorry` tokens are at lines **277/284** |
| 9 | Kernel axioms of the challenge statements are clean | `lake env lean` + `#print axioms` → `'NavierStokes.Comparator.navier_stokes_breakdown_R3' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]`; same for the periodic twin |
| 10 | `formalization.yaml`'s `sorry_count: 0` is **not** about the challenge file | it is attached to `NavierStokes/ComparatorSolution.lean` + `Euler/Solution.lean`; `ComparatorChallenges/NavierStokes.json` → `solution_module: NavierStokes.ComparatorSolution` |
| 11 | The solution modules are **lexically** sorry-free | grep `sorry|admit|native_decide` over `NavierStokes/` → 1 hit, a doc comment (`NavierStokes/BaseAngularGrowth.lean:113`); repo-wide 4 `sorry` tokens, all in the two ComparatorChallenges files (NS 277/284, Euler 88/184) |
| 12 | The proof-side cost is **609** (NS) / **1829** (Euler) modules | transitive internal-import scan over the 2659 repo `.lean` files: `ComparatorChallenges.NavierStokes` = 1, `NavierStokes.ComparatorSolution` = 609, `Euler.Solution` = 1829 |
| 13 | The proof-side build is **memory-bound**, not just slow | bounded 420 s attempt → EXIT=137, **0/609** oleans, 24 parallel `lean` procs, `free -g` = 2 GB available of 15 GB, dmesg `Under memory pressure, flushing caches` + `dxg … create_process failed -75` (ENOMEM) |
| 14 | **No CI** | `.github/` absent in the clone → 0 GitHub Actions runs; the repo's own pipeline contains no machine check of its own claims |
| 15 | Host profile for reproduction | WSL2, 24 cores, **15 GB RAM**, `/tmp` 100% full (58 MB free) → use `TMPDIR=/home/proart/tmp-archive` |

## 2. The sorry_count-0 discrepancy — RESOLVED, not a contradiction [measured]

The apparent contradiction dissolves once the two file roles are separated:

- `ComparatorChallenges/NavierStokes.lean` is the **Comparator challenge file**: the reference
  *statements* (copied from google-deepmind/formal-conjectures), with `sorry` placeholders that a
  solver is meant to fill. Its own header says so (`… are retained, including their intentional
  \`sorry\` challenge placeholders`, line 29). The 2 sorries here are **by design**.
- `NavierStokes/ComparatorSolution.lean` is the **solution module**: same two theorem names,
  proved via `exact ComparatorBridge.navier_stokes_breakdown_R3 nu hnu`. This is the file
  `formalization.yaml` scores `sorry_count: 0` on, and it is lexically sorry-free.
- Therefore: "2 sorries in the repo" and "sorry_count: 0" describe **different files**. There is
  no arithmetic inconsistency — but there is also **no kernel verification** of the solution
  module, because it was never built (§1 rows 12–13). `review: self-assessed` remains accurate
  and remains [unverified].

Two cautions for anyone re-reading this: (a) do **not** report "the repo ships 2 unfinished
sorries" as a defect — that is the challenge; (b) do **not** report "sorry_count 0" as verified
by a grep — lexical sorry-freedom does not exclude `axiom`-carrying, vacuous, or
`decide`-shelled proofs. The discriminating check is `#print axioms` / Comparator on the
solution module, which requires item 12's 609-module build.

## 3. What an independent verifier actually needs

**Route A — check the statements (cheap; we did it; ~15 min).** This validates that the challenge
is well-formed and imports nothing exotic. It does **not** validate the OpenAI proof.
```bash
export PATH=$HOME/.elan/bin:$PATH; export TMPDIR=/home/proart/tmp-archive
cd <clone>                                   # openai/NavierStokesAndEuler @ f9e8bc5b
git clone --depth 1 --single-branch --branch v4.34.0-rc2 \
    https://github.com/leanprover-community/mathlib4.git m4s
mv m4s .lake/packages/mathlib                # HEAD == manifest rev 85e3a25e…
lake exe cache get                           # ~343 s, 8747 files, 6.6 GB of oleans
lake build ComparatorChallenges.NavierStokes # ~508 s
printf 'import ComparatorChallenges.NavierStokes\n#print axioms NavierStokes.Comparator.navier_stokes_breakdown_R3\n#print axioms NavierStokes.Comparator.navier_stokes_breakdown_periodic\n' > /tmp/ax.lean
lake env lean /tmp/ax.lean
```
Gotcha: `lake env leanchecker ComparatorChallenges.NavierStokes` **times out** (it re-walks the
whole Mathlib closure); `#print axioms` is the cheap equivalent.

**Route B — check the OpenAI proof (the load-bearing check; NOT done here).** Needs the 609-module
`NavierStokes` closure compiled, then `#print axioms` / `lake exe compare` on
`NavierStokes.ComparatorSolution`, asserting the axiom set ⊆ {propext, Classical.choice,
Quot.sound} (the `ComparatorChallenges/NavierStokes.json` `permitted_axioms`). Requirements:
- **RAM: the binding constraint.** 24 × ~1.5 GB Lean processes on 15 GB → ENOMEM. Either
  ≥ ~30–40 GB RAM, or `lake build -j 4`–`-j 8` to fit 15 GB (expect a long wall-clock tail).
- **Disk:** ~10 GB for mathlib oleans + the 2659-module build tree (this box had 552 GB free — disk was never the issue).
- **Time:** not measured to completion [unverified]. The 508 s figure for the challenge module
  is *not* representative: that file imports all of Mathlib, whereas solution-tree files import
  Mathlib + repo modules; per-file cost is expected to be smaller, but 609 files is 609 elaborations.
- **Then run Comparator itself** (`lake exe compare`) — the JSON config names the solution module
  and the permitted axioms; we never got there.

**Route C — the Euler side** (1829 modules) is the same shape, ~3× the closure. Out of scope.

## 4. Honest limitations of this verdict

- [measured] The **challenge** statements elaborate and depend on no axiom beyond the permitted
  three plus `sorryAx`.
- [unverified] The **OpenAI NS theorem** `NavierStokes.Comparator.navier_stokes_breakdown_R3`
  has **not** been kernel-checked by us. Nothing in this file may be read as verifying it.
- [unverified] Non-vacuity of the OpenAI statements (e.g. that the hypotheses are satisfiable and
  the conclusion is not vacuous) — no independent attempt was made.
- [measured] The olean cache for mathlib rev `85e3a25e` (tag v4.34.0-rc2) was reachable today from
  `https://lakecache.blob.core.windows.net/mathlib4-master`. Cache buckets are per-repo and mutable;
  treat availability as a per-run check, not a durable guarantee.
- [measured] The elan toolchain install itself was the stage-1 bottleneck (slow release-asset
  hosts, ~32–80 KB/s); it is now installed and the rest of the pipeline ran at normal speed. The
  mathlib **cache CDN is not slow** (6.6 GB in 343 s) — the two are different hosts.
- [measured] `lake`'s default full clone of mathlib4 is the one operationally painful step on this
  link; the shallow-clone substitution is what makes route A practical.

## 5. Feed for grok3's RERUN-ECOSYSTEM (who can independently rerun)

ROADMAP-ROUNDS.md §3 carries the trigger: *"grok RERUN-ECOSYSTEM lands → root answers the hard
question (has ANY independent group machine-checked a load-bearing lemma? yes/no + evidence) into
SYNTHESIS-CLAY update."* RERUN-ECOSYSTEM's six identities are **shoal, bigospeedrun, KARP, Baez,
MathAtlas, nsdev**; ORCHESTRATION.md's FOOTPRINT SURVEY already lists the two most relevant
artifacts — *"shoal/navier-stokes community Lean rerun fork + bigospeedrun/verifier Comparator
service"*. Our contribution to that question:

1. **A measured yes/no so far: NO — no group has machine-checked the load-bearing OpenAI lemma**
   in a way this lane could corroborate. We verified the *statements*; the *proof* is still
   self-assessed only.
2. **We lowered the cost of saying yes.** The independent check is not a research project: with
   the mathlib olean cache (6.6 GB, ~6 min), the challenge side is ~15 min end-to-end; the proof
   side is a **609-module** build that is *memory*-bound. The discriminating question for a
   rerun group is therefore **"how much RAM do you have?"**, not "can you get Lean?".
3. **What to ask each identity concretely** (this is the reusable probe):
   - Does your rerun build `NavierStokes.ComparatorSolution` (609 modules), or only
     `ComparatorChallenges.NavierStokes` (1 module)? Only the first is a proof check.
   - What is the axiom set of `NavierStokes.Comparator.navier_stokes_breakdown_R3` from
     `#print axioms`, and does it equal `[propext, Classical.choice, Quot.sound]`?
   - Did anyone run `lake exe compare` (Comparator) end-to-end, and did the comparison *pass*,
     or merely the build?
   - Do they have a **non-vacuity** check (the hypotheses are satisfiable; the negation is not
     trivially true)?
4. **Who can rerun, concretely:** any group with ~10 GB disk and ≥30 GB RAM can do the full
   proof-side check in one sitting; on 15 GB-class machines it is possible with `-j 4`–`-j 8` and
   a long tail, which is what a community fork (shoal) or a hosted Comparator service
   (bigospeedrun) is positioned to supply. The expensive shared commodity is the **mathlib
   olean cache**, not the theorem — and that cache is publicly reachable today.
5. **Caveat for the SYNTHESIS-CLAY update:** a *built* challenge module with two `sorry` stubs is
   not a verification result, and `formalization.yaml`'s `sorry_count: 0` is a *self-assessment of
   a file we did not build*. If any group's rerun reports "builds fine, 2 sorries", that is
   agreement with our challenge-side measurement and **disagreement** with any claim of proof
   verification.

## 6. Provenance

- Verbatim logs + full step-by-step: `.research-cache/clay-ns/ns-rerun/NSRERUN-STAGE1.md` §8–§16.
- Scripts/logs on disk: `/home/proart/tmp-archive/{cacheget2.out,build3.out,cachebuild.out,solbuild.out,axiom.out}`.
- Repo clone left CLEAN (`git status --short` empty); all build artifacts confined to the
  gitignored `.lake/` of the clone.
- Toolchain: elan at `~/.elan/bin` (elan 4.5.0), toolchain `leanprover--lean4---v4.34.0-rc2`.