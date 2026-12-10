# Sub-plan: A build moves the project first

**plan-id:** 41  ·  **task-id:** 41.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 41.1

**After this you can:** start a build in a project filed by plan and see the Move PR open before any Task, with the plan built on top and its PRs saying "Merge the move first"; and continue a half-built plan whose branch holds old Checks and see them moved in its first commit.
**Worth attacking:** a build that starts Tasks before the move is proven, or a Move PR that holds anything but the move.

## Goal
At the start of every `/cross-execute` run on a plan, find which case of demo 01 the project is in and act on it: move the whole project in a Move PR and build the plan on top, move a half-built plan's own Checks on its branch first, stop on a half-moved project, or move nothing.

## Why
- **Why the user wants this:** ticket 64: any other project moves when the user next builds a plan there, before that plan's work starts, and a half-built plan has its Checks moved when the user continues it, before anything else.
- **Why this result:** the move is one PR of its own that the user merges, and the plan keeps building on top while it waits (ticket 64 rules 5, 6 and 8; ticket 88). Where main has nothing to keep safe, a Move PR would only add a click.
- **Why this approach:** one new step in `/cross-execute` that points to `move.md`, so the method stays in one place; the Execution Agent opens the PR as it opens every other PR of the run. Taken as approved with the user's yes in advance.

## Out of scope
- How Checks are sorted and checked (41.1).
- What happens after the Move PR is open: merged, changed, main moving, closed (41.3).
- Editing any plan file of the project. The Move PR lists unbuilt plans that name old paths.

## Permissions
- Practice runs happen only in a test home folder, throwaway copies and `cross-pr-sandbox`, with made-up projects. The user's real `~/.claude`, this project, Evonics_Gym, cross-skills-trial and their GitHub repos are never touched by them.
- Old Checks that freeze the text of a file in this Task's scope may be changed to allow this Task's lines. No other old Check may be loosened.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
A run in a project filed by plan opens the Move PR before any Task and builds the plan on top; a run that continues a half-built plan with per-plan Checks on its branch moves them first; a half-moved project stops; and the guides say so.

### Final Verification
- `plan/plan-41/task-2-demos/01-a-build-moves-first.spec.md`: what `/cross-execute` says and does at the start of a run in each case of demo 01, the brief, the Move PR's body order and the first line on PRs on top. Made with the spec playbook.
- Practice run 1 (`docs-site`, Hands-on): before any Task Branch exists, `cross/move-checks` is on the sandbox with one commit holding only the move, the Move PR is open with the body order of the spec, `cross/plan-2` starts from the move's last commit, plan 2's Checks are in Area folders, and every PR of plan 2 starts with `Merge the move first: #<n>`. (Must-haves 1, 4)
- Practice run 2 (`todo-cli`, Hands-on): the first commit of the continued run on `cross/plan-1` is `chore(plan-1): move plan 1's Checks into one set`, no Move PR is opened, plan 1's red Checks are counted as expected red, and the Plan PR's first part is `## The move of your tests`. (Must-have 5)
- Practice run 3 (`docs-site-2`, Hands-on): the Move PR is opened, then plan 2's own `verification/plan-2/` Checks are moved on its Plan Branch in a commit of their own, before any Task.
- Ordinary Checks on fixture repos with a bare `origin` and a fake `gh` walk demo 01's paths 3, 4, 5 and 7 with the outcomes shown, and a move whose `check-move` fails opens no PR and starts no Task.
- `docs/workflow.md` and `docs/branches.md` say in plain words that the first build in a project filed by plan opens a Move PR first and builds on top of it.

## Current Delta
- `skills/cross-execute/SKILL.md` step 2 (L60–71) starts a Verification Handler with `/cross-verification` and nothing before it.
- `new-branch.md` (as plan 38 leaves it) always starts the Plan Branch from `origin/<default branch>`.
- Plan 36's `templates/pr.md` and `opening-a-pr.md` know Task PRs, fix PRs and the Plan PR only.

## How
- One new step, the first of step 2: "Move old Checks first". It reads main on GitHub and the plan's branch, takes the path of demo 01, and for a move starts a fresh Verification Handler with `move.md`'s **Started by a build** and the brief of the spec. It goes on only once the Handler returns `check-move` passed and the fresh agent's points settled.
- `move.md` gains **Started by a build**: what the brief holds and what the Handler returns (the sorting table path, the numbers, the PR text).
- `opening-a-pr.md` opens the Move PR from `cross/move-checks` to main with the spec's title and body, and records it in `plan/plan-<id>/prs/move.md`. `templates/pr.md` gains the first line `Merge the move first: #<n>`, shown while the Move PR is open.
- `new-branch.md`: while the run has an open Move PR, the Plan Branch starts from `cross/move-checks`, and the Plan PR's base is `cross/move-checks`.
- `verification-layer-paths.txt` is written from the new paths, as step 2 already does from the Handler's return.

### How out of scope
- The PR Watcher and what each event does (41.3).

## Context
- [order] Second of three Tasks. Uses 41.1's `move.md` and `check-move`.

## Other Specs
- The made-up practice projects: `docs-site` (pytest, `verification/plan-1/` with 8 Checks including one that needs a missing tool and one unclear, a git-ignored `.claude/skills/verify-docs-site/` naming old paths, plan 2 approved), `todo-cli` (node:test, main with one ordinary test file, plan 1 half-built on `cross/plan-1` with 10 Checks, 7 of them Expected Red), `docs-site-2` (like `docs-site`, plus plan 2 half-built with `verification/plan-2/`).
