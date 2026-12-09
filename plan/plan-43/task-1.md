# Sub-plan: Your verify-skill fixes stay in your folder

**plan-id:** 43  ·  **task-id:** 43.1  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 

**After this you can:** run `/maintain-verification-skill` on a project whose verify skill has drifted, and get the fixes in your folder with before and after in the report, and no branch, commit, push or PR.
**Worth attacking:** a leftover "PR" or "ship" word elsewhere in the skill could still lead an agent to push.

## Goal
`maintain-verification-skill` stops making PRs: its proven corrections stay uncommitted in the user's folder, and its report shows each one before and after.

## Why
- **Why the user wants this:** only cross skills push work or make PRs, so the user can use the other skills "without having to worry about whether it's gonna create a bunch of PR's" (ticket 70, ADR 0042). The map's Notes name `maintain-verification-skill` explicitly.
- **Why this result:** the sample for this skill was "the corrected instruction, before and after" (ticket 70); with no PR, that goes in the report.
- **Why this approach:** the smallest change to the skill's text (principle-shaping-or-settled-work: tidying is Settled Work, and goes first). Tidying first means the later Tasks never meet a skill that still makes PRs.

## Out of scope
- The source wave, live pass and triage of the skill, which stay as they are.
- `create-verification-skill`, which makes no PR today.
- Offering a PR, or another skill, at the end of a run.

## Permissions
- Old Checks that freeze the text of a skill, agent, hook, tool or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.

## Final State
`skills/maintain-verification-skill/SKILL.md` and `docs/skill-catalogue.md` say its corrections stay in the user's folder, and a run with corrections leaves them uncommitted, with before and after in its report.

### Final Verification
- `plan/plan-43/task-1-demos/01-fixes-stay-in-your-folder.html` (+ `.spec.md`): the end of a run before and after this Task. Made with the interactive-prototype playbook. Every rule and example of the spec is a requirement.
- Practice run 5 of the plan: `/maintain-verification-skill` on `recipe-box` with a drifted verify skill. After it, `git status` shows only the corrections as uncommitted changes, `git branch --list` and `git log -1` are unchanged, and `gh pr list --state all` has no new PR.
- `grep -niE "\bPR\b|ship" skills/maintain-verification-skill/SKILL.md` finds no line that tells the agent to open a PR, push or ship.
- Lines no rule touches stay word for word (plan Must-have 9).

## Current Delta
- `skills/maintain-verification-skill/SKILL.md` L3, L17, L18, L37 and L39 speak of a PR (plan `Current Delta`).
- `docs/skill-catalogue.md` L81 names it as the one skill in that table that can open a PR.

## How 
- Change only the five lines of rule 1 of the demo's spec, and the sentence of its rule 3.
- This Task's Checks: a text Check on the skill and the catalogue line, and practice run 5, filed by the Verification Handler in `test/cross_verification/` with `test/coverage/cross-verification.md` (or the Area plan 33 gives these skills), fixtures in `test/fixtures/plan-43/`.

### How out of scope
- Rewording any other line of the skill.

## Context
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [auto-yes] Does the report offer a PR? → no (see the plan's `Context`).

## Other Specs
- none
