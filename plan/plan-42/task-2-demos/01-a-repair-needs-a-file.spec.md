# Spec: A repair needs a file the plan didn't list

The behaviors are copied word for word from the `tree-data` block of the attached tree, one per root-to-leaf path.

## Behaviors
- **Given** a builder's `needs-files` report, **when** a file is a plan file or a path of the Verification Layer, **then** the Execution Agent refuses it, and a change to the layer goes through a Verification Handler as today.
- **Given** a builder's `needs-files` report, **when** the plan's `Out of scope` or `Permissions` forbid the file, **then** the Execution Agent refuses it, and the builder looks for another way, asking only at a Dead End.
- **Given** a builder's `needs-files` report, **when** the file is on the file scope of another plan being built, **then** the entry becomes `needs-human` with a record that says so, and goes on only once that plan is done.
- **Given** a builder's `needs-files` report, **when** no other entry of this plan lists the file, **then** the Execution Agent adds it under `# added for a repair: why`, adds a dated line to `road map evolution`, resumes the same builder, and the Task PR names it.
- **Given** a builder's `needs-files` report, **when** an entry of this plan that has not started lists the file, **then** the file is added now, and that entry gets this one in its `waits-for`.
- **Given** a builder's `needs-files` report, **when** a running entry of this plan lists the file, **then** this entry waits until that one is `done` or `In Review`, then gets the file, takes in that work and goes on.
- **Given** two running entries of one plan, **when** each waits for a file the other is changing, **then** the Execution Agent writes a `needs-human` record of kind `your choice` with its recommendation of which goes first.

## Rules
- The builder reports `needs-files` with each file and one line why, and stops that item. It never edits around the hook. The hook does not change.
- The Execution Agent answers in the order of the tree, which is rule 20 of `plan/plan-42/demos/01-a-build-that-solves-problems.spec.md`.
- An added file is written to `plan/plan-<id>/file-scopes/<worktree folder>.txt` under `# added for a repair: <why>`. The hook ignores `#` lines and reads the list on every call, so the new file is allowed at once. A helper worktree `<name>-h<k>` (plan 40) uses the same list.
- A dated line in `road map evolution` names the entry, the file and why. The Road Map does not change.
- The same builder is resumed with SendMessage when it gets its files. When the entry waited for another, the builder first takes in the Plan Branch, or that Task's branch when it is `In Review`, then goes on.
- Every added file appears in the Task PR's `## Choices made for you` as `Also changed <file>, which the plan didn't list, because <why>`.
- A guard entry (Task 42.4) starts with an empty file list and gets its files the same way.

## Examples
| Situation | Path |
|---|---|
| `plan/plan-7/task-3.md` | 1 |
| `test/calendar/test_week.py`, a Check | 1 |
| `src/billing.js`, and `Out of scope` says "never change billing" | 2 |
| `src/shared/date.js`, which plan 8, being built in another chat, lists | 3 |
| `src/storage.js`, which no Task of plan 7 lists | 4 |
| `src/colors.js`, which Task 7.4 lists and 7.4 has not started | 5 |
| `src/colors.js`, which Task 7.2 lists and 7.2 is running | 6 |
| 7.2 is waiting for `src/storage.js` from 7.3, and 7.3 asks for `src/colors.js` from 7.2 | 7 |

## Not shown in the demo
- Why the repair needs the file: that is the builder's one line.
- What the user's chat looks like for path 7: the `## Needs human` record of demo 01's spec.
