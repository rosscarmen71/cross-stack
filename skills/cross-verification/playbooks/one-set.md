## Verification Layer In The One Set

Extend and adjust a one-set project's Verification Layer, the one set of Checks that describes how the project works today, to cover the given plan and/or Tasks. A project uses the one set when its verification home has `coverage/layer.md`, the **Layer File**.

**You own the design, plan, implementation, review and verification.** Your scope is restricted to altering the Verification Layer. Follow `principle-never-weaken-a-check` on every decision about an existing Check.

The layer:
* `<verification home>/coverage/layer.md`: the Layer File, in the shape of `../templates/layer.md`.
* `<verification home>/coverage/<area>.md`: one Coverage Map per Area, in the shape of `../templates/coverage-map.md`, and `whole-app.md` for Checks across Areas.
* `<verification home>/<area>/`: the Checks `/cross-verification` writes. The project's ordinary tests stay where they are and are listed in the map of the Area they test.
* `<evidence folder>/<area>/<check>/`: the Evidence of each Check.
* the runner that `Run all` starts, which leaves `<evidence folder>/run-record.json` after every run, in the shape of `../templates/run-record.md`.

Every change to a map adds one row at the bottom of its `History`, and no history row is ever edited, moved or removed. A row's `What happened` is one of `added`, `reused`, `changed`, `repaired`, `removed`, `sorted in`, `moved in` (only for the plans that move old Checks in), `kept after drop` or `last result`. Its `By` is the label of who did it. A label is `plan <id>` or `plan <id> · <task id>` for a plan's Check, `by hand` for a test someone added, `<skill> · <date>` for a Check a skill made without a plan (with the PR link in `Why` when there is one), and `run-only · plan <id>` for a Check that only matters while that plan is built. A Check with several labels lists them separated by `; `. A label you find is kept as it is.

### 1. Read The Layer

GOALS:
* Know the Areas, what each Check requires today, how they run, and whether the maps match the real Checks.

STEPS:
1. Read the Layer File and every Coverage Map.
2. Run `<path to cross-verification>/tools/check-coverage-maps <verification home>`. Keep its problems: step 2 sorts the tests no map lists, and any other problem is fixed under the rules above or returned in step 5.
3. Run the Layer File's `Run all` once and record which Checks pass. This is the baseline for the red-first check in step 6 of the skill.
4. If a visual Check will need a verify skill and the Layer File names none, follow `./from-scratch.md` step 2.
5. If `Run all` starts no runner that writes a Run Record, add one and point `Run all` at it (`../SKILL.md` step 1.7).

### 2. Sort Tests No Map Lists

GOALS:
* Every test in the layer is in exactly one map.

STEPS:
1. For every Check that `List all` prints and no map lists, add a row to the map of the Area whose Checks it tests most closely, or `whole-app`, with the label `by hand`, and a `sorted in` history row. Never change the test itself. Skip every test in the Builder Tests place (`../SKILL.md` step 1.6): a Builder Test is never sorted in as `by hand`. If `List all` prints one, narrow `List all` so that it never prints a Builder Test.

### 3. List Every Check

GOALS:
* The full list of Checks the plan needs, before looking at what already exists.

STEPS:
1. Build the list exactly as in `./from-scratch.md` step 3, with each Check's Area.

### 4. Match Against The Maps

GOALS:
* No Check is duplicated, an old Check changes only where the plan's What Changes From Before says so, and every change leaves a history row.

STEPS:
Read the plan's What Changes From Before. For each Check on the list, and for each existing Check that touches behavior the plan changes:
1. **Asks for something new.** No Check proves it. Mark the entry `add`: a new Check in its Area's folder, its row labelled `plan <id> · <task id>`, and an `added` history row.
2. **Asks for what a Check already proves.** Confirm it by reading the Check's assertions, not its name. Write no new Check: add the plan's label to the existing row, and a `reused` history row.
3. **Changes it, and a line of What Changes From Before says so.** Mark it `change`: edit the Check in place to demand the new behavior, which makes it fail now, and add a `changed` history row naming the plan and the line. Never copy it into a new file.
   The user's answer `re-anchor` to an Overtaken Check question stands in for that line: edit the Check to demand today's approved state, at least as strictly as it demanded the old one. Its Check Review must say ok, and a planted break of today's state must turn it red. The `changed` row's `Why` begins `by answer <record>`, then names the plan and the commit that overtook it.
4. **No longer needs it, and a line of What Changes From Before says so.** Mark it `remove`: delete the Check, its file or test, and its row, and add a `removed` history row with the plan and the reason. Every old history row stays. The user's answer `remove` to an Overtaken Check question stands in for that line, with `Why` as `by answer <record>` and the plan and commit that overtook it.
5. **Would change it or make it wrong, with no line of What Changes From Before.** Leave the Check as it is and put it on the list as a **Missed Impact**, with what the plan would change, for the user to decide. A `final verification` item alone is not enough. Go on with every other Check.
6. **Broken, but still demands the same thing.** Repair it without asking, so that it demands exactly what it did, and add a `repaired` history row.
7. Never change or delete a Check only because it fails, is slow or is inconvenient.
8. **No Check proves it.** An `uncovered` item gets a row in its Area's `## Not tested` table. When the list names a new Area or changes what one uses, update the Layer File's `## Areas` table to match.
9. Every Check marked `add`, `change` or `repair` gets `Catches:` and `Misses:` as the first two lines of its description (`../SKILL.md` step 5.4).

### 5. Return

Return the **Check list**: every entry marked `add`, `guard`, `reuse`, `change`, `repair`, `remove` or `sort in`, each with its `final verification` item or What Changes From Before line, Area, label, kind and Evidence location, plus any `uncovered` items, every Missed Impact, and any checker problem still open.

### When A Plan Finishes

Read by `/cross-execute` as it wraps up a plan, on the Plan Branch, before the plan's final PR into main, so run-only Checks never reach main.

1. Run each Check labelled `run-only · plan <id>` one last time.
2. Delete each one, its file or test, and its row, and add a `last result` history row to its Area's map, by `run-only · plan <id>`, with the result (`passed` or `failed: <why>`) in `Why`.
3. Run `check-coverage-maps <verification home>` and commit.

### When A Plan Is Dropped

Read by `/cross-execute` when the user discards a plan that has Tasks in main. The user has chosen to keep or take out the work that is in main.

1. **Tasks not in main.** Their Checks are deleted on the plan's branch, with their rows, and never reach main.
2. **Keep.** Each Check of the plan's Tasks in main stays with its labels and gets a `kept after drop` history row.
3. **Take out.** Each Check of that work is deleted, with its row, and gets a `removed` history row with the plan and the reason, in the same change that takes the work out.
4. Run `check-coverage-maps <verification home>` and commit.

A paused plan changes nothing: no Check is removed, nothing is asked, and no history row is added.
