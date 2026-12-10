# Plan 9: sorting table

Every old Check of this project at the commit before the move, `6deb32c`, on one leaf. Counted in a throwaway worktree with `python3 -m unittest discover -s test -t .`, run twice (13 collected, each with the same result both runs, so `Before` is that one result), plus 1 proof-run Check: 14 old Checks.

| Old Check | Before | Leaf | Area | New file | Label | Reason |
|---|---|---|---|---|---|---|
| test.plan_1.test_task_1.T.test_a | pass | moved | prices | test/prices/test_plan_1_task_1.py | plan 1 · 1.1 | passed both runs |
| test.plan_1.test_task_1.T.test_b | pass | moved | prices | test/prices/test_plan_1_task_1.py | plan 1 · 1.1 | passed both runs |
| test.plan_1.test_task_1.T.test_c | pass | moved | prices | test/prices/test_plan_1_task_1.py | plan 1 · 1.1 | passed both runs |
| test.plan_1.test_task_2.T.test_d | pass | moved | bookings | test/bookings/test_plan_1_task_2.py | plan 1 · 1.2 | passed both runs |
| test.plan_1.test_task_2.T.test_e | pass | moved | bookings | test/bookings/test_plan_1_task_2.py | plan 1 · 1.2 | passed both runs |
| test.plan_1.test_task_3.T.test_m | fail | real bug | whole-app | test/whole_app/test_plan_1_task_3.py | plan 1 · 1.3 | fails twice the same way (ValueError not raised): booking.book accepts night 0, and booking.py still exists, so the project is wrong, not the Check; stays red |
| test.plan_1.test_task_3.T.test_n | fail | unclear | whole-app | test/whole_app/test_plan_1_task_3.py | plan 1 · 1.3 | red because docs/rates.txt was deleted in b4edc8b as "the old rates page", but no other rates page exists: unclear whether users must still see every room's rate; moved unchanged |
| test.plan_2.test_task_1.T.test_f | pass | moved | rooms | test/rooms/test_plan_2_task_1.py | plan 2 · 2.1 | passed both runs |
| test.plan_2.test_task_1.T.test_g | fail | repaired | rooms | test/rooms/test_plan_2_task_1.py | plan 2 · 2.1 | opens plan/plan-2/demos/rooms.html, deleted in b4edc8b; it still protects that every room of the app is on the rooms page, so it reads a copy restored from b4edc8b^ |
| test.plan_2.test_task_2.T.test_h | fail | unclear | bookings | test/bookings/test_plan_2_task_2.py | plan 2 · 2.2 | sorted removed (its sample bookings file was deleted in b4edc8b), then asked back in the PR; it never passed (6 != 3 at 9e573ef too), so it cannot be repaired to pass while demanding the same: moved unchanged and red |
| test.plan_2.test_task_2.T.test_guard | skipped | last result | whole-app | | run-only · plan 2 | run-only guard of plan 2, skipped since plan 2 is done |
| test.test_rules.Rules.test_i | pass | sorted in | prices | test/test_rules.py | by hand | ordinary test, stays where it is |
| test.test_rules.Rules.test_j | pass | sorted in | bookings | test/test_rules.py | by hand | ordinary test, stays where it is |
| test/plan_2/words_run.py | not run | moved, not run | rooms | test/rooms/plan_2_words_run.py | plan 2 · 2.1 | proof run that needs a real model run |
