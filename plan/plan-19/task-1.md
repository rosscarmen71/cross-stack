# Sub-plan: Keeping and deleting

**plan-id:** 19  ·  **task-id:** 19.1  ·  **Date:** 2026-12-07  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none


## Goal
One small program that holds a prototype's versions while the user tries them, saves what is kept after a verdict, and deletes the rest. It also deletes everything when the chat ends without a verdict.

## Why
- **Why the user wants this:** "I don't want to keep a bunch of useless prototypes in my project."
- **Why this result:** Never coming back is the same as discarding it, so leaving deletes everything. A pick is worth keeping as a reference.
- **Why this approach:** Deleting can't be undone, so it runs the same steps in the same order every time. Every ending is treated the same, so there is one rule to remember: when the chat ends, the versions go.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Talking to the user, proposing or building versions (19.3), the switcher (19.2), and opening a saved prototype (19.4).

## Permissions
- No existing file may be deleted.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
An agent can start a prototype, and later save a pick, save only a note, or try a failed push again, each with one command. Versions live in a temporary folder outside any project. They are gone after a verdict or when the chat ends, and the project itself never changes.

### Final Verification
- `plan/plan-19/task-1-demos/01-keeping-and-deleting.html` (+ `.spec.md`): six situations, step by step, showing what is in the temporary files, on the side branch, on GitHub and in the project. Playbook: `interactive-prototype`.
- N2: the project's files, checked-out branch and uncommitted changes are the same before and after, for every ending.
- N3: when saving fails, every version is still there.
- N5: after a push to a test remote, the branch's whole history has only the pick and the note.
- When the pick is saved on the computer but cannot be pushed, the other versions are still deleted, and the user is told it is not on GitHub yet.
- The note is made from a template with the question, the date, the decision, why it won or what was wrong, every version tried, what was real, what was fake, and how to open the pick again.
- Closing a real VS Code chat tab deletes that chat's versions. The user closes the tab and looks.



## Current Delta
- `skills/cross-prototype/` does not exist. Nothing saves or deletes versions, or notices that a chat has ended.
- The steps in `skills/cross-map/SKILL.md`, "Files On Their Own Branch", show a way to commit to a branch that holds nothing else without touching the user's folder.



## How 
- **First, test that closing a VS Code chat tab ends the chat's process.** If it does not, stop and ask the user before building anything else.
- A small background helper starts with the versions, waits for the chat's process to end, deletes that chat's versions and stops. It needs no setup by the user.
- Python 3, standard library only, like `tools/show-plan`.
- Each prototype is saved on its own branch, `prototype/<short-name>`, with its files in a `prototypes/` folder. The program also works from a `/cross-map` chat, with that chat's hook unchanged.

### How out of scope
- Claude Code hooks. The user chose one rule for every ending, and the helper needs no setup.



## Context
- [how] Commands run from a chat have `CLAUDE_PID` and `CLAUDE_CODE_SESSION_ID`, seen in Claude Code 2.1.335 in VS Code and not found in its docs.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- None.
