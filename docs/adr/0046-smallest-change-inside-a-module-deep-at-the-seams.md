---
status: superseded by ADR-0026
---

# Smallest change inside a module, deep at the seams

Two rules pull against each other: "pick the smallest change that works" (plan 7, `principle-subtract-before-you-add`, `principle-laziness-protocol`) and "offer the deep option first and recommend it" (`principle-deep-modules`, plan 8). We split them by where the change lands. Inside one module, where no interface changes, the smallest change that works wins. At a Foundation Change (a module is added, an interface changes, or behavior moves between modules), the deep option is offered first and recommended. During execution, an Execution Sub-agent that meets a Foundation Change its plan did not already decide stops and asks the user rather than choosing either way, because a decision about seams belongs to planning, not to one Task.

## Consequences

- A sub-agent can never use "smallest change" to add a shallow module or widen an interface; that is a Foundation Change and goes to the user.
- A sub-agent can never use "deep first" to refactor the inside of a module beyond what its Task needs.
