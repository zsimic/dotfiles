---
name: wrap-up
description: >-
  End-of-session pass that leaves a repo's docs ready for the next session: aligns them with what
  changed, retires finished proposals, and names the next step.
disable-model-invocation: true
---

# Wrap up

Goal: a fresh agent, with no memory of this session, can carry on from the repo alone.

1. **Collect what changed**: `git status`, `git diff`, unpushed commits. Add what the diff doesn't show:
   decisions the user made, approaches tried and rejected, findings that took an experiment.
2. **Correct the docs**: search `AGENTS.md`, the dev-facing and the user-facing docs for every name,
   option or behavior that changed, and fix what's no longer true. Delete what's no longer relevant: the
   docs describe what is, not how this session got there. Then add what the next session couldn't work
   out from the code. Follow the `repo-docs` skill. Often that's a few lines, sometimes none.
3. **Retire finished work**: delete a proposal that's now built, after moving the facts that last to
   their page. Update the open tasks: remove what's done, add what was left open.
4. **Update `CHANGELOG.md`**, if the repo has one and users would notice the change.
5. **Review your own memories of this project**, if you have any: compare each one with the code, the
   docs and the global agent instructions. List those to delete (wrong, contradictory, or already
   recorded there), and those to move: facts about the repo to its docs, preferences of the user to the
   dotfiles. Leave them as they are until the user agrees.
6. **Run the repo's checks** that cover docs.
7. **Report**, briefly: what you changed in the docs, what you propose for the memories, what's
   unfinished, and the recommended next step with the file to start from. If everything was already in a
   good state, just say so.

If the user stated a preference in this session, or had to correct the same thing more than once,
suggest where to record it, in the narrowest place that works: a check, the repo's `AGENTS.md` or
`docs/`, or the dotfiles (a skill, or the global agent instructions). Suggest it, let the user decide.

Leave everything uncommitted, unless the user or the repo says otherwise.
