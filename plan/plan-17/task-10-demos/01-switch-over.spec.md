# Spec: Switch over

## Behaviors
- **Given** Task 17.10 is done, **when** this is checked, **then** it holds: **NN8:** following the README's Install steps into an empty home folder gives all 56 adapted skills and both agents.
- **Given** Task 17.10 is done, **when** this is checked, **then** it holds: **NN3:** across all adapted skills and agents, every skill, agent or file named exists in this repo or in Claude Code: 0 unresolved.
- **Given** Task 17.10 is done, **when** this is checked, **then** it holds: After the uninstall, Claude Code's plugin list has no pstack, its skill list has no `pstack:` entry, and no skill is listed twice.
- **Given** Task 17.10 is done, **when** this is checked, **then** it holds: The plugin is uninstalled only after every other Check of plan 17 passes.
- **Given** Task 17.10 is done, **when** this is checked, **then** it holds: `plan/plan-16.md` and `plan/plan-7/task-6.md` name no path inside the pstack plugin, and the paths they name exist.
- **Given** Task 17.10 is done, **when** this is checked, **then** it holds: The README's folder list, Install steps and Status, and the pstack rows in `docs/skill-catalogue.md`, match what is in the repo.
- **Given** Task 17.10 is done, **when** this is checked, **then** it holds: ADR 0011 has a note that an agent can now start `/arena`.

## Rules
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Examples
| Input | Expected output |
|-------|-----------------|
| Type `/pstack:why` after the uninstall | Unknown skill |
| Type `/why` | Runs the adapted `why` |
| README: the agents | for a in cross-research-chef poteto-agent comment-sicko; do |
| README: the status | (removed) |
| ADR 0011 | An agent cannot call `/arena` (`disable-model-invocation: true`).  …  Note (plan 17): `/arena` no longer has this flag, so an agent can start it. The decision stands. |

## Not shown in the demo
- The slides show a few of the edited lines, not all of them. The "after" wording is an example: what must hold is its meaning and the rules above.
- How long a live run takes and what it costs.
