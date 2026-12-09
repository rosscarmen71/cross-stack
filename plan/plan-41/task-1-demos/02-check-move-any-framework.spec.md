# Spec: check-move in any framework

What `check-move` does once this Task is built. Everything plan 33's `task-1-demos/01-check-move.spec.md` says still holds for this project; this spec adds what other projects need.

## Behaviors
- **Given** a sample move of a pytest project filed by plan (`pytest-clean`), **when** `check-move verification --before <commit> --table <table>` runs, **then** it runs the before command with the pytest runner twice in a throwaway worktree of `<commit>`, runs the Layer File's `Run all` once, reads the three Run Records, prints `✓ <n> old Checks: <n> moved, <n> sorted in, <n> moved not run, <n> repaired, <n> last result, <n> removed, <n> real bugs, <n> unclear, <n> expected red, 0 missing · every Check that passed still passes` and exits 0.
- **Given** the same for a node:test project (`node-clean`), **when** it runs, **then** it prints the same line for that project and exits 0.
- **Given** a pytest or node:test sample with one old Check dropped, renamed or weakened (`pytest-dropped`, `node-renamed`, `node-weakened`), **when** it runs, **then** it prints the same `✗` line plan 33's spec gives for that problem and exits 1.
- **Given** a node:test sample where a moved file changes a line that is neither an import line nor a moved path (`node-edited-body`), with no `repaired` row, **when** it runs, **then** it prints `✗ <file>: line <n> changed, and it is not a repair.` and exits 1.
- **Given** a node:test sample where a moved file's `import { check } from "../helpers/check.js";` becomes `"../helpers/plan_1/check.js"` and a path string `tests/plan-1/task-3` becomes `tests/cli` (`node-paths`), **when** it runs, **then** neither line is reported.
- **Given** a sample whose old Check is Expected Red before and still red after (`node-expected-red`), **when** it runs, **then** it is counted as expected red and nothing is reported. If the sorting table calls it Expected Red but the plan's baseline lists it as `existing` or `guard`, it prints `✗ "<check>" is called Expected Red, but its plan's baseline says it is not new.` and exits 1.
- **Given** a sample with a "moved, not run" row whose before result was `pass` (`pytest-not-run-lie`), **when** it runs, **then** it prints `✗ "<check>" ran before the move and is listed as moved, not run.` and exits 1.
- **Given** a sample whose Layer File has no `Run all` that writes a Run Record (`no-runner`), **when** it runs, **then** it prints `✗ The Layer File's Run all writes no Run Record.` and exits 2 without running anything else.
- **Given** this project's plan 33 sample moves, **when** they run again after this Task, **then** each gives the same exit code and the same `✗` lines as before.

## Rules
- `check-move` reads results only from Run Records (format of plan 39's `templates/run-record.md`). It never parses a framework's own output.
- The before command is the old whole-layer command, read from the sorting table's header line `Old run: <command>`, with the runner attached as the table's `Runner: <runner file>` line says. The runner file is copied into the throwaway worktree, never committed.
- "Passed twice" means `pass` in both before records. `untrusted` counts as passed once.
- The diff rule is the one in demo 03's spec: import lines of the file's language, and lines where swapping every moved path for its new one in the old line gives the new line exactly. Moved paths come from the sorting table's `old file` and `new file` columns, plus moved folders (plan folder, helpers, fixtures, Evidence).
- Standard library only. It writes nothing in the project, and removes its throwaway worktree even when it fails.
- The pytest runner is a plugin loaded with `-p`, needs only pytest, and never changes how a Check runs. The node:test runner is a reporter loaded with `--test-reporter`, needs nothing outside Node 20+, and never changes how a Check runs. Both write the Run Record format exactly, and both support `--twice` (pytest: reverse collection order; node:test: files in reverse order).

## Examples
| Sample move | Exit | Output |
|---|---|---|
| `pytest-clean` | 0 | `✓ 10 old Checks: 7 moved, 0 sorted in, 1 moved not run, 1 repaired, 0 last result, 1 removed, 0 real bugs, 0 unclear, 0 expected red, 0 missing · …` |
| `node-clean` | 0 | `✓ 9 old Checks: 4 moved, 3 sorted in, 0 moved not run, 0 repaired, 0 last result, 0 removed, 0 real bugs, 0 unclear, 2 expected red, 0 missing · …` |
| `pytest-dropped` | 1 | `✗ "verification/plan-1/test_task1_hub.py::test_a" has no new place and no removed row.` |
| `node-weakened` | 1 | `✗ "T1-B2 done filter" passed before the move and does not pass now.` |
| `node-edited-body` | 1 | `✗ tests/todos/plan-1-task-1-filter.test.js: line 14 changed, and it is not a repair.` |
| `no-runner` | 2 | `✗ The Layer File's Run all writes no Run Record.` |

## Not shown in the demo
n/a. This spec is the demo.
