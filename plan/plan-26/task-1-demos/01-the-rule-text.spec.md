# Spec: The rule text

## Behaviors
- **Given** the Task is built, **when** any of `grill-what`, `grill-how`, `grill-non-negotiables` or `grilling` starts, **then** it prints `📖 Applying principle-<name>` for `principle-get-specific`, `principle-clarify-first`, `principle-prefer-visual-explanation` and `principle-ask-only-real-choices`, before its first round.
- **Given** `/grill-how` on "give each event in my calendar a color", **when** it asks its rounds, **then** every question that can be drawn has a drawing, no question asks about a file or field name, and its Return ends with **I decided these**.

## Rules
- `skills/principle-ask-only-real-choices/SKILL.md` is the text on slide 1, word for word.
- Every changed passage is the "After" text on slides 2 to 10, word for word. Every other line of each file is unchanged and in the same order.

## Examples
| Input | Expected output |
|-------|-----------------|
| `grep -c "found by a sub-agent" skills/grill-how/SKILL.md` | 0 |
| `grep -c "dispatch a sub-agent" skills/grill-*/SKILL.md skills/third-party/matt_pocock/grilling/SKILL.md` | 0 in each |

## Not shown in the demo
- The `docs/principles.md` entry and pictures, the catalogue row, and the old tests' new limits, which follow the plan's `How`.
