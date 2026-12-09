# Coverage Map: Payments

**Area:** paying for a booking

**Run:** `python3 -m unittest discover -s test/payments -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/payments/test_pay.py::test_pay_by_card | A booking can be paid by card | python3 -m unittest test.payments.test_pay.PayTest.test_pay_by_card | test/evidence/payments/pay-by-card/ | plan 4 · 4.1 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2027-02-01 | test/payments/test_pay.py::test_pay_by_card | added | plan 4 · 4.1 | "Pay by card" |
