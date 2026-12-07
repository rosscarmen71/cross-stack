# Spec: Restore the principles

## Behaviors
- **Given** Task 17.3 is done, **when** this is checked, **then** it holds: All 15 missing and 6 partial rows for the principles in `plan/plan-17/demos/06-behavior-audit.html` are kept.
- **Given** Task 17.3 is done, **when** this is checked, **then** it holds: The 23 principles with `disable-model-invocation: true` keep it, and `principle-separate-before-serializing-shared-state` stays without it.
- **Given** Task 17.3 is done, **when** this is checked, **then** it holds: Every folder name and `name:` field is unchanged, so the cross skills still find each principle.

## Rules
- **NN1:** a Judge lists each original's behaviors and finds none missing or partial, apart from the changes plan 17 approves.
- **NN2:** the Markdown has no Cursor-only instruction, and the scripts no Cursor path or command.
- **NN3:** every skill, agent or file named exists in this repo or in Claude Code, or is on plan 17's in-scope list. Task 17.10 checks that they all exist.
- The text uses no word in the sense `GLOSSARY.md` says to avoid.
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Examples
| Input | Expected output |
|-------|-----------------|
| Read `principle-fix-root-causes` | Says to suspect saved state when a failure appears only after a restart |
| Compare the 24 folder names before and after | Identical |
| principle-fix-root-causes | Kept: "- When something fails only after a restart, suspect persisted state first: config files, caches, lock files, serialized state." |
| principle-sequence-verifiable-units | Kept: "Rebase onto clean trunk first so every check measures against the real baseline." |
| principle-explain-the-number | Kept: "For a performance number, run the full procedure with the [benchmark-checklist](../benchmark-checklist/SKILL.md) skill." |

## Not shown in the demo
- The slides show a few of the edited lines, not all of them. The "after" wording is an example: what must hold is its meaning and the rules above.
- How long a live run takes and what it costs.
