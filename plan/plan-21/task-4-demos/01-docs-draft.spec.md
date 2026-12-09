# Spec: The docs

## Behaviors
- **Given** `GLOSSARY.md`, **when** the user reads "Door", **then** it reads: "A skill that opens only when the user types its slash command, names it in words or says yes to an offer, or as a step of another `Door` the user already opened. Each has one job that no other `Door` does."
- **Given** `docs/adr/`, **when** the user opens the new record, **then** it reads as below.

## Rules
The new decision record, numbered after the highest number in `docs/adr/` when built:

> # Doors are locked, and opened by reading their instructions
>
> Every door sets Claude Code's `disable-model-invocation: true`, so Claude cannot start it by itself and its description leaves Claude's context. When the user names a door in words, says yes to an offer, or a step of an open door names it, Claude opens it by reading its `SKILL.md`, as `/cross-map` already did for `/cross-plan` and ADR 0011 for `/arena`. One always-loaded rules file, `rules/cross-doors.md`, lists the doors and says when to offer them, and a test fails for any skill not sorted into it.
>
> ## Considered Options
>
> - **A written rule only.** No lock, so the old "Use when…" descriptions and Claude's own judgment could still start a door now and then.
> - **The lock, plus a hook that checks the user's last message before a door's file is read.** No slips at all, but it would misread some real yeses ("sure, go ahead") and refuse them, and it is much more to build and keep working.

## Examples
| Input | Expected output |
|-------|-----------------|
| `grep -A1 '^\*\*Door\*\*' GLOSSARY.md` | the definition above |

## Not shown in the demo
- n/a
