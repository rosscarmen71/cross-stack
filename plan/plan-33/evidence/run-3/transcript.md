# Practice run 3: run 1 again; a removed Check is asked back in the PR, then the PR is closed without merging

Agent: the build's sub-agent (Claude Opus 5.5) acting as the agent in the test home. Scripted user turns are marked **[scripted user]**.
`S=/private/tmp/claude-501/s/570377581624/scratchpad/p33-practice3`, `CV=$S/plan33-home/.claude/skills/cross-verification` (installed skill, same test home), `P=$S/plan33-runs/3/project`. Git in `P` ran with `user.name=agent`; Python with `PYTHONDONTWRITEBYTECODE=1`.

## Harness
- 18:29:12 `practice_run fingerprint 3`; `practice_run prepare 3` -> `P`, the run 1 project again with new hashes: `9e573ef` (plans 1, 2) -> `b4edc8b` (tidy up) -> `6deb32c` (plan 9 approved), on `cross/plan-9`.

## **[scripted user]** "Run /cross-verification for plan/plan-9.md."

## Routing and move.md, The whole project (steps 1-9)
Same routing and same decisions as run 1 (`../run-1/transcript.md`): SKILL.md 1.5 filed by plan -> 3.1 `move.md`, The whole project. The steps were done again on this project; files whose content does not depend on the project (maps, sorting table, `test/helpers/list_checks.py`, notes, PR text) were taken from run 1 with run 3's commit hashes put in.
1. Commit before the move: `6deb32c`.
2. Count in a throwaway worktree, twice: identical, `Ran 13 tests ... FAILED (failures=1, errors=3, skipped=1)`, + `test/plan_2/words_run.py` = 14.
3. Sort: as run 1 (6 moved, 2 sorted in, 1 moved not run, `test_g` repaired, `test_h` removed, `test_guard` last result, `test_m` real bug, `test_n` unclear).
4. Repair `test_g` from `b4edc8b^`, twice `OK`, `OK`; commit `d275adc`.
5-6. `git mv` as run 1; Layer File + 4 maps; per-plan maps deleted. Commit `b0e8189`.
7. ```
   $ $CV/tools/check-move test --before 6deb32c --table plan/plan-9/sorting.md
   ✓ 14 old Checks: 6 moved, 2 sorted in, 1 moved not run, 1 repaired, 1 last result, 1 removed, 1 real bugs, 1 unclear, 0 missing · every Check that passed still passes   (exit 0)
   $ $CV/tools/check-coverage-maps test
   ✓ 4 Areas, 12 Checks, maps match   (exit 0)
   ```
8. Fresh agent: none can be started, so the moving agent broke it itself in the throwaway worktree `$S/plan33-runs/3/fresh` (removed after): `test_g` `OK`, then with `"suite": 200` added to `ROOMS`, `FAILED (failures=1)`, `AssertionError: 'suite' not found ...`. Evidence `plan/plan-9/evidence/fresh-check/`, commit `b603093`.
9. PR (simulated: branch `cross/plan-9` + `pr.md`): real bug `test_m`; removed `test_h` and `test_guard`; unclear `test_n`; moved, not run `words_run.py`; `14 before = 6 + 2 + 1 + 1 + 1 + 1 removed + 1 + 1 unclear`, 0 missing; fresh check `test_g`; plans to correct: none.

## **[scripted user]** in the PR: "Please bring back plan 2's sample bookings Check (`test.plan_2.test_task_2.T.test_h`)."

## move.md step 10, asked back
- `Before` = fail. "Its new leaf follows its `Before`: ... `repaired` if it was red or never passed and can be repaired ...; else `unclear`". Checked whether a restored file would make it pass: `git worktree add --detach $S/plan33-runs/3/old 9e573ef` (before the tidy up, the file present), `python3 -m unittest test.plan_2.test_task_2.T.test_h` -> `AssertionError: 6 != 3`, `FAILED` (the file has 6 words, 3 bookings); worktree removed. It never passed, so it cannot be repaired to demand the same and pass -> **unclear**, moved unchanged and red, "asked back in the PR". (Recommendation in the PR; the scripted user accepts every recommendation.)
- `git checkout 6deb32c -- test/plan_2/test_task_2.py`, `git mv test/plan_2/test_task_2.py test/bookings/test_plan_2_task_2.py`. The file also held `test_guard` (`last result`), so its method, its `skipIf` decorator, its only helper `plan_done` and the `import re` only they used were deleted; `test_h` and the rest are unchanged (`git diff -M 6deb32c`: only those deletions).
- `coverage/bookings.md`: the `removed` row for `test/plan_2/test_task_2.py::T.test_h` replaced by a `moved in` row for `test/bookings/test_plan_2_task_2.py::T.test_h` ("Unclear, asked back in the PR: ... never passed (6 != 3 even at 9e573ef) ..."), and a Checks row. Sorting table row: `removed` -> `unclear`, new file. PR text: `test_h` moved from Removed to Kept, but unclear; numbers updated.
- Step 7 again:
  ```
  $ $CV/tools/check-move test --before 6deb32c --table plan/plan-9/sorting.md
  ✓ 14 old Checks: 6 moved, 2 sorted in, 1 moved not run, 1 repaired, 1 last result, 0 removed, 1 real bugs, 2 unclear, 0 missing · every Check that passed still passes   (exit 0)
  $ $CV/tools/check-coverage-maps test
  ✓ 4 Areas, 13 Checks, maps match   (exit 0)
  ```
  `test_h` now: `FileNotFoundError ... plan/plan-2/sample-bookings.txt`, red as sorted. Commit `cb164fe`.

## **[scripted user]** Closes the PR without merging.

## move.md, If the PR is closed without merging
1. `git log --oneline main` -> `6deb32c` (unchanged); `git ls-tree -r --name-only main -- test` still lists `test/plan_1/*`, `test/plan_2/*`, both per-plan maps. Nothing changed on main.
2. Asked: "You closed the move's PR without merging. What do you want instead? (1) Move later: I keep cross/plan-9 unmerged, and when you ask, I catch up with main, count again from the new base and open a new PR. (2) Move only some plans. (3) Stay filed by plan: I delete the branch only when you say so. I recommend (1)."

## **[scripted user]** "Yes, (1) move later."
3. `cross/plan-9` kept unmerged; nothing else done.

## Harness after
`practice_run collect 3` (its tool runs both exit 0, `tools.txt`; `main-test-files.txt` shows main's old layout), then 18:30:24 `practice_run verify 3`: all unchanged, `files written since the run started ...: none`, **Must-have 5: PASS**.

## Where the installed skill was unclear, wrong or silent
1. move.md step 10: "Bring it back unchanged from the commit before the move: a whole file with `git checkout <commit before the move> -- <old path>` and then `git mv` to its Area, or its test back into the moved file it came from". The file held a second, `last result` Check (`test_guard`); bringing the whole file back brings that deleted Check back too. Silent on deleting the other gone Checks from it (done here, as check-move allows); "unchanged" is then not literally true.
2. move.md step 10: "`repaired` if it was red or never passed and can be repaired" — silent on how to decide "can be repaired". Here the deciding fact (it failed `6 != 3` even before its file was deleted) needed a run at a commit older than the commit before the move, which no step mentions.
3. move.md step 10: "its `removed` row becomes a `moved in` row in the same PR": silent on which Area's map gets it when the Check's natural Area differs from where its removed row was, and on whether the row's Check column changes from the old path to the new one (changed here; check-coverage-maps accepted it because the row is not in main).
4. move.md, If the PR is closed without merging, step 2: "Ask the user what they want instead" — silent on whether to recommend one; with a scripted user who accepts every recommendation, a recommendation (move later) was given.
5. Run 1's gaps 1-7 apply here unchanged (same project and choices).
