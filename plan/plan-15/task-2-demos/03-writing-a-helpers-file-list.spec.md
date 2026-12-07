# Spec: What may go on a Helper's file list? (the hook on file lists)

## Behaviors
- **Given** a cross-helper-chef that has created the worktree cross-plan-15-task-1-h1-h1 for its own Helper, **when** it writes that worktree's file list, naming only files on its own list that no other Helper has, **then** the call is allowed, and any later change to that list is refused.
- **Given** an agent whose own file list does not name README.md, **when** it writes a Helper's file list that names README.md, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): README.md is not on your own file list, so you cannot give it to a Helper."
- **Given** an agent whose Helper in cross-plan-15-task-1-h2 has src/ui/a.ts, **when** it writes a second Helper's file list that names src/ui, **then** the call is refused with "Refused by the cross-execute guard (ADR 0005): src/ui is already on the file list of cross-plan-15-task-1-h2. No two Helpers get the same file."

## Rules
- A refused call exits with code 2 and the text on stderr.
- A Helper's worktree folder is `<its starter's worktree folder>-h<n>`, and its file list is `plan/plan-<id>/file-scopes/<that folder>.txt` in the project root.
- A Helper's file list is written once, with the Write tool, after its worktree exists. It holds plain file and folder paths, with no wildcards.
- The paths on it come from the starter's own file list, and none overlaps the list of another Helper of that starter whose worktree still exists.

## Examples
| Input | Expected output |
|-------|-----------------|
| A Helper edits its own file list to add a file | exit 2, "a Helper's file list is written once, with Write. For other files, start another Helper with its own list." |
| A Helper's file list with `src/ui/*` | exit 2, "src/ui/* is not a plain path inside the worktree. A Helper's file list names files and folders, with no wildcards." |
| A file list for a worktree that does not exist | exit 2, "create the Helper's worktree cross-plan-15-task-1-h7 first, then write its file list." |
| A sub-chef writes `file-scopes/cross-plan-15-task-1.txt`, its own list | exit 2, "you write file lists only for your own Helpers, named <your worktree folder>-h<n>.txt." |

## Not shown in the demo
- These paths were part of demo 02. They have their own tree because a tree holds at most 12 outcomes.
- File lists written through the shell. They are checked on a best-effort basis only, as today.
- The projects, files and folder names are made up. The refusal texts come from a throwaway prototype of the hook that was given sample calls, not from a real run.
