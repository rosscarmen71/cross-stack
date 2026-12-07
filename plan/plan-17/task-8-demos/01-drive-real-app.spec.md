# Spec: Drive the real app

## Behaviors
- **Given** Task 17.8 is done, **when** this is checked, **then** it holds: `control-ui` opens a small sample page in a browser, clicks a button, and stores a screenshot from before and after.
- **Given** Task 17.8 is done, **when** this is checked, **then** it holds: `control-cli` runs a small sample command-line program, answers its prompt, and stores the transcript.
- **Given** Task 17.8 is done, **when** this is checked, **then** it holds: **NN5, live:** each one stops, gives the install command, installs nothing and leaves `git status` clean when no driver can do the task. For `control-cli`, that is a task that needs a rendered screen without `tmux`.
- **Given** Task 17.8 is done, **when** this is checked, **then** it holds: Neither names `verify-this`, which does not exist here.

## Rules
- **NN1:** a Judge lists each original's behaviors and finds none missing or partial, apart from the changes plan 17 approves.
- **NN2:** the Markdown has no Cursor-only instruction, and the scripts no Cursor path or command.
- **NN3:** every skill, agent or file named exists in this repo or in Claude Code, or is on plan 17's in-scope list. Task 17.10 checks that they all exist.
- The text uses no word in the sense `GLOSSARY.md` says to avoid.
- None of these skills has `disable-model-invocation: true`, so Claude can start them.
- **NN9:** Any of these skills that can commit, push, merge, delete or post has this line: "If you started this skill on your own, ask the user before you commit, push, merge, delete or post anything."
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Examples
| Input | Expected output |
|-------|-----------------|
| `/control-cli` on a program that asks for a name, no `tmux` | Works through `pty` |
| `/control-cli` on a full-screen program, no `tmux` | Stops with the command that installs `tmux` |
| control-ui: which browser tools | Prefer existing dev dependencies. Otherwise use Chrome DevTools MCP, and Playwright MCP for accessibility snapshots. If none is available, stop and give the command that adds one. |
| control-ui: a missing skill | Creating before/after evidence. |
| control-cli: without tmux | PTY probe: use a short Python `pty` script when tmux is unavailable. It cannot show a rendered screen. If the task needs one, stop and give the command that installs tmux. |

## Not shown in the demo
- The slides show a few of the edited lines, not all of them. The "after" wording is an example: what must hold is its meaning and the rules above.
- How long a live run takes and what it costs.
