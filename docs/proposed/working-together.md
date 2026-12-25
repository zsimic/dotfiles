# Working together, differently

Not built yet. Goal: follow several projects at once, and still understand where each one is going. How
it works today, and what I look for in a review, is in
[`mix/agents/working-together.md`](../../mix/agents/working-together.md).

**Status**: ideas only, none tried on a real project. Keep this line current, and add findings below as
they come.

## What limits the current way

- The agent waits for my review after each step, so it works for one project at a time.
- `git commit --amend` drops the individual steps: one can't be undone later on its own.
- My questions on a line of code go through the chat, away from the code they're about.

## Idea: agents commit each step

The agent commits after each step, however many that makes. At the end, a session similar to `/wrap-up`
grooms them into one or two commits, each with a good description.

- It keeps every step, gives better commit messages, and the agent doesn't have to wait.
- The risk is an agent that gets ten steps ahead of a wrong design. It should carry on with routine
  steps, and stop when the design or the spec is in question.

## Remembering what I reviewed

With many commits, "what's new since I last looked" needs a marker. A private git ref does it:

```shell
git update-ref refs/reviewed HEAD  # All reviewed up to here
git diff reviewed                  # All that changed since, in one diff
git reset -N reviewed              # Turns the commits since then back into local changes
```

- Unlike a tag, it doesn't get pushed by accident: `git push` leaves it out, also with `--all`, `--tags`
  or `--follow-tags`.
- All worktrees of a clone share it. A name under `refs/worktree/` is separate for each.
- Before `git reset`, create a branch, to keep the individual steps.
- PyCharm can compare local files with a branch ("Show Diff with Working Tree"). To check: does it also
  accept such a ref? If not, a local branch would do, but `git push --all` sends that one.

## The tool I'd like

- Agents do all the commits.
- It knows what I reviewed last, and shows what changed since.
- I can tick a file as reviewed, and that's undone when the file changes again.
- I can leave notes on a file or a line, as in a PR review, and the agent sees them.

## What exists

From their READMEs, in December 2026. None tried yet.

| Tool | Reviewed files | Notes for the agent | Remarks |
| --- | --- | --- | --- |
| [diffui] | Yes, undone when the file changes | Yes, sent to the agent | Closest to the list above, but very new, and not open source ("all rights reserved") |
| [lgtmaybe] | Yes, and shows what changed since | Not mentioned | macOS app, several repos in tabs, very new |
| [crit] | Yes | Yes, sent to the agent | Also shows the diff from one round to the next |
| [difit] | Yes | Yes, copied as a prompt | Simple, runs in the browser |
| [plannotator] | Not mentioned | Yes, sent to the agent | The most used, also reviews plans |

[Jujutsu](https://github.com/jj-vcs/jj) is a different take: it records the working copy as a commit all
the time, and a change keeps its id when it's amended or squashed.

[diffui]: https://github.com/dgsienko/diffui
[lgtmaybe]: https://github.com/ymatuhin/lgtmaybe
[crit]: https://github.com/tomasz-tomczyk/crit
[difit]: https://github.com/yoshiko-pg/difit
[plannotator]: https://github.com/backnotprop/plannotator

## Steps

1. **Try one or two of these tools** with the current way of working: they show uncommitted changes too,
   so nothing else has to change. What do I miss from PyCharm?
2. **Try a commit per step** with the marker, on one project where little is at stake.
3. **Decide**: use a tool as is, contribute to one, or write a small one.
