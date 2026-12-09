# Spec: /cross-design, today and after

## Behaviors
- **Given** the stack after this plan, **when** the user types `/cross-design`, **then** the skill opens; before this plan there is no such skill.
- **Given** the stack after this plan, **when** `/cross-plan`, `/cross-execute`, `/cross-critique` or `/cross-mode` reach a step that names it, **then** they can open it by reading its `SKILL.md`.
- **Given** a `/cross-design` session, **when** it calls `architect`, **then** it uses only the parts that think (grounding, several designs, comparing), never the part that writes code.
- **Given** a finished session, **when** the user looks at the project, **then** no file in it has changed.

## Rules
- `/cross-design` is a door: listed in `rules/cross-doors.md` with its one job, locked with `disable-model-invocation: true`, and with no "Use when…" line in its description.
- It changes no code and writes no design file, glossary word or decision record.
- The steps of other skills that ask it are added by their own plans, not this one.

## Examples
| Input | Expected output |
|-------|-----------------|
| Today: "is this repo a mess?" | No door for it; `/architect` and `improve-codebase-architecture` exist but neither is the place for it |
| After: `/cross-design is this repo a mess?` | The temporary page from demo 02 |
| After: a builder meets an open design choice | Asks `/cross-design`, carries on (once Plan: Builds that solve problems adds that step) |

## Not shown in the demo
- The exact files the plan adds; that is settled in the `how`.
- The steps of other skills that ask `/cross-design`; those belong to their own plans.
