# Spec: When a build moves a project's Checks

What `01-when-a-project-moves.html` shows: what `/cross-execute` does about a project's Checks when a plan is built or continued, before any Task. One behavior per path, copied word for word from the tree.

## Behaviors
- **Given** a project whose main has Checks filed by plan and no Layer File, such as Evonics_Gym, **when** the user starts building a new plan there, **then** before any Task a Verification Handler moves the whole project on a branch `cross/move-checks` made from the latest main, the Move PR is opened, the Plan Branch starts from the move, the plan's own Checks are written in the one set, and every PR of the plan says "Merge the move first" until the user merges the Move PR.
- **Given** a project whose main is filed by plan and a half-built plan whose branch holds its own per-plan Checks, **when** the user continues that plan, **then** the whole project moves in the Move PR first, the Plan Branch is put on top of the move, and the plan's own Checks are moved there in a commit of their own before any other work.
- **Given** a project whose main has both a Layer File and a per-plan map, **when** a build starts, **then** it stops before any work and tells the user the project is half moved, as plan 32 says, and nothing is moved.
- **Given** a project whose main uses the one set and a plan whose branch still holds its own per-plan Checks, **when** the user continues that plan, **then** those Checks are moved on its Plan Branch in a commit of their own, as plan 33's One late plan section says, and no Move PR is opened.
- **Given** a project whose main uses the one set, **when** a plan with no per-plan Checks is built, **then** nothing moves and the build works in the one set.
- **Given** a project whose main has no Checks the stack wrote and a half-built plan whose branch holds per-plan Checks, such as cross-skills-trial's plan 1, **when** the user continues it, **then** before anything else its Checks are moved on its Plan Branch in a commit of their own, with a new Layer File and the ordinary tests the old run collected sorted in, no Move PR is opened, and the Plan PR lists the move first.
- **Given** a project with no Checks the stack wrote, **when** a plan is built there, **then** nothing moves and `/cross-verification` builds the one set from scratch.

## Rules
- **Filed by plan** means a verification home holds a `plan-<n>-coverage.md` and no `coverage/layer.md` (plan 32's layout test). The verification home is the folder that holds the per-plan map, wherever it is: `verification/` in Evonics_Gym, `tests/` in cross-skills-trial, `test/` here.
- **What main holds** is read from the latest main on GitHub (`origin/<default branch>` after `git fetch`), never from the user's folder, which may be on another branch or have uncommitted changes (plan 38).
- **What the plan's branch holds** is read from its Plan Branch on GitHub, or the local one when it was never pushed.
- The check runs at the start of every `/cross-execute` run on a plan, and when a paused or half-built plan is continued, before step 2 (Update The Verification Layer) and before any Task.
- The move of the whole project is done by a fresh Verification Handler (`cross-verification-chef`) following `move.md`'s **The whole project** section, on a branch `cross/move-checks` from the latest main. It opens the Move PR only after `check-move` passed and the fresh agent's comparison is settled.
- The Plan Branch of the plan being built starts from the move's last commit, not from main, while the Move PR is open (Task Branches and stacked PRs follow plan 38).
- The plan's own Checks are written in the one set, by the Verification Handler that writes them anyway (plan 35), using the sorting table to read any old path its plan names as the new one. No plan file is edited by the build.
- A plan's own per-plan Checks on its branch (half-built plan) move as `move.md`'s **One late plan** section says, in a commit `chore(plan-<id>): move plan <id>'s Checks into one set` of their own, before any other work of the continued run.
- With no Move PR (main had no Checks the stack wrote), the Plan PR's first part after plan 36's first lines is the move: what moved where, the outcomes and the numbers, in the order of the Move PR.
- The Move PR goes into main, so only the user merges it, in Hands-on and in Hands-off (ADR 0039, plan 38's guard).
- A project is moved at most once: once main has a Layer File, later builds take the "a Layer File" branch.

## Examples
| Project and moment | Path | What happens |
|---|---|---|
| Evonics_Gym, the user builds plan 5 (main: `verification/plan-1-coverage.md`, no Layer File) | per-plan maps → new | Move PR from `cross/move-checks`, plan 5 built on top in the one set |
| Evonics_Gym, a plan 6 started after the Move PR is merged | a Layer File → no | Nothing moves |
| cross-skills-trial, the user continues plan 1 (main: no map; `cross/plan-1`: `tests/plan-1-coverage.md`) | no Checks → yes | First commit on `cross/plan-1` moves its Checks, no Move PR |
| cross-skills-trial, a new plan 2 while plan 1 is still unfinished | no Checks → no | Plan 2 builds the one set from scratch; plan 1 moves when it is continued (a Layer File → yes once plan 2 is in main, else no Checks → yes) |
| A project where someone copied a per-plan map into a one-set main | both kinds | Stops, half moved |

## Not shown in the demo
- How each old Check is sorted: `task-1-demos/01-which-outcome.html`.
- What happens while the Move PR waits: `02-while-the-move-pr-waits.html`.
- The branch names of the Task Branches and PRs on top, which plan 38 sets.
- A project with several half-built plans: each moves when it is continued, one late plan at a time.
