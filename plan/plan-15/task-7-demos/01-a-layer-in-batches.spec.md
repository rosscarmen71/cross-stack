# Spec: A layer in batches

## Behaviors
- **Given** parallel-safe batches that meet the split rule, **when** `/cross-verification` reaches step 5, **then** it writes and commits the shared batches itself, then starts one Helper per batch or group of batches, each with its own worktree, branch and file list.
- **Given** too few parallel-safe batches, **when** step 5 starts, **then** one agent writes every Check and starts no Helper.
- **Given** two batches whose Checks share a port, a database or an output file, **when** batches are marked, **then** they are sequential and never run in two Helpers at once.
- **Given** a Helper, **when** it has written a Check, **then** it runs only that Check in its own worktree, confirms that it fails because the behavior is missing, and returns the Coverage Map row and the failure message.
- **Given** a guard Check in a Helper's batch, **when** the Helper proves it, **then** it passes now and fails in a scratch copy where the item is broken.
- **Given** all Helpers have returned, **when** their work is folded in, **then** the starter compares each branch with its file list, removes the worktrees, writes the Coverage Map, finishes what was left undone, and runs the whole layer in its own folder.
- **Given** the skill runs in the main session, **when** it makes worktrees, **then** they start from a snapshot commit, and the user's branch, index and uncommitted changes stay as they were.
- **Given** a Verification Handler inside a Task, **when** it has changed a Check, **then** it starts a `cross-judge-chef`, which starts no one, and asks it only about the changed Checks and their items.
- **Given** a Check changed as `moved code` or `flaky Check`, **when** the Judge reviews it, **then** it is asked whether the Check still asserts exactly what it did, and a passing Check is not a dispute.
- **Given** no Agent tool, or a slot budget of none, **when** the Judge is due, **then** the agent ends with a Return that asks for what it needs, and never judges the layer itself.
- **Given** enough feature files to split, **when** `create-verification-skill` seeds the feature map, **then** each file is written by its own Helper, and the starter writes the README. Only the starter launches or drives the app.
- **Given** more feature files than free slots, **when** `maintain-verification-skill` starts its source wave, **then** it groups the files. With too few to split, it reads them itself.

## Rules
- Only the agent that runs `/cross-verification` writes the Coverage Map.
- No file is on two Helpers' lists.
- Only the whole-layer run after folding in counts as the red-first result.
- An import error, a missing file of the layer, a missing dependency or a busy port is never red for the right reason.
- Below a Verification Handler, Helpers are `cross-verification-helper-chef` and the Judge is `cross-judge-chef`. From the main session, Helpers are `general-purpose`.
- The final Return has the standard's four parts. Every `uncovered` item, open dispute and unfinished Check is under "Not done", with its reason.
- `maintain-verification-skill`'s readers, and anything they start, never drive the app and never edit a file.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan 5's layer: 4 independent batches after the shared one | 4 Helpers; 0 merge conflicts; the same files as commit `9ae3dbd` |
| Plan 5's Checks after folding in, before plan 5 was carried out | 172 run, 167 red, 5 pass |
| A plan with one Task and no separate plan-level batch | No Helpers |
| A worktree made before the shared batch is committed | `ImportError: cannot import name 'SCOPE_FILES'`: the wrong reason |
| Main session, with staged, unstaged and untracked changes | The same `git status` before and after the snapshot commit |
| A feature map with 4 features | 4 Helpers and a README by the starter |
| `maintain-verification-skill`, 12 feature files, 10 free slots | 5 readers with 2 or 3 files each |
| `maintain-verification-skill`, 2 feature files | No readers |

## Not shown in the demo
- Real Helpers. The batches were replayed with git and the finished files of commit `9ae3dbd`, so the demo shows that the split and the red-first proof work, not how well agents write the Checks.
- A run of this repo's whole layer after folding in. Slide 4 shows plan 5's Checks only.
- The "busy port" line comes from a small script that opens one port twice, not from plan 5's Checks.
- The snapshot commit. It was tried in a throwaway repository with changed and untracked files.
- The edits to steps 4, 6 and 7 and to `from-scratch.md`. They are in `How` of `plan/plan-15/task-7.md`.
- The text after plans 8, 9 and 17. The slides show today's text.
