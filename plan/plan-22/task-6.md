# Sub-plan: The principles get back what they lost

**plan-id:** 22  ·  **task-id:** 22.6  ·  **Date:** 2026-12-08  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 22.5


## Goal
Restore the 14 cut-down principles in full, and remove the Cursor folder names left in `create-verification-skill` and `maintain-verification-skill`.

## Why
- **Why the user wants this:** the stack is bad at problem-solving, and the user really likes how pstack does it.
- **Why this result:** pstack's skills stay as close to the original as possible, because cut-down copies lost behavior (`why` went from 810 lines to 8). Only cross skills make PRs, so the user can use these skills "without having to worry about whether it's gonna create a bunch of PR's".
- **Why this approach:** editing pstack's text in place keeps every behavior and a small difference from pstack (decision record 0021, which the user chose).

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- The line that tells every skill to read `principle-work-like-a-professional`. That belongs to Plan: Work like a professional.
- `maintain-verification-skill` no longer making PRs. That belongs to Plan: PRs without a plan.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
Every principle does everything pstack's does, `principle-redesign-from-first-principles` keeps "or feature", and the link to `benchmark-checklist` works.

### Final Verification
- `plan/plan-22/task-6-demos/01-principles.html` (+ `.spec.md`). Each principle's missing pieces, before and after. Made with the interactive-prototype playbook.
- Each of the 14 principles in demo 3 has every piece back. `principle-type-system-discipline` drops only its `typescript-best-practices` pointer.
- `principle-separate-before-serializing-shared-state` has `disable-model-invocation: true`, like every other principle.
- `principle-explain-the-number:14` links to `../benchmark-checklist/SKILL.md`, which exists.
- `create-verification-skill` and `maintain-verification-skill` name no `.cursor/skills/` folder.
- Every principle still has no `hooks:` line, so `test/plan_2/test_plan_level.py` still passes (NN10). A fresh agent finds 0 missing and 0 partial behaviors (NN1).



## Current Delta
- 14 principles are 3 to 23 lines shorter than pstack's (demo 3).
- `principle-separate-before-serializing-shared-state` lost its `disable-model-invocation`.
- `create-verification-skill:11,27,38` and `maintain-verification-skill:25` name `.cursor/skills/verify-*`.



## How
- Keep pstack 0.15.36's text line for line. Change only lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, things that are left out, and the plan's deliberate differences. Remove a clause that names a left-out skill rather than rewording around it (decision record 0021).
- Take every file from `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (NN9), never from a newer version.
- Turn Cursor names into Claude Code names with `skills/third-party/pstack/claude-code.md`. Point every "Subagents section of the poteto-mode skill" line to the Subagents section in that file.
- Where pstack's default model is Grok, the default is Sonnet. `~/.claude/rules/pstack-models.md` still wins. Opus, Sonnet and Haiku count as different models.
- Every incoming skill goes in `skills/<name>/` with all of its reference and script files.
- Each principle starts again from pstack's text, with the allowed edits.

### How out of scope
- Touching the pstack plugin (NN5).
- Rewording pstack's text beyond the lines the rules above allow.



## Context
- [scope] The source is pstack 0.15.36, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (marketplace commit `05b49176`).
- [users] "Anyone" means anyone who installs the stack from its README, with Claude Code and without the pstack plugin.



## Other Specs
- `plan/plan-22/task-6-demos/01-01-principles.spec.md`
