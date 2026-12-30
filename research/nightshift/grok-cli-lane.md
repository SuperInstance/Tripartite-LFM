# Grok Build CLI lane (added 2026-12-30)

User logged in the desktop grok CLI (v2.0.31, Ultra tier, casey.digennaro@gmail.com) in WSL.
It is a SECOND agent substrate outside the harness child-cap (cap 4), with web + GitHub tools.

Usage patterns that work:
- headless one-shot: `nohup grok --prompt-file <f> --reasoning-effort high
  --permission-mode bypassPermissions --output-format plain > out.md 2>err &`
- `-p` and `--prompt-file` are MUTUALLY EXCLUSIVE.
- WITHOUT bypassPermissions a headless run hard-stops on the first tool needing approval
  ("headless run cannot ask for approval") — output file gets the error text, exit looks clean.
- Prompts live /home/proart/grok/prompts/, outputs /home/proart/grok/out/ (never /tmp: tmpfs).
- Its GitHub integration (GitHub__search_repositories etc.) is authenticated — estate scouting
  can use it directly.

Discipline: grok outputs are IDEATION/SCOUT INPUTS, same as subagent output — evidence labels
required before anything lands in a build lane; root synthesizes. Third-lens rule: blind prompts
must forbid reading sibling lens files.
