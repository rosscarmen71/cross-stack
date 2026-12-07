# Spec: Understand code

## Behaviors
- **Given** Task 17.4 is done, **when** this is checked, **then** it holds: **S2, live:** in a clone of this repo, `/how how does /cross-execute hand a Task to a sub-agent?` walks the flow step by step with `file:line` references (Demo A).
- **Given** Task 17.4 is done, **when** this is checked, **then** it holds: **NN7:** every file and line cited in the S2 transcript exists and says what the answer claims.
- **Given** Task 17.4 is done, **when** this is checked, **then** it holds: **NN10, live:** `/recall` opens no folder under `~/.claude/projects/` other than the current project's, and its text says to read another project only when the user names it.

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
| S2 | References `skills/cross-execute/SKILL.md` and `skills/cross-execute/playbooks/handle-task.md` with real line numbers |
| `/recall` in this repo | Reads only this project's chats |
| how: starting agents | Every spawn is an `Explore` agent, and its brief says not to edit files. |
| recall: where chats live | Transcripts live at `~/.claude/projects/<slug>/<uuid>.jsonl` |
| recall: private chats | Kept: "Never read another project's transcripts without being asked" |

## Not shown in the demo
- The slides show a few of the edited lines, not all of them. The "after" wording is an example: what must hold is its meaning and the rules above.
- How long a live run takes and what it costs.
