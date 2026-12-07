# Sub-plan: Formal checking

**plan-id:** 17  ·  **task-id:** 17.7  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 17.1

## Goal
`statechart`, `create-formal-verification-skill` and `maintain-formal-verification-skill` work in Claude Code from this repo, and never install software unasked.

## Why
- **Why the user wants this:** Inherited from plan 17: the user's stack is bad at problem-solving, and they like how pstack problem-solves.
- **Why this result:** `statechart` installs Java and the TLA+ checker by itself today, which the user ruled out.
- **Why this approach:** Inherited from plan 17 (ADR 0021): in-place edits keep every behavior and a small diff against the source.

## Out of scope
- Formally checking any part of this repo.
- Any other change to `statechart`'s code.
- Any `skills/cross-*` file.

## Permissions
- Tools needed for testing may be installed only in a temporary folder that is deleted afterwards. Nothing is added to the user's Mac or Claude Code settings. If a tool cannot be installed that way, stop and ask the user.
- Test installs and live runs use a temporary home folder, never the user's real `~/.claude`. If a live run cannot work that way, stop and ask the user.

## Final State
The three skills are in `skills/`. `statechart` is copied whole, tests included, with one code change: it stops and prints the install command instead of installing.

### Final Verification
- `plan/plan-17/task-7-demos/01-formal-checking.slides.html` (+ `.spec.md`). What this Task changes, with real lines from the source before and after, and what done looks like. Playbook: slides.
- **NN5, live:** `/statechart` without the TLA+ checker stops, prints the command that installs it, installs nothing and leaves `git status` clean. When `mise` is missing too, the message covers installing `mise`.
- With the tools installed, `statechart` checks a small model with one broken rule, draws the Mermaid chart, and gives the shortest path to the broken state.
- `statechart`'s own tests in `scripts/test` pass, apart from any that expect the automatic install, which are updated to expect the stop.
- A diff of `skills/statechart/scripts/` against pstack 0.15.36 shows only the install change and its tests.
- The two formal-verification skills say to stop and give the install command when the tool they pick is missing.
- **NN1:** a Judge lists each original's behaviors and finds none missing or partial, apart from the changes plan 17 approves.
- **NN2:** the Markdown has no Cursor-only instruction, and the scripts no Cursor path or command.
- **NN3:** every skill, agent or file named exists in this repo or in Claude Code, or is on plan 17's in-scope list. Task 17.10 checks that they all exist.
- The text uses no word in the sense `GLOSSARY.md` says to avoid.
- None of these skills has `disable-model-invocation: true`, so Claude can start them.
- **NN9:** Any of these skills that can commit, push, merge, delete or post has this line: "If you started this skill on your own, ask the user before you commit, push, merge, delete or post anything."
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Current Delta
- None of the three exists here.
- `statechart/scripts/run.ts` runs `mise install` when TLC or Java is missing.

## How
- Adapt in place (ADR 0021): keep the source's text line for line, and change only lines that name Cursor things, use a word `GLOSSARY.md` avoids, or name a skill that is left out. Remove such a clause rather than reword around it.
- Adapt from the pinned source, pstack 0.15.36 or `cursor-team-kit`, at commit `05b4917`. Translate Cursor names with `skills/third-party/pstack/claude-code.md`.
- Use `opus` where the source defaults to Opus and `sonnet` where it defaults to Grok. A role line in `~/.claude/rules/pstack-models.md` overrides the default.
- Copy `statechart` whole, then change only the install step in `scripts/run.ts` and the sentence about it in `SKILL.md`.
- Setting `TLA2TOOLS` and `JAVA` by hand keeps working.

### How out of scope
- Rewording, shortening or "improving" text that breaks no rule.

## Context
- [scope] The user is planning many changes to the existing workflows and cross skills, so nothing here is wired into them.

## Other Specs
- Plan 17's non-negotiables apply.
