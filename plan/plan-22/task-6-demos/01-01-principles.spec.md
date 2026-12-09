# Spec: Task 22.6 · The principles get back what they lost

## Behaviors
- **Given** the stack installed from the README with this Task built, **when** the user does: open principle-fix-root-causes, **then** 21 lines, everything pstack's has.
- **Given** the stack installed from the README with this Task built, **when** the user does: open principle-explain-the-number, follow its link, **then** The link opens benchmark-checklist.

## Rules
- Each of the 14 principles in demo 3 has every piece back. `principle-type-system-discipline` drops only its `typescript-best-practices` pointer.
- `principle-separate-before-serializing-shared-state` has `disable-model-invocation: true`, like every other principle.
- `principle-explain-the-number:14` links to `../benchmark-checklist/SKILL.md`, which exists.
- `create-verification-skill` and `maintain-verification-skill` name no `.cursor/skills/` folder.
- Every principle still has no `hooks:` line, so `test/plan_2/test_plan_level.py` still passes (NN10). A fresh agent finds 0 missing and 0 partial behaviors (NN1).

## Examples
| Input | Expected output |
|-------|-----------------|
| open principle-fix-root-causes | 21 lines, everything pstack's has. |
| open principle-explain-the-number, follow its link | The link opens benchmark-checklist. |

## Not shown in the demo
- The answers are shortened. Real ones are longer.
- The comparison with pstack, behavior by behavior, which a fresh agent does.
