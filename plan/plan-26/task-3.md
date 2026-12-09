# Sub-plan: Remove the old interviews

**plan-id:** 26  ·  **task-id:** 26.3  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 26.1

## Goal
Remove `grill-what-with-docs`, `grill-how-with-docs`, `grill-with-docs` and `grill_me` from the project and from the user's skills folder, keeping a copy of the user's own `grill_me`, and make `/cross-plan` step 3.1 run `grill-how` and `domain-modeling` instead.

## Why
- **Why the user wants this:** the stack keeps only skills with one clear job. The interviews and `domain-modeling` now do what the wrappers did.
- **Why this result:** the user's own `grill_me` is their own text, so a copy is kept before it is deleted.
- **Why this approach:** removal comes last, once nothing points to the removed skills.

## Out of scope
- Every file in `~/.claude/skills/` other than the four entries named here.
- Everything in the plan's `out of scope`.

## Permissions
- The build may delete `grill-what-with-docs`, `grill-how-with-docs`, `grill-with-docs` and the folder `grill_me` in `~/.claude/skills/`, only after `plan/plan-26/your-grill_me/SKILL.md` exists, and nothing else in `~/.claude/skills/`.

## Final State
The four skills are gone from `skills/` and `~/.claude/skills/`, a byte-for-byte copy of the user's own `grill_me` is at `plan/plan-26/your-grill_me/SKILL.md`, `/cross-plan` step 3.1 runs `grill-how` and `domain-modeling`, and no guide or current test names the removed skills.

### Final Verification
- `plan/plan-26/task-3-demos/01-what-goes.slides.html` (+ `.spec.md`). Each removal and each changed line, today next to after. Made with the slides playbook.
- `plan/plan-26/demos/03-every-file-it-changes.slides.html` slide 2.
- **Try it:** typing `/grill-with-docs` or `/grill_me` starts no skill.
- `plan/plan-26/your-grill_me/SKILL.md` matches the user's original byte for byte, checked against a hash taken before anything is deleted. (Must-have 3)
- None of the four names appears in any file outside `plan/`, `test/fixtures/` and `.git/`.
- In `~/.claude/skills/`, only those four entries are gone.
- `docs/images/calls.svg` and `docs/images/pick-a-skill.svg` are rebuilt by `docs/images/build.py` and show none of the removed skills.

## Current Delta
- `skills/grill-what-with-docs/`, `skills/grill-how-with-docs/`, `skills/grill-with-docs/` (with `agents/openai.yaml`) and `skills/third-party/matt_pocock/grill_me/` (with `agents/openai.yaml`) exist.
- `~/.claude/skills/` has links `grill-what-with-docs`, `grill-how-with-docs`, `grill-with-docs` into this project, and a real folder `grill_me` holding the user's own version, which asks one question at a time.
- `skills/cross-plan/SKILL.md` step 3.1 item 1 runs `/grill-how-with-docs` (in whatever wording plan 21 leaves it).
- `docs/skill-catalogue.md` lines 22 to 24, `docs/picking-a-skill.md` line 21, `docs/images/build.py` lines 412 and 429, `docs/images/calls.svg`, `docs/images/pick-a-skill.svg` name them.
- `test/plan_2/test_plan_level.py` guards `skills/grill-how-with-docs/SKILL.md`. `test/plan_1/test_plan_level.py` guards `skills/cross-plan`. Plan 23's test lists the wrappers among every skill.

## How
- Copy first, hash, then delete. Delete the links in `~/.claude/skills/` with `rm` on the link, never on its target.
- In `/cross-plan` step 3.1 item 1, only the skill name changes: `/grill-how-with-docs` becomes `/grill-how`, with `domain-modeling` (for example "Run the **`/grill-how`** skill, with **`domain-modeling`**, to get…"). If plan 21 changed how the step starts a skill, keep its way.
- Remove whole rows or list items that name the removed skills. Where a row names a kept skill too (`grilling`, `domain-modeling`), keep that skill in the row.
- Old tests drop the removed files from their lists, and keep guarding everything else.

### How out of scope
- Any other line of `/cross-plan`.

## Context
- [map] Plan: Interviews: https://github.com/rosscarmen71/cross-stack/issues/78
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [user] The user's own `grill_me` is deleted, as the ticket says, after a copy is kept in this plan's folder (round 1).

## Other Specs
- `docs/skill-catalogue.md` after this Task: the row "`grill-what-with-docs`, `grill-how-with-docs`" is gone; the row "`grill-with-docs`, `domain-modeling`" names only `domain-modeling`; the row "`grilling`, `grill_me`" names only `grilling`.
- `docs/picking-a-skill.md`: the `/grill-with-docs` row is gone.
- `docs/images/build.py`: the `/grill-with-docs` box (line 412) is gone, and line 429's `grill-how-with-docs` becomes `grill-how`.
