# Spec: The Move PR's events

What the build does for each event of an open Move PR, as `plan/plan-41/demos/02-while-the-move-pr-waits.html` shows, written once in `pr-events.md`'s section **The Move PR**.

## Behaviors
- **Given** a run with an open Move PR, **when** the PR Watcher reports `merged:<move pr>`, **then** the Execution Agent changes the base of every PR on `cross/move-checks` to main or the Plan Branch, takes main into the Plan Branch, removes the `Merge the move first` line from every PR of the plan, deletes `cross/move-checks` on GitHub and locally by plan 38's "Deleting A Branch", and tells the user in one line.
- **Given** that merge, and git-ignored files in the user's folder listed in the Move PR as naming old paths, **when** the merge is handled, **then** the user is asked once "Update <files> in your folder to the new test paths? (yes/no)", and on yes only those path lines change, in the user's folder, uncommitted.
- **Given** a comment or review on the Move PR, **when** it is noticed, **then** a fresh Verification Handler makes the change on `cross/move-checks` with `move.md`, `check-move` and the fresh agent run again, the build replies below the comment with before and after, and every PR of the plan becomes a draft with plan 38's "Waiting" line until the Move PR is merged, then catches up once.
- **Given** main gets new commits while the Move PR is open, **when** it is noticed, **then** the Move PR becomes a draft, `cross/move-checks` takes main in, any new per-plan folder is moved the same way, `check-move` runs against the new base, the PR says what changed, and it is ready again only when that passes.
- **Given** the Plan PR is merged while the Move PR is open, **when** it is noticed, **then** the chat says "Plan <id> went into the Move PR's branch, so merging the Move PR now brings both into main." and nothing else changes.
- **Given** the Move PR is closed without merging, **when** it is noticed, **then** the user is asked "You closed the Move PR. Change the move, keep the old way for this project, or pause plan <id>?" and nothing is deleted until they answer.
- **Given** the answer "keep the old way", **when** it is handled, **then** a fresh Verification Handler files the plan's own Checks by plan on a new Plan Branch from main (`<home>/plan-<id>/`, `<home>/plan-<id>-coverage.md`), the plan's Task work is carried over, every open PR of the plan is redone on it as a draft until verified, and `cross/move-checks` is deleted.
- **Given** the answer "change the move", **when** the user says what to change, **then** the move is redone with that change and opened as a new Move PR, and the plan's PRs move onto it.
- **Given** the answer "pause the plan", **when** it is handled, **then** the plan's status is `paused` and every branch and PR stays.
- **Given** no answer before the chat ends, **when** `/cross-execute` next runs in that project, **then** the question is asked again before anything else, and nothing was deleted meanwhile.

## Rules
- The Move PR is merged only by the user, in both modes. "merge it" in the chat counts for it exactly as for a Plan PR (plan 38 rule 5).
- Every reply the build posts on the Move PR ends with plan 38's hidden marker.
- The section reuses plan 38's PR Watcher, "Deleting A Branch", "Building On A Waiting PR" and "A PR Closed Without Merging" and copies none of their text.

## Examples
| `pr-events.md` line | What the user sees |
|---|---|
| `merged:12` | "You merged the Move PR. Plan 5's PRs now go into main and no longer wait for it." |
| `comment:12:<id>` asking a removed Check back | A reply below the comment with the Check's old and new row, plan 5's PRs as drafts |
| `closed:12` | The three-way question |

## Not shown in the demo
- How events are detected and logged: plan 38's `tools/pr-watch`.
