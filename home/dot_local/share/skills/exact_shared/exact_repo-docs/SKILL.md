---
name: repo-docs
description: >-
  How to write, review or restructure a project's docs: dev-facing (docs/, AGENTS.md) and
  user-facing (README, guide/, changelog). Use before doing any of that, except for a small fix.
---

# Repo docs

Docs play one of these roles. The locations are the ones to prefer, not to enforce:

| Role | For | Preferred location |
| --- | --- | --- |
| **Dev-facing docs** | Maintainers and coding agents | `docs/` |
| **User-facing docs** | People who use the project | `README.md`, `CHANGELOG.md`, `guide/` |
| **`AGENTS.md`** | Coding agents, in every session | Top level |

- Start from what the project has. If something already plays a role, that's its place, whatever the
  name: a `manual/` folder, a wiki, a website. Use the preferred location for a role nothing plays yet.
- If `docs/` is the user-facing site, and nothing plays the dev-facing role yet, ask where that should
  go, suggesting `internal-docs/`.
- Apply this to what you write. Restructure, rename or shorten the rest only when asked to.
- Asked for a review: report what's wrong, stale or could be deleted, and don't edit.
- Start small: an `index.md` with a few facts is enough for a small project. It needs the three parts
  listed in [Shape](#shape) once following one command takes more than a few files.
- Each page has one audience.
- Write in plain language (ISO 24495-1), for maintainers too: short full sentences, the names the code
  uses, no label the reader hasn't seen defined.
- The project's own conventions win over anything below.

Before writing or reviewing user-facing docs, read [`user-facing.md`](./user-facing.md). The rest of
this page is about dev-facing docs: a short, interlinked map of the code.

## Code is the authority

- Say **where to look** and **what is surprising there**. Never restate what one file already says:
  point at it ("see `--help`", "in `pyproject.toml`").
- Cut what a refactor would make stale, and what a reader finds in ten seconds.
- Don't paste output: name the command that shows it. A copy goes stale, and the reader can run it.
- Keep what no single file tells: cross-file flows, entry points, footguns, why a weird thing is that
  way, what took an experiment to find out. If it's about one place in the code, put it in a comment
  there.
- On the pages you touch, verify every fact against the code, including those already there.

## Describe what is, not how it got there

Docs are for someone who arrives in a year. The story of a change belongs in its commit.

- Test each sentence: **would a reader who never saw the previous design need it?** If not, delete it.
- Mention a rejected approach only while someone could still propose it, in one line, with the reason.
  Once the design makes it pointless, delete it, even if it was a real problem once.

## Shape

- `index.md` is the overview, with links to the pages:
  1. **Follow one command** (or request, or build) through the code, from its entry point.
  2. **Where changes belong**: the main parts, what each one owns, which depends on which.
  3. **Decisions**: what the project does, or refuses to do, on purpose, and why.
- One concept per page, one place per fact. Subfolders only for real content, one level deep.
- Keep pages short. Around 60 lines, tables aside, look for what to cut: narration first, then what the
  code should own. Split last. It's a nudge, not a limit: don't squeeze a page that needs its length.
- Each folder of dev-facing docs has an `index.md`, and a two-line `README.md` that links to it: GitHub
  shows that one when browsing.
- A project that holds domain state and will grow has an object-model page: the main concepts, which
  class owns what, how they collaborate.
- Plain `# H1` title, no frontmatter. Links are relative, to the `.md` file.

## Proposals and todos

- A design that isn't built yet goes in a `proposed/` subfolder.
- All other pages describe only what exists.
- Once a proposal is built, move the facts that last to their page, what's left to do to the open tasks,
  and delete the proposal. Same for plans or notes found elsewhere, but only those tracked in git: it
  can't restore the others, such as what's in `_tmp/`.

## `AGENTS.md`

- One or two sentences on what the project is, a link to the dev-facing docs, then the few notes that
  change what an agent would write. No preview of the docs.
- Word links as triggers ("read `docs/x.md` before changing Y"): the wording decides if they get read.
- Say what to do, rather than what to avoid.

## Checks

- What a tool can check doesn't need a line in the docs. Suggest the checks that are missing: `rumdl`
  for markdown, `lychee` for links.
- Code blocks must be lint-clean too: `ruff format`, for one, reaches into them.
- After a restructuring, or several new pages, suggest the `reader-test` skill to the user. Don't run it
  unasked.

## Restructuring existing docs

1. List every doc there is (READMEs, notes, long docstrings), and the role each one plays.
2. Propose what moves, and what gets deleted. Wait for an OK.
3. Move each fact to its one place, or delete it.
4. Search the whole repo for links to what moved, and update them. Link checkers miss those in
   docstrings, comments, `pyproject.toml` and a site's nav.
5. Run the [checks](#checks).
