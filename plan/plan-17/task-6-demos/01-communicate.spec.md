# Spec: Communicate and clean up

## Behaviors
- **Given** Task 17.6 is done, **when** this is checked, **then** it holds: **NN5, live:** `/ketchup-video` without a video renderer stops, names the renderer and the command to install it, installs nothing and leaves `git status` clean (Demo D).
- **Given** Task 17.6 is done, **when** this is checked, **then** it holds: `no-comments` starts the agent named `comment-sicko`, and that agent exists in `agents/`.
- **Given** Task 17.6 is done, **when** this is checked, **then** it holds: `deslop` is adapted from `cursor-team-kit`, not from pstack.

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
| `/ketchup-video` without `ffmpeg` | Stops with `brew install ffmpeg` |
| `/bro` | Restates the last message in plain words |
| ketchup-video: check the tool first | Before you write anything, check that `ffmpeg` is installed. If it is not, stop, and give the command `brew install ffmpeg`. Render one silent landscape video, such as an mp4, with motion between slides. |
| deslop: kept as it is | Kept: "Check the diff against main and remove AI-generated slop introduced in the branch." |

## Not shown in the demo
- The slides show a few of the edited lines, not all of them. The "after" wording is an example: what must hold is its meaning and the rules above.
- How long a live run takes and what it costs.
