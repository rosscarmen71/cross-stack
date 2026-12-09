# Coverage Map: Booking

**Area:** opening hours and the slots a customer can book
**Run:** `python3 -m unittest discover -s test/booking -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/booking/test_slots.py::test_one_slot_per_opening_hour | one slot per opening hour | `python3 -m unittest test.booking.test_slots` | `test/evidence/booking/test_one_slot_per_opening_hour/` | by hand |
| test/booking/test_labels.py::test_label_has_two_digits | `label(9)` is `09:00` | `python3 -m unittest test.booking.test_labels` | `test/evidence/booking/test_label_has_two_digits/` | plan 7 · 7.1 |
| test/booking/test_prices.py::test_price_before_noon | `price(9)` is 10 | `python3 -m unittest test.booking.test_prices` | `test/evidence/booking/test_price_before_noon/` | plan 7 · 7.3 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-01 | test/booking/test_slots.py::test_one_slot_per_opening_hour | sorted in | by hand | it was there before the one set |
| 2026-12-09 | test/booking/test_prices.py::test_price_before_noon | added | plan 7 · 7.3 | Task 7.3: prices |
| 2026-12-10 | test/booking/test_labels.py::test_label_has_two_digits | added | plan 7 · 7.1 | Task 7.1: slot labels |
