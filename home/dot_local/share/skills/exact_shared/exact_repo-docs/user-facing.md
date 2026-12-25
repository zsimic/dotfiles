# User-facing docs

Two things that dev-facing docs avoid are fine here, when they help with a task: explaining what
`--help` also says, and showing output. These readers may not have the project installed yet, and need
to see what to expect. Facts still get verified against the code, and output comes from a real run.

## Plain language

Write for someone who has never seen the project. For them, the four principles of plain language mean:

- **Relevant**: open with what the reader can do, not with how it works.
- **Findable**: one task per page, titled the way the reader would say it.
- **Understandable**: show real output, then explain it. Define a term where it's first used.
- **Usable**: every command runs as pasted. Say what it changes before the reader runs it.

## Top-level README

- One sentence on what the user gets, a first run that needs no setup, then a few things to try next.
- Package indexes may render it too: links to files of the repo must then be absolute URLs.
- It holds the whole reference while that stays short. Once it doesn't, start a guide and link to it.

## Guide

- The overview shows one real example of what the project is for. Then come install and first run, one
  page per task, and reference pages (commands, config).
- A task page covers the common path. Exact rules and edge cases go in a reference page it links to.
- A change to what users see (commands, options, output, config) updates the guide too.
- If it's published as a site, a strict build is one of the project's checks.

## Changelog

- If there's one, it's best as a top-level `CHANGELOG.md`, in
  [Keep a Changelog](https://keepachangelog.com) style: `## <version> - <date>`, then `### Added` /
  `### Changed` / `### Fixed`.
- Brief, and only what a user would notice, in their words. Options and details belong in the guide.
