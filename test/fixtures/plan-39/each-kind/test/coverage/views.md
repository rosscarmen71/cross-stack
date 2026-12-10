# Coverage Map: views

**Area:** the week view and its PDF export

**Run:** `python3 -m unittest discover -s test/views -t .`

## Checks

| Check | Requires today | Run | Evidence | Labels |
|---|---|---|---|---|
| test/views/test_views.py::Views.test_calendar_looks_right | The week view looks right | python3 -m unittest test.views.test_views.Views.test_calendar_looks_right | test/evidence/views/test_calendar_looks_right/ | plan 1 · 1.3 |
| test/views/test_views.py::Views.test_pdf_export | The week can be exported as a PDF | python3 -m unittest test.views.test_views.Views.test_pdf_export | test/evidence/views/test_pdf_export/ | plan 1 · 1.3 |

## History

| Date | Check | What happened | By | Why |
|---|---|---|---|---|
| 2026-12-01 | test/views/test_views.py::Views.test_calendar_looks_right | added | plan 1 · 1.3 | Task 1.3 |
