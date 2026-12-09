# Spec: A build moves the project first

What `/cross-execute` does, before a plan's first Task, in each case of `plan/plan-41/demos/01-when-a-project-moves.html`, and what the user sees.

## Behaviors
- **Given** a run on a plan in a project whose main on GitHub is filed by plan, **when** the run starts, **then** before step 2 it tells the user in one line "Your tests here are still filed by plan. I'll move them into one set first, in a PR of their own, and build plan <id> on top while it waits.", and starts a fresh Verification Handler with `move.md`'s **The whole project** and the brief below.
- **Given** that Verification Handler's return, **when** `check-move` and `check-coverage-maps` passed and the fresh agent's points are settled, **then** `cross/move-checks` is pushed and the Move PR is opened against main, with the title `Move <project>'s Checks into one set` and the body below, and the run's `plan/plan-<id>/prs/` folder records it as `move.md`.
- **Given** the Move PR is open, **when** the Plan Branch is made, **then** it starts from `cross/move-checks`'s last commit, the Verification Handler of step 2 writes the plan's Checks in the one set, and `plan/plan-<id>/verification-layer-paths.txt` names the new paths (`coverage/layer.md`, the Area maps, the Area folders, `helpers/`, `fixtures/`).
- **Given** a PR the run opens while the Move PR is open (Task PR, fix PR, Plan PR), **when** it is opened, **then** its first line is `Merge the move first: #<n>`, before plan 38's own first lines, and the Plan PR's base is `cross/move-checks`.
- **Given** the move fails (`check-move` exits 1 after the Verification Handler's fixes, or the fresh agent's point cannot be settled), **when** the run would open the Move PR, **then** it opens nothing, starts no Task, and asks the user, as a dead end, with what failed.
- **Given** a run that continues a half-built plan whose own branch holds per-plan Checks, **when** it starts, **then** after any Move PR it starts a fresh Verification Handler with `move.md`'s **One late plan** (or **A plan's branch only**, when main has no Checks) on the Plan Branch, which commits `chore(plan-<id>): move plan <id>'s Checks into one set` before any Task of the continued run.
- **Given** the move happened on the Plan Branch with no Move PR, **when** the Plan PR is opened, **then** its first part after plan 36's first lines is `## The move of your tests` with the PR text of `move.md` in the same order, and the user approves both by merging it.
- **Given** main on GitHub has both a Layer File and a per-plan map, **when** the run starts, **then** it stops before any work with "Your tests here are half moved: main has both <map> and coverage/layer.md. Tell me which to keep." and changes nothing.

## Rules
- **The brief** to the moving Verification Handler holds only: the project root, the verification home, the commit of the latest main, the branch name `cross/move-checks`, the old whole-layer command from the per-plan map, the path of `move.md`, the plans in `plan/` whose status is `approved`, `in progress` or `paused`, and "write nothing outside the move".
- **The Move PR body,** in this order: one line saying what it is and that merging it is the user's yes; real bugs; removed Checks with reasons; unclear ones; "moved, not run" with what was missing; Expected Red, by plan; the numbers with `0 missing`; the Areas and what went in each; plans that name old paths; files git ignores that name old paths; the run command changes (old → new) from the maps.
- **No plan file is edited** by the move or the build. The Verification Handlers of the plan on top get the sorting table, and read any old path the plan names as its new path.
- A project moves only when a plan is built or continued there. `/cross-verification` started on its own in a project filed by plan still works the old way, as plan 32 says.

## Examples
| Case | First line to the user | Branches | PRs |
|---|---|---|---|
| Evonics_Gym, plan 5 | "Your tests here are still filed by plan. I'll move them into one set first, in a PR of their own, and build plan 5 on top while it waits." | `cross/move-checks`, `cross/plan-5` from it | Move PR #12 → main; plan 5's PRs start "Merge the move first: #12" |
| cross-skills-trial, plan 1 continued | "Plan 1's tests are filed the old way. I'll move them into one set as the first step of this run." | `cross/plan-1` gains the move commit | No Move PR; the Plan PR starts with `## The move of your tests` |

## Not shown in the demo
- How each Check is sorted and checked: Task 41.1.
- What happens after the Move PR is opened: Task 41.3.
