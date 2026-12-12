# Spec: /cross-survey listed as a door

## Behaviors
- **Given** `rules/cross-doors.md`, **when** it is read, **then** "The doors" has a row `| /cross-survey | Write a survey you send to people for their views |`, in the format of the other rows, and "Offers" says it is never offered, only the user or a `Survey:` ticket opens it, and no other skill creates a survey. (Slide 11.)
- **Given** the README, skill catalogue, "picking a skill" and architecture pages, **when** they list the doors, **then** `/cross-survey` is among them, marked never offered.

## Rules
- Every skill folder is a door or a part, and every door is locked (`test/test_doors.py`).

## Examples
| Input | Expected output |
|-------|-----------------|
| A chat where a survey would fit | Claude does not offer `/cross-survey` |

## Not shown in the demo
- The exact wording of each docs line, written in the build.
