# Plan: Slot booking

**id:** 1  ·  **Date:** 2026-12-01  ·  **Status:** done

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 1.1 | Book a slot | book a free slot | `plan/plan-1/task-1.md` | `src/booking.py`<br>`test/booking/` |  | no |
| 1.2 | Cancel and prices | cancel up to 2 hours before and see the prices | `plan/plan-1/task-2.md` | `src/booking.py`<br>`prices.csv` | 1.1 | no |
| 1.3 | The week view | see the week and export it as a PDF | `plan/plan-1/task-3.md` | `src/views/calendar.html`<br>`src/views/export.py` | 1.1 | no |
