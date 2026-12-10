# Rule 7: two parallel Tasks add Checks to the same Coverage Map

`python3 -m test.plan_35.practice_run prepare conflict` builds a one-set project where Task 7.1's Checks are merged into
the Plan Branch `cross/plan-7`, and Task 7.3's branch `cross/plan-7-task-3` (checked out) added a row to the same
`test/coverage/booking.md`. Taking in the Plan Branch (`git merge cross/plan-7`) conflicts only in that map.
`expected/` is the resolution rule 7 asks for: every row from both sides, and the history rows in date order
(7.3's row of 2026-12-09 before 7.1's row of 2026-12-10).
