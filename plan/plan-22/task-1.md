# Sub-plan: /how and /why, and what every pstack skill shares

**plan-id:** 22  ·  **task-id:** 22.1  ·  **Date:** 2026-12-08  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none


## Goal
Bring in `how` and restore `why` in full, write the shared notes and the source table every pstack skill relies on, and make bug fixes in `/cross-execute` read commits and PRs instead of starting `why`.

## Why
- **Why the user wants this:** the stack is bad at problem-solving, and the user really likes how pstack does it.
- **Why this result:** pstack's skills stay as close to the original as possible, because cut-down copies lost behavior (`why` went from 810 lines to 8). Only cross skills make PRs, so the user can use these skills "without having to worry about whether it's gonna create a bunch of PR's".
- **Why this approach:** editing pstack's text in place keeps every behavior and a small difference from pstack (decision record 0021, which the user chose).

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Every other pstack skill. They are Tasks 22.2 to 22.6.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`/how` and `/why` work as in demo 1 for anyone who installs from the README. `claude-code.md` holds poteto-mode's Subagents section, and `ADAPTED.md` lists every skill and agent of this plan with its pstack source.

### Final Verification
- `plan/plan-22/task-1-demos/01-how-and-why.html` (+ `.spec.md`). `/how` and `/why` on the demo 1 questions, before and after this Task. Made with the interactive-prototype playbook.
- `/how` "how does /cross-map pick the next ticket?" walks the steps in order, and every `file:line` it names exists and says what the answer claims. It runs on 3 requests (normal, hard, hold back), judged by two judges on different models.
- `/why` "why did the verification hook start blocking edits?" names commits `e66bbbb` and `bfce77c`, marks each claim as found or guessed, and lists every source it couldn't reach. It runs on 3 requests, judged the same way.
- `skills/why/` has all 13 of pstack's files, and `skills/how/` all 3. A fresh agent finds 0 missing and 0 partial behaviors (NN1).
- `why` has `disable-model-invocation: true` (NN4). `how` has it too, and steps that name it open its file.
- `skills/cross-execute/playbooks/bug-fix.md` step 2 reads the related commits and PRs itself, and names no `why`.
- `skills/third-party/pstack/claude-code.md` holds poteto-mode's Subagents section from 0.15.36, and no `/pstack:<name>` row.
- `skills/third-party/pstack/ADAPTED.md` has one row for every skill and agent in this plan: name, pstack path, version 0.15.36, commit `05b49176` (NN9).
- No file of this Task names a Cursor-only thing or a left-out skill (NN2), and every test that passed before still passes (NN10).



## Current Delta
- `how` is not in the stack (3 files, 128 lines in pstack).
- `skills/why/SKILL.md` has 8 lines in 1 file, against 810 lines in 13 files.
- `skills/cross-execute/playbooks/bug-fix.md:13` starts `why`.
- `claude-code.md` has no Subagents section, and tells agents to call `/pstack:<name>`.
- There is no `ADAPTED.md`.
- Cursor names in pstack's `how:13` and `why:13,15,25,37,51`.



## How
- Keep pstack 0.15.36's text line for line. Change only lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, things that are left out, and the plan's deliberate differences. Remove a clause that names a left-out skill rather than rewording around it (decision record 0021).
- Take every file from `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (NN9), never from a newer version.
- Turn Cursor names into Claude Code names with `skills/third-party/pstack/claude-code.md`. Point every "Subagents section of the poteto-mode skill" line to the Subagents section in that file.
- Where pstack's default model is Grok, the default is Sonnet. `~/.claude/rules/pstack-models.md` still wins. Opus, Sonnet and Haiku count as different models.
- Every incoming skill goes in `skills/<name>/` with all of its reference and script files.
- `why` reads only the sources it can reach, and lists the ones it couldn't check.

### How out of scope
- Touching the pstack plugin (NN5).
- Rewording pstack's text beyond the lines the rules above allow.



## Context
- [scope] The source is pstack 0.15.36, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (marketplace commit `05b49176`).
- [users] "Anyone" means anyone who installs the stack from its README, with Claude Code and without the pstack plugin.



## Other Specs
- `plan/plan-22/task-1-demos/01-01-how-and-why.spec.md`
