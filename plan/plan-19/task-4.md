# Sub-plan: show-prototype

**plan-id:** 19  ·  **task-id:** 19.4  ·  **Date:** 2026-12-07  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 19.1


## Goal
A terminal command, `show-prototype`, that lists a project's saved prototypes and opens one in the browser, with a short guide to it.

## Why
- **Why the user wants this:** They like how `show-plan` works, and chose a tool for prototypes after trying both ways in the demo.
- **Why this result:** The prototype itself is not part of a plan. A plan holds only the decisions, what to reuse and a link, so there has to be a way to look at the prototype again.
- **Why this approach:** It works with no chat open, and it lists the names, so there is nothing to remember.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Editing, renaming or deleting a saved prototype.
- The lists of tools in `README.md` and `docs/README.md` (19.5).

## Permissions
- No existing file may be deleted.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
In any project with saved prototypes, `show-prototype` lists them and `show-prototype <name>` opens the pick and its note, or only the note. The project does not change. `docs/show-prototype.md` explains when to use it, how to set it up and what to do if something goes wrong.

### Final Verification
- `plan/plan-19/demos/04-show-prototype.html` (+ `.spec.md`): listing and opening saved prototypes, with the tool and by asking in chat. Playbook: `interactive-prototype`.
- N2: the project's files, checked-out branch and uncommitted changes are the same before and after every command.
- It lists prototypes that are only on GitHub too, such as ones made on another computer, and can open them. With no internet, it lists what is on this computer and says it couldn't check GitHub.
- A prototype saved by the program from 19.1 can be listed and opened.
- Someone who has only `docs/show-prototype.md` can set the command up, list the prototypes and open one.



## Current Delta
- `tools/` has only `show-plan`, and nothing reads files from a `prototype/` branch.
- `docs/show-plan.md` is the model for the guide.



## How 
- Python 3, standard library only, set up with one line in the terminal, like `tools/show-plan`.
- It opens a temporary copy of the files on the side branch. Old copies are deleted the next time it runs.

### How out of scope
- A server or a live page like the Plan View. A saved prototype is finished and does not change.



## Context
- None.

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- None.
