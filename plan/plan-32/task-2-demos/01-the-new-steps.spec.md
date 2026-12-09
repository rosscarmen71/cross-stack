# Spec: the new steps of /cross-verification

## Behaviors

- **Given** a verification home with `coverage/layer.md`, **when** `/cross-verification` runs, **then** it uses `playbooks/one-set.md`.
- **Given** `plan-<id>-coverage.md` files and no Layer File, **when** it runs, **then** it uses `playbooks/from-existing.md` and writes nothing of the one set.
- **Given** both, **when** it runs, **then** it stops before writing, names the files, and tells the user the project is half moved.
- **Given** no verification at all, **when** it runs, **then** `from-scratch.md` writes the Layer File, one map per Area and Checks in Area folders.
- Paths 1 to 7 of `demos/01-what-happens-to-a-check.html`, word for word.
- **Given** a project that already has tests, **when** from scratch builds its first one-set layer, **then** each existing test is listed in its Area as `by hand` with a `sorted in` row, unchanged, and the checker passes.

## Rules

- Every change to a map adds a history row, and no row is edited.
- The whole-layer run ends with `check-coverage-maps`. A failing checker is a failing layer.

## Examples

| Practice run | Ends with |
|---|---|
| 1, first plan on a tiny new project | `layer.md`, 2 Area maps, every Check `added` |
| 1, second plan | 1 `reused`, 1 `changed`, 1 `removed`, 1 `sorted in`, a run-only guard labelled, checker passes |
| 2, old per-plan project | only `test/plan_<n>/` and `plan-<n>-coverage.md` changed, no `coverage/` |
