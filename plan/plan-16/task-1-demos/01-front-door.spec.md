# Spec: The front door of /cross-critique

## Behaviors
- **Given** any mix of the words `whole`, `plan N`, a path and `fix`, **when** the user types them in any order, **then** the skill resolves the same scope and mode.
- **Given** a resolved scope, **when** the run starts, **then** the chat shows the scope, the mode (`report only` or `fix`) and the playbook before anything is attacked.
- **Given** words that match no known form, or more than one scope, **when** the command runs, **then** the skill asks which code is meant and attacks nothing until it is answered.
- **Given** a project without git, **when** the command runs, **then** the run stops, says why, and changes nothing.
- **Given** a path that does not exist, **when** the command runs, **then** the run stops with "Path not found" and changes nothing.
- **Given** a plan that has not been executed, **when** it is named, **then** the run stops and says it has built nothing yet.
- **Given** no scope and no new changes, **when** the command runs, **then** the whole codebase is the scope, with equal weight, and the chat says there was nothing new to focus on.

## Rules
- Every path of `plan/plan-16/demos/02-scope-tree.html` holds.
- Only the user can start the skill (`disable-model-invocation: true`).
- The only playbook is code review, so the skill never asks which playbook to use. It finds playbooks by looking in its `playbooks/` folder, so adding one needs no change to `SKILL.md`.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-critique plan 7 fix` | Whole codebase, focused on what plan 7 built; fix mode |
| `/cross-critique fix plan 7` | The same |
| `/cross-critique skills/cross-plan/tools` | Only that folder; report only |
| `/cross-critique skills/nope` | Stopped: path not found |
| `/cross-critique the hook stuff` | Asks which code is meant |

## Not shown in the demo
- The example project is made up: four files, with plan 7 done and plan 16 not.
- How the files a plan built are found.
