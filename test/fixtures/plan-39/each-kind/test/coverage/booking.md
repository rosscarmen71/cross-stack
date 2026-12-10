# Coverage Map: booking

**Area:** booking, cancelling and the price list

**Run:** `python3 -m unittest discover -s test/booking -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/booking/test_booking.py::Booking.test_books_a_free_slot | A free slot can be booked and is yours | python3 -m unittest test.booking.test_booking.Booking.test_books_a_free_slot | test/evidence/booking/test_books_a_free_slot/ | plan 1 · 1.1 |
| test/booking/test_booking.py::Booking.test_cancel_up_to_2_hours_before | Cancelling is allowed up to 2 hours before | python3 -m unittest test.booking.test_booking.Booking.test_cancel_up_to_2_hours_before | test/evidence/booking/test_cancel_up_to_2_hours_before/ | plan 1 · 1.2 |
| test/booking/test_booking.py::Booking.test_old_guard | Nothing outside the booking files changed while plan 1 ran | python3 -m unittest test.booking.test_booking.Booking.test_old_guard | test/evidence/booking/test_old_guard/ | run-only · plan 1; plan 1 · 1.1 |
| test/booking/test_booking.py::Booking.test_reads_the_price_list | The price list is read from prices.csv | python3 -m unittest test.booking.test_booking.Booking.test_reads_the_price_list | test/evidence/booking/test_reads_the_price_list/ | plan 1 · 1.2 |
| test/booking/test_booking.py::Booking.test_slot_clock | A slot opens at its start time | python3 -m unittest test.booking.test_booking.Booking.test_slot_clock | test/evidence/booking/test_slot_clock/ | plan 1 · 1.1 |
| test/booking/test_booking.py::Booking.test_waits_forever | Booking answers before the time limit | python3 -m unittest test.booking.test_booking.Booking.test_waits_forever | test/evidence/booking/test_waits_forever/ | plan 1 · 1.1 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-01 | test/booking/test_booking.py::Booking.test_books_a_free_slot | added | plan 1 · 1.1 | Task 1.1 |
