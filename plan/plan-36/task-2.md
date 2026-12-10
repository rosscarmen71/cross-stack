# Sub-plan: Every Task opens its own PR

**plan-id:** 36  ·  **task-id:** 36.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 36.1

**After this you can:** build a sample three-Task plan and get one Task PR for each Task, reviewed first, with test code folded shut, plus `a` and `b` PRs for a Task that splits and none for a stuck one.
**Worth attacking:** opening a PR in hands-off and then merging it must leave the Plan Branch with exactly the commit the judge passed.

## Goal
Every Task that works opens one Task PR into the Plan Branch after the PR Review, in both `Task merge approval` modes. Test code folds shut in GitHub, a Task that is two things becomes two PRs, a fix to something approved has its own PR or goes into the open one, and a stuck Task gets no PR but a picture in its message.

## Why
- **Why the user wants this:** "It's more an issue with how and when PR's are created for what not the exact size." One Task is one PR, so each PR is narrow but complete ([What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47)).
- **Why this result:** rules 1, 2, 4 to 7, 9, 12, 20 and 21 of `demos/01-prs-you-can-review.spec.md`. A PR always means "this works, do you like it?".
- **Why this approach:** opening the PR before merging, in hands-off too, gives one PR per Task to look back at without changing how merging works, which [Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87) decides. GitHub marks a PR merged when its commits reach its base, so the fast-forward merge of today still closes it.

## Out of scope
- What `hands-on` and `hands-off` mean, merge detection, branch deletion, drafts and comments ([Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87)).
- When a build may repair something already approved ([Plan: Builds that solve problems](https://github.com/rosscarmen71/cross-stack/issues/89)).
- The Plan PR and the words (36.3).

## Permissions
- `.gitattributes` in a user's project may gain the two fold lines of rule 20, and nothing else in it may change.
- Old Checks that freeze the text of a skill, agent, playbook or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder, throwaway copies and `cross-pr-sandbox`. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
In a real build, every Task that works reaches GitHub as one reviewed Task PR into the Plan Branch, test files are folded, splits give two PRs, fixes have the fix form, and a stuck Task gives only a `## Needs human` record with a picture.

### Final Verification
- `plan/plan-36/task-2-demos/01-one-pr-per-task.spec.md`: every rule and the practice runs. Made with the spec playbook.
- Rules 1, 2, 4 to 7, 9, 12, 20 and 21 of `demos/01-prs-you-can-review.spec.md`.
- Practice run 1: three Task PRs in `cross-pr-sandbox`, each merged into the Plan Branch, each with a `pr-<task id>.md` verdict ending `ok` older than the PR. (Must-have 1)
- Practice run 1: the screenshot of one Task PR's changed files shows test files collapsed and code files open. (Must-have 2)
- Practice runs 2 and 3: `a` and `b` PRs for the Task built to split, and none for the stuck Task, whose record has `**Picture:**`. (Must-have 4)
- In hands-off, the Plan Branch's tip after each merge is the commit its Task's verdict passed.

## Current Delta
- `handle-task.md` step 5.3 (L79–81), its report (L84–95) and step 7 (L102–109). `new-branch.md` L18. `agents/cross-execute-chef/AGENT.md` L41. `SKILL.md` L144, L174–184 and L202.
- `handle-verification.md` step 6.1: fix branches merge with no PR.
- `task-decompose.md` "Changing The List": no split.
- `agents/cross-verification-chef/AGENT.md`: no `.gitattributes` duty. `SKILL.md` step 2's brief names none.
- `agents/cross-execute-sub-chef/AGENT.md`: says nothing of PRs or the PR Review.

## How
- `handle-task.md` step 5.3 becomes: write the description from the template in your scratch folder, run the PR Review, push your branch and open the PR (`./opening-a-pr.md`); then `hands-off` merges as today, and `hands-on` reports `needs-human` with "review the PR at <link>" as today. The report gains `**PR:**` and `**PR description:**`.
- Step 7, after changes asked for in a PR, runs the PR Review again before pushing.
- `new-branch.md` L18 pushes the Plan Branch whenever the project has a remote.
- `agents/cross-execute-chef/AGENT.md` L41: `hands-off` "opens the Task's PR and merges it right away". Nothing else in the row changes.
- `SKILL.md` L144: "With `Task merge approval` set to `hands-on`, the user merges the Task's PR instead" stays; a sentence says every Task opens a PR in both modes. L202's report lists every Task's PR. The `## Needs human` format gains `**Picture:**`. Step 3.2 "One writer" adds `plan/plan-<id>/prs/`.
- `handle-verification.md` step 6.1: a fix branch opens a fix PR (rule 12) before it merges as `hands-off`.
- `task-decompose.md` "Changing The List" gains the split of rule 21. `handle-task.md` step 5 runs for part `a`, then for part `b`.
- `agents/cross-verification-chef/AGENT.md` and `SKILL.md` step 2 gain rule 20.
- `agents/cross-execute-sub-chef/AGENT.md` lists the PR Review among the judges it may start.

### How out of scope
- Any change to how or when a branch is merged, beyond opening the PR first.

## Context
- [order] After 36.1, which writes the template and the review.

## Other Specs
- Practice runs 1, 2 and 3, as the plan's `How` says. The Task built to split in run 2 adds a list and a filter that share no code. The stuck Task in run 3 asks for a library that does not exist.
