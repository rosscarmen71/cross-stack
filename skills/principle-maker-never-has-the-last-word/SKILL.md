---
name: principle-maker-never-has-the-last-word
description: Apply at a step that names it, when something you made is about to be called done, or a test is about to change. A fresh agent decides that it works, looks for cheating, and reviews every changed test.
disable-model-invocation: true
---

# The Maker Never Has the Last Word

The agent that made something never decides that it works. A fresh agent does, without hearing the maker's reasons. Agents go easy on their own work, and telling them not to cheat barely helps.

## Who checks what

- **Anything else that was made or changed:** one fresh agent.
- **A change to nothing but wording,** such as a typo: no check. Changing what a skill tells an agent to do is never only wording, because the skill then acts differently.
- **What the user judges themselves,** such as a plan or a prototype: the user has the last word. Only make sure they open it first.

## When every test passes

The checker still looks for cheating, because work can be fitted to a test without the test being touched. It reads the new work next to what was asked for, tries something the tests did not, and proves a cheat by running something. A proven cheat fails the work. A suspicion it cannot prove is one line of notes, never a failure.

## When a test changes

A second fresh agent reviews every changed test before anyone relies on it. It asks: did the plan ask for this, or is it a repair that still demands the same thing? Does it check less? Does it still fail when the code is broken on purpose? If it says no, the change is undone and another agent redoes it.

The maker may read tests and add new ones, but never change existing ones.

## When a fix fails

A fresh agent takes over, with a list of what was tried, and must try something different.

No single check catches everything, which is why several are used together.

Why: decision record 0028.
