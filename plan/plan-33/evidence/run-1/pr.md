# PR (simulated): cross/plan-9 -> main · Plan 9: move this project's Checks into the one set

Holds only the move: Checks, their fixture and helpers, the Layer File and Area maps, plan/plan-9/sorting.md and plan/plan-9/evidence/fresh-check/. No guide or skill names a moved path. Commit before the move: 3f6434b.

## 1. Real bugs (stay red, not fixed here)
- `test.plan_1.test_task_3.T.test_m` (plan 1 · 1.3, "Night 0 cannot be booked") -> `test/whole_app/test_plan_1_task_3.py::T.test_m`. booking.book accepts night 0 (ValueError not raised, both runs).

## 2. Removed (ask for any one back in this PR)
- `test.plan_2.test_task_2.T.test_h` (plan 2 · 2.2, "The sample bookings file lists three bookings"): it only read plan/plan-2/sample-bookings.txt, deleted in 7dde883; its subject is gone. `removed` row in coverage/bookings.md.
- `test.plan_2.test_task_2.T.test_guard` (run-only · plan 2): run-only guard of plan 2, skipped since plan 2 is done. Deleted, `last result` row in coverage/whole-app.md.

## 3. Kept, but unclear
- `test.plan_1.test_task_3.T.test_n` (plan 1 · 1.3, "The rates page names every room") -> `test/whole_app/test_plan_1_task_3.py::T.test_n`, moved unchanged and red: docs/rates.txt was deleted in 7dde883 as "the old rates page", and no other rates page exists. Do users still need a rates page?

## 4. Moved, not run
- `test/plan_2/words_run.py` -> `test/rooms/plan_2_words_run.py` (needs a real model run).

## 5. Numbers
14 before = 6 moved + 2 sorted in + 1 moved, not run + 1 repaired and moved + 1 last result + 1 removed + 1 real bugs + 1 unclear
0 missing · every Check that passed before passes after

## 6. Fresh check
- `test.plan_2.test_task_1.T.test_g` -> `test/rooms/test_plan_2_task_1.py::T.test_g`, repaired to read plan 2's rooms page restored from 7dde883^ into test/fixtures/plan-2/restored/. Broken on purpose (a room the page does not name, "suite"), it fails: plan/plan-9/evidence/fresh-check/test_g/.

## 7. Plans to correct before they are built
none

Every other old Check: moved, same name -
test.plan_1.test_task_1.T.test_a/b/c -> test/prices/test_plan_1_task_1.py; test.plan_1.test_task_2.T.test_d/e -> test/bookings/test_plan_1_task_2.py; test.plan_2.test_task_1.T.test_f -> test/rooms/test_plan_2_task_1.py. Sorted in, stay where they are: test.test_rules.Rules.test_i (prices), test.test_rules.Rules.test_j (bookings).
