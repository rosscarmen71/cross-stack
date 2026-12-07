# Sub-plan: Switch over

**plan-id:** 17  ·  **task-id:** 17.10  ·  **Date:** 2026-12-06  ·  **Status:** approved

**depends-on:** 17.9

## Goal
Cross_Skills replaces the pstack plugin: the README installs everything, the docs are right, every name resolves, and the plugin is uninstalled.

## Why
- **Why the user wants this:** Inherited from plan 17: the user's stack is bad at problem-solving, and they like how pstack problem-solves.
- **Why this result:** Uninstalling last means pstack's originals stay on this computer until everything that replaces them is proven.
- **Why this approach:** Inherited from plan 17 (ADR 0021): in-place edits keep every behavior and a small diff against the source.

## Out of scope
- New guide pages.
- Removing the `cursor-plugins` marketplace or any other plugin.
- Any change to plans 7 and 16 other than the plugin paths.
- Any `skills/cross-*` file.

## Permissions
- Tools needed for testing may be installed only in a temporary folder that is deleted afterwards. Nothing is added to the user's Mac or Claude Code settings. If a tool cannot be installed that way, stop and ask the user.
- Test installs and live runs use a temporary home folder, never the user's real `~/.claude`. If a live run cannot work that way, stop and ask the user.
- Task 17.10: always stop and ask the user right before uninstalling the pstack plugin. It is the only change allowed to the user's real Claude Code setup.

## Final State
A clean install from the README gives every in-scope skill and agent without the plugin. The plugin is uninstalled, and no skill is listed twice.

### Final Verification
- `plan/plan-17/task-10-demos/01-switch-over.slides.html` (+ `.spec.md`). What this Task changes, with real lines from the source before and after, and what done looks like. Playbook: slides.
- **NN8:** following the README's Install steps into an empty home folder gives all 56 adapted skills and both agents.
- **NN3:** across all adapted skills and agents, every skill, agent or file named exists in this repo or in Claude Code: 0 unresolved.
- After the uninstall, Claude Code's plugin list has no pstack, its skill list has no `pstack:` entry, and no skill is listed twice.
- The plugin is uninstalled only after every other Check of plan 17 passes.
- `plan/plan-16.md` and `plan/plan-7/task-6.md` name no path inside the pstack plugin, and the paths they name exist.
- The README's folder list, Install steps and Status, and the pstack rows in `docs/skill-catalogue.md`, match what is in the repo.
- ADR 0011 has a note that an agent can now start `/arena`.
- **NN4:** no file outside this Task's file scope changes, and every test that passed before still passes.

## Current Delta
- The README's Install steps link only the cross agents, and its Status says `architect` is a two-line version and `interrogate` is behind.
- `docs/skill-catalogue.md` lists `architect` as shortened and `blast-radius` and `sharpen` as unchanged third-party copies, and lacks the new skills.
- `plan/plan-16.md` and `plan/plan-7/task-6.md` name paths in the plugin's folder.
- The plugin is enabled in `~/.claude/settings.json`.

## How
- Uninstall with `claude plugin uninstall pstack@cursor-plugins`, as the last step.
- In ADR 0011, add a note and leave the decision's text as it is.

### How out of scope
- Rewording, shortening or "improving" text that breaks no rule.

## Context
- [scope] The user is planning many changes to the existing workflows and cross skills, so nothing here is wired into them.

## Other Specs
- Plan 17's non-negotiables apply.
