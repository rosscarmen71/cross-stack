# Spec: One question, five Output Types

## Behaviors
- **Given** a section of type `answer`, `options`, `principles`, `explanation` or `examples`, **when** it is written, **then** it has the parts of its sample in `task-2-demos/samples/<type>.md`, in the same order and with the same labels.
- **Given** a Kind of SCHOOLS OF THOUGHT, **when** the section is written, **then** camps appear as `Camp A — <name>`, in the place its sample shows.
- **Given** a Kind of CONSENSUS, EMERGING or THIN EVIDENCE, **when** the section is written, **then** it has no camp headings, no Camp column and no "Where camps differ", and keeps the rest of its layout.

## Rules
- `answer`: Answer in at most 2 sentences, Why, Where camps differ, Evidence, Confidence with what would change it.
- `options`: Findings, a table with a Camp column, How it works and The case for it per option, Decision rule with Why, one Recommendation that names its Findings.
- `principles`: per camp Who and Wins when, then per principle Rule, Why it holds and In plain words. Then Consensus across camps with Why, and Bearing on the request.
- `explanation`: Finding, then per camp a numbered chain whose every step names a Finding, plus In plain words. Then Where they disagree, Best supported (a camp or `unsettled`), and So what.
- `examples`: cases grouped by camp, at least one per camp, each with Relation and What happened. Then Pattern, read by camp.
- Every How it works, The case for it, In plain words and What happened has 2–4 sentences.
- Today's item counts per type stay as they are, and move into the template with the layout.

## Examples
| Input | Expected output |
|-------|-----------------|
| Each file in `task-2-demos/samples/` | Passes the report checker |
| `answer.md` without its `Kind:` line | Fails |
| `options.md` without the Camp column | Fails |
| `explanation.md` with a chain step that names no Finding | Fails |
| `examples.md` with no case under Camp B | Fails |

## Not shown in the demo
- The content and sources are made up, so the links go nowhere.
- A section whose Kind is not SCHOOLS OF THOUGHT.
