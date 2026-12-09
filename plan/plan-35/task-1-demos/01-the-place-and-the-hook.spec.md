# Spec: The Builder Tests place and the hook

## Behaviors

- **Given** a project with no Builder Tests place recorded, **when** `/cross-verification` builds its layer, **then** it picks the place by rule 8, writes the two lines by rule 9, and runs the command once to confirm no Check ran.
- **Given** a place already recorded, **when** `/cross-verification` runs again, **then** it changes neither line.
- **Given** a one-set project, **when** `one-set.md` sorts unlisted tests, **then** it skips every file in the Builder Tests place, and `List all` prints none of them.
- **Given** a builder-tests command that also runs a Check, **when** the Handler confirms it, **then** it narrows the command until no Check runs, and changes no Check.

## Sample calls

Paths file used: `test/` (or, for one set, `test/coverage` and `test/booking`), `command: python3 -m pytest`, `builder-tests: python3 -m pytest builder-tests -q`. File list: the Task's files plus `builder-tests/`.

| Agent | Call | Answer |
|---|---|---|
| builder | Write `builder-tests/test_booking.py` | allowed |
| builder | Bash `python3 -m pytest builder-tests -q` | allowed |
| builder | Bash `python3 -m pytest builder-tests -q -k times` | allowed |
| builder | Bash `python3 -m pytest builder-tests test/booking -q` | refused: `test/booking` is part of the layer |
| builder | Bash `python3 -m pytest` | refused: only a judge runs Checks |
| builder | Bash `python3 -m pytest -q` | refused: only a judge runs Checks |
| builder | Read `test/booking/test_times.py` | refused |
| builder | Grep content in `test/` | refused |
| builder | Write `test/booking/test_mine.py` | refused: only a Verification Handler changes the layer |
| builder | Write `builder-tests/../test/booking/x.py` | refused |
| runner | the same calls | the same answers |
| Execution Agent | Bash `python3 -m pytest builder-tests -q` | refused: it never runs tests |
| any | a paths file with no `builder-tests:` line | every answer exactly as today |

## Examples of the place

| Project | Place |
|---|---|
| `src/booking.ts` and `src/booking.test.ts`, verification home `test/` | `src/**/*.test.ts` |
| Go, `booking_test.go` beside `booking.go` | `**/*_test.go` |
| Python, only `test/` | `builder-tests/` |
| This project | `builder-tests/` |
