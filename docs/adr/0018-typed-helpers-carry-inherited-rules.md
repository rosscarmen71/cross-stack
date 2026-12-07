---
status: proposed
---

# Typed helpers carry the rules they inherit

Every agent may start Helpers, and every rule an agent is under must bind them at every Nesting Depth. Claude Code does not apply an agent's hook to the agents it starts, so a rule that a hook enforces stops at the first hand-off. We therefore start Helpers as their own agent types, each with its own hook or tool list: `cross-helper-chef` below a sub-chef or runner, `cross-check-helper-chef` below a judge, `cross-verification-helper-chef` below a Verification Handler. Rules a hook cannot check, such as never asking the user, go in the Brief.

## Considered Options

- **Rules in the Brief only, with `general-purpose` Helpers.** Simplest, but nothing stops a nested agent from reading the Verification Layer or editing files on another Helper's list.
- **Keep the exemption by agent type at any depth.** It lets a Helper start a judge and receive more than a verdict, so a Helper may start only its own type.

## Consequences

- A judge or Verification Handler started by a sub-chef is the one exception: it runs under its own rules, and only its verdict goes back.
- Each writing Helper gets its own worktree, branch and file list, because the guard hook keys file lists by worktree.
- Extends ADR 0005.
