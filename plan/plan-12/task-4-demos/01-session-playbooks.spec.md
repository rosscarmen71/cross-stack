# Spec: The five session playbooks

## Behaviors
- **Given** a grill ticket, **when** its agent follows `grill.md`, **then** it asks in rounds with a recommended answer for each question, records the decision, and writes an ADR or glossary entry only when the decision is lasting.
- **Given** a prototype ticket, **when** its agent follows `prototype.md`, **then** it builds 2 or 3 throwaway variants in the map's `assets/`, shows them side by side, and closes the ticket only with the user's pick and reason.
- **Given** a research ticket, **when** its agent follows `research.md`, **then** the research runs in the background, the findings are saved and linked from the ticket, and the user is then grilled on them before the ticket closes.
- **Given** a plan ticket, **when** its agent follows `plan.md`, **then** it follows `/cross-plan` for that part of the map, adds a `- [map] <ticket name>: <link>` line to the plan's `context` for every decision the plan came from, and closes the ticket when the user approves the plan.
- **Given** an errand the agent can do, **when** its agent follows `errand.md`, **then** it does it and records the facts later sessions need.
- **Given** an errand the agent cannot do, **when** its agent follows `errand.md`, **then** it gives the user a checklist and closes the ticket only when the user says it is done.
- **Given** any session, **when** the user stops or does not decide, **then** what was made so far is kept in the ticket and the ticket is released.

## Rules
- Every playbook has the same sections: When To Use, Steps, Leaves Behind, Never.
- Every playbook starts by checking the ticket is claimed and ends by closing or releasing it with `map.py`.
- No playbook lets the agent write outside the folders the hook allows.

## Examples
| Input | Expected output |
|-------|-----------------|
| A prototype session where the user says "none of these" | The ticket stays open with the variants and the user's reason kept |
| A grill about a one-off choice | The decision is in the ticket; no ADR is written |


## Not shown in the demo
n/a
