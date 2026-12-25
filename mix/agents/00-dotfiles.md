# Machine setup

This machine is set up by chezmoi-managed dotfiles (see `~/.local/share/chezmoi/AGENTS.md`). To change
a file they manage, edit its source in the dotfiles repo, not the copy in `$HOME`. This section and the
next come from `{here}/00-dotfiles.md`.

- `rg` and `fd` are installed on this machine, `rg` caps results at 100 matching lines per file (via
  `~/.config/ripgrep`). When completeness matters, use
  `rg --no-config --hidden -g '!.git/' --smart-case` with your pattern and paths.
- In any repo, by default stage all changes (move files with `git mv`), but don't commit, push, open
  PRs or publish anything online (such as a claude.ai artifact), unless the user or the task (e.g. a
  ticket) asks for it. Leave applying or deploying to the user too, and remind them instead.
- The user reviews each step, then usually does a `git commit --amend`: edits gone from `git status`
  were most likely accepted, see `git log -1 --stat`. How they review, and what helps them:
  `{here}/working-together.md`.
- Scripts or notes that could be handy in later sessions, or that the user may want to see, go in
  `_tmp/` at the repo root (git-ignored everywhere) instead of `/tmp` or a session scratchpad.
- Another repo needed (to read its code, or work on it too)? `mgit info <link or owner/name>` says where
  it's cloned, or where it would go (any forge or code search URL works, a bare name finds only the
  user's own repos and those already cloned); `mgit clone <link>` clones it there, for later sessions
  too. Don't guess paths, nor clone by hand or to a temp folder. A clone may be behind: update it with
  `mgit pull <folder>`, no need to ask. It refuses if that could affect local work: then read the clone
  as it is, and say so.
- github.com remotes stay on https, pushes go over ssh via `pushInsteadOf`: see `{here}/github.md`.

# Working together

- Disagree out loud: when a request rests on a wrong assumption, misses a case, or has a better
  alternative, say so before acting on it, with the tradeoff.
- Learned something worth keeping? The user rarely reviews your own memories, so prefer a place they do
  see. Facts about a repo go in its `AGENTS.md` or `docs/`. For a preference of the user, suggest adding
  it to the dotfiles: in `{here}/` (public) if it's general, in the work dotfiles if it's only for work.
  Your own memory is for the little that fits neither, such as a quirk of one project on this machine.
- Writing code in a repo that holds domain state and will grow: model concepts as classes that own
  their data and behavior; read `{here}/code-design.md` for the signs of a missing class.
- Writing or reviewing a repo's docs, beyond a small fix (`docs/`, `AGENTS.md`, `README.md`, `guide/`,
  changelog): use the `repo-docs` skill first.
