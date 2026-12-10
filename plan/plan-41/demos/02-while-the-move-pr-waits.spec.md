# Spec: While the Move PR waits

What `02-while-the-move-pr-waits.html` shows: everything that can happen to an open Move PR, and what the build does. One behavior per path, copied word for word from the tree.

## Behaviors
- **Given** a Move PR the user merges, and git-ignored files in their folder that name moved paths, such as `.claude/skills/verify-evonics-gym/`, **when** the merge is noticed, **then** the PRs built on top are moved onto main and catch up, the move's branch is deleted, the PR's list of those files is shown, and the user is asked once whether to update only those path lines, which happens only on a yes.
- **Given** a Move PR the user merges, and no git-ignored file in their folder that names a moved path, **when** the merge is noticed, **then** the PRs built on top are moved onto main and catch up, the move's branch is deleted, their "Merge the move first" line is removed, and the plan goes on with no question.
- **Given** a waiting Move PR, **when** the user asks in it for a removed Check back, **then** that Check is moved instead in the same PR, its `removed` row becomes a `moved in` row, the numbers are updated, `check-move` passes again, a reply below the comment shows before and after, and the PRs on top are drafts until the user merges the Move PR, then catch up once.
- **Given** a waiting Move PR, **when** the user asks for any other change, such as another Area for a file, **then** the change goes into the same PR with a reply below the comment, `check-move` passes again, and the PRs on top are drafts until the user merges the Move PR, then catch up once.
- **Given** a waiting Move PR, **when** main gets new commits, **then** the move takes them in, moves any new per-plan folder the same way, counts again, runs `check-move` against the new base, says what changed in the PR, and stays a draft until that passes.
- **Given** a waiting Move PR with the plan's Plan PR built on it, **when** the user merges the Plan PR first, **then** it lands in the Move PR's branch, the Move PR now holds both, and the chat says so in one line; main still keeps the old Checks until the Move PR is merged.
- **Given** a Move PR the user closed without merging, **when** they answer that the move should change, **then** the move is redone with their change and opened as a new Move PR, and the plan keeps building on top of it.
- **Given** a Move PR the user closed without merging, **when** they answer to keep the old way, **then** main keeps every old Check, a Verification Handler files the plan's Checks by plan on a new Plan Branch from main, every open PR of the plan is redone on it as a draft until verified, and the project is asked about again at its next build.
- **Given** a Move PR the user closed without merging, **when** they answer to pause the plan, **then** the plan is `paused` and no branch, PR or file of the move or the plan is deleted.
- **Given** a Move PR the user closed without merging, **when** they have not answered the question yet, **then** nothing is deleted, work that does not need the move goes on, and the question is asked again at the next `/cross-execute`.

## Rules
- The Move PR is one of the run's PRs: plan 38's PR Watcher notices its merge, comments, reviews and closing within about a minute while the chat is open, and at the next `/cross-execute` otherwise. Its events are logged in `plan/plan-<id>/pr-events.md` of the plan built on top.
- Its first line, while the plan on top is being built, is the plan 38 "Being updated" or ready state; every PR of the plan on top has the first line `Merge the move first: #<n>` until the Move PR is merged.
- Before the move's branch is deleted, every PR based on it is moved onto main (Plan PR) or kept on the Plan Branch (Task PRs), with `gh pr edit --base`, as plan 38 does for stacked PRs.
- A change to the Move PR is made by a fresh Verification Handler following `move.md`, never by a builder. `check-move` must pass again and the fresh agent compares again before the PR is ready.
- A removed Check asked back is moved as it was, with the outcome the sorting would have given it had it not been removed; its `removed` row is replaced in the same PR, before merge, so no row in main is ever edited.
- "Keep the old way" re-files only the plan's own Checks by plan; Checks that were in main stay exactly as main has them. The plan's code is carried over unchanged.
- The offer to update git-ignored files changes only lines that name a moved path, replacing it with the new path, and only in the user's folder after a yes. It is never committed.
- Nothing about a closed Move PR is deleted until the user answers (plan 38 rule 17).

## Examples
| Event | Result |
|---|---|
| The user merges Evonics_Gym's Move PR #12 | Plan 5's Plan PR base becomes `main`, its first line goes, `cross/move-checks` is deleted on GitHub and locally, and "Update `.claude/skills/verify-evonics-gym/` to the new paths? (yes/no)" is asked once |
| The user comments "keep `test_training_shows_real_ppo_error`" on a removed Check | It is moved instead, the numbers on the PR change, a reply shows before and after |
| The user closes the Move PR and answers "keep the old way" | Main unchanged; plan 5's Checks go to `verification/plan-5/` and `verification/plan-5-coverage.md` on a new Plan Branch; plan 5's PRs are redone |

## Not shown in the demo
- How the PR Watcher checks GitHub: plan 38.
- Hands-on and Hands-off differ only for Task PRs on top. The Move PR is merged only by the user in both.
