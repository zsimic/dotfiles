# Documentation

A small, public-safe chezmoi source state keeping bash and zsh, CLI tools, and macOS applications
consistent across machines. Repo layout is in the [README](../README.md#layout); the
[chezmoi documentation](https://www.chezmoi.io/) covers the underlying tool.

## What `cz apply` does

1. `cz` is an alias for [`cz.sh`](../cz.sh), which hands `apply` to chezmoi as is. On work machines, the
   work repo's own `cz.sh` applies this repo first, then the work one: see
   [work overlay](./reuse/work-overlay.md).
2. [`.chezmoiroot`](../.chezmoiroot) makes `home/` the source: chezmoi never deploys the other folders,
   only templates and hooks reach into them (`mix/`, `resources/`).
3. [`.chezmoiignore`](../home/.chezmoiignore) leaves out what isn't for this machine: by OS, by
   username, and by which coding agents are installed.
4. The `run_onchange_before_*` [hooks](../home/.chezmoiscripts/) run: folders, macOS settings.
5. Files are written, `.tmpl` ones rendered first. Those built from fragments of both repos go through
   [mix](./mix.md).
6. The `run_onchange_after_*` hooks run, for what needs the new files: Homebrew, skills, upgrades.

A hook runs again only when its own rendered text changes. That's why many contain the checksum of the
file that drives them, or the current month: without it, they wouldn't notice a change.

## Dotfiles, the main job

- [Bootstrap](./bootstrap.md): fresh-machine checklist.
- [Development](./dev/index.md): design decisions, where changes belong, working conventions. Read it
  before changing anything.
- [Mix](./mix.md): one target built from fragments of both repos (agents, `gh` hosts).
- [Tools](./tools/index.md): tool inventory, Homebrew and Python maintenance, terminals.
- [Reuse this setup](./reuse/index.md): adapt this base for someone else, or run it underneath a
  private work overlay.
- [Todo](./todo.md): open tasks.

## Helping agents help me, across repos

- [Across repos](./across-repos.md): the goal, how to improve it, why it's here.
- [Agent instructions](./agent-instructions.md): notes rendered into every coding agent's global
  instructions file.
- [Skills](./skills.md): know-how agents load only when a task calls for it.
- [Proposed](./proposed/index.md): not built yet, a typical project setup, and other ways of working
  with agents.
