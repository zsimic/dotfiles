# Todo

- **End of January 2027: keep ty-lsp, or remove it?** It's there for code navigation only, and agents
  hadn't used that on their own by the end of 2026. Run `python3 _tmp/lsp_tally.py` (not in git, it
  reads Claude Code's local transcripts). If navigation is still unused, remove
  [`ty-lsp.json`](../resources/ty-lsp.json), its
  [install script](../home/.chezmoiscripts/personal/run_onchange_after_60-claude-ty-lsp.sh.tmpl), the
  "Code intelligence" section of [`CLAUDE.md.tmpl`](../home/dot_claude/CLAUDE.md.tmpl) with its mention
  in [agent instructions](./agent-instructions.md), and `~/.claude/skills/ty-lsp` on each machine.
