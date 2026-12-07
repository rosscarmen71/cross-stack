# Spec: /cross-critique · 1. Choosing the scope

## Behaviors
- **Given** the branch has changes compared with `main` or uncommitted work, **when** you run `/cross-critique` with no scope, **then** it attacks the whole codebase, focused on those changes and the code they touch.
- **Given** there are no changes compared with `main` and no uncommitted work, **when** you run `/cross-critique` with no scope, **then** it attacks the whole codebase with equal weight and says there was nothing new to focus on.
- **Given** a path that exists, **when** you run `/cross-critique <path>`, **then** it attacks only that file or folder.
- **Given** a path that does not exist, **when** you run `/cross-critique <path>`, **then** it stops before attacking and says the path was not found.
- **Given** plan N has been executed, **when** you run `/cross-critique plan N`, **then** it attacks the whole codebase, focused on what plan N built.
- **Given** plan N has not been executed, **when** you run `/cross-critique plan N`, **then** it stops before attacking and says plan N has built nothing yet.
- **Given** any project, **when** you ask for the whole codebase, **then** it attacks every part with equal weight, split into slices, and attacks every slice.

## Rules
- Exactly one scope mode is chosen per run, before any attack starts.
- "Just built" means the branch's changes compared with `main` plus uncommitted work, or what a named, executed plan built.
- A scope that cannot be resolved stops the run with a one-line reason; nothing is attacked and nothing changes.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-critique` on a branch with 3 changed files | Whole codebase, focused on the 3 files and the code that calls them |
| `/cross-critique skills/cross-plan/tools` | Only `serve-plan.py` and `plan-view.html` |
| `/cross-critique skills/nope` | Stops: "path not found" |
| `/cross-critique plan 7` | Whole codebase, focused on the files plan 7 changed |

## Not shown in the demo
- How the code that the focused changes touch is found.
- What happens when the words typed are unclear: the skill asks which scope was meant.
