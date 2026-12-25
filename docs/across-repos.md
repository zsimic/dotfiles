# Across repos

I work on many projects, open source and internal, mostly with coding agents. Advice that holds in all
of them is kept here once, so that each session starts from the best of what earlier ones found, and I
don't repeat myself.

This comes second to the dotfiles: it must not complicate them, nor slow down `cz apply`.

## How it improves

1. Something comes up in a project: a correction I make twice, a tool worth using everywhere, a setup
   that works.
2. It goes [in the narrowest place that works](#where-a-piece-of-advice-goes): often that
   project itself, and here only if it holds in others.
3. The next projects use it, and show what's missing or wrong. Fix it here, not with a copy there.

Try advice on a real project before adding more of it, and remove what doesn't change what agents do.

This repo follows its own advice: docs as in the
[`repo-docs`](../home/dot_local/share/skills/exact_shared/exact_repo-docs/SKILL.md) skill, `rumdl` in
`tox`.

## Where a piece of advice goes

In the narrowest place that works:

| The advice | Goes in |
| --- | --- |
| Can be checked by a tool | A linter or test, in each repo |
| Is true of one repo | Its `AGENTS.md` or `docs/` |
| Helps with some tasks, in any repo | A [skill](./skills.md) |
| Matters in every session | [`mix/agents/`](./agent-instructions.md) |

## Decisions

- **It lives in the dotfiles** because that's what installs instructions and skills on every machine,
  work ones included. A separate repo would be one more thing to sync. To reconsider if others want to
  use the skills: they shouldn't need my dotfiles for that.
- **Preferences go here rather than in agents' own memories**: those are per project and per machine,
  and I rarely look at them, so they go stale or contradict each other unnoticed. `/wrap-up` reviews
  them.
- **Advice is a default, not a rule**: a project's own `AGENTS.md` and docs win.
- **A real project is the example, not a template repo**: a template goes stale, a project in use
  doesn't. [mgit](https://github.com/zsimic/mgit) is the current one.
- **Only what's fit to publish**, as for the rest of this repo. What's specific to work goes in the
  [work overlay](./reuse/work-overlay.md).
