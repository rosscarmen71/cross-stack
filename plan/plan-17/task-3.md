# Sub-plan: Restore the principles

**plan-id:** 17  ·  **task-id:** 17.3  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 17.1

## Goal
The 24 principles copied from pstack say everything their originals say, in this repo's words.

## Why
- **Why the user wants this:** Inherited from plan 17: the user's stack is bad at problem-solving, and they like how pstack problem-solves.
- **Why this result:** The cut lines include the debugging habits the user likes in pstack.
- **Why this approach:** Inherited from plan 17 (ADR 0021): in-place edits keep every behavior and a small diff against the source.

## Out of scope
- Principles that did not come from pstack, such as `principle-get-specific`.
- How the cross skills name or read principles.
- Any `skills/cross-*` file.

## Permissions
- Tools needed for testing may be installed only in a temporary folder that is deleted afterwards. Nothing is added to the user's Mac or Claude Code settings. If a tool cannot be installed that way, stop and ask the user.
- Test installs and live runs use a temporary home folder, never the user's real `~/.claude`. If a live run cannot work that way, stop and ask the user.

## Final State
All 24 principles hold every behavior of pstack 0.15.36. They are still read by name, as today.

### Final Verification
- `plan/plan-17/task-3-demos/01-principles.slides.html` (+ `.spec.md`). What this Task changes, with real lines from the source before and after, and what done looks like. Playbook: slides.
- All 15 missing and 6 partial rows for the principles in `plan/plan-17/demos/06-behavior-audit.html` are kept.
- The 23 principles with `disable-model-invocation: true` keep it, and `principle-separate-before-serializing-shared-state` stays without it.
- Every folder name and `name:` field is unchanged, so the cross skills still find each principle.
- **NN1:** a Judge lists each original's behaviors and finds none missing or partial, apart from the changes plan 17 approves.
- **NN2:** the Markdown has no Cursor-only instruction, and the scripts no Cursor path or command.
- **NN3:** every skill, agent or file named exists in this repo or in Claude Code, or is on plan 17's in-scope list. Task 17.10 checks that they all exist.
- The text uses no word in the sense `GLOSSARY.md` says to avoid.
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Current Delta
- 13 principles have gaps: 15 behaviors missing and 6 partial (Demo F).
- The other 11 have every behavior.

## How
- Adapt in place (ADR 0021): keep the source's text line for line, and change only lines that name Cursor things, use a word `GLOSSARY.md` avoids, or name a skill that is left out. Remove such a clause rather than reword around it.
- Adapt from the pinned source, pstack 0.15.36 or `cursor-team-kit`, at commit `05b4917`. Translate Cursor names with `skills/third-party/pstack/claude-code.md`.
- Use `opus` where the source defaults to Opus and `sonnet` where it defaults to Grok. A role line in `~/.claude/rules/pstack-models.md` overrides the default.
- Start the 13 principles with gaps again from pstack 0.15.36, then make the minimal edits.
- In the other 11, change only lines that break a rule.

### How out of scope
- Rewording, shortening or "improving" text that breaks no rule.

## Context
- [scope] The user is planning many changes to the existing workflows and cross skills, so nothing here is wired into them.

## Other Specs
- Plan 17's non-negotiables apply.
