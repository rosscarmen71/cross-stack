# Spec: What cross-map does in the chat

The behaviors are in `../demos/01-cross-map-start.spec.md` and `../demos/02-cross-map-drive.spec.md`. This spec adds only what those leave to the skill.

## Behaviors
- **Given** a GitHub project where `gh` is missing or not logged in, **when** cross-map needs the tracker, **then** it asks the user to fix that and stops. It does not fall back to local files.
- **Given** a map was just made, **when** cross-map stops, **then** it gives the map's link, names the ready tickets, and says to open a new chat for each.
- **Given** a decision was decided again, **when** the chat ended before every decision that relied on it was re-checked, **then** the map is not done, and cross-map asks about the rest before it finishes.
- **Given** cross-map starts an agent to look something up, **when** it writes the brief, **then** the agent is read-only, or is told to change, commit and push nothing.
- **Given** the map is done, **when** it is an issue, **then** the issue is closed with the summary. Reopening a decision reopens it.

## Rules
- Plans, ADRs and glossary entries stay uncommitted.
- `SKILL.md` reads one playbook per ticket, not all five.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/cross-map rename one README heading` | No map: nothing is left to decide. Cross-map asks how you want to proceed |
| "build it now" in a cross-map chat | Cross-map says to open a new chat to build |

## Not shown in the demo
n/a
