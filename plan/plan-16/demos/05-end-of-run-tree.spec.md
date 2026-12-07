# Spec: /cross-critique · 4. End-of-run check

## Behaviors
- **Given** a finished run, **when** any grid cell is blank or a part of the scope has no row, **then** the chat and the report both say the run is incomplete and is not a pass.
- **Given** every cell is filled, **when** there are no proven breaks, **then** the chat says 0 proven breaks, and the report still shows the full grid and the unproven list.
- **Given** every cell is filled, **when** there are proven breaks, **then** the chat shows the summary table and the report lists every break with its proof, plus the unproven list and the full grid.

## Rules
- A blank cell or missing part is never shown as a pass.
- The full grid and the unproven list are always in the report.

## Examples
| Input | Expected output |
|-------|-----------------|
| One attacker timed out on one slice | "Run incomplete — not a pass" |
| All cells filled, 0 proven | "0 proven breaks" plus the full grid |
| All cells filled, 5 proven | Summary table in chat; report with 5 breaks |

## Not shown in the demo
- What the report looks like: see demo 01-example-report.html.
