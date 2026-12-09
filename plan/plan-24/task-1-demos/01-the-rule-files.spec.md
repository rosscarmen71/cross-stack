# Spec: Task 24.1, the rule files

## Behaviors
- **Given** Task 24.1 is done, **when** an agent opens `skills/principle-<name>/SKILL.md` for any of the three rules, **then** it reads the text in `plan/plan-24/task-1.md`, `Other Specs`, word for word.
- **Given** a fresh agent with only one rule and one close call from `plan/plan-24/demos/03-close-calls.html`, **when** it is asked which side the case lands on, **then** it gives the side shown in that demo.

## Rules
- Each file has `disable-model-invocation: true`.
- No skill names the three rules after this Task alone.
- `docs/skill-catalogue.md` says "Eight are mine" and has one row per rule.

## Examples
| Input | Expected output |
|-------|-----------------|
| "teh" → "the" in a skill, with rule 3 | No check |
| 40 tests in 6 independent batches, with rule 2 | A helper for each |
| "Let show-plan hide finished plans", with rule 1 | Settled Work |

## Not shown in the demo
- `rules/cross-doors.md`, which exists only if plan 21 is built first.
