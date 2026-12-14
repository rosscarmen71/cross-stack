# Spec: PR Review rounds

## Behaviors
- **Given** a reviewer sends back `Broken: <rule> · "<line text>"`, **when** the builder fixes the description, **then** it deletes that line and appends it to `broken-lines.md`.
- **Given** a fresh reviewer, **when** it starts, **then** it gets `broken-lines.md` and sends back any of those lines that came back reworded.
- **Given** the review at the `fix attempts` limit still sends back, **then** the user is asked, with the disputed lines, instead of another round.

## Examples
| Input | Expected output |
|-------|-----------------|
| Round 1: "History pages load in 7 s instead of 15 s." not proven | line deleted; `broken-lines.md` has it |
| Round 2: fresh reviewer, nothing else broken | `ok` |
| Round 2 sees "about twice as fast" | sent back as a reworded disputed line |
| Round 4 still sends back | question to the user |

## Not shown in the demo
- The question's exact wording follows today's open-dispute question.
