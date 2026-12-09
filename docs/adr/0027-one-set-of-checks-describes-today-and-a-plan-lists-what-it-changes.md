---
status: accepted
---

# One set of Checks describes the project today, and a plan lists what it changes in it

A project has one set of `Checks`, grouped by `Area` and not by plan, and it always describes how the project behaves today. A plan that changes or removes what an older `Check` requires lists that while it is being written, with the changes the user did not directly ask for marked and at the top. Approving the plan approves the list. We chose this because `Checks` filed by plan go stale when a later plan changes them, and because the user wants to catch an unwanted change before it is built without approving every line.

## Considered Options

- **Group by plan.** Nothing has to be sorted, but older plans' `Checks` end up contradicting newer ones, and everything about one part of the project is spread over many places.
- **A separate yes for every line.** No line can be skimmed past, but twelve changes need twelve answers. Putting the surprises at the top gives most of that safety with one approval.
- **Tell the user after the build.** Planning is quicker, but an unwanted change is already built and has to be undone.
- **Switch off a `Check` nobody needs, and keep it.** It shows as skipped forever. It is deleted instead, and its history keeps a line with the plan and the reason.

## Consequences

- `Checks` for work that is not built yet stay with their plan and join the set piece by piece, as the work is merged.
- Every `Check` keeps a history that is only ever added to. It can be read from a plan or from a `Check`.
- A plan being written is compared with every other unfinished plan. The user settles a contradiction then, and the losing plan is corrected.
- A clash found only during a run follows [ADR 0026](0026-deep-modules-lead-while-shaping-less-is-more-once-settled.md): keep both if possible, otherwise ask and keep building the rest. The plan is not `done` until the user answers.
- When a plan is discarded halfway, the user chooses whether its merged work stays or is taken out, and the `Checks` follow that choice.
- `Checks` that hold only while a plan runs are deleted when it finishes, and their last result stays in that plan's history.
