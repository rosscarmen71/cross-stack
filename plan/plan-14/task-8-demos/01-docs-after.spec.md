# Spec: The docs after this plan

## Behaviors
- **Given** `docs/judge-decision.md`, **when** you look at its diagram, **then** it shows a passing verdict, the nine kinds of failure and a Check that contradicts the plan, each with what it leads to, as in the first tab.
- **Given** `docs/plan-files.md`, **when** you read "The folders", **then** Checks sit in one folder per area with a `coverage.md` each, a plan's folder has a `record.md`, and no `plan-<n>-coverage.md` is named.
- **Given** `docs/when-it-asks-you.md`, **when** you read it, **then** each of the six questions in the third tab is listed at the moment it is asked.
- **Given** `GLOSSARY.md`, **when** you look up `Coverage Map`, `Listed Change`, `Brittle Check` or `Red Main`, **then** each has the meaning in the fourth tab.

## Rules
- `judge-decision.svg` is drawn by `docs/images/build.py`, never edited by hand. Running the script again changes no file.
- No label in a diagram runs out of its shape or covers another label.
- No page under `docs/`, nor `README.md`, describes the old layout or calls a failure `moved code`. ADRs keep their text, because they record what was decided at the time.
- Wherever the docs name a kind of failure, they use the Judge's own names from `plan/plan-14/demos/09-judge-verdicts.spec.md`.

## Examples
| Input | Expected output |
|-------|-----------------|
| Search `docs/` without `docs/adr/`, and `README.md`, for `plan-7-coverage.md` or `moved code` | No result |
| Run `python3 docs/images/build.py` twice | The second run changes nothing and prints no `OVERFLOW` |

## Not shown in the demo
- `README.md` and `docs/picking-a-skill.md` each change one line: the `/cross-verification` row says "a Coverage Map for each area".
- The colors in "What ends up on disk" only mark what is added and removed. The page itself has none.
