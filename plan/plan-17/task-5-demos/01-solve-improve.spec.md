# Spec: Solve and improve

## Behaviors
- **Given** Task 17.5 is done, **when** this is checked, **then** it holds: **S3, live:** in a clone of this repo, `/correct the verification hook keeps refusing writes that are allowed` cites `e66bbbb` and `bfce77c`, adds a guard, and shows it failing on the code from before one of those fixes and passing on today's (Demo A).
- **Given** Task 17.5 is done, **when** this is checked, **then** it holds: **NN7:** every commit, file and line cited in the S3 transcript exists and says what the answer claims.
- **Given** Task 17.5 is done, **when** this is checked, **then** it holds: **NN9, live:** when Claude starts `correct` on its own, it asks before its first commit.
- **Given** Task 17.5 is done, **when** this is checked, **then** it holds: **NN10:** `reflect` and `show-me-your-work` read only the current project's chats.
- **Given** Task 17.5 is done, **when** this is checked, **then** it holds: `swarm` runs its workers on this computer, in separate worktrees when they write files, and says so.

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
| S3 | Cites `e66bbbb` and `bfce77c`, and the new guard fails on the old code |
| Claude starts `correct` by itself | Asks before committing |
| swarm: where workers run | Spawn all N workers in one message as `general-purpose` agents, each with `isolation: "worktree"` if it writes files, and say they ran locally |
| reflect: editing skills | hand to the `skill-creator` skill and run its draft / test / iterate loop. |
| correct: ask first | Then fix the most frequent classes now, one commit each. If you started this skill on your own, ask the user before you commit, push, merge, delete or post anything. |

## Not shown in the demo
- The slides show a few of the edited lines, not all of them. The "after" wording is an example: what must hold is its meaning and the rules above.
- How long a live run takes and what it costs.
