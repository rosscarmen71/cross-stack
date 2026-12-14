# Spec: The judges' Break Collection

## Behaviors
- **Given** the collection, **when** a Check lists it, **then** each of the five jobs has at least one break, and every rule of its judge-file section is reached.
- **Given** `task/01-board-step-bug`, **when** it is put back, **then** a throwaway Evonics_Gym worktree at 189a3c89's parent state with fix 06428558 reverted, and `check_board_step` exists there.
- **Given** `coverage/02-skip-fooled-guard`, **when** it is put back, **then** the planted `break.patch` applies on bb703f7e and the guard passes a skipped test.

## Rules
- Every rule of plan 59's `how` that applies to this Task holds.

## Examples
| Input | Expected output |
|-------|-----------------|
| put back any break | the user's Evonics_Gym `git status` unchanged |
| a break whose `expect` Check doesn't exist at its base | the Check fails, naming the break |

## Not shown in the demo
- n/a
