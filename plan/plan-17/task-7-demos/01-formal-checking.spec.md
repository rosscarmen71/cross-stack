# Spec: Formal checking

## Behaviors
- **Given** Task 17.7 is done, **when** this is checked, **then** it holds: **NN5, live:** `/statechart` without the TLA+ checker stops, prints the command that installs it, installs nothing and leaves `git status` clean. When `mise` is missing too, the message covers installing `mise`.
- **Given** Task 17.7 is done, **when** this is checked, **then** it holds: With the tools installed, `statechart` checks a small model with one broken rule, draws the Mermaid chart, and gives the shortest path to the broken state.
- **Given** Task 17.7 is done, **when** this is checked, **then** it holds: `statechart`'s own tests in `scripts/test` pass, apart from any that expect the automatic install, which are updated to expect the stop.
- **Given** Task 17.7 is done, **when** this is checked, **then** it holds: A diff of `skills/statechart/scripts/` against pstack 0.15.36 shows only the install change and its tests.
- **Given** Task 17.7 is done, **when** this is checked, **then** it holds: The two formal-verification skills say to stop and give the install command when the tool they pick is missing.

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
| `/statechart` without TLC | Prints the `mise install` command and stops |
| `/statechart` with TLC, on a model with a broken rule | A Mermaid chart and the shortest path to the broken state |
| statechart: the script | throw new Error(`TLC or Java is missing. Install them with: mise install ${JAVA_TOOL} ${TLC_TOOL}`); |
| statechart: the instructions | It needs TLC and Java. If they are missing, the script stops and prints the command that installs them. Give the user that command, and do not run it unasked. |

## Not shown in the demo
- The slides show a few of the edited lines, not all of them. The "after" wording is an example: what must hold is its meaning and the rules above.
- How long a live run takes and what it costs.
