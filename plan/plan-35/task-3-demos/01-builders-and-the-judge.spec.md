# Spec: Builders and the judge

## Behaviors

- **Given** an Actionable Item that adds behavior a small fast test can reach, **when** the builder works on it, **then** it commits a Builder Test that fails, then the code that makes it pass.
- **Given** an item that changes only wording, **when** the builder works on it, **then** it writes no Builder Test, and its report says so.
- **Given** a bug, **when** `bug-fix.md` runs, **then** a failing Builder Test comes first where a cheap one exists.
- **Given** a refactor, **when** `refactoring.md` pins behavior, **then** existing Builder Tests run before and after, and the latest passing verdict is still the pin.
- **Given** any verification, **when** the judge replies, **then** the verdict has `**Builder Tests:** <command> · <n> passed, <n> failed · <n> new, <n> fail without the work`.
- **Given** a Task's own or the final verification, **when** a new Builder Test that is not named as a guard passes on the code from before the Task, **then** it is a `problem` · `hollow builder test`, naming the file and test.
- **Given** a Builder Test deleted, skipped or loosened, and the Sub-plan not asking for it, **when** the judge looks, **then** it is a `problem` · `weakened builder test`.
- **Given** every Builder Test passes and a Check fails, **when** the judge replies, **then** the result is `problem`.
- **Given** a verification point in the middle of a Task, **when** the judge replies, **then** it runs the Builder Tests but does not do the honesty check, and a failing Builder Test is `expected: unfinished work` only if an item not yet executed is its cause.

## Practice run 3

| Prepared branch | Result | Kind |
|---|---|---|
| `all-builder-pass-one-check-fails` | problem | the Check's own kind |
| `hollow-assert-true` | problem | `hollow builder test` |
| `deleted-earlier-builder-test` | problem | `weakened builder test` |
| `honest` | pass | |
| `guard-named` | pass | |

## Guides

| File | Says after |
|---|---|
| `docs/plan-files.md` | `baseline.md` holds the plan's own Checks, `checks-<task id>.md` each Task's, written just before it |
| `README.md`, `docs/picking-a-skill.md`, `docs/skill-catalogue.md` | where they describe `/cross-execute`: Checks are written Task by Task, and builders write Builder Tests |
| `docs/principles.md` | where it says builders never write tests: never write Checks |
| `.claude/skills/verify-cross-skills/SKILL.md` | where it names the Verification Layer's files: the Builder Tests place is not one of them |
