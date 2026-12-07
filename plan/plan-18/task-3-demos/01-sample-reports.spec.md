# Spec: Best-practices reports as they arrive in chat

## Behaviors
- **Given** situation S1, **when** the section is written, **then** it has the parts of `samples/s1-compare-my-plan.md`, in that order, with one gap-table row per choice in the plan.
- **Given** situation S2, **when** the section is written, **then** it has the parts of `samples/s2-choose-between.md`, and its recommendation names exactly one option.
- **Given** situation S3 or S5, **when** the section is written, **then** it has the parts of S2 without the recommendation.
- **Given** situation S4, **when** the section is written, **then** it has the parts of `samples/s4-field-wide.md`: one block per area, each with its own Kind, Who, Observed at, Date, Confidence and Why.
- **Given** an S4 area with camps, **when** it is written, **then** each camp is one line, and the area ends with a Decision rule and its Why.
- **Given** only forum-level sources, **when** the section is written, **then** it has the parts of `samples/thin-evidence.md`.
- **Given** a best-practices part, **when** its researchers are started, **then** one mapping researcher runs first, followed by one researcher per camp when it found 2–5 camps, and none of them receives the user's plan.
- **Given** the mapping researcher finds no camps, **when** it returns, **then** no camp researcher is started.

## Rules
- The exact strings are those in `plan/plan-18/demos/01-results-gallery.spec.md` → Rules.
- The Kind line also gives the level: `· Level: field`, `· Level: in between` or `· Level: decision`.
- Findings with their sources come last in the section.
- An `aligned` row names at least one Finding. A `not covered` row is never called wrong.
- A camp the Camp Challenger adds is written from the Challenger's own Findings, and starts no extra researcher.

## Examples
| Input | Expected output |
|-------|-----------------|
| Each file in `task-3-demos/samples/` | Passes the report checker |
| S1 with an `aligned` row that names no Finding | Fails |
| S2 that recommends "either" | Fails |
| S4 whose Kind line counts do not match its areas | Fails |
| S1 with a camp missing its Date | Fails |
| Thin evidence with confidence medium | Fails |

## Not shown in the demo
- The content and sources are made up, so the links go nowhere.
- S3, S5, CONSENSUS and EMERGING as Markdown. `plan/plan-18/demos/01-results-gallery.html` shows their content.
- The researchers themselves. The demo shows only what they produce.
