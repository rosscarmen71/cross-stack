# Spec: Nothing lost

## Behaviors
- **Given** pstack 0.15.36's `why`, `architect`, `arena` and the 14 principles in the demo, **when** a fresh agent lists every behavior of each original and looks for it in the copy, **then** it finds each one, apart from the differences listed in the demo.
- **Given** pstack's reference files for `why` (12) and `architect` (3), **when** the copies are listed, **then** each reference file is there, and every link to one works.
- **Given** `principle-separate-before-serializing-shared-state`, **when** its settings are read, **then** it has the same switch as the other principles.

## Rules
- A restored copy differs from pstack 0.15.36 only on lines that name Cursor-only things, glossary words to avoid, things that are left out, and the four deliberate differences.
- `principle-redesign-from-first-principles` keeps "or feature".
- `blast-radius` keeps its quick look at PRs and commits in place of `why`.

## Examples
| Input | Expected output |
|-------|-----------------|
| `why`'s section "Operating Posture" in pstack | present in the copy |
| `architect`'s 8 warning signs in `references/design-red-flags.md` | present, and linked from its main file |
| `arena` line 19 | ends with a pointer to the shared notes in place of poteto-mode's Subagents section |
| `principle-type-system-discipline` | everything back except the `typescript-best-practices` pointer |

## Not shown in the demo
- The new skills: they come in whole, so there is nothing to restore. The same fresh-agent comparison covers them.
- The exact wording of each restored line.
