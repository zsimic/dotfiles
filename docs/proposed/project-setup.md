# Typical project setup

Not built yet. Goal: know what a good open source Python project of mine looks like, so that an agent
can bring an existing one up to it, or start a new one. See [across repos](../across-repos.md) for the
wider goal.

**Status**: no step started. Keep this line current, and add findings below as they come.

## Steps

1. **Compare my own projects** in `~/github`: checks, CI, releases, type checking, docs. Keep the best
   of each, and list where they disagree. Read-only.
2. **Look at other open source projects** for what's missing or better.
3. **Decide the open questions** below, with the pros and cons written down.
4. **Write it down**, probably as a `project-setup` skill, with [mgit](https://github.com/zsimic/mgit)
   as the example. What a tool can check goes in a check instead.
5. **Try it**, with the `repo-docs` skill: first on pickley (its `docs/` is nearly empty), then on
   portable-python (many doc pages in another format). Fix the skills on the way.

## Findings

- mgit is ahead of the others: `rumdl` for markdown, `lychee` for links, a published user `guide/`.
- "`tox.ini` is the hub, CI just calls its environments" is in most of them, and worth keeping whatever
  the tool.

## Open questions

- **Is tox the best fit?** Two separate questions: what runs the checks, over several Python versions
  (tox, nox, plain `uv run`), and what one types (a `Makefile` on top, say). Make only answers the
  second.
- Which of these belong in every project, and which only once it has users?
