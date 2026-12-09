# Spec: Task 24.2, the pointers

## Behaviors
- **Given** Task 24.2 is done, **when** /cross-plan reaches steps 3, 3.1, 4, 4.1 or 4.4, **then** it prints `📖 Applying principle-shaping-or-settled-work`.
- **Given** grill-how asks a question about how pieces are arranged, **when** it asks, **then** it reads rule 1 first and prints its 📖 line. For other questions it does not.
- **Given** /cross-verification at step 4 item 3, **when** it decides on helpers, **then** it follows `principle-use-helpers-on-purpose`.
- **Given** /cross-research at step 4 or 6 of either scope playbook, **when** it starts researchers or the Link Checker, **then** the step names rule 2 or rule 3, and what it does is unchanged.

## Rules
- Additions only, in the files of this Task's scope.
- `docs/principles.md` has an entry with the six usual parts and an index row for `principle-shaping-or-settled-work`.

## Examples
| Input | Expected output |
|-------|-----------------|
| `grep -c "principle-use-helpers-on-purpose" skills/cross-research/playbooks/scope-narrow.md` | 1 |
| `grep -c "principle-maker-never-has-the-last-word" skills/cross-research/playbooks/scope-broad.md` | 1 |
| A step in `skills/cross-execute/` | Unchanged |

## Not shown in the demo
- Exact line breaks may differ from the slides.
