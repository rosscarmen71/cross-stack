---
status: accepted
---

# A plan waits for what it needs, and plans that share a file run one at a time

A plan lists its `Depends-on Plans` and why it needs each one. `/cross-plan` works the list out, and approving the plan approves it. `/cross-execute` checks it before it builds anything. If a needed plan is not finished, the user chooses between building that one first and not now. If a plan being built edits the same file, the new plan cannot start at all. We chose this because a plan built on one the user has not approved may have to be redone, and two plans editing the same file at once always leaves edits to fit together. This replaces [ADR 0012](0012-plan-dependencies-are-enforced-when-cross-execute-runs.md).

Changed by [ADR 0039](0039-only-the-user-brings-a-plan-into-the-project.md): the user could first choose to start anyway, and a `hands-off` run could merge a plan by itself. The user may want a setting for starting early later.

## Considered Options

- **Let the user start a plan before the one it needs is merged.** It helps when the list is wrong or outdated, but the user prefers to wait, and a wrong list can be corrected.
- **Warn about a shared file and let the user start anyway.** Faster, but the user wants such plans to run one at a time.
- **A paused plan keeps its turn.** It would never have to redo an edit, but one forgotten plan could hold up every plan that edits the same file.
- **Wait only for the `Task` that is needed.** Less waiting, but more to track, and the user would not have approved the finished result yet. The user may want to change this later.

## Consequences

- A paused plan gives up its turn. It cannot resume until the plan that shares its file finishes, and then it takes in the changes.
- A plan that is only approved holds nothing up by sharing a file.
- A needed plan is finished when the user has approved the whole plan and it is merged. The user is then asked whether to start the waiting plan.
- In a `Hands-off` run, a waiting plan the user already asked to run starts by itself once the user merges the plan it needs.
- When a needed plan is discarded, the waiting plan cannot be built until the user changes it, moves the missing part into it or discards it too. A plan discarded by hand is noticed only the next time a plan is run or written.
