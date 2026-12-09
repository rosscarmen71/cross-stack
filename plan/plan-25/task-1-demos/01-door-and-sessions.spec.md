# Spec: Task 25.1: the door and sessions with you

## Behaviors
- **Given** the user types `/cross-design` with something new, **when** the session runs, **then** it follows `playbooks/new.md`: sharpen if vague, look, design via `architect` stopping before code, 2 or 3 designs on the page, push back once, picture plus story, offer `/cross-plan`.
- **Given** one question, **when** the session runs, **then** it follows `playbooks/one-question.md` and shows 2 to 4 choices, or 1.
- **Given** a request that is not a design question, **when** `SKILL.md` reads it, **then** it says so, names what fits, and stops.
- **Given** a session with the user, **when** it shows a picture, **then** it writes one page in the temp folder that updates itself every 2 seconds and opens it once.

## Rules
- `SKILL.md` links to all four playbooks.
- The description has no "Use when", and `disable-model-invocation: true` is set.
- `SKILL.md` reads `principle-work-like-a-professional` at its start and names `principle-shaping-or-settled-work` at its steps.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-design one skill or two?` | 2 to 4 choices on the page |
| `/cross-design make Save green` | Says it is how a screen looks, names what fits, stops |

## Not shown in the demo
- The exact description and door row wording are defaults the user can change at review.
- Live runs and judges' scorecards.
