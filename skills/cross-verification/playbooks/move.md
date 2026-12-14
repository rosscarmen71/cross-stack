## Moving Old Checks Into The One Set

Move a project's Checks, filed by plan, into the one set (`./one-set.md`), with none lost or weakened. Use it for a whole project that is filed by plan, and for one late plan whose branch still files its Checks by plan in a project that has already moved.

**You own the design, plan, implementation, review and verification.** Your scope is the Verification Layer: Checks, their fixtures and helpers, the Coverage Maps, the sorting table and, in skills and guides, only the lines that name moved paths. Follow `principle-never-weaken-a-check` on every decision about an old Check. Never fix a real bug in the project: it stays red.

Words used here:
* **Old Checks:** every test the old whole-layer run collects at the commit before the move, plus every proof-run Check: each test of a proof-run module (a module that checks a real run, such as `test/plan_5/research_run_checks.py`, which the whole-layer run does not collect), and each other proof-run module under `<verification home>/plan_<n>/` or `plan/plan-<n>/run/`.
* **Filed by plan:** a Check in `<verification home>/plan_<n>/`, or one a per-plan map `<verification home>/plan-<n>-coverage.md` lists. Every other test is an **ordinary test**, and stays where it is.
* **The sorting table:** `plan/plan-<id>/sorting.md` of the plan that runs the move, one row per old Check, in this shape:

  | Old Check | Before | Leaf | Area | New file | Label | Reason |
  |---|---|---|---|---|---|---|
  | <the Check's id as the framework's Run Record writes it (the unittest id, `<file>::<name>`), or the proof-run module> | <pass, fail, flaky, skipped or not run> | <one of the nine leaves> | <the Area> | <its file after the move, empty when it is removed> | <its label> | <why, in plain words> |

* **The sorting table's header lines:** above the table, `Old run: <the old whole-layer command>` and `Runner: <the project's Run Record runner file, relative to the project root>`. With them, `check-move` reads results only from Run Records, in any framework (the **Another project** rules below); without them, it runs unittest itself, as before.
* **`check-move`:** `<path to cross-verification>/tools/check-move <verification home> --before <commit before the move> --table <sorting table> [--plan <n>]`. It lists the old Checks at that commit in a throwaway worktree, runs them twice there (through the runner, when the table names one) and once now (the Layer File's `Run all`), and checks that every old Check has exactly one row in the table and a matching history row in a map, that every Check that passed both runs before passes now, that a Check that passed only one run was repaired, that every `removed` and `last result` row says why, and that a moved file changed only what a move may change. It writes nothing in the project, prints the numbers and one `✗` line per problem, and exits 1 on any.

### The nine leaves

Every old Check lands on exactly one leaf. `Before` is decided by running the old whole layer twice at the commit before the move. A Check that passes one run and fails the other is **flaky**, which means broken: it is always sorted `repaired`, and never run again until it passes.

| Leaf | When | What happens to it | History row |
|---|---|---|---|
| `sorted in` | An ordinary test that no plan's folder holds, such as `test/test_doors.py`. | It stays where it is, unchanged, is listed in the map of the Area it tests, and gets a `sorted in` row. | `sorted in` |
| `last result` | A Check that only held while its plan was built, such as a run-only guard switched off because its plan is done. | It is deleted. | `last result` in the Area it guarded, by `run-only · plan <n>` (its plan, as in `./one-set.md`), with its last known result |
| `moved, not run` | A Check that cannot run during the move, such as a proof-run Check that needs a real run, or one whose Run Record says `could-not-run` because a tool, environment, network or git-ignored file is missing in the throwaway copy. | It moves unchanged. The PR lists it as "moved, not run" with what was missing, never as passed. | `moved in` |
| `moved` | A Check that passed both runs. | Its file moves into its Area folder, demanding exactly the same, with the same test name. It still passes after the move. | `moved in` |
| `expected red` | A Check of a plan not built yet: its plan's `verdicts/baseline.md` lists it as `new`, its Task is not verified, and it fails before the move because the work is not done. Decided before `real bug` and `repaired`: it is never a bug or a repair. | It moves unchanged and is counted apart. The PR lists it by plan. `check-move` never requires it to pass. | `moved in`, with Why `Expected Red, plan <n> not built yet` |
| `real bug` | A Check that fails twice the same way, whose subject still exists, where the project, not the Check, is wrong. | It moves unchanged and stays red. The bug is listed first in the PR, and is not fixed in the move. | `moved in` |
| `repaired` | A broken or flaky Check that still protects something, such as one that opens a deleted file. | It is repaired to demand exactly what it did, a fresh agent breaks what it protects in a throwaway copy and sees it fail, and it moves. | `repaired` and `moved in` |
| `removed` | A broken Check whose subject no longer exists, red only because something it was about was deleted. | It is deleted, and the Area it would have joined gets a `removed` row with the reason. The PR lists it near the top. | `removed`, with the reason |
| `unclear` | A failing Check where it is unclear whether it still protects something. | It is kept and moves unchanged. The PR lists it with the real bugs. | a `moved in` row saying "unclear" and why |

Every `removed`, `last result` and `unclear` row names the old Check, its plan and the reason in plain words.

### The whole project

GOALS:
* Every old Check is on one leaf, in one set, with its history, and `check-move` and `check-coverage-maps` both pass.
* The move reaches main in one PR that holds only the move, and merging it is the user's yes. Until then, main keeps every old Check.

STEPS:
1. **Branch.** Work on a branch of its own, made from main. Note the commit it starts from: the **commit before the move**. Never change main until the PR is merged.
2. **Count.** In a throwaway copy, run the old whole-layer command twice, and list the proof-run Checks. Record each old Check's result of both runs. The count is the number of old Checks.
3. **Sort.** Put every old Check on one leaf of the nine, in the sorting table, with its Area, its new file and its label. The Areas are the parts a user would call the project's parts, as few as make sense, plus `whole-app` for Checks across Areas. A plan folder goes to the Area its Checks test, and a new Area is added only when none fits.
   * **Labels:** a moved Check gets `plan <n> · <n>.<task>` from its old file (`test_task_2_*` → `· <n>.2`), and `plan <n>` for plan-level ones. A sorted-in test gets its label from its class's `PLAN` and `GROUP` when `PLAN` is a plan number (`PLAN = "19"`, `GROUP = "task-2"` → `plan 19 · 19.2`), else the plan its first commit names (`feat(plan-21): …` → `plan 21`; a commit naming two plans gives both, `plan 21; plan 22`), else `by hand`. A run-only guard keeps `run-only · plan <n>`.
4. **Repair.** For each Check sorted `repaired`, in place, before anything moves, change only what is needed to reach what it protects again, never what it demands, and keep its test name and docstring. A Check that opens a deleted file reads a copy restored from git (`git show <commit that deleted it>^:<path>`) into `<verification home>/fixtures/plan-<n>/restored/<path>`. A Check that is only red because something it was about was deleted is removed, not repaired. Run each repaired Check twice: it must pass both times. Commit the repairs on their own, so the move after them is a pure rename.
5. **Move.** Only filed-by-plan Checks move. Files move whole with `git mv` and are never split:
   * A Check file goes to the Area most of its Checks test, or to `whole-app` when no Area has most of them, renamed `test_plan_<n>_<old name without test_>.py`, in `<verification home>/<area>/`. The Area folder is the Area's name with `-` written `_`, so the language can import it, with an `__init__.py` when Python needs one.
   * A module that the whole-layer run does not collect, such as one `discover` skips (a proof run, or a helper such as `fake_gh.py`) goes with the Checks that use it, renamed `plan_<n>_<old name>.py`.
   * A per-plan `__init__.py` with shared helpers becomes `<verification home>/helpers/plan_<n>.py`, unchanged except its own imports.
   * A moved file may change only its `import` lines (at any indent), the `python3 -m test.<module>` commands in its text, and path text that names a moved file or its Evidence folder. Anything else is a repair (step 4).
   * Evidence of a moved Check lands in `<evidence folder>/<area>/<check>/`, by one change in the shared helper that writes Evidence, reading the Area from the Check's folder. With no shared helper, change the Evidence path text in each moved file instead: it names its Evidence folder, so it is a move change, not a repair. An ordinary test that stays where it is keeps its Evidence path.
   * Fixtures stay in `<verification home>/fixtures/plan-<n>/`. A fixture that only removed Checks used is deleted, and named in their removed rows.
   * Delete each Check sorted `removed` or `last result`.
   * Update every guide or skill line that names a moved path, such as the project's verify skill. Plan files and bug reports are records, and keep their old paths.
6. **Write the Layer File and the maps.** Write `<verification home>/coverage/layer.md` from `../templates/layer.md`, and one `<verification home>/coverage/<area>.md` per Area from `../templates/coverage-map.md`. List every Check that is in the set after the move, with what it requires today (the old map's `item`, shortened to one line), its run command, its Evidence location and its label. A `moved, not run` Check is listed in its Area's map like any other, by its new path (`<path>::<Class.method>` for each test of a proof-run module, `<path>` for a module with none), with its proof-run command as Run. The whole-layer run does not collect it, so make the Layer File's `List all` print these ids too, after the ids it already prints (for example `<list command> && printf '%s\n' <each id>`), or `check-coverage-maps` reports them as listed but missing. Add one history row per old Check, by `plan <id>` of the plan running the move:
   * `moved in`, with Why `from <old path>::<test name>, map <old map>@<commit>`, where `<commit>` is the commit before the move, so nothing the old map said is lost;
   * `sorted in`, `repaired`, `removed` or `last result` as its leaf says, with the reason or the last result in Why. A `last result` row is by `run-only · plan <n>`, the guard's own plan, and its Why is `passed` or `failed: <why>` from its last run, or `skipped since plan <n> was done, no result` for a guard that was only ever skipped.
   Delete the per-plan maps `plan-<n>-coverage.md`, and every `<verification home>/plan_<n>/` folder that is now empty.
7. **Prove it.** Run `check-move <verification home> --before <commit before the move> --table <sorting table>` and `check-coverage-maps <verification home>`. Fix every `✗` under the rules above, never by weakening a Check, until both pass. There is no PR unless `check-move` passes with `0 missing`.
8. **Hand the fresh agent its brief.** Start a fresh agent that did not do the move, with only the sorting table, the commit before the move and the branch. For every repaired Check, and every moved file whose diff goes beyond imports, it makes a throwaway worktree, breaks what the Check protects in the plainest way, runs the Check, saves the break and the failure as Evidence in `plan/plan-<id>/evidence/fresh-check/<check>/`, committed with the move, and removes the worktree. It reports anything it disagrees with. The move is not finished until each point is settled.
9. **Write the PR**, holding only the move: Checks, their fixtures, helpers and maps, the sorting table, and in skills and guides only the lines that name moved paths. Its text has, in this order, with "none" for a section with nothing in it:
   1. **Real bugs** (stay red, not fixed here).
   2. **Removed**, with their reasons, and "ask for any one back in this PR".
   3. **Kept, but unclear.**
   4. **Moved, not run**, each with what was missing.
   5. **Numbers:** `<old count> before = <n> moved + <n> sorted in + <n> moved, not run + <n> repaired and moved + <n> last result + <n> removed + <n> real bugs + <n> unclear + <n> expected red`, then `0 missing · every Check that passed before passes after`.
   6. **Fresh check:** the repaired Checks, each caught failing on a break on purpose.
   7. **Plans to correct before they are built:** every approved plan that is not built yet and names a `<verification home>/plan_<n>/` path or a `plan-<n>-coverage.md`.
   8. **Expected Red, by plan** (after 4), and **Files in your folder that git ignores** that name a moved path, left unchanged, when the project has them.
   Every Check is named by its old id, with its new place or its reason.
10. **When the user asks for a removed Check back** in the PR, move it instead: its `removed` row becomes a `moved in` row in the same PR (the history at the base is unchanged, so this is allowed), its table row changes leaf, the numbers are updated, and step 7 runs again. Its new leaf follows its `Before`: `moved` if it passed both runs; `repaired` if it was red or never passed and can be repaired (step 4, then the fresh agent's break of step 8 for it, with a `repaired` row too); else `unclear`, moved unchanged and red, with "asked back in the PR" in its Why. Bring it back unchanged from the commit before the move: a whole file with `git checkout <commit before the move> -- <old path>` and then `git mv` to its Area, or its test back into the moved file it came from, so its history stays reachable by its old path.

### One late plan

For a plan whose Checks are still filed by plan on its own branch, in a project whose main has already moved: `/cross-verification` finds a Layer File plus a per-plan map whose Checks are only on the current branch.

GOALS:
* The late plan's Checks join the existing Area maps, the same way, in a commit of its own, and the build carries on in the one set.

STEPS:
1. Note the current commit: the **commit before the move** of this plan.
2. Run the same steps as The whole project, for this plan's Checks only: count them, sort them into `plan/plan-<id>/sorting.md`, repair, move them into the existing Area folders (adding an Area only when none fits), and add their rows to the existing Area maps. Never edit an old history row. Every repaired Check gets the fresh agent's break too (step 8), with its Evidence in `plan/plan-<id>/evidence/fresh-check/`.
3. Delete the plan's `plan-<n>-coverage.md` and its `<verification home>/plan_<n>/` folder.
4. Run `check-move <verification home> --before <commit before the move> --table <sorting table> --plan <n>`, which checks only that plan's old Checks, and `check-coverage-maps <verification home>`. Both must pass.
5. Commit the move on that plan's branch, in a commit of its own, and tell the user in one line that the plan's Checks moved into the one set.
6. Carry on with `./one-set.md`.

### Another project

For a project that is not this one, with its own framework, folders and per-plan map. Everything above holds. The method is the same: count, sort, repair, move, write the Layer File and maps, prove it, hand the fresh agent its brief, write the PR. These rules add what another project needs.

GOALS:
* The project reaches the one set in its own framework, with its own commands, and none of its Checks is lost or weakened.

STEPS:
1. **Find the verification home** from the project's per-plan map (`<home>/plan-<n>-coverage.md`) or its per-plan folders. **Find the old whole-layer command** in that map's header or Commands table, and write it as the sorting table's `Old run:` line. Old Checks are only what that command collects, plus any proof-run Check the map names. A project's own tests that command never collected (such as a `tests/` folder outside the layer) are not old Checks: do not move, sort in or list them.
2. **Add the Run Record runner first**, before anything moves: copy the shipped runner of the project's framework to `<home>/record_run.py` or `<home>/record_run.mjs` (`../templates/runners/`: `unittest-record-run.py`, `pytest-record-run.py`, `node-test-record-run.mjs`), unchanged, and write the sorting table's `Runner:` line. For any other framework, write a runner that meets `../templates/run-record.md`, as `./one-set.md` says. The "before" runs use this file copied into a throwaway worktree of the commit before the move; the "after" run is the Layer File's `Run all`, which names the runner.
3. **Sort** as the nine leaves say, reading "how did it do before" from the two before Run Records: `pass` twice is passed; `could-not-run` for a missing tool, environment, network or git-ignored file is "moved, not run" (the throwaway copy is where Checks run, never the user's folder); a Check of an unbuilt plan (baseline `new`, Task not verified) that is `fail` or `could-not-run` is Expected Red; everything else, `untrusted` included, is failed, crashed or flaky. A `could-not-run` that names a crash in the Check's own code is broken, not "not run".
4. **Names keep the framework's pattern and gain the plan,** and every Area folder is the Area's name with `-` written `_`:
   * pytest and unittest files: `test_plan_<n>_<old name without test_>.py`; node:test files: `plan-<n>-<task folder>-<old name>.test.js`, so two plans' files never clash.
   * A plan folder's helpers go to `<home>/helpers/plan_<n>/`, unchanged except their import lines and path text. A pytest `conftest.py` that put the plan folder on `sys.path` becomes one `<home>/conftest.py` that puts `helpers/plan_<n>/` there, so the Check files' `import` lines stay as they are.
   * Fixtures go to `<home>/fixtures/plan-<n>/`.
   * A runner config that names the plan folder (`testpaths = plan-1` in a pytest ini, `"test": "node --test tests/"` in `package.json`) changes only that path text. Markers stay.
   * Evidence of a moved Check stays where it was, written in each map's Evidence column. In another project no helper changes for Evidence.
5. **Labels:** the labels of step 3 of The whole project, plus the plan of every "Updated for plan <n>" section of the old map that lists the Check, with the `moved in` row's Why linking that section of the old map at the commit before the move.
6. **The lines a moved file may change** are its import lines (Python `import` and `from … import`, JavaScript `import … from` and `require(`), and lines where replacing every moved path with its new path in the old line gives the new line exactly (commands, path strings, comments). Anything else is a repair.
7. **List, in the PR text,** the git-ignored files of the project that name a moved path, such as a project verify skill, under "Files in your folder that git ignores", and leave them unchanged. List every approved plan not built yet that names an old path (item 7 of the PR text). No plan file is edited.
8. **The project's own commands, conda env, Chrome and network** are used as the project already uses them. The move installs nothing.
9. **Prove it** with `check-move` as in step 7 of The whole project. A Check sorted Expected Red must be new in its plan's baseline, or `check-move` fails.

### A plan's branch only

For a project whose main has none of the stack's Checks, but where a half-built plan's own branch holds per-plan Checks (a Plan Branch with `<home>/plan-<n>/` and `<home>/plan-<n>-coverage.md` that main does not have).

GOALS:
* The plan's Checks join the one set on its own branch, in the branch's first commit of the continued run, and no Move PR is opened, because main has nothing to keep safe.

STEPS:
1. Note the Plan Branch's current commit: the **commit before the move**.
2. Follow **Another project** for this plan's Checks only: make a Layer File and the Area maps on the Plan Branch (there are none yet), add the runner, count, sort (Checks of this plan whose work is not built yet are Expected Red), repair, move, and sort in the project's ordinary tests where they are, with the plan their first commit names, or `by hand`.
3. Run `check-move <home> --before <commit before the move> --table <sorting table>` and `check-coverage-maps <home>`. Both must pass.
4. Commit the move on the Plan Branch in a commit of its own, `chore(plan-<id>): move plan <id>'s Checks into one set`, before any Task of the run. The Plan PR shows it first, under `## The move of your tests`, with the PR text of The whole project in the same order, and the user approves the move by merging the Plan PR.

### Started by a build

`/cross-execute` starts a move when a plan is built or continued in a project whose Checks are filed by plan (`../../cross-execute/SKILL.md`, step 2, "Move old Checks first"). `/cross-verification` used on its own never starts one. Only the run that holds the `move-checks` Claim starts it; a run that lost the Claim waits and builds on the winner's Move PR. A run that took over a stale Claim first deletes the stopped run's unproven `cross/move-checks` branch and worktree.

GOALS:
* The move is done by a fresh Verification Handler, proven, and handed back as a branch and PR text, before the plan's first Task.

STEPS:
1. **The brief** holds only: the project root, the verification home, the commit of the latest main, the branch name `cross/move-checks`, the old whole-layer command from the per-plan map, the path of this file, the plans in `plan/` whose status is `approved`, `in progress` or `paused`, and "write nothing outside the move".
2. **Do The whole project** on `cross/move-checks`, made from that commit (or **A plan's branch only**, or **One late plan**, when the brief says so).
3. **Return** the branch, the sorting table's path, the numbers, and the PR text in the order of The whole project step 9, with the Areas and what went in each, and the run command changes (old to new) from the maps. The run opens the PR (`../../cross-execute/playbooks/opening-a-pr.md`), never this agent. No PR and no Task if `check-move` does not pass with `0 missing` or a point of the fresh agent cannot be settled: return what failed.

### While the PR waits

GOALS:
* Nothing is lost between the moment the move's PR opens and the moment it is merged, and the plan that is built meanwhile builds on top of it.

STEPS:
1. Plans built meanwhile, including the plans that waited for the Claim, are built on top of the move, in the one set, and their PRs start with `Merge the move first: #<n>` (`../../cross-execute/playbooks/pr-events.md`, "The Move PR", says what the build does for each event).
2. Before the merge, the move catches up with main: merge main into the move's branch, move any new `<verification home>/plan_<n>/` the same way, count again, and run `check-move` against the new base, with the merge base as `--before`.
3. Update the PR's numbers and lists from the new count.
4. A comment that asks for a change (a removed Check back, another Area) is made on `cross/move-checks` with this playbook, `check-move` and the fresh agent run again.

### If the PR is closed without merging

GOALS:
* The user decides what happens instead, and nothing is lost.

STEPS:
1. Main keeps every old Check, as it always did until a merge. Change nothing on main.
2. Ask the user: "You closed the Move PR. Change the move, keep the old way for this project, or pause plan <id>?" Keep the move's branch and every branch built on it until they answer. Ask again at the next `/cross-execute` if there is no answer.
3. **Change the move:** redo it with the change the user names, open a new Move PR, and move the plan's PRs onto it. **Keep the old way:** a fresh Verification Handler files the plan's own Checks by plan on a new Plan Branch from main (`<home>/plan-<id>/`, `<home>/plan-<id>-coverage.md`), the plan's Task work is carried over, every open PR of the plan is redone on it as a draft until verified, and `cross/move-checks` is deleted. **Pause the plan:** the plan's status is `paused` and every branch and PR stays.
