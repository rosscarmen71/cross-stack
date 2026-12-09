# Coverage Map: Booking

**Area:** making, changing and cancelling a booking

**Run:** `python3 -m unittest discover -s test/booking -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/booking/test_booking.py::test_book_a_free_slot | A free slot can be booked and shows as yours | python3 -m unittest test.booking.test_booking.BookingTest.test_book_a_free_slot | test/evidence/booking/book-a-free-slot/ | plan 1 · 1.2; plan 3 · 3.1 |
| test/booking/test_cancel.py::test_cancel_up_to_2_hours_before | Cancelling works up to 2 hours before | python3 -m unittest test.booking.test_cancel.CancelTest.test_cancel_up_to_2_hours_before | test/evidence/booking/cancel-2h/ | plan 3 · 3.2 |
| test/booking/test_waitlist.py::test_full_slot_offers_waitlist | A full slot offers the waiting list | python3 -m unittest test.booking.test_waitlist | test/evidence/booking/waitlist/ | by hand |
| test/whole-app/test_flows.py::test_book_then_cancel | Booking a slot then cancelling it frees the slot | python3 -m unittest test.whole-app.test_flows.FlowsTest.test_book_then_cancel | test/evidence/whole-app/book-then-cancel/ | plan 1 · 1.4 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-10 | test/booking/test_booking.py::test_book_a_free_slot | added | plan 1 · 1.2 | "A free slot can be booked" |
| 2026-12-10 | test/booking/test_cancel.py::test_cancel_up_to_24_hours_before | added | plan 1 · 1.3 | "Cancel up to 24 hours before" |
| 2026-12-10 | test/booking/test_guard.py::test_no_other_file_changes | added | run-only · plan 1 | "No other file changes" holds only while plan 1 is built |
| 2026-12-12 | test/booking/test_guard.py::test_no_other_file_changes | last result | run-only · plan 1 | passed |
| 2027-01-04 | test/booking/test_waitlist.py::test_full_slot_offers_waitlist | sorted in | by hand | found unlisted, left unchanged |
| 2027-01-20 | test/booking/test_booking.py::test_book_a_free_slot | reused | plan 3 · 3.1 | plan 3 asks for the same thing |
| 2027-01-20 | test/booking/test_cancel.py::test_cancel_up_to_24_hours_before | removed | plan 3 · 3.2 | "What Changes: 24 hours → 2 hours" |
| 2027-01-20 | test/booking/test_cancel.py::test_cancel_up_to_2_hours_before | added | plan 3 · 3.2 | replaces the 24-hour Check |
| 2027-01-21 | test/whole-app/test_flows.py::test_book_then_cancel | added | plan 4 · 4.1 | listed twice by mistake |
