# Spec: Who starts whom

## Behaviors
- **Given** /cross-mode is open, **when** a request fits one of its skills, **then** it opens the first one straight away and offers each one after that, and it never opens or offers /cross-plan or /cross-map.
- **Given** /cross-map is open, **when** a ticket needs an interview, a prototype, research or a plan, **then** it starts grilling, grill-what, grill-how, /cross-prototype, /cross-research or /cross-plan without asking.
- **Given** /cross-plan is open, **when** its steps reach an interview or a small design decision, **then** it starts grill-what, grill-how, grill-non-negotiables or /cross-design without asking.
- **Given** /cross-execute is open, **when** it builds a plan, or meets a design decision the plan left open, **then** it starts /cross-verification or /cross-design without asking.
- **Given** /cross-critique is open, **when** it meets an architecture question or one of its few biggest choices, **then** it starts /cross-design or /cross-research without asking.
- **Given** /cross-design is open, **when** it needs to know what the user wants, **then** it starts the grill-what questions without asking.
- **Given** /cross-research is open, **when** a request needs best practice or a choice between options, **then** it starts find-best-practice or research-options without asking.
- **Given** /cross-verification, /cross-prototype, find-best-practice, research-options or an interview is open, **when** it runs, **then** it starts no other skill without a yes.

## Rules
- A door starts another door without asking only where its own steps name it, as listed in the Behaviors.
- Only the user and /cross-map start /cross-plan. Only the user starts /cross-map.
- Any open skill may also offer another skill whose job clearly fits, in one line, and starts it only on a yes. Examples: /cross-plan offers a /cross-design session for a big decision, /cross-prototype and /cross-research; grill-how offers /cross-prototype or grill-what; /cross-research offers /cross-prototype for "try it"; /cross-design offers /cross-plan when there is something to build.
- An offer from inside a door follows the same one-line form as any other offer.
- 🟡 /cross-design offering /cross-plan is this chat's reading of "it offers /cross-plan" in What does /cross-design give you?: a yes to the offer is the user starting /cross-plan.

## Examples
| Input | Expected output |
|-------|-----------------|
| /cross-plan reaches step 1.1 | grill-what starts with no question |
| /cross-execute starts a build | /cross-verification starts with no question |
| /cross-mode has opened /cross-critique, and the user then asks a design question | One-line offer of /cross-design |
| /cross-mode gets "plan a sharing feature" | It builds it itself. It never opens or offers /cross-plan |

## Not shown in the demo
- Doors that are not built yet (/cross-design, /cross-critique, find-best-practice, research-options) show what their settled tickets say. Their own plans build them.
