# Sub-plan: `wayfinder` is gone

**plan-id:** 45  ·  **task-id:** 45.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none

**After this you can:** type `/wayfinder` and see nothing start, while the skill guide still credits Matt Pocock's Wayfinder for `/cross-map`, with a link.

## Goal
Remove `wayfinder`, which `/cross-map` replaces, from the project and from the user's skills folder, without losing the credit and licence that `/cross-map`'s adaptation still owes it.

## Why
- **Why the user wants this:** "`wayfinder`, because `/cross-map` replaces it" ([Which skills should the stack have?](https://github.com/rosscarmen71/cross-stack/issues/34), "Removed, when a plan gets to it").
- **Why this result:** done when "removing a skill loses nothing it could do, unless the user agreed to lose it" (same ticket, "Done when" 4): everything Wayfinder did lives on in `/cross-map`.
- **Why this approach:** tidying first, as its own Task (`principle-shaping-or-settled-work`), the way plan 26 removed the old interviews: delete the link, never its target, and change only the lines that name it. The MIT licence still applies to `/cross-map`'s adaptation, `grilling` and `improve-codebase-architecture`, so it stays.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Every other file in `~/.claude/skills/`, including the dangling links earlier plans left.
- `skills/third-party/matt_pocock/THIRD_PARTY_LICENSE.md`, `grilling` and `improve-codebase-architecture`.
- Old coverage notes and fixtures that mention `wayfinder` as history (`test/plan-3-coverage.md`, `test/plan-5-coverage.md`, `test/fixtures/`), and `plan/`.
- Everything in the plan's `out of scope`.

## Permissions
- The build may delete the link `~/.claude/skills/wayfinder` (with `rm` on the link, never its target), and nothing else in `~/.claude/`.
- Old Checks that freeze the text of `rules/cross-doors.md` or `docs/skill-catalogue.md` may be changed to allow this Task's lines. No other old Check may be loosened.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`skills/third-party/matt_pocock/wayfinder/` and `~/.claude/skills/wayfinder` are gone, no current rule, guide or test names `wayfinder` as a skill, and the skill guide's `cross-map` row credits Matt Pocock's Wayfinder with a link to the original.

### Final Verification
- `plan/plan-45/task-1-demos/01-wayfinder-gone.spec.md`: every file this Task changes, and how. Made with the spec playbook. Every rule and example is a requirement.
- `plan/plan-45/demos/03-today-and-after.slides.html` slide 8 (+ its spec's rule 3).
- **Try it:** typing `/wayfinder` in a new chat starts no skill.
- `test/test_doors.py` passes, including `test_every_skill_is_a_door_or_a_part` and `test_every_name_in_the_rules_has_a_folder`.
- Plan Must-have 8 (lines no rule touches stay word for word) for `rules/cross-doors.md` and `docs/skill-catalogue.md`.

## Current Delta
- `skills/third-party/matt_pocock/wayfinder/SKILL.md` and `agents/openai.yaml` are tracked in git.
- `~/.claude/skills/wayfinder` is a link to that folder (made by the README's install loop over `skills/third-party/*/*/`).
- `rules/cross-doors.md` L41 lists `wayfinder` among the parts.
- `docs/skill-catalogue.md` L8 ends "Adapted from Matt Pocock's Wayfinder." with no link.

## How 
- `git rm -r skills/third-party/matt_pocock/wayfinder`; then `rm ~/.claude/skills/wayfinder` only if it is a link (`test -L`).
- In `rules/cross-doors.md` L41, remove "`, `wayfinder`" from the list only; the list stays in name order.
- In `docs/skill-catalogue.md` L8, only the last sentence changes: "Adapted from [Matt Pocock's Wayfinder](https://github.com/mattpocock/skills)."
- A Check that `skills/third-party/matt_pocock/wayfinder/` does not exist and that no file under `skills/`, `agents/`, `rules/`, `docs/` (other than `docs/adr/`) or `README.md` names `wayfinder` as a skill to use.

### How out of scope
- Any other line of `rules/cross-doors.md` or `docs/skill-catalogue.md`.
- Keeping a copy of `wayfinder`: it is third-party text that stays available upstream.

## Context
- [map] Which skills should the stack have?: https://github.com/rosscarmen71/cross-stack/issues/34
- [map] Plan: One PR for each map: https://github.com/rosscarmen71/cross-stack/issues/95
- [auto-yes] Removing `wayfinder`: see the plan's `Context`.

## Other Specs
- Runs in parallel with 45.2: they share no file.
