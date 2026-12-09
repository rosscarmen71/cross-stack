# Sub-plan: Writing and code clean-up

**plan-id:** 22  ·  **task-id:** 22.5  ·  **Date:** 2026-12-08  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 22.1


## Goal
Bring in `no-comments` with its `comment-sicko` agent, `unslop`, `technical-writing` and `benchmark-checklist`, and move `blast-radius` in with the other skills.

## Why
- **Why the user wants this:** the stack is bad at problem-solving, and the user really likes how pstack does it.
- **Why this result:** pstack's skills stay as close to the original as possible, because cut-down copies lost behavior (`why` went from 810 lines to 8). Only cross skills make PRs, so the user can use these skills "without having to worry about whether it's gonna create a bunch of PR's".
- **Why this approach:** editing pstack's text in place keeps every behavior and a small difference from pstack (decision record 0021, which the user chose).

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Deciding whether `no-comments` runs before review. That belongs to the plans that make PRs.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
The user or a step can start `no-comments` and `blast-radius`. Any agent can use `unslop`, `technical-writing` and `benchmark-checklist` when they fit. `comment-sicko` installs from the README.

### Final Verification
- `plan/plan-22/task-5-demos/01-writing-and-clean-up.html` (+ `.spec.md`). `/no-comments` and `/blast-radius` in a chat. Made with the interactive-prototype playbook.
- `agents/comment-sicko/AGENT.md` exists and the README's install steps link it (NN7). It reads commits itself and names no `why`.
- `no-comments` and `blast-radius` have `disable-model-invocation: true`. `unslop`, `technical-writing` and `benchmark-checklist` don't.
- `skills/blast-radius/` exists, `skills/third-party/pstack/blast-radius/` doesn't, and `blast-radius` keeps its quick look at PRs and commits in place of `why`.
- A fresh agent finds 0 missing and 0 partial behaviors against pstack 0.15.36 (NN1). No Cursor-only or left-out name remains (NN2).



## Current Delta
- `no-comments` (26 lines), `unslop` (62), `technical-writing` (108), `benchmark-checklist` (39) and the agent `comment-sicko` (32) are not in the stack.
- `no-comments:21` starts `comment-sicko` through Cursor's Task tool. `comment-sicko:26` starts `why`.
- `blast-radius` sits unchanged in `skills/third-party/pstack/blast-radius/`.
- `README.md:149-155` link only the cross agents.



## How
- Keep pstack 0.15.36's text line for line. Change only lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, things that are left out, and the plan's deliberate differences. Remove a clause that names a left-out skill rather than rewording around it (decision record 0021).
- Take every file from `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (NN9), never from a newer version.
- Turn Cursor names into Claude Code names with `skills/third-party/pstack/claude-code.md`. Point every "Subagents section of the poteto-mode skill" line to the Subagents section in that file.
- Where pstack's default model is Grok, the default is Sonnet. `~/.claude/rules/pstack-models.md` still wins. Opus, Sonnet and Haiku count as different models.
- Every incoming skill goes in `skills/<name>/` with all of its reference and script files.
- Only the README's agent install lines change in this Task.

### How out of scope
- Touching the pstack plugin (NN5).
- Rewording pstack's text beyond the lines the rules above allow.



## Context
- [scope] The source is pstack 0.15.36, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (marketplace commit `05b49176`).
- [users] "Anyone" means anyone who installs the stack from its README, with Claude Code and without the pstack plugin.



## Other Specs
- `plan/plan-22/task-5-demos/01-01-writing-and-clean-up.spec.md`
