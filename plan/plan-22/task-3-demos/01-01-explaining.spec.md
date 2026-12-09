# Spec: Task 22.3 · Explaining to you: bro, ketchup and teach

## Behaviors
- **Given** the stack installed from the README with this Task built, **when** the user does: /teach how /cross-map works, **then** A plain explanation built from `how` and the commits behind it.
- **Given** the stack installed from the README with this Task built, **when** the user does: /bro, **then** The last message again, with no jargon.
- **Given** the stack installed from the README with this Task built, **when** the user does: /ketchup, **then** What changed since your last message, and every item waiting for you.

## Rules
- All three have `disable-model-invocation: true` (NN4). `teach` is marked 🟡 as uncertain in `ADAPTED.md`, because it may change when `/cross-teach` is built.
- `teach` names no `why`, and gets the history behind the code from commits and PRs.
- A fresh agent finds 0 missing and 0 partial behaviors against pstack 0.15.36, apart from the change to `teach` (NN1). No Cursor-only or left-out name remains (NN2).

## Examples
| Input | Expected output |
|-------|-----------------|
| /teach how /cross-map works | A plain explanation built from `how` and the commits behind it. |
| /bro | The last message again, with no jargon. |
| /ketchup | What changed since your last message, and every item waiting for you. |

## Not shown in the demo
- The answers are shortened. Real ones are longer.
- The comparison with pstack, behavior by behavior, which a fresh agent does.
