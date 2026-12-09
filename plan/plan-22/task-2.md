# Sub-plan: /correct, /reflect and /recall

**plan-id:** 22  ·  **task-id:** 22.2  ·  **Date:** 2026-12-08  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 22.1


## Goal
Bring in `correct`, `reflect` and `recall`, which only the user starts, with their deliberate differences.

## Why
- **Why the user wants this:** the stack is bad at problem-solving, and the user really likes how pstack does it.
- **Why this result:** pstack's skills stay as close to the original as possible, because cut-down copies lost behavior (`why` went from 810 lines to 8). Only cross skills make PRs, so the user can use these skills "without having to worry about whether it's gonna create a bunch of PR's".
- **Why this approach:** editing pstack's text in place keeps every behavior and a small difference from pstack (decision record 0021, which the user chose).

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- PRs for what `/correct` leaves in the folder. That belongs to Plan: /cross-mode: everyday jobs.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
The user can type `/correct`, `/reflect` and `/recall` in any project. None of them pushes or makes a PR, and none reads another project's chats unless asked.

### Final Verification
- `plan/plan-22/task-2-demos/01-correct-reflect-recall.html` (+ `.spec.md`). One chat for each skill. Made with the interactive-prototype playbook.
- `/correct` in this project names the mistake that happened twice (`e66bbbb`, `bfce77c`), says which level it chose and why a higher one didn't work, adds a guard that fails on the code from before `e66bbbb`, and leaves one commit on the current branch for each mistake. It runs on 3 requests, judged by two judges on different models.
- After the `/correct` runs, nothing new is on GitHub, and the only new commits are guards (NN3).
- `/reflect` asks before adding anything to the project's GitHub issues. It changes a skill of this stack in place only after the user's yes, and commits nothing. For a skill from elsewhere, it shows the change and asks where to put it.
- `/recall` reads only the current project's chats under `~/.claude/projects/` unless the user names another project (NN8). It reads commits and PRs itself, and never starts `why`.
- All three have `disable-model-invocation: true` (NN4).
- A fresh agent finds 0 missing and 0 partial behaviors against pstack 0.15.36, apart from the differences above (NN1). No Cursor-only or left-out name remains (NN2).



## Current Delta
- None of the three is in the stack (`correct` 32 lines, `reflect` 5 files and 250 lines, `recall` 37 lines).
- pstack's `reflect` files to a tracker without asking (`:51`), copies skills to `.cursor/skills/` (`:53`) and hands off to Cursor's `create-skill` (`:58-60`).
- `recall:17` and `reflect:17,20` read Cursor chat transcripts. `recall:15,22` use `why`. `recall:19` names `automate-me` and `session-pickup`.



## How
- Keep pstack 0.15.36's text line for line. Change only lines that name Cursor-only things, words `GLOSSARY.md` says to avoid, things that are left out, and the plan's deliberate differences. Remove a clause that names a left-out skill rather than rewording around it (decision record 0021).
- Take every file from `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (NN9), never from a newer version.
- Turn Cursor names into Claude Code names with `skills/third-party/pstack/claude-code.md`. Point every "Subagents section of the poteto-mode skill" line to the Subagents section in that file.
- Where pstack's default model is Grok, the default is Sonnet. `~/.claude/rules/pstack-models.md` still wins. Opus, Sonnet and Haiku count as different models.
- Every incoming skill goes in `skills/<name>/` with all of its reference and script files.
- Chat history is read from `~/.claude/projects/<slug>/<session>.jsonl`, with helpers' transcripts in `<session>/subagents/`.
- Where pstack's `reflect` hands off to `create-skill`, it hands off to the user's `skill-creator`.

### How out of scope
- Touching the pstack plugin (NN5).
- Rewording pstack's text beyond the lines the rules above allow.



## Context
- [scope] The source is pstack 0.15.36, at `~/.claude/plugins/cache/cursor-plugins/pstack/0.15.36/` (marketplace commit `05b49176`).
- [users] "Anyone" means anyone who installs the stack from its README, with Claude Code and without the pstack plugin.



## Other Specs
- `plan/plan-22/task-2-demos/01-01-correct-reflect-recall.spec.md`
