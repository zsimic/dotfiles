# Skills

Know-how or steps that coding agents load only when a task calls for it.

1. Chezmoi applies all skills, as plain files, to `~/.local/share/skills/<audience>/<name>/`. Agents
   don't look there, so a skill that isn't for this machine is present but inactive.
2. [`config.ini`](../home/dot_local/share/skills/config.ini.tmpl), rendered next to them, lists the
   audiences active on this machine. It's the only place with conditions.
3. [`manage-skills sync`](../home/bin/gremlins/executable_manage-skills) links the active ones into
   `~/.claude/skills` (claude) and `~/.agents/skills` (codex, opencode, pi), for the agents installed. A
   [hook](../home/.chezmoiscripts/personal/run_onchange_after_60-manage-skills.sh.tmpl) runs it when
   something changed.

| Audience | Active on |
| --- | --- |
| [`shared`](../home/dot_local/share/skills/exact_shared/) | All machines |
| [`personal`](../home/dot_local/share/skills/exact_personal/) | Personal machines |
| `work` | Work machines, comes [from the work repo](./reuse/work-overlay.md#skills), as does the hook there |

## Adding one

Create `home/dot_local/share/skills/exact_<audience>/exact_<name>/SKILL.md`, starting with:

```text
---
name: <name>
description: What it does, and when to use it
---
```

- Name it after the task: codex shows the model names only, not descriptions, when it picks a skill. If
  one must not be missed, also mention it in [`00-dotfiles.md`](../mix/agents/00-dotfiles.md).
- `disable-model-invocation: true` is for steps you ask for by name (`/wrap-up`), not for know-how that
  agents should find themselves (`repo-docs`). Codex has its own setting for that.
- Run `tox`: it finds malformed skills, and folders without `exact_`. Then the user runs `cz apply`.

To move or remove a skill, do just that with its folder.

## How it stays in sync

- All folders are `exact_`, at every level, so chezmoi deletes what's gone. Only `~/.local/share/skills`
  itself must not be: this repo and the work one would delete each other's audiences.
- The hook embeds `manage-skills checksum`, which covers the active skills and the agents installed.
  It's computed after the files are applied, so `cz diff` doesn't announce that the hook will run.
- A failing checksum must stop `cz diff` and `cz apply`: ignored, it would look the same each time, and
  skills would silently go stale.
- To troubleshoot, `manage-skills sync -n` shows what would change. It never touches what other tools
  put in the agents' folders, and stops if one of them has the name of a skill.
