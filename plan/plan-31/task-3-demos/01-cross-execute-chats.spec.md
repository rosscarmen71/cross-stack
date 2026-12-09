# Spec: /cross-execute checks the other plans before it builds

## Behaviors
- Every behavior of `plan/plan-31/demos/01-running-a-plan.spec.md`.
- **Given** queued plans whose wait is over, **when** the user uses /cross-execute for anything, **then** its first message has one line per such plan asking whether to start it, before the plan they asked for is confirmed.
- **Given** a Task finds mid-build that it needs a file in the file scope of another plan being built, **when** it reports, **then** its `needs-human` record names that plan and says the Task goes on only once that plan is done, and every other entry keeps building.
- **Given** the user drops a plan during a run, **when** an unfinished plan needs it, **then** the three questions are asked about that plan.
- **Given** `docs/workflow.md`, **when** the user reads "Coming back to a plan", **then** it has a row for a plan that needs one not in main, one that shares a file with a plan being built or paused, and one that needed a dropped plan.

## Rules
- The check runs in step 1, before the Execution Agent is started, and the Execution Agent is started only when nothing stands in the way, or for the needed plan the user chose to build first.
- Non-negotiable 8 gains three allowed changes: writing a confirmed `Depends-on Plans` list, setting `queued`, and the dated line in another plan's `road map evolution` when it gives up its turn. Nothing else in it changes.
- Every other line of `skills/cross-execute/SKILL.md` and `docs/workflow.md` stays word for word.

## Examples
| Input | Expected output |
|-------|-----------------|
| The 8 situations on the demo page | The "After this plan" side |

## Not shown in the demo
- Asking right after a merge, and starting by itself in a `Hands-off` run: Plan: Merges.
