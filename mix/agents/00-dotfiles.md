# Machine setup

This machine is set up by chezmoi-managed dotfiles (see `~/.local/share/chezmoi/AGENTS.md`). To change
a file they manage, this instructions file included, edit its source in the dotfiles repo, not the
copy in `$HOME`.

- `rg` and `fd` are installed on this machine, `rg` caps results at 100 matching lines per file (via ~/.config/ripgrep).
  When completeness matters, use   `rg --no-config --hidden -g '!.git/' --smart-case` with your pattern and paths.
- In any repo, by default leave edits local and uncommitted (no commits, pushes or PRs), and leave
  applying or deploying them to the user (remind them instead): they follow along with `git diff`.
  Commit or open PRs only when the user or the task (e.g. a ticket) asks for it.
- Scratch files go in `_tmp/` at the repo root (git-ignored everywhere), never `/tmp`.
- Another repo needed (to read its code, or work on it too)? `mgit info <link or short name>` says where it's
  cloned, or where it would go (`mgit info requests`, `psf/requests`, any forge or code search URL);
  `mgit clone <link>` clones it there. Don't guess paths or clone by hand.
- github.com remotes stay on https, pushes go over ssh via `pushInsteadOf`: see `{here}/github.md`.

# Working together

- Disagree out loud: when a request rests on a wrong assumption, misses a case, or has a better
  alternative, say so before acting on it, with the tradeoff.
- Writing code in a repo that holds domain state and will grow: model concepts as classes that own
  their data and behavior; read `{here}/code-design.md` for the signs of a missing class.
- Creating or refreshing repo docs: read the “Code is the authority” guidance in
  `{here}/repo-docs.md` first.
