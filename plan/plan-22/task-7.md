# Sub-plan: sharpen gone, and the guides say what's true

**plan-id:** 22  ·  **task-id:** 22.7  ·  **Date:** 2026-12-08  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 22.2, 22.3, 22.4, 22.5, 22.6


## Goal
Remove `sharpen`, and make the README, the skill list and the glossary match the pstack skills as they now are.

## Why
- **Why the user wants this:** the stack is bad at problem-solving, and the user really likes how pstack does it.
- **Why this result:** pstack's skills stay as close to the original as possible, because cut-down copies lost behavior (`why` went from 810 lines to 8). Only cross skills make PRs, so the user can use these skills "without having to worry about whether it's gonna create a bunch of PR's".
- **Why this approach:** editing pstack's text in place keeps every behavior and a small difference from pstack (decision record 0021, which the user chose).

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- The overview of the whole stack. That belongs to Plan: Guides and clean-up.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.
- Task 22.7: always stop and ask the user right before deleting the link `~/.claude/skills/sharpen`.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
A README install into an empty test home gives every skill and agent of this plan and no `sharpen`, and the guides describe each pstack skill truly.

### Final Verification
- `plan/plan-22/task-7-demos/01-install-and-guides.html` (+ `.spec.md`). A README install into an empty test home, and the skill list. Made with the interactive-prototype playbook.
- Following the README's install steps in an empty test home with no pstack plugin gives every incoming skill and agent (NN7).
- `skills/third-party/pstack/sharpen/` and the link `~/.claude/skills/sharpen` are gone. No guide, and no test fixture that is still used, names `sharpen` as a skill.
- `README.md` and `docs/skill-catalogue.md` no longer call `architect` "a two-line version" or "shortened", and list the new skills.
- `docs/picking-a-skill.md` and the lines of `GLOSSARY.md` that name these skills match who can start each one.
- The pstack plugin's files and its line in `~/.claude/settings.json` are the same as before the plan (NN5). Every test that passed before the plan still passes (NN10).



## Current Delta
- `~/.claude/skills/sharpen` links to `skills/third-party/pstack/sharpen`.
- `README.md:7,120,218`, `docs/skill-catalogue.md:41-58`, `docs/picking-a-skill.md:24` and `GLOSSARY.md:261,409` describe the pstack copies as they were.
- `docs/skill-catalogue.md:58` and test fixtures name `sharpen`.



## How
- Keep pstack 0.15.36's text line for line. Change only lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, things that are left out, and the plan's deliberate differences. Remove a clause that names a left-out skill rather than rewording around it (decision record 0021).
- Take every file from `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (NN9), never from a newer version.
- Turn Cursor names into Claude Code names with `skills/third-party/pstack/claude-code.md`. Point every "Subagents section of the poteto-mode skill" line to the Subagents section in that file.
- Where pstack's default model is Grok, the default is Sonnet. `~/.claude/rules/pstack-models.md` still wins. Opus, Sonnet and Haiku count as different models.
- Every incoming skill goes in `skills/<name>/` with all of its reference and script files.
- Only the lines this plan makes wrong change. No new guide pages.

### How out of scope
- Touching the pstack plugin (NN5).
- Rewording pstack's text beyond the lines the rules above allow.



## Context
- [scope] The source is pstack 0.15.36, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (marketplace commit `05b49176`).
- [users] "Anyone" means anyone who installs the stack from its README, with Claude Code and without the pstack plugin.



## Other Specs
- `plan/plan-22/task-7-demos/01-01-install-and-guides.spec.md`
