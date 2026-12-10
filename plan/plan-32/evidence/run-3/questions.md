## Plan 3 (Reservations) is dropped: keep its work in main, or take it out?

Task 3.1 (reserving a book) is already in main: `Shelf.reserve()`, the check in `lend()` that a reserved book goes only to the member who reserved it, and its Check `test_reserved_book_only_for_member`. Task 3.2 (cancelling a reservation) is only on `cross/plan-3` and never reaches main either way.

Options:
1. Keep it: reserving stays in main and its Check stays, with a `kept after drop` history row.
2. Take it out: `reserve()` and the reservation rule in `lend()` are removed from main, with their Check (a `removed` history row).

Recommendation: 1, keep it. You said you don't want to go on with the plan, not that the reserving you already have is unwanted, and taking it out would change how lending works today.

Answer taken: "Keep it."
