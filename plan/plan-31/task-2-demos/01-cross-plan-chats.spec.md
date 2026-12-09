# Spec: /cross-plan reads the other unfinished plans

## Behaviors
- Every behavior of `plan/plan-31/demos/02-writing-a-plan.spec.md`.
- **Given** a plan that was set to `discarded` by hand and an unfinished plan that needs it, **when** /cross-plan starts, **then** before anything else it asks the three questions about that plan, with "change it to work without it" recommended.
- **Given** the user drops the plan being written, **when** another unfinished plan needs it, **then** the same three questions are asked about that plan.

## Rules
- The new lines sit at step 0 (after the Plan View opens), at step 2 (after the delta is recorded), and in step 6.5 where the user refuses the plan. Every other line of `skills/cross-plan/SKILL.md` stays word for word, and no step heading changes.
- Each new line points to `plans-that-wait.md` or runs `tools/plan-waits`, and copies none of their rules.

## Examples
| Input | Expected output |
|-------|-----------------|
| The 7 situations on the demo page | The "After this plan" side |

## Not shown in the demo
- The exact wording, which the agent writes in plain words each time.
- The Plan View showing the changed lines of a corrected plan.
