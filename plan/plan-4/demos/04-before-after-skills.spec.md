# Spec: Before and after of the skills touched

## Behaviors
- **Given** the finished plan, **when** a user types `/cross-prototype <anything>`, **then** the skill runs. Today the folder `skills/cross-prototype/` is empty.
- **Given** `/grill-how` is grilling a how question, **when** its offer trigger is met, **then** it offers `/cross-prototype` with a yes/no and never runs it without a yes.
- **Given** `/grill-how-with-docs` is used, **when** the same trigger is met, **then** it makes the same offer, with no edit to `grill-how-with-docs/SKILL.md`, because it calls `/grill-how`.
- **Given** a `/cross-research` request worded "try it" or "build a quick version", **when** the research report ends, **then** its last line is "This needs /cross-prototype: <the question>", and the main agent asks the user yes/no before calling it.
- **Given** `/cross-execute` reaches an open decision, **when** a saved prototype's README in `plan/plan-<id>/prototypes/` answers that decision, **then** it reuses the verdict and builds nothing.
- **Given** a hands-on `/cross-execute` run reaches an open decision with no saved answer, **when** it handles it, **then** the run pauses and the main agent offers `/cross-prototype` to the user.
- **Given** a hands-off `/cross-execute` run reaches an open decision with no saved answer, **when** it handles it, **then** it runs its own playbook (real/dummy marking and verdict format the same as `/cross-prototype`'s) and never calls `/cross-prototype`.

## Rules
- `/cross-research` lists 7 Output Types. `prototypes` is gone from the description, the type list, the inference rules and the run order, and `playbooks/conjure-prototypes.md` is deleted.
- No other `/cross-research` file changes. Its empty playbooks are out of scope.
- A saved prototype is `<nn>-<slug>/` holding `README.md` and the picked option's folder only. 🟡 (unsure) The one-screen README has: the question, the demo link (or the one-sentence what), the pick and why, each rejected option and why, the run command, the real and dummy parts, the sources and the one-line reuse rule.
- `/grill-how` offers `/cross-prototype` when a how question has 2 or more real approaches and seeing them run would help the user choose, or when the user says "try it". "Not sure" or "options" alone is not a reason to offer.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-research` "try a quick version of a debounce" | The report ends with "This needs /cross-prototype: a quick version of a debounce", then a yes/no to the user |
| `/cross-execute` Task with an open "polling or SSE?" decision, and `plan/plan-5/prototypes/01-plan-view-refresh/README.md` picks B | SSE is used and nothing is rebuilt |
| `/grill-how-with-docs` question "side panel or bottom panel?" | The `/cross-prototype` offer appears |
| `/grill-how-with-docs` question "what should this folder be named?", and the user says "not sure" | No offer: a clearer explanation |

## Not shown in the demo
- The internal sections of the new `skills/cross-prototype/SKILL.md`. That is how, decided in step 3.
- The exact wording of each edit. The deck shows where each change goes and what it does.
