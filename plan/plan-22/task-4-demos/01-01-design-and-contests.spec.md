# Spec: Task 22.4 · Design, contests and long jobs

## Behaviors
- **Given** the stack installed from the README with this Task built, **when** the user does: /architect where should show-prototype's list of saved prototypes live?, **then** Grounds itself with `how`, then 2 or 3 designers on different models each sketch it. Warning signs are checked, and it recommends one with its reasons.
- **Given** the stack installed from the README with this Task built, **when** the user does: /swarm test every Plan View button, **then** "I'll start 6 helpers, one for each button, because each needs its own browser." Then one report.

## Rules
- `skills/architect/` has all 4 of pstack's files. It always uses several designers on different models, unless the change is really small.
- `skills/arena/SKILL.md:19` ends with its pointer, now to the Subagents section in `claude-code.md`.
- `swarm` tells the user how many helpers it will start and why, before it starts them.
- All six have `disable-model-invocation: true`. `architect` and `interrogate` get it back.
- `/cross-execute` still starts the helpers of an `arena` or `interrogate` as `cross-runner-chef`, and its existing tests still pass (NN10).
- `show-me-your-work` reads only the current project's chats (NN8).
- A fresh agent finds 0 missing and 0 partial behaviors against pstack 0.15.36, apart from the differences above (NN1). No Cursor-only or left-out name remains (NN2).

## Examples
| Input | Expected output |
|-------|-----------------|
| /architect where should show-prototype's list of saved prototypes live? | Grounds itself with `how`, then 2 or 3 designers on different models each sketch it. Warning signs are checked, and it recommends one with its reasons. |
| /swarm test every Plan View button | "I'll start 6 helpers, one for each button, because each needs its own browser." Then one report. |

## Not shown in the demo
- The answers are shortened. Real ones are longer.
- The comparison with pstack, behavior by behavior, which a fresh agent does.
