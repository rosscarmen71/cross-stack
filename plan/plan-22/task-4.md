# Sub-plan: Design, contests and long jobs

**plan-id:** 22  ·  **task-id:** 22.4  ·  **Date:** 2026-12-08  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 22.1


## Goal
Restore `architect` in full and `arena`'s missing line, clean the Cursor lines out of `interrogate`, and bring in `swarm`, `figure-it-out` and `show-me-your-work`.

## Why
- **Why the user wants this:** the stack is bad at problem-solving, and the user really likes how pstack does it.
- **Why this result:** pstack's skills stay as close to the original as possible, because cut-down copies lost behavior (`why` went from 810 lines to 8). Only cross skills make PRs, so the user can use these skills "without having to worry about whether it's gonna create a bunch of PR's".
- **Why this approach:** editing pstack's text in place keeps every behavior and a small difference from pstack (decision record 0021, which the user chose).

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Changing which steps of the cross skills name these skills. That belongs to Plan: Builds that solve problems, Plan: /cross-critique and Plan: /cross-design.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`architect` does everything pstack's does and always uses several designers unless the change is really small. `swarm` tells the user how many helpers and why before it starts. All six start only when the user types them or a step names them.

### Final Verification
- `plan/plan-22/task-4-demos/01-design-and-contests.html` (+ `.spec.md`). `/architect` and `/swarm` in a chat. Made with the interactive-prototype playbook.
- `skills/architect/` has all 4 of pstack's files. It always uses several designers on different models, unless the change is really small.
- `skills/arena/SKILL.md:19` ends with its pointer, now to the Subagents section in `claude-code.md`.
- `swarm` tells the user how many helpers it will start and why, before it starts them.
- All six have `disable-model-invocation: true`. `architect` and `interrogate` get it back.
- `/cross-execute` still starts the helpers of an `arena` or `interrogate` as `cross-runner-chef`, and its existing tests still pass (NN10).
- `show-me-your-work` reads only the current project's chats (NN8).
- A fresh agent finds 0 missing and 0 partial behaviors against pstack 0.15.36, apart from the differences above (NN1). No Cursor-only or left-out name remains (NN2).



## Current Delta
- `skills/architect/SKILL.md` has 10 lines in 1 file, against 193 lines in 4 files.
- `skills/arena/SKILL.md:19,24,30` name `~/.cursor/rules/pstack-models.mdc`, Grok, the Task tool and a readonly judge, and `:19` lost its ending.
- `skills/interrogate/SKILL.md:16` names `generalPurpose`, and its adapter line was removed. It lost its `disable-model-invocation`.
- `swarm` (43 lines), `figure-it-out` (54) and `show-me-your-work` (3 files, 127) are not in the stack. `swarm:29,31` send work to Cursor cloud machines. `figure-it-out:15` reads poteto-mode's Principles section.



## How
- Keep pstack 0.15.36's text line for line. Change only lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, things that are left out, and the plan's deliberate differences. Remove a clause that names a left-out skill rather than rewording around it (decision record 0021).
- Take every file from `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (NN9), never from a newer version.
- Turn Cursor names into Claude Code names with `skills/third-party/pstack/claude-code.md`. Point every "Subagents section of the poteto-mode skill" line to the Subagents section in that file.
- Where pstack's default model is Grok, the default is Sonnet. `~/.claude/rules/pstack-models.md` still wins. Opus, Sonnet and Haiku count as different models.
- Every incoming skill goes in `skills/<name>/` with all of its reference and script files.
- Where pstack's `swarm` sends work to a Cursor cloud machine, it runs it locally, and says so.
- `figure-it-out:15` points to the Subagents section in `claude-code.md` and the principles it names, instead of poteto-mode's Principles section.

### How out of scope
- Touching the pstack plugin (NN5).
- Rewording pstack's text beyond the lines the rules above allow.



## Context
- [scope] The source is pstack 0.15.36, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (marketplace commit `05b49176`).
- [users] "Anyone" means anyone who installs the stack from its README, with Claude Code and without the pstack plugin.



## Other Specs
- `plan/plan-22/task-4-demos/01-01-design-and-contests.spec.md`
