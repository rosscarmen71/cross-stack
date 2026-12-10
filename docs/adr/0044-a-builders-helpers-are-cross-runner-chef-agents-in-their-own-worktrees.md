---
status: accepted
---

# A builder's helpers are `cross-runner-chef` agents in their own worktrees

Claude Code does not pass an agent's hook to the agents it starts, so [ADR 0018](0018-typed-helpers-carry-inherited-rules.md) has every helper started as an agent type that carries its starter's blocks, and leaves which types to the plan. A builder (`cross-execute-sub-chef`) starts every agent other than its one judge or Verification Handler as `cross-runner-chef`: helpers that write a part of its Task, lookups, and the agents of `arena`, `interrogate` and other skills a step names. `cross-runner-chef` already carries the builder's hook and cannot start agents, so a part too big for it goes back to the builder. Each writing helper works in its own worktree, `<task worktree>-h<k>`, which the hook holds to the Task's file list, and the builder reads each helper's diff before it merges it. A Verification Handler starts its helpers as `cross-verification-chef`, and the judge starts none.

## Considered Options

- **A new `cross-helper-chef` agent.** It would duplicate `cross-runner-chef` line for line and add an install step.
- **Helpers started as `cross-execute-sub-chef`.** They could start agents of their own, which their hook does not cover.
- **A hook in the settings file instead of in the agent types.** It would undo ADR 0018.
- **One shared worktree for all helpers.** One helper's half-done work would break another's runs.
