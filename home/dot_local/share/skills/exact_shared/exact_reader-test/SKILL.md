---
name: reader-test
description: >-
  Test a repo's docs on a fresh reader: a subagent answers realistic questions from the docs alone, then
  what it got wrong or had to guess gets fixed.
disable-model-invocation: true
---

# Reader-test

Goal: find what the docs get wrong or leave out, which whoever wrote them no longer sees.

By calling this skill, the user asks for the subagent below. If you can't start one, give them its
prompt, to paste in a new session.

1. **Pick the pages**: those the user named, else those changed in the working tree, else all the docs.
2. **Write 3-5 questions** that a newcomer to these pages would have: "where would I change X?", "why
   does it do Y?", "how do I Z?". Don't reuse the words of the docs. Find each answer in the code.
3. **Start one fresh subagent**, not a fork: it must know nothing of this conversation. Give it the
   questions, the page to start from, and these rules: read only the docs, not the code nor the git
   history; for each answer, name the page it came from, and say what was a guess or hard to find. Don't
   give it the answers, nor hints.
4. **Compare its answers with the code**: a wrong one means that the docs are wrong or unclear, a guess
   that something is missing or hard to find.
5. **Fix the docs**, following the `repo-docs` skill. That's often a clearer link or a deletion, not
   more text. Leave out what a reader finds in the code in ten seconds.
6. **Report**, briefly: the questions, how each one went, and what you changed.
