---
status: accepted
---

# Typed helpers carry the rules they inherit

Every agent may start Helpers, and every rule an agent is under must bind the Helpers below it, at every level. Claude Code does not apply an agent's hook or tool limits to the agents it starts, so a block stops at the first hand-off. A Helper of an agent that is under a block is therefore started as an agent type that has the same block built in, as `cross-runner-chef` already does. Rules a hook cannot check, such as never asking the user, go in the Brief.

Accepted on 2026-12-08 in a shorter form. The proposal also fixed three new agent types, and a worktree, branch and file list for each Helper. The plan that builds this decides those.

## Considered Options

- **Rules in the Brief only, with `general-purpose` Helpers.** Simplest, but nothing stops a nested agent from reading the Verification Layer.

## Consequences

- Checkers are the one exception, because they have to see the `Checks`. A Judge or Verification Handler started by a builder runs under its own rules, and only its verdict goes back.
- Limiting which agent types an agent may start through its `tools` list was not enforced when tested on Claude Code 2.1.337, so a block cannot rely on it.
- Extends ADR 0005.
