# Sub-plan: While the Move PR waits

**plan-id:** 41  ·  **task-id:** 41.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 41.2

**After this you can:** merge the Move PR, comment on it, move main or close it, say nothing else, and see the plan on top catch up, wait as drafts, or the question asked, with nothing deleted before you answer.
**Worth attacking:** a Move PR that changes after the user looked at it without saying so, or a closed Move PR whose branch or work disappears before the user answers.

## Goal
Handle every event of an open Move PR as demo 02 says, in one section **The Move PR** of `pr-events.md`, reusing plan 38's rules, and make `move.md`'s **While the PR waits** and **If the PR is closed without merging** say the same.

## Why
- **Why the user wants this:** ticket 64: merging the Move PR is the yes, a removed Check can be asked back in the same PR, and closing it keeps the old Checks and asks what they want instead. Ticket 48: the user never reports a merge or deletes a branch the build made, and never reviews an out-of-date PR without it saying so.
- **Why this result:** the plan on top keeps going while the Move PR waits, and catches up once after the user approves it (ticket 48 rule 11).
- **Why this approach:** plan 38 already notices events and handles stacked and closed PRs; the Move PR needs only its own few rules. Taken as approved with the user's yes in advance.

## Out of scope
- Noticing events, deleting branches and moving stacked PRs in general: plan 38.
- Starting the move (41.2).

## Permissions
- Practice runs happen only in a test home folder, throwaway copies and `cross-pr-sandbox`, with made-up projects. Branches on GitHub may be deleted only in `cross-pr-sandbox`, and only branches a practice run made.
- Old Checks that freeze the text of a file in this Task's scope may be changed to allow this Task's lines. No other old Check may be loosened.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
Every path of demo 02 is handled by `pr-events.md`'s **The Move PR**, walked by a practice run, and described for the user in `docs/when-it-asks-you.md`.

### Final Verification
- `plan/plan-41/task-3-demos/01-while-the-move-pr-waits.spec.md`: what the build does and says for each event of the Move PR. Made with the spec playbook.
- Every path of `plan/plan-41/demos/02-while-the-move-pr-waits.html` is walked by a practice run, as follows: run 1 "you ask a removed Check back", "main moves", "you merge it" (yes); run 3 "closed without merging" → "keep the old way"; run 4 "you ask for another change", "the Plan PR is merged first", "pause the plan", "change the move", "no answer yet" (chat reopened); run 2 has no Move PR. A fresh judge checks the transcript and the GitHub state after each step against the path's behavior.
- In run 1, within 120 seconds after the scripted user merges the Move PR, `cross/move-checks` is gone on GitHub and locally, no open PR of plan 2 is based on it, and no PR of plan 2 starts with `Merge the move first`. (Must-have 1)
- In run 1, while the Move PR is being changed, every PR of plan 2 is a draft with plan 38's "Waiting" line at every check (every 10 seconds).
- In run 3, after "keep the old way", main on the sandbox has every old Check at its old path, and plan 2's Checks are in `verification/plan-2/` with `verification/plan-2-coverage.md` on its new Plan Branch.
- In run 4, no branch, PR or file of the move or the plan is deleted between a close and its answer.
- `docs/when-it-asks-you.md` lists the question asked when the Move PR is closed and the offer after it is merged.

## Current Delta
- Plan 38's `pr-events.md` has no section for a Move PR, and plan 33's `move.md` "While the PR waits" says plans built meanwhile file the old way.

## How
- `pr-events.md` gains **The Move PR**, with one rule per path of demo 02, each pointing to plan 38's section it reuses.
- `SKILL.md` names the Move PR among the PRs the watcher follows, if plan 38's text does not already cover every PR in `prs/`.
- `move.md`'s **While the PR waits** and **If the PR is closed without merging** are rewritten to demo 02, and point to `pr-events.md` for what the build does.
- "Keep the old way" starts a fresh Verification Handler with `from-existing.md` (the old way) for the plan's own Checks only, on a new Plan Branch from main.

### How out of scope
- Any change to how plan 38 handles Task PRs or the Plan PR when there is no Move PR.

## Context
- [order] Last of three Tasks.

## Other Specs
- Run 4 is Hands-off: Task PRs on top are merged for the scripted user, but the Move PR is not.
