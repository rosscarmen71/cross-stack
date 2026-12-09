# Spec: The `checks` entry

## Behaviors

- **Given** a plan, **when** `/cross-execute` reaches step 2, **then** `/cross-verification` writes only the plan's own `final verification` items that no Task covers, and `baseline.md` lists only those Checks and the ones the project already had.
- **Given** the sample plan 7, **when** step 3.1 writes the queue, **then** it is exactly slide 4 of `demos/01-one-run-task-by-task.slides.html`.
- **Given** `C2` waits for `V1`, **when** `V1` is `done`, **then** `C2` starts, the Handler makes `cross/plan-7-task-2` from the Plan Branch tip, which holds 7.1's work, and commits 7.2's Checks there first.
- **Given** a `checks` entry has finished, **when** the Execution Agent starts its Task, **then** `verdicts/checks-<task id>.md` exists with its `Commit:` line, and `verification-layer-paths.txt` already lists every path the entry returned.
- **Given** a builder starts a Task whose branch exists, **when** it reaches `handle-task.md` step 2.2, **then** it works in that worktree and makes no new branch.
- **Given** two parallel Tasks added Checks to the same Coverage Map, **when** the second takes in the Plan Branch and git reports a conflict only in layer files, **then** a Verification Handler resolves it keeping every row, history in date order, and the builder never opens the file.
- **Given** a conflict in a layer file and in product code, **when** it is taken in, **then** the Handler resolves the layer part and the builder the rest, in that order.
- **Given** a `checks` entry's Handler stops, **when** it reports, **then** the entry is `needs-human` with a record, its Task and everything that waits for it stay `pending`, and the rest of the run goes on.
- **Given** a run of selected Tasks where 7.1 is already `done`, **when** the queue is written, **then** 7.1 gets no `checks` entry.

## Baseline examples

| Check | `baseline.md` (commit A) | `checks-7.1.md` (B) | `V1` verdict (C) | `checks-7.2.md` (D) | Baseline used when verifying E (A, B, C, D are ancestors) |
|---|---|---|---|---|---|
| plan item 1 | fail | | fail | | fail (C) |
| 7.1 Check | | fail | pass | | pass (C) |
| 7.2 Check | | | | fail | fail (D) |
| old Check | pass | | pass | | pass (C) |

A result on a commit that is not an ancestor, such as `checks-7.3.md` on a branch not merged yet, is never used.
