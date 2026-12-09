# Sub-plan: Explaining to you: bro, ketchup and teach

**plan-id:** 22  ·  **task-id:** 22.3  ·  **Date:** 2026-12-08  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 22.1


## Goal
Bring in `bro`, `ketchup` and `teach`, which only the user starts.

## Why
- **Why the user wants this:** the stack is bad at problem-solving, and the user really likes how pstack does it.
- **Why this result:** pstack's skills stay as close to the original as possible, because cut-down copies lost behavior (`why` went from 810 lines to 8). Only cross skills make PRs, so the user can use these skills "without having to worry about whether it's gonna create a bunch of PR's".
- **Why this approach:** editing pstack's text in place keeps every behavior and a small difference from pstack (decision record 0021, which the user chose).

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- `/cross-teach`, which the user wants later.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
The user can type `/bro`, `/ketchup` and `/teach`. `teach` uses `how`, and reads commits and PRs itself instead of starting `why`.

### Final Verification
- `plan/plan-22/task-3-demos/01-explaining.html` (+ `.spec.md`). One chat for each skill. Made with the interactive-prototype playbook.
- All three have `disable-model-invocation: true` (NN4). `teach` is marked 🟡 as uncertain in `ADAPTED.md`, because it may change when `/cross-teach` is built.
- `teach` names no `why`, and gets the history behind the code from commits and PRs.
- A fresh agent finds 0 missing and 0 partial behaviors against pstack 0.15.36, apart from the change to `teach` (NN1). No Cursor-only or left-out name remains (NN2).



## Current Delta
- None of the three is in the stack (`bro` 7 lines, `ketchup` 43, `teach` 23).
- `teach` runs `why`, and its line 9 points to Cursor's adapter.



## How
- Keep pstack 0.15.36's text line for line. Change only lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, things that are left out, and the plan's deliberate differences. Remove a clause that names a left-out skill rather than rewording around it (decision record 0021).
- Take every file from `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (NN9), never from a newer version.
- Turn Cursor names into Claude Code names with `skills/third-party/pstack/claude-code.md`. Point every "Subagents section of the poteto-mode skill" line to the Subagents section in that file.
- Where pstack's default model is Grok, the default is Sonnet. `~/.claude/rules/pstack-models.md` still wins. Opus, Sonnet and Haiku count as different models.
- Every incoming skill goes in `skills/<name>/` with all of its reference and script files.

### How out of scope
- Touching the pstack plugin (NN5).
- Rewording pstack's text beyond the lines the rules above allow.



## Context
- [scope] The source is pstack 0.15.36, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (marketplace commit `05b49176`).
- [users] "Anyone" means anyone who installs the stack from its README, with Claude Code and without the pstack plugin.



## Other Specs
- `plan/plan-22/task-3-demos/01-01-explaining.spec.md`
