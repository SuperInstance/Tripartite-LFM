# HODGE-BODIES-AUDIT-CHECK — parent re-read of saved Hodge module bodies

Access date 2026-12-30. Parent re-read window 2026-12-31T04:59Z–05:00Z. `HODGE-BODIES-AUDIT.md` was left unchanged. No cargo test. One-lens evidence, not a Clay verdict.

The three sibling audits `HODGE-BODIES-AUDIT.md`, `NUMERICAL-BODIES-AUDIT.md`, and `TREE-REMAIN-AUDIT.md` landed inside grok2 commit `8c381d4` because they were already staged when the Hodge crates.io r2 commit was made. This check covers the Hodge bodies note only.

Saved bodies re-read:

- `sources/converge-20261230/parent-recheck-bodies/hodge/`
- `sources/converge-20261230/parent-recheck-bodies/master-retry/func-analysis__src_sobolev.rs`
- `sources/converge-20261230/parent-recheck-bodies/master-retry/func-analysis__src_spectral.rs`
- `sources/converge-20261230/parent-recheck-bodies/hodge/hodge-consensus-rs__src_lib.rs`

## Cites that matched

- `decomposition.rs:28-31` `verify` checks the three-way sum. `:97-98` is `// Coexact = remainder = non_harmonic - exact`.
- `hodge_star.rs:129-131` uses `d2.transpose()` as a duality proxy. `:224-238` builds unused star matrices, then returns signed `d^T`. `:260` is `placeholder, actual adjoint check`.
- `betti.rs:26-31` computes harmonic dimension and returns cohomology dimension.
- `serre.rs:41-46` skips a failed harmonic check. `:65-67` `verify_poincare_duality` always returns `true`.
- `forms.rs:324-335` `torus_small` writes all-zero `d1` and `d2`.
- `spectral.rs:21-28` sets `spectral_gap` from the first eigenvalue with `|λ| ≥ 1e-8`.
- `agent.rs:40-52` labels exact / coexact / harmonic as exploration / exploitation / prior.
- `func-analysis` `sobolev.rs:6-8` is a discrete `[0,1]` Sobolev space. `:91-95` `is_in_h1` tests that the discrete derivative L2 square is finite. `:100-104` `verify_embedding` checks `h1 >= l2 - 1e-10`.
- `func-analysis` `spectral.rs:19-25` calls `symmetric_eigen`.
- `hodge-consensus-rs` `src/lib.rs` is 34 bytes: `// Hodge consensus implementation`.

## Verdict

The saved bodies match the note. None of these modules is a 3D Leray projection or an NS residual certificate. Tests were not re-run. `func-analysis` `operator.rs`, `compact.rs`, and `fredholm.rs` remain unread, as the note records.
