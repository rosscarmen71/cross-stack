# Spec: The five session playbooks

## Behaviors
- **Given** a grill ticket, **when** the chat follows `grill.md`, **then** it asks in rounds with a recommended answer for each question, records the decision, and writes an ADR or glossary entry only when the decision is lasting.
- **Given** a prototype ticket, **when** the chat follows `prototype.md`, **then** it runs `/cross-prototype`, and the ticket closes only when the user says the result is right, with their pick and reason.
- **Given** a prototype ticket and no `/cross-prototype` installed, **when** the chat follows `prototype.md`, **then** it says what the ticket waits for, frees it and stops.
- **Given** a research ticket, **when** the chat follows `research.md`, **then** the research runs in the background, the findings are saved on their own branch and linked, and the ticket closes without the user. The decision that rests on them is a separate ticket.
- **Given** the user has not said that `/cross-research` is ready, **when** a research ticket is ready, **then** it is not started, and the user is told it is waiting for that.
- **Given** a plan ticket, **when** the chat follows `plan.md`, **then** it follows `/cross-plan` for that part of the map, adds a `- [map] <ticket name>: <link>` line to the plan's `context` for every decision the plan came from, and closes the ticket when the user approves the plan.
- **Given** an errand the agent can do, **when** the chat follows `errand.md`, **then** it does it and records the facts later sessions need.
- **Given** an errand the agent cannot do, **when** the chat follows `errand.md`, **then** it gives the user a checklist and closes the ticket only when the user says it is done.
- **Given** any session, **when** the user stops or does not decide, **then** what was made so far is kept in the ticket and the ticket is freed.

## Rules
- Every playbook has the same sections: When To Use, Steps, Leaves Behind, Never.
- `SKILL.md` takes, closes and frees tickets. A playbook covers only the work in between, except research, which runs beside the chat's own ticket.
- No playbook lets the agent write outside the folders the hook allows.

## Examples
| Input | Expected output |
|-------|-----------------|
| A prototype session where the user says "none of these" | The ticket stays open with the user's reason kept |
| A grill about a one-off choice | The decision is in the ticket; no ADR is written |


## Not shown in the demo
n/a
