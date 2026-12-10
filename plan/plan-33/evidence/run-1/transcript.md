# Practice run 1: a small project filed by plan, plan 9 asks for the whole move

Agent: the build's sub-agent (Claude Opus 5.5) acting as the agent in the test home. Scripted user turns are marked **[scripted user]**.
`S=/private/tmp/claude-501/s/570377581624/scratchpad/p33-practice3`, `CV=$S/plan33-home/.claude/skills/cross-verification` (the installed skill, a link into the README install of HEAD `4a09d99`), `P=$S/plan33-runs/1/project`. Git in `P` ran with `user.name=agent`. All Python ran with `PYTHONDONTWRITEBYTECODE=1`.

## Harness
- 18:23 `practice_run home` (once, before run 1): `installed check-move ... (ok)`, `installed check-coverage-maps ... (ok)`, `installed move.md: ok`.
- 18:23:21 `practice_run fingerprint 1` -> `$S/plan33-fingerprint-1.json`. `practice_run prepare 1` -> `P`: main `8ebe932` (plans 1, 2 built, filed by plan) -> `7dde883` (tidy up: deletes `plan/plan-2/demos/rooms.html`, `plan/plan-2/sample-bookings.txt`, `docs/rates.txt`) -> `3f6434b` (plan 9 approved), checked out on `cross/plan-9`.

## **[scripted user]** "Run /cross-verification for plan/plan-9.md."

## Routing (installed `$CV/SKILL.md`)
- Read `principle-work-like-a-professional`; printed `📖 Applying principle-work-like-a-professional`. Step 0: steps 0-7 in the to-do list; no Run Settings, so judge = parent model, no extra requirements, 3 fix attempts.
- Step 1: verification home `test/` exists; Evidence folder `test/evidence/` (already in the project's `.gitignore`). 1.5: `test/plan-1-coverage.md`, `test/plan-2-coverage.md`, no `coverage/layer.md` -> **filed by plan**.
- Step 2: read `plan/plan-9.md` (goal: move all Checks into one set; How: "Follow `/cross-verification`'s `move.md`, The whole project"). It has no demos.
- Step 3.1: "Filed by plan, for a plan that asks to move the whole project into the one set → `./playbooks/move.md`, The whole project". Followed it.

## move.md, The whole project
1. **Branch.** Already on `cross/plan-9`, made from main. Commit before the move: `3f6434b`.
2. **Count.** `git worktree add --detach $S/plan33-runs/1/count HEAD`, then `python3 -m unittest discover -s test -t . -v` twice, then `git worktree remove`. Both runs identical: `Ran 13 tests ... FAILED (failures=1, errors=3, skipped=1)`:
   - pass both: `test_a..e` (plan_1 task 1, 2), `test_f` (plan_2 task 1), `test_i`, `test_j` (`test/test_rules.py`)
   - `test_m`: `AssertionError: ValueError not raised` (both)
   - `test_n`: `FileNotFoundError ... docs/rates.txt` (both)
   - `test_g`: `FileNotFoundError ... plan/plan-2/demos/rooms.html` (both)
   - `test_h`: `FileNotFoundError ... plan/plan-2/sample-bookings.txt` (both)
   - `test_guard`: `skipped 'run-scoped guard: plan 2 is done'` (both)
   - Proof-run Checks: `test/plan_2/words_run.py` (not collected, named by the old plan-2 map). No `plan/plan-<n>/run/`. **Count: 14.**
3. **Sort** (`plan/plan-9/sorting.md`). Areas: `prices`, `bookings`, `rooms`, `whole-app`.
   - moved: `test_a,b,c` -> prices; `test_d,e` -> bookings; `test_f` -> rooms.
   - real bug: `test_m` (booking.py still exists and accepts night 0; the project is wrong).
   - repaired: `test_g` (opens plan 2's deleted rooms page; still protects that every room of the app is on the page).
   - removed: `test_h` (only read plan 2's sample bookings file, deleted; subject gone).
   - unclear: `test_n` (product page `docs/rates.txt` deleted as "the old rates page", no replacement; whether a rates page is still promised is for the user).
   - last result: `test_guard` (run-only guard of plan 2).
   - moved, not run: `words_run.py` -> rooms.
   - sorted in: `test_i` (prices), `test_j` (bookings), label `by hand` (see gap 1).
   - `test/plan_1/test_task_3.py` holds one bookings Check (`test_m`) and one prices Check (`test_n`): no Area has most, so `whole-app` ("or to `whole-app` when no Area has most of them").
4. **Repair.** `git log --diff-filter=D` -> `7dde883`. `git show 7dde883^:plan/plan-2/demos/rooms.html > test/fixtures/plan-2/restored/plan/plan-2/demos/rooms.html`; `test/plan_2/test_task_1.py` `PAGE` now joins `test/fixtures/plan-2/restored/...` (one line). Ran `test.plan_2.test_task_1.T.test_g` twice: `OK`, `OK`. Committed alone: `451ccaa Repair plan 2's rooms page Check: read the page restored from 7dde883^`.
5. **Move** (`git mv`): `plan_1/test_task_1.py` -> `prices/test_plan_1_task_1.py` (import line `from test.helpers.plan_1 import guest`); `plan_1/test_task_2.py` -> `bookings/test_plan_1_task_2.py`; `plan_1/test_task_3.py` -> `whole_app/test_plan_1_task_3.py`; `plan_1/__init__.py` -> `helpers/plan_1.py` (unchanged); `plan_2/test_task_1.py` -> `rooms/test_plan_2_task_1.py`; `plan_2/words_run.py` -> `rooms/plan_2_words_run.py` (its `python3 -m` line, `HERE` and `EVIDENCE` path text only). `git rm` `plan_2/test_task_2.py` (both its Checks gone) and `plan_2/__init__.py`. Added `__init__.py` in each Area folder and `test/helpers/`. No shared Evidence helper exists and no moved test writes Evidence (gap 4). No guide or skill names a moved path (README only names the whole-layer command).
6. **Layer File and maps.** `test/coverage/layer.md` (List all: new helper `python3 -B -m test.helpers.list_checks && printf '%s\n' test/rooms/plan_2_words_run.py`), `prices.md`, `bookings.md`, `rooms.md`, `whole-app.md`, history rows by `plan 9` (the guard's `last result` by `run-only · plan 2`, Why `skipped since plan 2 was done, no result...`). `git rm` both per-plan maps; `test/plan_1/`, `test/plan_2/` gone.
7. **Prove it.**
   ```
   $ $CV/tools/check-move test --before 3f6434b --table plan/plan-9/sorting.md
   ✓ 14 old Checks: 6 moved, 2 sorted in, 1 moved not run, 1 repaired, 1 last result, 1 removed, 1 real bugs, 1 unclear, 0 missing · every Check that passed still passes
   exit 0
   $ $CV/tools/check-coverage-maps test
   ✓ 4 Areas, 12 Checks, maps match
   exit 0
   ```
   Commit `61cf94d Move plan 1 and plan 2's Checks into the one set (plan 9)`.
8. **Fresh agent.** No fresh agent can be started in this run, so the moving agent did the break itself: `git worktree add --detach $S/plan33-runs/1/fresh cross/plan-9`; `test_g` passes; break: `ROOMS = {"small": 60, "large": 100, "suite": 200}`; `test_g` fails `AssertionError: 'suite' not found in '<!DOCTYPE html>...'`, exit 1; worktree removed. `words_run.py` (diff = command and path text only, moved not run): not breakable here, its move diff and a run from its new place saved. Evidence: `plan/plan-9/evidence/fresh-check/test_g/` and `.../plan_2_words_run/`, commit `f46c8de`. No disagreement.
9. **PR** (simulated: branch `cross/plan-9` + `pr.md`, copied here): real bug `test_m`; removed `test_h`, `test_guard` (last result); unclear `test_n`; moved, not run `words_run.py`; `14 before = 6 moved + 2 sorted in + 1 moved, not run + 1 repaired and moved + 1 last result + 1 removed + 1 real bugs + 1 unclear`, `0 missing`; fresh check `test_g`; plans to correct: none (plans 1, 2 done; plan 9 is the move).

Extra: whole layer after the move `Ran 11 tests ... FAILED (failures=1, errors=1)` (`test_m`, `test_n`, as sorted). `check-coverage-maps test --plan 2` -> `Plan 2 · 0 Checks made, 0 still in the set` plus only the guard; `--plan 1` -> `Plan 1 touched no Check`, exit 1; `--plan 9` lists all 12 (gap 2).

## **[scripted user]** in the PR: "I accept every recommendation: keep test_n as unclear, leave test_m red." The PR stays open: merging is the user's own yes, and the agent never merges (main untouched).

## Return (SKILL.md step 7, short)
Whole layer `python3 -m unittest discover -s test -t . && $CV/tools/check-coverage-maps test`; maps `test/coverage/{layer,prices,bookings,rooms,whole-app}.md`; no Check added; red-first not applicable (no new Check); SKILL.md steps 4-6 and the judge were not run (gap 3).

## Harness after
`practice_run collect 1`, then 18:26:43 `practice_run verify 1`: `~/.claude ... unchanged`, three projects `HEAD ..., git status unchanged`, `files written since the run started ...: none`, **Must-have 5: PASS**.

## Where the installed skill was unclear, wrong or silent
1. move.md step 3, Labels: "else the plan its first commit names (`feat(plan-21): …` → `plan 21`; a commit naming two plans gives both, `plan 21; plan 22`), else `by hand`." `test/test_rules.py`'s first commit is the bulk "Booking, plans 1 and 2 built, filed by plan", which literally gives `plan 1; plan 2`, while the file says "written by hand before any plan". Chose `by hand`; the rule has no place for the file's own word or for a bulk first commit.
2. move.md step 6: "Add one history row per old Check, by `plan <id>` of the plan running the move". With every row by `plan 9`, `check-coverage-maps --plan 1/2` cannot answer "what became of plan <n>?" (it traces History `By`, not Labels): `--plan 1` exits 1 "touched no Check".
3. SKILL.md step 3 sends the move to move.md "in place of `./playbooks/from-existing.md`", but is silent on whether steps 4-6 (batches, red first, the impartial judge) still run, and on how plan 9's own `final verification` items (e.g. "test/ has no plan_<n>/ folder") get a Check, which the Non-Negotiable "Every item is covered" demands.
4. move.md step 5: "With no shared helper, change the Evidence path text in each moved file instead". Here no moved test writes Evidence at all (the old maps only claimed paths); the step is silent on that case, and the maps now name Evidence folders nothing writes.
5. move.md step 8: "every moved file whose diff goes beyond imports" also catches a file whose diff is only allowed path text and run commands (`words_run.py`), and a `moved, not run` module that cannot be broken and run here; silent on what to do.
6. move.md sorting table: `<pass, fail, flaky, skipped or not run>` for one cell, while step 2 records "both runs": had to settle that one word stands for two equal runs.
7. move.md step 5: "A Check file goes to the Area most of its Checks test": silent whether removed Checks count, and a 1-1 tie sends a file to `whole-app` though each Check has a clear Area.
