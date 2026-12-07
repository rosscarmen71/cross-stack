# Spec: poteto-mode

## Behaviors
- **Given** Task 17.9 is done, **when** this is checked, **then** it holds: **Live:** the 5 example requests in `plan/plan-17/demos/05-poteto-mode-routing.spec.md` each go to the skill or playbook listed there. Each run may stop once the route is clear.
- **Given** Task 17.9 is done, **when** this is checked, **then** it holds: **NN9:** `poteto-mode` has `disable-model-invocation: true`, so it runs only when the user types it.
- **Given** Task 17.9 is done, **when** this is checked, **then** it holds: All 23 playbooks of pstack 0.15.36 are there, Orchestrate included.
- **Given** Task 17.9 is done, **when** this is checked, **then** it holds: Orchestrate, Autopilot-full, Multi-phase plan and Shipping run their agents on this computer, in separate worktrees when they write files, and say so.
- **Given** Task 17.9 is done, **when** this is checked, **then** it holds: The tests that ship in `skills/poteto-mode/scripts/` pass.

## Rules
- **NN1:** a Judge lists each original's behaviors and finds none missing or partial, apart from the changes plan 17 approves.
- **NN2:** the Markdown has no Cursor-only instruction, and the scripts no Cursor path or command.
- **NN3:** every skill, agent or file named exists in this repo or in Claude Code, or is on plan 17's in-scope list. Task 17.10 checks that they all exist.
- The text uses no word in the sense `GLOSSARY.md` says to avoid.
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Examples
| Input | Expected output |
|-------|-----------------|
| "the Plan View stops refreshing after a save" | Reproduces it with `control-ui`, then follows Bug fix |
| "run this whole migration over the next week with a fleet of agents" | Orchestrate, with local workers |
| Orchestrate: where workers run | Run each worker in its own worktree on this machine (`isolation: "worktree"`), and say so |
| Before a commit | Before commit → the **deslop** skill (`/deslop`). |
| Choosing models | Defaults `sonnet` for code, `opus` for prose and judgment |

## Not shown in the demo
- The slides show a few of the edited lines, not all of them. The "after" wording is an example: what must hold is its meaning and the rules above.
- How long a live run takes and what it costs.
