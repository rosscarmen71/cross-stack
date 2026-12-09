# Spec: builds and judges read the one set

## Behaviors

- **Given** a one-set project, **when** `/cross-execute` sets up a plan, **then** `verification-layer-paths.txt` lists `coverage/`, every Area folder and every Check file `List all` reports outside them, and a `command:` line for each Task from `check-coverage-maps --task`.
- **Given** a builder in a one-set project, **when** it reads or edits a file in `coverage/` or an Area folder, **then** the hook blocks it.
- **Given** a one-set project, **when** the judge looks for a Task's Target Checks, **then** it uses `check-coverage-maps --task` and the Layer File's `Run all`.
- **Given** an old per-plan project, **when** any of the above happens, **then** it behaves exactly as today.
- Paths 8 to 12 of `demos/01-what-happens-to-a-check.html`, word for word.
- **Given** a plan dropped with only some Tasks in main, **when** the user answers, **then** the Checks of the Tasks not in main are deleted on its branch and never reach main.

## Examples

| Practice run 3 | Ends with |
|---|---|
| Plan dropped after Task 1 is in main, user keeps | each of its Checks has a `kept after drop` row |
| `cross-mode · <date>` Check in the layer | untouched, still listed |
| Second plan finishes with a run-only guard | guard deleted, `last result: passed` row |
| Checker | passes |
