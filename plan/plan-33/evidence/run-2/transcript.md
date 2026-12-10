# Practice run 2: a moved project, plan 4's branch still filed by plan

Agent: the build's sub-agent (Claude Opus 5.5) acting as the agent in the test home. Scripted user turns are marked **[scripted user]**.
`S=/private/tmp/claude-501/s/570377581624/scratchpad/p33-practice3`, `CV=$S/plan33-home/.claude/skills/cross-verification` (installed skill, same test home as run 1), `P=$S/plan33-runs/2/project`. Git in `P` ran with `user.name=agent`; Python with `PYTHONDONTWRITEBYTECODE=1`.

## Harness
- 18:27:30 `practice_run fingerprint 2`; `practice_run prepare 2` -> `P`: main `75b7c19` (moved into one set by plan 9: `test/coverage/layer.md`, `booking.md`, `reports.md`), `cross/plan-4` `500d1cd` (Task 4.1 built, `test/plan_4/test_task_1.py` + `test/plan-4-coverage.md`; Task 4.2 approved, not built). Checked out: `cross/plan-4`.

## **[scripted user]** "Run /cross-verification for plan/plan-4.md."

## Routing (installed `$CV/SKILL.md`)
- Read `principle-work-like-a-professional`, printed `📖 Applying principle-work-like-a-professional`. Step 0: to-do list; defaults (parent-model judge, 3 fix attempts).
- Step 1: home `test/`, Evidence `test/evidence/` (in `.gitignore`). 1.5: `test/coverage/layer.md` and `test/plan-4-coverage.md`.
  ```
  $ git cat-file -e main:test/plan-4-coverage.md   -> fatal: path 'test/plan-4-coverage.md' exists on disk, but not in 'main' (exit 128)
  $ git cat-file -e main:test/coverage/layer.md     -> exit 0
  ```
  -> **one late plan**, not half moved.
- Step 2: plan 4 (in progress) and its Task 4.2 Sub-plan; final verification: 200 for two large nights (4.1), no discount under 300 (4.1), `week_price("small", 7)` is 357 (4.2). No demos or specs.
- Step 3.1: "One late plan ... → `./playbooks/move.md`, One late plan, first ... Then `./playbooks/one-set.md`."

## move.md, One late plan
1. Commit before the move: `500d1cd`.
2. Count: throwaway `git worktree add --detach $S/plan33-runs/2/count HEAD`, whole layer twice, worktree removed. Both: `Ran 11 tests ... OK`. Plan 4's old Checks: `test.plan_4.test_task_1.T.test_k`, `.test_l` (pass, pass). No proof run. Sort (`plan/plan-4/sorting.md`): both `moved`, Area Booking, `test/booking/test_plan_4_task_1.py`, `plan 4 · 4.1`. Nothing to repair. `git mv test/plan_4/test_task_1.py test/booking/test_plan_4_task_1.py` (no change: R100). Two Checks rows and two history rows added at the bottom of `test/coverage/booking.md`, `moved in` by `plan 4`, Why `from test/plan_4/test_task_1.py::T.test_k, map test/plan-4-coverage.md@500d1cd`. No old history row edited.
3. `git rm test/plan_4/__init__.py test/plan-4-coverage.md`; `test/plan_4/` gone.
4. Before the move, `check-coverage-maps test` gave `✗ ... test/plan_4/test_task_1.py::T.test_k exists, but no map lists it.` (and `test_l`), exit 1. After:
   ```
   $ $CV/tools/check-move test --before 500d1cd --table plan/plan-4/sorting.md --plan 4
   ✓ 2 old Checks: 2 moved, 0 sorted in, 0 moved not run, 0 repaired, 0 last result, 0 removed, 0 real bugs, 0 unclear, 0 missing · every Check that passed still passes
   exit 0
   $ $CV/tools/check-coverage-maps test
   ✓ 2 Areas, 12 Checks, maps match
   exit 0
   ```
   Fresh agent (step 8): nothing to break, no repaired Check and the moved file is a pure rename.
5. Commit of its own: `32ca8bb Plan 4: move its Checks into the one set (late plan)` (sorting table, rename, `booking.md`, two deletions).
   **Told the user:** "Plan 4's 2 Checks moved into the one set (Booking) in commit 32ca8bb, and the build carries on there."
6. Carried on with `one-set.md`.

## one-set.md for plan 4
1. Read the layer; `check-coverage-maps test` passes; Run all baseline: `OK` (11) then `✓ 2 Areas, 12 Checks, maps match`.
2. Unlisted tests: none.
3. List (from-scratch.md step 3): 4.1 items -> `test_k`, `test_l` (already plan 4's, label `plan 4 · 4.1`); 4.2 item, in both the plan and Task 4.2 -> one new automated Check, label `plan 4; plan 4 · 4.2`, Area Booking.
4. Match: 4.1 items are proven by plan 4's own moved Checks, so no new Check and no `reused` row (gap 1). 4.2: `add` `test/booking/test_plan_4_task_2.py::T.test_week_price`, writes Evidence to `test/evidence/booking/test_week_price/result.txt`.
SKILL.md step 5/6: run alone -> `AssertionError: False is not true : booking.week_price is missing` (red for the right reason; Evidence `week_price("small", 7) -> 'booking.week_price is missing', expected 357`). Row + `added` history row by `plan 4 · 4.2`. Whole layer: `Ran 12 tests ... FAILED (failures=1)` (only the new Check; `check-coverage-maps` after `&&` therefore not reached in Run all, run alone: `✓ 2 Areas, 13 Checks, maps match`). `--task 4.1` prints the two `test_plan_4_task_1` commands, `--task 4.2` the new one; `--plan 4`: `Plan 4 · 3 Checks made, 3 still in the set`. Commit `bdbff81 Plan 4: Task 4.2's Check, red first (one set)`.
- Step 6.3 judge: a fresh sub-agent could not be started in this run; not run, and no self-judgment stands in for it.

## Harness after
`practice_run collect 2` (its `check-move --plan 4` and `check-coverage-maps` both exit 0, see `tools.txt`; `late-commits.txt` shows the move commit alone), then 18:28:28 `practice_run verify 2`: all unchanged, `files written since the run started ...: none`, **Must-have 5: PASS**.

## Where the installed skill was unclear, wrong or silent
1. one-set.md step 4.2: "Asks for what a Check already proves ... add the plan's label to the existing row, and a `reused` history row." After a late move the Checks proving Task 4.1 are plan 4's own (already labelled, `moved in` by `plan 4`); the step does not say whether a `reused` row is still added. None was added.
2. move.md, One late plan, step 2: "Run the same steps as The whole project, for this plan's Checks only: count them" — the whole layer must still run twice to get them, and the sorting table's Area takes the map's title ("Booking") or file stem ("booking"); silent which (check-move accepts both).
3. move.md, One late plan, step 5: "tell the user in one line" — no wording or place given (chat only); fine here but the PR of the plan is not mentioned (the plan's final PR will carry this commit; nothing says to name it there).
4. SKILL.md step 6.1 + Layer File: Run all is `<unittest> && check-coverage-maps`, so while a new Check is red (as red-first requires) the checker never runs as part of Run all; step 6.2 has to run it by hand.
