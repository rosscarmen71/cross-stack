# Coverage Map: Whole app

**Area:** flows that cross Areas

**Run:** `python3 -m unittest discover -s test/whole-app -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/whole-app/test_flows.py::test_book_then_cancel | Booking a slot then cancelling it frees the slot | python3 -m unittest test.whole-app.test_flows.FlowsTest.test_book_then_cancel | test/evidence/whole-app/book-then-cancel/ | plan 1 · 1.4 |
| test/whole-app/test_flows.py::test_home_page_loads | The home page loads with no error | python3 -m unittest test.whole-app.test_flows.FlowsTest.test_home_page_loads | test/evidence/whole-app/home-page/ | cross-mode · 2027-01-08 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-10 | test/whole-app/test_flows.py::test_book_then_cancel | added | plan 1 · 1.4 | "Book, then cancel" |
| 2027-01-08 | test/whole-app/test_flows.py::test_home_page_loads | added | cross-mode · 2027-01-08 | https://github.com/example/booking/pull/7 |
