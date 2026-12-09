---
status: superseded by ADR-0029
---

# Slot budgets replace `Parallel entries`

`Parallel entries` counted Queue Entries, not agents, so judges, handlers and Helpers were uncounted and a run's real size was unbounded. We replace it with the Run Setting `Agents alive at once` (default 10), held by whoever starts the run and divided into slot budgets: every parent gives each agent it starts a share of its own budget in the Brief, and an agent with no free slot for a Helper does that piece itself. A sub-chef, judge or Verification Handler waits for a slot instead, because the agent that starts it may not do its work.

## Considered Options

- **A shared counter file that every agent updates.** Exact, but race-prone, and it breaks the rule that only the Execution Agent writes the plan's shared files.

## Consequences

- Every agent counts, including judges and Verification Handlers, which replaces the lines in ADR 0003 and ADR 0005 that said they do not.
