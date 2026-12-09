# Spec: One project over three plans

What `02-one-project-over-three-plans.slides.html` summarises, in full.

## Rules

- **Layout test, in this order.** `coverage/layer.md` in the verification home → one set. `plan-<id>-coverage.md` files and no Layer File → the old playbook (`from-existing.md`), unchanged. Both → stop and tell the user the project is half moved, naming the files. Neither, and no verification at all → `from-scratch.md`, which builds the one set.
- **Coverage Map shape** (`skills/cross-verification/templates/coverage-map.md`), in this order and nothing else:
  1. `# Coverage Map: <Area name>`
  2. `**Area:** <one line: what part of the project this is>`
  3. `**Run:** \`<command that runs every Check of this Area>\``
  4. `## Checks`, a table with exactly the columns `Check`, `Requires today`, `Run`, `Evidence`, `Labels`. One row per Check. `Check` is `<path>::<test name>`, or the project's own Check id.
  5. `## History`, a table with exactly the columns `Date`, `Check`, `What happened`, `By`, `Why`. Oldest first. Rows are only added at the bottom.
- **Layer File shape** (`templates/layer.md`): `# Verification Layer`, then `**Framework:**`, `**Run all:**`, `**List all:**`, `**Verify skill:**` (a path or `none`), `**Evidence:**`. `Run all` ends with `check-coverage-maps <verification home>`. `List all` prints one Check id per line, in the same form as the `Check` column. When the framework has no such command, the handler adds a small script in the project's own framework.
- **Labels:** `plan <id>`, `plan <id> · <task id>`, `by hand`, `<skill> · <date>`, `run-only · plan <id>`, separated by `; `.
- **What happened:** `added`, `reused`, `changed`, `repaired`, `removed`, `sorted in`, `moved in`, `kept after drop`, `last result`. `moved in` is for the move plans.
- **`check-coverage-maps <home>`** exits 0 with `✓ <n> Areas, <n> Checks, maps match` only when:
  - every Coverage Map and the Layer File have the fixed shape;
  - every `Check` row names a Check that `List all` prints;
  - every Check `List all` prints is in exactly one map;
  - every Check in a `Checks` table has an `added`, `sorted in` or `moved in` history row, and no later `removed` or `last result` row;
  - the History table of each map at `--base` (default the merge-base of the current branch with the project's main branch) is, row for row, the start of its History table now. A map that is new since the base passes this rule.
  Otherwise it prints one `✗` line per problem in plain words, says how to fix a history problem, and exits 1.
- **`--plan <id>`** lists every Check that ever had that plan's label, by Area, with what became of it, plus its run-only Checks and their last results. **`--task <task id>`** prints one run command per line for the Checks labelled with that Task. **`--check <check>`** prints its Area, what it requires today, its labels and every history row.
- **Evidence** lands in `<evidence folder>/<area>/<check>/`.

## Examples

| Situation | Checker output |
|---|---|
| A listed Check that does not exist | `✗ Booking: "<check>" is listed, but no such Check exists.` |
| A test no map lists | `✗ Booking: <check> exists, but no map lists it.` |
| An old history row edited | `✗ Login: history row 3 (<date>, <check>) was changed since HEAD.` and the fix line |
| A column missing | `✗ whole-app.md: the Checks table is missing the "Labels" column.` |
| A Check deleted with no row | `✗ Booking: "<check>" was in the Checks table at HEAD and is gone, with no removed or last result row.` |

## Not shown in the demo

- The checker is Python 3 with the standard library only, like `tools/show-plan`, and never writes a file.
- `/cross-verification` runs it at the start of the one-set playbook (to find tests added by hand and drift) and again after step 6.1.
