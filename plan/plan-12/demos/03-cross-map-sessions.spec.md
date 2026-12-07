# Spec: Cross-map: what each kind of ticket does

## Behaviors
- **Given** a grill ticket, **when** you make the decision, **then** the ticket closes with your decision. A lasting decision also gets an ADR or glossary entry.
- **Given** a grill ticket, **when** you stop before deciding, **then** the ticket stays open with its notes kept, and the agent never answers for you.
- **Given** a prototype ticket, **when** `/cross-prototype` has shown you different ways to do it and you say one is right, after any changes you asked for, **then** the ticket closes with your pick and why, and links any saved files.
- **Given** a prototype ticket, **when** you do not say that one is right, **then** the ticket stays open with your reasons kept, and the agent never picks for you.
- **Given** a research ticket, **when** the background research succeeds, **then** the ticket closes without you, with the facts and a link to the file. The decision that rests on them is a separate ticket.
- **Given** a research ticket, **when** the background research fails, **then** cross-map says what went wrong and asks whether to retry, and the ticket stays open.
- **Given** a plan ticket, **when** you approve the plan written with `/cross-plan`, **then** the ticket closes, and the plan links back to the decisions it came from.
- **Given** a plan ticket, **when** you stop before approving the plan, **then** the ticket stays open and the unfinished plan is kept.
- **Given** an errand ticket, **when** the agent has done it, or you say its checklist is done, **then** the ticket closes with the facts later tickets need.
- **Given** an errand ticket the agent cannot do itself, **when** you have not said its checklist is done, **then** the ticket stays open with the checklist kept.

## Rules
- There are exactly five kinds of ticket: grill, prototype, research, plan and errand. 🟡 (agreed, but unsure) The name "errand".
- A ticket that needs you closes only on your answer. Research, and an errand the agent can do itself, close without you.
- Grilling asks in rounds: every question you can already answer comes together, each with a recommended answer. A question that depends on another waits for the next round.
- A prototype can show anything that is easier to react to than to describe: a look, a method or a workflow. `/cross-prototype` decides how many to make.
- Research and saved prototype files go on their own branches, are linked from the ticket, and are never merged.
- A plan ticket covers a part of the map that is ready to plan, or one of the final plans once everything is decided.
- An errand is only real-world work that must happen before a decision can be made.
- No kind of ticket writes product code.
- Every closed ticket in this demo also adds one line to the map's decisions.

## Examples
| Input | Expected output |
|-------|-----------------|
| Grill: "Where do retired tests go?" You decide, and it changes the structure for good | Closed with the decision, and an ADR is written |
| Prototype: "How should old tests be retired?" You pick the second way, ask for one change, and say it is right | Closed with your pick and why |
| Research: "How do other teams retire old tests?" | Closed with the facts. "How should we retire ours?" is a separate ticket |
| Plan: "Plan the retiring step." You approve the plan | Closed, and the plan links to the decisions it came from |
| Errand: "Get access to the CI dashboard." The agent cannot do it; you say it is done and give the URL | Closed with the URL recorded |

## Not shown in the demo
- A ticket that has to wait for another one, or does not belong on the map: see `02-cross-map-drive.html`.
- What `/cross-prototype`, `/cross-research` and `/cross-plan` do inside: each has its own skill.
