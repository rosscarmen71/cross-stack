# Sub-plan: Sort and repair the old Checks

**plan-id:** 33  ·  **task-id:** 33.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

**depends-on:** 33.1

**After this you can:** read one table that says what happens to each of this project's Checks and why, and see the broken ones that still protect something pass again, each caught failing when what it protects is broken.
**Worth attacking:** a Check sorted as "removed" that still protects something is a Check lost in plain sight.

## Goal
Count this project's Checks again, sort every one onto a leaf of demo 01 in `plan/plan-33/sorting.md`, and repair, in place, the broken ones that still protect something.

## Why
- **Why the user wants this:** none lost or weakened, and the broken ones dealt with ([Grill: How do existing Checks move into the new set?](https://github.com/rosscarmen71/cross-stack/issues/64)).
- **Why this result:** a broken Check that still protects something is repaired, then moved. One whose subject is gone is removed with the reason. An unclear one is kept.
- **Why this approach:** repairing in place before the move keeps the move itself a pure rename that `check-move` can prove.

## Out of scope
- Moving any file (33.3). Fixing a real bug in the project.

## Permissions
- A repair changes only what is needed to reach what the Check protects again, and never what it demands.
- No real bug is fixed.

## Final State
`sorting.md` has one row per old Check, and every Check sorted "repaired" passes, with break Evidence from the fresh agent.

### Final Verification
- `plan/plan-33/task-2-demos/01-sorting-table.spec.md`: the table's shape and the rules for each leaf. Made with the spec playbook.
- The table's row count equals the old whole-layer count plus the proof-run Checks, counted that day, and every row has a leaf of demo 01 and a reason for every non-moved leaf.
- Every Check sorted "repaired" passes twice, and the fresh agent's Evidence shows it failing on a break of what it protects.
- No file outside the Road Map's file scope for 33.2 changes. (Must-have 4)
- A Check that passed one run and failed the other is sorted `repaired`, and repaired.

## Current Delta
- 67 broken Checks on 2026-12-09: 66 in `test/plan_3/` and 1 in `test/plan_2/test_task_2_plan_view.py`. Plans built before this Task may add more, anywhere in `test/plan_<n>/`. A first estimate: 34 decision tree template Checks still protect something, about 32 are about plan 3's deleted samples, and the plan page Check (KeyError `'h1'`) is either a real bug or a Check to repair.

## How
- Run the old whole layer twice in a throwaway copy, and read each failure's message.
- Restore a deleted file a repaired Check needs with `git show 4e91c8f^:<path>` into `test/fixtures/plan-<n>/restored/<path>`, and point the Check at it.
- The fresh agent gets only the table, the commit before 33.2 and the branch.

### How out of scope
- Rewriting a Check to a better shape.

## Context
- [order] Second of three Tasks. 33.3 moves what this Task sorted.

## Other Specs
- n/a
