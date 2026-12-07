# Sub-plan: Credits and conversion table

**plan-id:** 17  ·  **task-id:** 17.1  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 

## Goal
Every adapted skill and agent has a credit row with its source, version and commit, and every Cursor name has one agreed Claude Code translation for the later Tasks to follow.

## Why
- **Why the user wants this:** Inherited from plan 17: the user's stack is bad at problem-solving, and they like how pstack problem-solves.
- **Why this result:** The rows are all written here so that the seven parallel Tasks never edit the same table.
- **Why this approach:** Inherited from plan 17 (ADR 0021): in-place edits keep every behavior and a small diff against the source.

## Out of scope
- Adapting any skill or agent.
- Moving `blast-radius` (Task 17.4) and `sharpen` (Task 17.5).
- Any `skills/cross-*` file.

## Permissions
- Tools needed for testing may be installed only in a temporary folder that is deleted afterwards. Nothing is added to the user's Mac or Claude Code settings. If a tool cannot be installed that way, stop and ask the user.
- Test installs and live runs use a temporary home folder, never the user's real `~/.claude`. If a live run cannot work that way, stop and ask the user.

## Final State
`skills/third-party/` holds both sources' licenses and one credits table each, and `claude-code.md` translates every Cursor name the in-scope skills use into a Claude Code name that works without the plugin.

### Final Verification
- `plan/plan-17/task-1-demos/01-credits.slides.html` (+ `.spec.md`). What this Task changes, with real lines from the source before and after, and what done looks like. Playbook: slides.
- pstack's `ADAPTED.md` has exactly 55 rows: the 21 new skills, the 32 copies, `poteto-agent` and `comment-sicko`. Each has the name, source path, version `0.15.36` and commit `05b4917`.
- `cursor-team-kit`'s `ADAPTED.md` has exactly 3 rows: `control-cli`, `control-ui` and `deslop`, each with the version in that plugin's manifest and commit `05b4917`.
- Each `ADAPTED.md` names its source's GitHub URL and folder.
- **NN6:** both `THIRD_PARTY_LICENSE.md` files hold the source's full MIT license text, copyright line included.
- `claude-code.md` contains no `pstack:` name, and has a row for each Cursor thing in the plan's `current delta`: Task, AskQuestion, agent types, `readonly`, cloud machines, model names, the models rule, chat transcripts, `create-skill` and Bugbot.
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Current Delta
- Neither `ADAPTED.md` exists, and there is no `skills/third-party/cursor-team-kit/`.
- `claude-code.md` tells agents to use `/pstack:<name>`, `pstack:poteto-agent` and `pstack:comment-sicko`, which stop working once the plugin is gone.

## How
- Copy each license from the source plugin's `LICENSE` file.
- Keep `claude-code.md`'s existing tables. Change the rows that name the plugin, and add the missing rows.
- Model names: pstack's Opus default becomes `opus` and its Grok default becomes `sonnet`.
- Where a skill asks for another model family, Opus, Sonnet and Haiku count as different families.

### How out of scope
- Rewording, shortening or "improving" text that breaks no rule.

## Context
- [scope] The user is planning many changes to the existing workflows and cross skills, so nothing here is wired into them.

## Other Specs
- Plan 17's non-negotiables apply.
