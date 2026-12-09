# Coverage Map: Lending

**Area:** lending, returning and reserving books

**Run:** `python3 -m unittest discover -s test/lending -t . && python3 -m unittest test.test_returns`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/lending/test_lending.py::test_already_lent_refused | A book already lent cannot be lent again | python3 -m unittest test.lending.test_lending.LendingTest.test_already_lent_refused | test/evidence/lending/test_already_lent_refused/ | plan 1 · 1.2 |
| test/lending/test_lending.py::test_limit_5 | A member can borrow at most 5 books at once | python3 -m unittest test.lending.test_lending.LendingTest.test_limit_5 | test/evidence/lending/test_limit_5/ | plan 1 · 1.2; plan 2 · 2.1 |
| test/lending/test_lending.py::test_due_date | A loan is due 14 days after it starts | python3 -m unittest test.lending.test_lending.LendingTest.test_due_date | test/evidence/lending/test_due_date/ | plan 2 · 2.1 |
| test/test_returns.py::test_return_makes_book_available | A returned book can be lent again | python3 -m unittest test.test_returns.ReturnsTest.test_return_makes_book_available | test/evidence/lending/test_return_makes_book_available/ | by hand |
| test/lending/test_lending.py::test_reserved_book_only_for_member | A reserved book is lent only to the member who reserved it | python3 -m unittest test.lending.test_lending.LendingTest.test_reserved_book_only_for_member | test/evidence/lending/test_reserved_book_only_for_member/ | plan 3 · 3.1 |
| test/lending/test_fines.py::test_late_fine_10_cents_a_day | A late book costs 10 cents a day after its due date | python3 -m unittest test.lending.test_fines.FinesTest.test_late_fine_10_cents_a_day | test/evidence/lending/test_late_fine_10_cents_a_day/ | plan 4 · 4.1 |
| test/lending/test_fines.py::test_readme_unchanged_while_plan_4_is_built | README.md does not change while plan 4 is built | python3 -m unittest test.lending.test_fines.Plan4GuardTest.test_readme_unchanged_while_plan_4_is_built | test/evidence/lending/test_readme_unchanged_while_plan_4_is_built/ | run-only · plan 4 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-11-10 | test/lending/test_lending.py::test_already_lent_refused | added | plan 1 · 1.2 | "lending a book that is already lent raises ValueError" |
| 2026-11-10 | test/lending/test_lending.py::test_limit_3 | added | plan 1 · 1.2 | "at most 3 books at once" |
| 2026-11-10 | test/lending/test_lending.py::test_card_needed | added | plan 1 · 1.2 | "Lending needs a card number" |
| 2026-11-15 | test/test_returns.py::test_return_makes_book_available | sorted in | by hand | found unlisted, left unchanged |
| 2026-11-20 | test/lending/test_lending.py::test_limit_3 | removed | plan 2 · 2.1 | What Changes: "A member can borrow up to 5 books at once. Today 3." Replaced by test_limit_5 |
| 2026-11-20 | test/lending/test_lending.py::test_limit_5 | added | plan 2 · 2.1 | replaces test_limit_3 |
| 2026-11-20 | test/lending/test_lending.py::test_card_needed | removed | plan 2 · 2.1 | What Changes: "Lending no longer needs a card number." |
| 2026-11-20 | test/lending/test_lending.py::test_due_date | added | plan 2 · 2.1 | "records the due date day + 14" |
| 2026-11-28 | test/lending/test_lending.py::test_reserved_book_only_for_member | added | plan 3 · 3.1 | "A reserved book is lent only to the member who reserved it" |
| 2026-12-05 | test/lending/test_fines.py::test_late_fine_10_cents_a_day | added | plan 4 · 4.1 | "10 cents a day after the due date" |
| 2026-12-05 | test/lending/test_fines.py::test_readme_unchanged_while_plan_4_is_built | added | run-only · plan 4 | "README.md does not change" holds only while plan 4 is built |
