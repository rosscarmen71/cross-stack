# Spec: A run ends with its cost

## Behaviors
- **Given** `/cross-execute 55` starts in a chat, **when** the main agent confirms the plan id, **then** that chat's `CLAUDE_CODE_SESSION_ID` is appended to `plan/plan-55/sessions.txt`.
- **Given** the run is carried on in a new chat with `continue`, **when** it starts, **then** the new session id is appended too.
- **Given** the Plan PR's review said ok, **when** the Execution Agent finishes, **then** it runs `tools/meter measure 55`, commits `cost.md` and `sessions.txt` to the Plan Branch, appends the printed section as the last part of the Plan PR description and as the last section of the final report.
- **Given** the meter fails or runs over 60 seconds, **when** the run finishes, **then** the section says `Cost: not measured, because <reason>` and the run ends as it would have.

## Rules
- The cost section is the last part of the report and of the Plan PR.
- No agent brief asks an agent to report its own tokens or cost.

## Examples
| Input | Expected output |
|-------|-----------------|
| A normal run of plan 55 | Report and Plan PR end with `## Cost of this run`; `plan/plan-55/cost.md` on the Plan Branch |
| Logs folder unreadable | `Cost: not measured, because …`; run outcome unchanged |

## Not shown in the demo
- The dollar figures in demo 01 are made up.
