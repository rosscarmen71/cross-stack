---
status: superseded by ADR-0032
---

# Plan dependencies are enforced when /cross-execute runs

A plan records its `Depends-on Plans` on its own line under the header, proposed by `/cross-plan` in step 4 and confirmed by the user. `/cross-execute` checks it in step 1, before it confirms the plan id or creates a branch. It refuses a plan when a listed plan is not `done`, or when an `in progress` plan's Road Map file scopes overlap this plan's. It names the blocker and sets the plan to `Queued`. At the start and end of every run, it lists queued plans whose blockers are now `done` or `discarded` and asks the user about each. A queued plan never starts without the user's yes. We chose to check only when `/cross-execute` runs because plan statuses such as `discarded` are often set by hand, and a background watcher would be a new long-running process for a rare event.

## Consequences

- A blocker discarded by hand is noticed only at the next `/cross-execute` run, not when it is discarded.
- An overlap with a running plan blocks a plan even when neither lists the other.
