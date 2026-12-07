# Spec: Cross-map: what each session type does

## Behaviors
- **Given** a claimed grill ticket, **when** you answer every question and the decision is a lasting one, **then** the ticket closes with the decision recorded in it, a one-line summary goes on the map, and an ADR or glossary entry is written.
- **Given** a claimed grill ticket, **when** you answer every question and the decision is not a lasting one, **then** the ticket closes with the decision recorded in it and a one-line summary goes on the map.
- **Given** a claimed grill ticket, **when** you stop before answering every question, **then** the ticket stays open with its notes kept, and the agent never answers a question for you.
- **Given** a claimed prototype ticket, **when** you pick one of the 2–3 variants shown side by side, **then** the ticket closes with your pick and why, and the variants are kept and linked but never merged into product code.
- **Given** a claimed prototype ticket, **when** you do not pick a variant, **then** the ticket stays open with the variants kept, and the agent never picks for you.
- **Given** a claimed research ticket, **when** the background research is done and you make the decision while grilled on the findings, **then** the ticket closes with your decision and links the findings.
- **Given** a claimed research ticket, **when** you do not make the decision, **then** the ticket stays open with the findings kept.
- **Given** a claimed plan ticket, **when** it covers a part of the map that is already clear, **then** it runs `/cross-plan` on that part and closes when that plan is approved.
- **Given** a claimed plan ticket, **when** it is the final step of a finished map, **then** it turns the map into one or more plans, each linking back to the decisions it came from.
- **Given** a claimed errand ticket, **when** the agent can do the work itself, **then** it does the work without touching product code and closes the ticket with the facts later sessions need.
- **Given** a claimed errand ticket the agent cannot do, **when** you say the checklist it gave you is done, **then** the ticket closes with the facts later sessions need.
- **Given** a claimed errand ticket the agent cannot do, **when** you have not said the checklist is done, **then** the ticket stays open with the checklist kept.

## Rules
- There are exactly five session types: grill, prototype, research, plan and errand.
- A ticket that needs you closes only on your answer; the agent never answers its own grilling questions and never picks a prototype variant.
- Every closed ticket records its answer in the ticket and adds a one-line summary to the map's "decisions so far".
- Prototype variants are throwaway: kept and linked from the ticket, never merged into product code.
- Research runs in the background without you; the decision is made with you in the same session.
- An errand is only real-world work that must happen before a decision can be made; it never edits product code.
- A plan ticket either runs `/cross-plan` on a part of the map that is already clear, or is the final step that turns the finished map into plans that link back to their decisions.
- A ticket left open because you stopped a session is takeable again on the next pass.
- Grilling asks in rounds: every question you can already answer comes together, each with a recommended answer, so "yes to all" works. A question that depends on another waits for the next round.

## Examples
| Input | Expected output |
|-------|-----------------|
| Grill ticket "Where do retired Checks go?"; you answer every question; the decision changes the layer's structure for good | Closed with the decision, a line on the map, and an ADR written |
| Prototype ticket "How should area folders look in the Layer View?"; 3 variants shown; you pick B because it groups guards separately | Closed with "B" and your reason; the 3 variants stay linked |
| Research ticket "How do other teams retire acceptance tests?"; findings ready; you decide to retire at plan done | Closed with your decision; the findings file is linked |
| Errand ticket "Get access to the CI dashboard"; the agent cannot do it; you say it's done and give the URL | Closed with the URL recorded for later sessions |
| Plan ticket, final step, on the finished verification-layer map | One or more `/cross-plan` plans, each linking back to the decisions it came from |

## Not shown in the demo
- Where variants and checklists are stored: `plan/map-<id>/assets/`, see `08-cross-map-map-file.spec.md`.
