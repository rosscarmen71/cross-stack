# Sub-plan: The tour, with your new words

**plan-id:** 36  ·  **task-id:** 36.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 36.2

**After this you can:** finish the sample plan and get one tour PR with a picture and a link for every Task, and its new words and decision records numbered so no two plans clash.
**Worth attacking:** two plans built side by side must never take the same record number.

## Goal
The run ends with one Plan PR that is a tour of the whole plan. The words entry replaces plan 26's stopgap and puts the plan's waiting words and decision records in it, numbered against `main` and every other Plan Branch, and renumbered if another plan is merged first. Every guide tells the new story.

## Why
- **Why the user wants this:** new words and big decisions reach the real docs only when the user merges ([How should the planning interview behave?](https://github.com/rosscarmen71/cross-stack/issues/45)). The last PR is a tour, so the user sees the whole plan in one place ([What goes in each PR, and how does it read?](https://github.com/rosscarmen71/cross-stack/issues/47)).
- **Why this result:** rules 3, 16 to 19 of `demos/01-prs-you-can-review.spec.md`.
- **Why this approach:** numbering at the last moment, against every other Plan Branch, leaves only one clash: two plans numbering at the same moment. Rule 18 repairs it when the second is merged.

## Out of scope
- Taking in `main` while the Plan PR waits ([Plan: Merges](https://github.com/rosscarmen71/cross-stack/issues/87)). This Task writes rule 18 into `merge.md` for it to use.
- What run-only Checks are deleted before the Plan PR (plan 32).

## Permissions
- Old Checks that freeze the text of a skill, agent, playbook or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.
- Practice runs happen only in a test home folder, throwaway copies and `cross-pr-sandbox`. The user's real `~/.claude`, this project and the other projects are never touched by them.

## Final State
`shipping.md` opens one reviewed Plan PR with the parts of rule 19. `/cross-execute` step 3.1 has the words entry instead of the stopgap, and the guides describe Task PRs in every mode, the tour and the words.

### Final Verification
- `plan/plan-36/task-3-demos/01-the-tour-and-the-words.spec.md`: every rule and practice run 2. Made with the spec playbook.
- Rules 3 and 16 to 19 of `demos/01-prs-you-can-review.spec.md`.
- Practice run 2's numbering and renumbering. (Must-have 3)
- Practice run 1's Plan PR has every part of rule 19 that has something to say, with a link to each Task PR.
- No guide says that a Task gets a PR only with `hands-on`.

## Current Delta
- `SKILL.md` step 3.1 item 5: plan 26's stopgap bullet.
- `shipping.md`: one PR through `opening-a-pr.md` with today's parts. No renumber check.
- `merge.md`: no rule for record numbers.
- `docs/plan-files.md`, `docs/execution-settings.md` L12–15, `docs/when-it-asks-you.md` L30–31, L55, L68–80, and `README.md` wherever it describes the PRs a build makes.

## How
- The stopgap bullet is replaced by rule 16's words entry, with its file list `GLOSSARY.md` and `docs/adr/`, and rule 17's numbering.
- `shipping.md` step 1 becomes: run the renumber check (rule 18), write the tour from the template, using every Task's saved description in `plan/plan-<id>/prs/` and the final verdict, run the PR Review, then open it. Plan 32's deletion of run-only Checks stays before this.
- `merge.md` gains a section "Record Numbers", holding rule 18, for whenever a Plan Branch takes in the branch its run started from.
- The guides change only where they describe PRs, and gain the three new words in plain words.

### How out of scope
- Any change to `GLOSSARY.md` or `docs/adr/` in this project: the new words and the record wait in the plan until it is merged.

## Context
- [order] Last Task. It updates every guide.

## Other Specs
- Practice run 2, as the plan's `How` says.
