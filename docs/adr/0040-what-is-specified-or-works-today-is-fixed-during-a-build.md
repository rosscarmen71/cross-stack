---
status: accepted
---

# What is specified, or works today, is fixed during a build

When a design does not work as planned, a run may change only what is not fixed. Fixed is everything the plan specifies, and everything that works today and that the plan does not say to change. The run finds another way that keeps it, and asks only at a `Dead End`. For the rest, a `Major Change` is asked about in `Hands-on`, and made and reported first in `Hands-off`. Anything smaller is made and reported. We chose this because a specification is not the run's to trade away, and the user should not have to write down everything that must stay the same.

This sharpens the rule for repairs in [ADR 0026](0026-deep-modules-lead-while-shaping-less-is-more-once-settled.md). The rest of that record stands.

## Considered Options

- **Ask about what the user would notice.** Things they never notice, such as who can open their data, can be extremely important.
- **Ask about big changes.** Size says little: a rename in 40 files is safe, and one line can change how everything is saved.
- **Ask whenever something specified is in the way.** It treats the specification as open to trade, when there is usually another way.
- **Only what the plan says is fixed.** The user would have to list everything that must stay the same.

## Consequences

- The file list of a `Task` is not a specification, because the user does not choose it. A run may change another file when a repair needs it, and says so in the PR. Today it stops and asks.
- What the plan puts out of scope or forbids is a specification.
- Whether a change is major is the agent's judgment, guided by the definition in `GLOSSARY.md`.
- In both modes, a run asks before anything that cannot be undone, as pstack does.
