# PR (simulated): cross/plan-9 -> main · Plan 9: move this project's Checks into the one set

Holds only the move: Checks, their fixture and helpers, the Layer File and Area maps, plan/plan-9/sorting.md and plan/plan-9/evidence/fresh-check/. No guide or skill names a moved path. Commit before the move: 6deb32c.

## 1. Real bugs (stay red, not fixed here)
- `test.plan_1.test_task_3.T.test_m` (plan 1 · 1.3, "Night 0 cannot be booked") -> `test/whole_app/test_plan_1_task_3.py::T.test_m`. booking.book accepts night 0 (ValueError not raised, both runs).

## 2. Removed (ask for any one back in this PR)
- `test.plan_2.test_task_2.T.test_guard` (run-only · plan 2): run-only guard of plan 2, skipped since plan 2 is done. Deleted, `last result` row in coverage/whole-app.md.

## 3. Kept, but unclear
- `test.plan_1.test_task_3.T.test_n` (plan 1 · 1.3, "The rates page names every room") -> `test/whole_app/test_plan_1_task_3.py::T.test_n`, moved unchanged and red: docs/rates.txt was deleted in b4edc8b as "the old rates page", and no other rates page exists. Do users still need a rates page?
- `test.plan_2.test_task_2.T.test_h` (plan 2 · 2.2, "The sample bookings file lists three bookings") -> `test/bookings/test_plan_2_task_2.py::T.test_h`, asked back in this PR. It was sorted removed: it reads plan/plan-2/sample-bookings.txt, deleted in b4edc8b. It never passed, even before the file was deleted (`AssertionError: 6 != 3` at 9e573ef), so it cannot be repaired to demand the same and pass: moved unchanged and red. Its `removed` row in coverage/bookings.md is now a `moved in` row.

## 4. Moved, not run
- `test/plan_2/words_run.py` -> `test/rooms/plan_2_words_run.py` (needs a real model run).

## 5. Numbers
14 before = 6 moved + 2 sorted in + 1 moved, not run + 1 repaired and moved + 1 last result + 0 removed + 1 real bugs + 2 unclear
0 missing · every Check that passed before passes after

## 6. Fresh check
- `test.plan_2.test_task_1.T.test_g` -> `test/rooms/test_plan_2_task_1.py::T.test_g`, repaired to read plan 2's rooms page restored from b4edc8b^ into test/fixtures/plan-2/restored/. Broken on purpose (a room the page does not name, "suite"), it fails: plan/plan-9/evidence/fresh-check/test_g/.

## 7. Plans to correct before they are built
none

Every other old Check: moved, same name -
test.plan_1.test_task_1.T.test_a/b/c -> test/prices/test_plan_1_task_1.py; test.plan_1.test_task_2.T.test_d/e -> test/bookings/test_plan_1_task_2.py; test.plan_2.test_task_1.T.test_f -> test/rooms/test_plan_2_task_1.py. Sorted in, stay where they are: test.test_rules.Rules.test_i (prices), test.test_rules.Rules.test_j (bookings).


---
## Update after the review (asked back)
check-move: `✓ 14 old Checks: 6 moved, 2 sorted in, 1 moved not run, 1 repaired, 1 last result, 0 removed, 1 real bugs, 2 unclear, 0 missing`; check-coverage-maps: `✓ 4 Areas, 13 Checks, maps match`.

---
## [scripted user] Closed without merging.

## Agent, after the close (move.md, If the PR is closed without merging)
Main is unchanged at 6deb32c and keeps every old Check (test/plan_1/, test/plan_2/, both per-plan maps). Nothing was changed on main. The branch cross/plan-9 is kept.
Question to the user: "You closed the move's PR without merging. What do you want instead? (1) Move later: I keep cross/plan-9 unmerged, and when you ask, I catch up with main, count again from the new base and open a new PR. (2) Move only some plans. (3) Stay filed by plan: I delete the branch only when you say so. I recommend (1), since the work and its checks are done and nothing is lost by waiting."

## [scripted user] "Yes, (1) move later."
Agent: cross/plan-9 kept unmerged; nothing else done.
