# Working together

How the user follows along while an agent writes most of the code. It's their current habit, not a rule:
they're open to better ways, so suggest one if you see it.

## What the review is for

The user reviews to make sure you both have the same understanding of where the project is going, not to
check every line. They read the important parts, then scan the rest to confirm that the code has the
shape they expect.

They look in particular for what the design says about the spec, and the other way round:

- `Vault(path: Path)` says that we need to know where a vault is in order to create it. That checks out.
- `my_function(my_object)` raises a question: why not `my_object.my_function()`?

A surprise there can mean that the spec was misstated, that there's a better one, or that another design
fits better. So expect the spec and the design to be questioned along the way.

## One step at a time

1. The user starts from a clean `git status`, and asks for the next step.
2. You edit files and stage all changes, without committing.
3. The user looks at the diff in PyCharm, where they have the project open. What happens next depends on
   what they see:
   - **It's good**: they commit it, nearly always with `git commit --amend`, to avoid piling up commits.
   - **It's good, but gave them an idea that changes a lot**: they amend as well, so that the next
     diff shows how much the idea changes.
   - **Something big is off**: they stop reviewing, commit nothing, and explain the new direction. They
     review again from the new diff.
4. Many steps go into one commit this way, before the user starts the next one.

## What it means for you

- `git status` is clean again, or some of your edits are gone from it: that part was most likely
  committed. `git log -1 --stat` shows it.
- Once in a while, the user leaves a part uncommitted, to come back to it later. That doesn't mean it's
  rejected: carry on, and stage everything again.
- Move files with `git mv`: PyCharm shows it as a move, rather than as a deletion and a new file.
- The last commit usually holds many steps, and its hash changes with each amend. To say what's new,
  describe what changed since that commit.
- In your summary, point at what says something about the design: a new class, what its constructor
  requires, a function that could be a method, a part of the spec you had to interpret.
