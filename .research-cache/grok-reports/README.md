# GROK PUSH-REPORT PROTOCOL (established 2026-12-30 17:2x AKST by root)

The grok desks (3 distinct sessions: grok==grok4 shared, grok2, grok3) run in ALWAYS-APPROVE
mode under a standing operating order. This dir is the visibility channel root reviews.

## Standing order given to every grok session
1. GIT: push ONLY to branches `grok/<lane>-<YYYYMMDD>`. NEVER main/master, NEVER force-push,
   NEVER delete branches. Grok does NOT open PRs or merge — root does, after review.
2. DATA: NEVER delete/overwrite data. No rm -rf, no destructive git. Remove via mv to
   /home/proart/tmp-archive/. Never touch other agents' files (gguf-mmap, csfl-sync, .worktrees).
3. REPORT: every push appends to PUSHES.md: UTC ts | repo | branch | SHA | files | what+why | uncertainties.
4. SCOPE: stay in lane dirs; publish NOTHING to crates.io/PyPI — root publishes after final review.
5. Unsure if destructive/out-of-scope -> STOP and write a question here instead of acting.

## Root review routine (each turn)
- Read PUSHES.md + any lane reports; `gh api repos/SuperInstance/<repo>/branches` to see grok/* branches.
- Review each grok branch diff vs main; correct defects (commit fixes to the branch or a root branch).
- Open PRs from reviewed branches; merge; publish crates only after the full gate battery.
- Nothing grok pushes reaches main or the registry without root final review.

## Residual risk (honest)
Auto-approve removes per-command friction; the safety net is branch isolation + no-delete +
this report channel + root final review. Instructions are not a hard sandbox — root monitors
PUSHES.md and branch list every turn and corrects. Optional hardening: GitHub branch protection
on main per repo (rejects direct main pushes even from grok).
