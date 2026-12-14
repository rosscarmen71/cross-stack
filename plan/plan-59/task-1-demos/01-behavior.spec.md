# Spec: A model per Judge Job

## Behaviors
- **Given** no proof index, **when** `judge-model task` runs, **then** prints `opus medium · no Catch Proof`.
- **Given** a proof section for `coverage` saying `sonnet high` with matching sha256s and no miss, **when** `judge-model coverage` runs, **then** prints `sonnet high`.
- **Given** that proof, and one byte added to `agents/cross-judge-chef/AGENT.md`, **when** `judge-model coverage` runs, **then** prints `opus medium · proof stale: judge instructions changed`.
- **Given** a Task's own verification, **when** the Execution Agent starts its judge, **then** the spawn has the model and effort from `judge-model task` and the description `judge · task: <task id>`.
- **Given** a run where the user set `Model: judges` to opus, **when** any judge starts, **then** it runs on opus whatever `judge-model` prints.

## Rules
- Every rule of plan 59's `how` that applies to this Task holds.

## Examples
| Input | Expected output |
|-------|-----------------|
| `judge-model hunt` | error: unknown Judge Job, exit 2 |
| closing cost of a run with all jobs on Opus | six `judge · <job>` rows, each `opus` with `stayed: no Catch Proof` |

## Not shown in the demo
- n/a
