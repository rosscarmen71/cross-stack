---
status: accepted
---

# An old problem holds up a plan only if the plan needs that part

A `Check` can go wrong without the run causing it: it was already failing, its result changes with nothing changed, or it cannot run. `/cross-execute` then does what pstack does. A problem in a part the plan needs is dealt with now, and the plan is not finished until it is. A problem anywhere else does not hold the plan up, and is reported. We chose this because the user wants bugs handled as pstack handles them, and accepts that a plan can finish while an unrelated `Check` is not passing.

## Considered Options

- **Finish only when every `Check` passes.** Safest, but an expired sign-in for one part would hold up work on another.
- **Always finish, with a warning.** New work could be accepted that nobody was able to check.
- **Fix every old bug that is found.** It pulls a run away from what the user asked for.
- **Tell the user about every problem right away.** pstack interrupts only for a real decision, or for something it cannot get past alone.

## Consequences

- A failing `Check` is run once more, only to find out whether its result changes. It is never run until it passes, and never switched off.
- An old bug the plan needs fixed is fixed without asking, separately from the plan's own work. Any other old bug becomes a ticket, which is an addition to pstack.
- pstack has no rule for an unrelated `Check` that cannot run. It is treated like any other unrelated problem, and never counts as a pass.
- How any of this appears in PRs is not settled here.
