# Coverage Map: Lending

**Area:** lending books to members, with a limit per member and a card number

**Run:** `python3 -m unittest discover -s test/lending -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/lending/test_lending.py::LendingChecks.test_lending_a_lent_book_raises_value_error | lending a book already lent to one member to another raises `ValueError` | python3 -m unittest test.lending.test_lending.LendingChecks.test_lending_a_lent_book_raises_value_error | test/evidence/lending/test_lending_a_lent_book_raises_value_error/ | plan 1; plan 1 · 1.2 |
| test/lending/test_lending.py::LendingChecks.test_lent_book_counts_for_its_member | books lent to a member count against that member only: her 4th lend is refused, another member can still borrow | python3 -m unittest test.lending.test_lending.LendingChecks.test_lent_book_counts_for_its_member | test/evidence/lending/test_lent_book_counts_for_its_member/ | plan 1; plan 1 · 1.2 |
| test/lending/test_lending.py::LendingChecks.test_member_can_borrow_three_books | a member with a card can borrow 3 different books without an error | python3 -m unittest test.lending.test_lending.LendingChecks.test_member_can_borrow_three_books | test/evidence/lending/test_member_can_borrow_three_books/ | plan 1; plan 1 · 1.2 |
| test/lending/test_lending.py::LendingChecks.test_fourth_lend_to_a_member_raises_value_error | a 4th `lend` to a member holding 3 books raises `ValueError` | python3 -m unittest test.lending.test_lending.LendingChecks.test_fourth_lend_to_a_member_raises_value_error | test/evidence/lending/test_fourth_lend_to_a_member_raises_value_error/ | plan 1; plan 1 · 1.2 |
| test/lending/test_lending.py::LendingChecks.test_lend_with_empty_card_raises_value_error | `lend` with an empty `card` raises `ValueError` | python3 -m unittest test.lending.test_lending.LendingChecks.test_lend_with_empty_card_raises_value_error | test/evidence/lending/test_lend_with_empty_card_raises_value_error/ | plan 1; plan 1 · 1.2 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-09 | test/lending/test_lending.py::LendingChecks.test_lending_a_lent_book_raises_value_error | added | plan 1 · 1.2 | Final Verification: `lend(title, member, card)` marks the book lent to the member, and lending a book that is already lent raises `ValueError`. |
| 2026-12-09 | test/lending/test_lending.py::LendingChecks.test_lent_book_counts_for_its_member | added | plan 1 · 1.2 | Final Verification: `lend(title, member, card)` marks the book lent to the member, and lending a book that is already lent raises `ValueError`. The plan names no way to read who holds a book, so the member is observed through the per-member limit. |
| 2026-12-09 | test/lending/test_lending.py::LendingChecks.test_member_can_borrow_three_books | added | plan 1 · 1.2 | Final Verification: a member can borrow at most 3 books at once: a 4th `lend` raises `ValueError`. |
| 2026-12-09 | test/lending/test_lending.py::LendingChecks.test_fourth_lend_to_a_member_raises_value_error | added | plan 1 · 1.2 | Final Verification: a member can borrow at most 3 books at once: a 4th `lend` raises `ValueError`. |
| 2026-12-09 | test/lending/test_lending.py::LendingChecks.test_lend_with_empty_card_raises_value_error | added | plan 1 · 1.2 | Final Verification: lending needs a card number: `lend` with an empty `card` raises `ValueError`. |
