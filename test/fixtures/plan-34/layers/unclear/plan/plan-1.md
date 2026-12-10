# Plan: Greet people

**id:** 1  ·  **Date:** 2026-12-09  ·  **Status:** approved

## Goal
`greet.py` greets a person by name.

## Final State
`python3 greet.py Sam` prints a greeting for Sam.

### Final Verification
- `python3 greet.py Sam` prints `Hello, Sam!`.
- The greeting reads its name from the command line, never from a file.
- Each greeting is logged with the time it was made.
- 🟡 The greeting feels friendly: `plan/plan-1/demos/01-greeting.md`.

## Road Map

| id | Title | After this you can | Sub-plan | File scope | depends-on | Parallel |
|----|-------|--------------------|----------|------------|------------|----------|
| 1.1 | Greet by name | run `python3 greet.py Sam` | | `greet.py` | | no |
