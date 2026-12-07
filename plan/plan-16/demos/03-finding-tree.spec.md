# Spec: /cross-critique · 2. What happens to each finding

## Behaviors
- **Given** an attacker reports a possible break, **when** its command does not reproduce it on a re-run, **then** it goes only in the Unproven list, as a suspected risk or a weak spot, and is never fixed.
- **Given** a break that reproduces, **when** fix mode is off, **then** it is listed as a proven break with a severity, an area (or Other), the proof and where, and no code is changed.
- **Given** a proven security, data or product-behaviour break, **when** fix mode is on, **then** it is not fixed until you answer yes, no or show me.
- **Given** a proven break whose fix needs code outside the scope, **when** fix mode is on, **then** it is reported to you and not fixed. Only new tests may be added outside the scope.
- **Given** a proven break whose fix stays inside the scope, **when** fix mode is on, **then** it is sent to pstack's bug-fix route, and fresh attackers re-attack it in the next round.

## Rules
- A break is proven only when its command reproduces it when re-run by someone other than the attacker that found it.
- Unproven findings are always shown and never fixed.
- A security, data or product-behaviour break is never fixed before you answer.
- A fix never changes an existing file outside the scope. It may add new tests there.

## Examples
| Input | Expected output |
|-------|-----------------|
| Attacker: "bad JSON may crash the hook", re-run shows it does not | Unproven list, tagged suspected, with what was tried |
| Proven path traversal, fix mode on | Held; the chat asks you yes / no / show me |
| Proven crash in `serve-plan.py`, fix stays in scope, fix mode on | Sent to pstack's bug-fix route, re-attacked next round |

## Not shown in the demo
- Who does the re-run, and how severity and area are chosen.
- What happens after answering a held break: see `07-fix-mode-run.spec.md`.
