# Spec: the checker

## Behaviors

- **Given** the `booking` sample layer, **when** `check-coverage-maps` runs, **then** it prints `✓ 3 Areas, <n> Checks, maps match` and exits 0.
- **Given** a map listing a Check that `List all` does not print, **when** it runs, **then** it prints `✗ <Area>: "<check>" is listed, but no such Check exists.` and exits 1.
- **Given** a Check `List all` prints that no map lists, **when** it runs, **then** it prints `✗ <Area or file>: <check> exists, but no map lists it.` and exits 1.
- **Given** a history row changed, reordered or deleted since the base, committed or not, **when** it runs, **then** it names the map and row, says history is only ever added to, and exits 1.
- **Given** a Check gone from a Checks table with no `removed` or `last result` row, **when** it runs, **then** it names the Check and exits 1.
- **Given** a map with a missing or extra column, **when** it runs, **then** it names the map and the column and exits 1.
- **Given** one Check listed in two maps, **when** it runs, **then** it names both maps and exits 1.
- **Given** `--plan 1` on `booking`, **when** it runs, **then** it lists each Check that ever had the label, with what became of it, and the run-only ones with their last result.
- **Given** `--task 3.2`, **when** it runs, **then** it prints one run command per line, and nothing else.
- **Given** `--check <check>`, **when** it runs, **then** it prints the Area, what it requires today, its labels and every history row.

## Rules

- Standard library only. It never writes a file, in the layer or anywhere else.
- Plain words, one `✗` line per problem, every problem listed in one run.

## Not shown in the demo

- How the base version is read: `git show <base>:<path>`. Outside git, the history rule passes and a note says so.
