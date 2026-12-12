# Spec: The cost section's 1-hour lines

## Behaviors
- **Given** a run where the Execution Agent, Verification Handlers or builders made 1-hour cache writes, **when** the meter writes `## Cost of this run`, **then** it adds `1-hour memory extra $<x>` after the re-loaded line.
- **Given** a run with long waits where none of those three agent types made a 1-hour write, **when** the meter writes the section, **then** it adds `1-hour memory did not apply (usage credits, an older Claude Code, or a 5-minute override)`.
- **Given** a run whose agents of those types all finished within 5 minutes, **when** the meter writes the section, **then** it shows `1-hour memory extra $<x>` for the writes made, and no warning if any 1-hour write exists.

## Rules
- 1-hour extra = Σ over agents of 1-hour write tokens × (1-hour write price − 5-minute write price) for that agent's model; a model with no known price adds `price unknown`, as plan 54 does.
- Judges and helpers are expected to have no 1-hour writes; any they have is still priced.

## Examples
| Input | Expected output |
|-------|-----------------|
| Execution Agent 1.2M 1-hour write tokens, Opus 5.5 | `1-hour memory extra $3.60` |
| No 1-hour writes by the three types, a 25-min wait in the run | `1-hour memory did not apply (…)` |
