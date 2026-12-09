# Spec: One run of each kind

A sample one-set project, `test/fixtures/plan-39/each-kind/`, with one Check of each kind, and the Run Record one run of `python3 test/record_run.py --twice` must leave there. The Run Record has no screen, so this spec is the demo.

## Behaviors

- **Given** the sample project, **when** `python3 test/record_run.py --twice` runs in it, **then** `test/evidence/run-record.json` holds exactly the eight entries below, in the order the Checks were collected, and `test/evidence/runs/` holds one copy.
- **Given** the same project, **when** `python3 test/record_run.py` runs without `--twice`, **then** the flaky Check's entry is `pass` or `fail`, never `untrusted`, and every other entry is as below.
- **Given** a run with `--task 1.2`, **when** it finishes, **then** only the two Checks labelled `· 1.2` in the sample's map changed their `ran_at`, and `whole_run` is unchanged.
- **Given** the run finished, **when** `git status --porcelain` runs, **then** it prints nothing.

## Rules

- Every entry has every field of demo 05's Rules, even when empty.
- `reason` is plain words and starts with what happened: `crashed:`, `skipped:`, `missing tool:`, `timed out:`, `passed, then failed`, `failed, then passed` or `you said yes on <date>`.

## Examples

| Check in the sample | Expected entry |
|-------|-----------------|
| `test_books_a_free_slot` passes | `result: pass`, `reason: ""`, `catches` and `misses` from its two description lines |
| `test_cancel_up_to_2_hours_before` asserts and fails with "expected cancel allowed at 2h, found refused" | `result: fail`, `message: "expected cancel allowed at 2h, found refused"` |
| `test_reads_the_price_list` opens a missing file | `result: could-not-run`, `reason: "crashed: FileNotFoundError: prices.csv"` |
| `test_old_guard` is skipped with "run-scoped guard of plan 1" | `result: could-not-run`, `reason: "skipped: run-scoped guard of plan 1"` |
| `test_pdf_export` needs `wkhtmltopdf`, which is not installed | `result: could-not-run`, `reason: "missing tool: wkhtmltopdf"` |
| `test_slot_clock` passes on the first run and fails on the second | `result: untrusted`, `reason: "passed, then failed"` |
| `test_calendar_looks_right` is a needs-human Check, with no yes recorded | `result: needs-human`, `evidence` is its picture's folder |
| `test_waits_forever` sleeps past `--limit 2` | `result: could-not-run`, `reason: "timed out: over 2 seconds"` |

## Not shown in the demo

- n/a. This spec is the demo.
