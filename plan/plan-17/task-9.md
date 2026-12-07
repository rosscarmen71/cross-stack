# Sub-plan: poteto-mode

**plan-id:** 17  ·  **task-id:** 17.9  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 17.2, 17.3, 17.4, 17.5, 17.6, 17.7, 17.8

## Goal
`poteto-mode`, its 23 playbooks and the agent `poteto-agent` work in Claude Code, and send each request to the right skill or playbook.

## Why
- **Why the user wants this:** Inherited from plan 17: the user's stack is bad at problem-solving, and they like how pstack problem-solves.
- **Why this result:** `poteto-mode` is what ties pstack's skills together into the problem-solving the user likes.
- **Why this approach:** Inherited from plan 17 (ADR 0021): in-place edits keep every behavior and a small diff against the source.

## Out of scope
- `cross-mode`.
- Cursor's separate `orchestrate` plugin.
- Linking the agent in the README (Task 17.10).
- Any `skills/cross-*` file.

## Permissions
- Tools needed for testing may be installed only in a temporary folder that is deleted afterwards. Nothing is added to the user's Mac or Claude Code settings. If a tool cannot be installed that way, stop and ask the user.
- Test installs and live runs use a temporary home folder, never the user's real `~/.claude`. If a live run cannot work that way, stop and ask the user.

## Final State
`skills/poteto-mode/` holds the adapted skill with all 23 playbooks, its reference and its scripts, and `agents/poteto-agent/AGENT.md` holds its agent. Work that went to Cursor's cloud runs locally.

### Final Verification
- `plan/plan-17/task-9-demos/01-poteto-mode.slides.html` (+ `.spec.md`). What this Task changes, with real lines from the source before and after, and what done looks like. Playbook: slides.
- **Live:** the 5 example requests in `plan/plan-17/demos/05-poteto-mode-routing.spec.md` each go to the skill or playbook listed there. Each run may stop once the route is clear.
- **NN9:** `poteto-mode` has `disable-model-invocation: true`, so it runs only when the user types it.
- All 23 playbooks of pstack 0.15.36 are there, Orchestrate included.
- Orchestrate, Autopilot-full, Multi-phase plan and Shipping run their agents on this computer, in separate worktrees when they write files, and say so.
- The tests that ship in `skills/poteto-mode/scripts/` pass.
- **NN1:** a Judge lists each original's behaviors and finds none missing or partial, apart from the changes plan 17 approves.
- **NN2:** the Markdown has no Cursor-only instruction, and the scripts no Cursor path or command.
- **NN3:** every skill, agent or file named exists in this repo or in Claude Code, or is on plan 17's in-scope list. Task 17.10 checks that they all exist.
- The text uses no word in the sense `GLOSSARY.md` says to avoid.
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Current Delta
- Neither `poteto-mode` nor `poteto-agent` exists here.
- 114 lines of `poteto-mode` and 2 of `poteto-agent` name Cursor things.
- Its text names `setup-pstack`, which is left out.

## How
- Adapt in place (ADR 0021): keep the source's text line for line, and change only lines that name Cursor things, use a word `GLOSSARY.md` avoids, or name a skill that is left out. Remove such a clause rather than reword around it.
- Adapt from the pinned source, pstack 0.15.36 or `cursor-team-kit`, at commit `05b4917`. Translate Cursor names with `skills/third-party/pstack/claude-code.md`.
- Use `opus` where the source defaults to Opus and `sonnet` where it defaults to Grok. A role line in `~/.claude/rules/pstack-models.md` overrides the default.
- Adapt every playbook in place. Do not merge, drop or shorten any.
- `references/bugbot-triage.md` becomes guidance for any automated PR reviewer.
- Where the text points to `/setup-pstack`, point to `~/.claude/rules/pstack-models.md` instead when the sentence is about choosing models. Remove the clause otherwise.

### How out of scope
- Rewording, shortening or "improving" text that breaks no rule.

## Context
- [scope] The user is planning many changes to the existing workflows and cross skills, so nothing here is wired into them.

## Other Specs
- Plan 17's non-negotiables apply.
