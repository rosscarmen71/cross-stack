# Spec: One big Task, split and merged

## Behaviors
- **Given** a Task whose Actionable Items form 3 or more independent pieces with separate files, **when** `task-decompose.md` runs, **then** it marks them as one split, gives each piece its own file list and places at most one verification point, after the split.
- **Given** items that build on each other, **when** pieces are formed, **then** they are in the same piece.
- **Given** two pieces that edit the same file, **when** the split is marked, **then** the sub-chef keeps both and splits the others only if 3 or more remain.
- **Given** a Task with fewer pieces than the split rule needs, **when** it is carried out, **then** the sub-chef does it alone and starts no Helper.
- **Given** a split, **when** the sub-chef starts a Helper, **then** the Helper's branch `<starter's branch>-h<k>`, its worktree and its `file-scopes/<worktree>.txt` already exist.
- **Given** more pieces than free slots, **when** the split starts, **then** the sub-chef starts as many Helpers as it has free slots, does the other pieces itself, and waits for no slot.
- **Given** a running Helper, **when** it edits a file in its worktree that is not on its list, **then** the hook refuses, and the Helper reports the file under "Not done" instead of looking for a way around it.
- **Given** a running Helper, **when** another Helper edits a file in its worktree, **then** the hook refuses, also for a file that is on that worktree's list.
- **Given** all Helpers have returned, **when** the sub-chef folds in their work, **then** for each one it checks the changed files against the list, commits leftovers on the list, merges the branch, removes the worktree, deletes the branch and deletes the list, in that order.
- **Given** a Helper that is `partly done`, `blocked` or crashed, **when** its work is folded in, **then** its commits are merged too, and the sub-chef does what is left of the piece.
- **Given** something a Helper left undone, **when** its file is in the Task's file scope, **then** the sub-chef does it after the merge.
- **Given** something a Helper left undone in a file outside the Task's file scope, **when** no line of the Sub-plan asks for it, **then** the sub-chef's Return lists it under "Not done" with the reason and who reported it.
- **Given** the same, **when** a line of the Sub-plan does ask for it, **then** the sub-chef reports `needs-human`.
- **Given** a verification point, **when** the Judge starts, **then** no Helper is running and no Helper branch, worktree or file list is left.
- **Given** an item that changes the Verification Layer, **when** the sub-chef starts a Verification Handler, **then** it gives it a budget of at least 1, and the Handler starts its own Judge at Nesting Depth 4.
- **Given** a choice that depends on a fact from outside the repo, **when** the sub-chef reaches it, **then** it commits and Returns `blocked` with the question, the options and the items still to do, and starts no Research Agent.
- **Given** a fresh sub-chef started with the findings, **when** it continues the Task, **then** it works on the same branch and in the same worktree.
- **Given** a Fix Attempt, **when** it starts, **then** the sub-chef may start one fresh sub-chef for it. It starts a sub-chef for nothing else.
- **Given** a sub-chef with no Agent tool, **when** it reaches a verification point, **then** it commits, stops, and asks for a fresh Judge in its Return.

## Rules
- No file is on the lists of two running Helpers, and every file on a Helper's list is on its starter's list.
- The sub-chef edits no file a Helper has until that Helper's worktree is removed. The hook refuses it.
- A Helper's worktree folder is `<starter's folder>-h<n>`, and a number is never used twice in a run. Its file list is written once.
- A Helper's branch starts from its starter's branch, is merged only into that branch, and is never pushed.
- Only one Judge or Verification Handler runs at a time under one sub-chef, and never beside another agent of that sub-chef.
- The Judge's Brief holds facts and paths only, and its fifth part is always "none".
- Judges, Verification Handlers and their Helpers have neutral names, such as `T1.judge-1.checks-1`, that never say what a Check tests.
- A sub-chef or Helper never reads another agent's status file. The hook refuses it.
- `.git/info/exclude` of the project holds `.cross-worktrees/` and `plan/*/agents-live/`.
- Every Brief has five labelled parts and every Return has the four parts.

## Examples
| Input | Expected output |
|-------|-----------------|
| Task 21.1: 8 files in `api/`, `ui/` and `docs/`, 3 slots | 3 Helpers with 3, 3 and 2 files |
| The same Task, 2 slots | 2 Helpers; the sub-chef does the third piece |
| 1 line in 1 file | No Helper |
| 5 items, 2 of them in `config.json`, 3 with their own files | 3 Helpers; the sub-chef does both `config.json` items |
| Helper 2 needs `api/export.py`, on Helper 1's list | The sub-chef makes the change after the merge |
| Helper 2 needs `ui/toast.js`, outside the Task's file scope and not asked for | Listed in the sub-chef's "Not done" |
| A sub-chef with a budget of 1 needs a Verification Handler | It Returns `blocked` with the 2 slots it needs: the Handler and its Judge |
| `git branch --list '*-h*'` when the Judge starts | Nothing |

## Not shown in the demo
- The sample project, its line numbers and its Returns are made up. The git output is from a real run of the commands on a sample repo, shortened.
- The refusal text comes from today's hook for sub-chefs. 15.2 gives Helpers the same rules, and adds the refusal for a file a Helper has.
- The refusal for editing in another Helper's worktree. The exact text is 15.2's.
- How many slots a sub-chef gets (15.4), and Helpers that start Helpers.
- What plan 7's fix loop does when the Judge finds a problem.
