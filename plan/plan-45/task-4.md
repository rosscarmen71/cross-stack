# Sub-plan: After the Map PR opens

**plan-id:** 45  ·  **task-id:** 45.4  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 45.3

**After this you can:** merge the Map PR on GitHub, say nothing, and have the next map chat clean up and start a new one; comment on it or say "merge it"; and get asked in any chat when a new word clashes with one waiting there, with record numbers that never clash.
**Worth attacking:** a renumber that leaves a link pointing at the old number, and the hook's new `gh pr merge` door letting a map chat merge a PR that is not a Map PR.

## Goal
Every `/cross-map` chat starts by catching up on Map PRs and handles them as job-pr "After It Opens" says, plus what is special to a map: a kept PR is reopened, a comment that changes a decision reopens its ticket only on the user's yes, "merge it" works, and main moving renumbers clashing records. Words and records waiting in an open Map PR are seen by `domain-modeling` in any chat, and a plan from a map ticket says which Map PR it waits for.

## Why
- **Why the user wants this:** "The user merges whenever they like, and the next chat starts a new one" (ticket 70). The user never wants to report a merge or delete a branch ([What happens around a merge?](https://github.com/rosscarmen71/cross-stack/issues/48)). "Until the user merges a map's PR, its decisions aren't in the project. Work out how other skills see them, as `/cross-plan` already has to read what waits in other unfinished plans" (ticket 70, "For the plans that build this").
- **Why this result:** demo 01's moment 3 and its spec, demo 02's paths 7 and 8, and slides 5 and 6 of demo 03.
- **Why this approach:** job-pr already handles merges, closes, comments and main moving for every Job PR; `/cross-map` adds only its few map rules in `map-pr.md`. Clashes are caught where words are already compared, in `domain-modeling` (plan 26), so every skill that records a word gets it without a change of its own. Renumbering in the Map PR follows plan 36's rule that the one merged second moves up.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- job-pr's own "After It Opens" rules and `tools/pr-watch` (plan 43): used, not changed.
- Handling other Job PRs' events from a map chat: they are named in one line and left to their own skill.
- `/cross-execute`'s Words Entry: it already numbers against main and Plan Branches (plan 36); a Map PR that clashes with it moves up itself.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions. Old Checks that pin the hook's refusal of `git merge`, `push --delete` or `gh pr merge` may be changed to allow only the `cross/job-map-…` cases of demo 03's table; nothing else in them may be loosened. Old Checks that freeze `skills/domain-modeling/SKILL.md` (plan 26's) may be changed to allow this Task's one bullet.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`/cross-map` steps 2.1 and 3.1 start with the catch-up; `map-pr.md` "After It Opens" holds the map's rules; `plan.md` adds the `[order]` line; `domain-modeling` reads open Map PRs before saving any word or record; the hook allows taking in main, deleting a merged map branch, merging a Map PR on "merge it" and writing `job-pr-events.md`; `docs/branches.md` names the Map PR.

### Final Verification
- `plan/plan-45/demos/01-the-map-pr.html` (+ `.spec.md`): moment 3, and the behaviors and examples about merging, main moving, renumbering and "merge it". Made with the interactive-prototype playbook.
- `plan/plan-45/demos/02-what-a-chat-does-with-its-words.html` (+ `.spec.md`): paths 7 and 8.
- `plan/plan-45/demos/03-today-and-after.slides.html` slides 5 and 6, and its spec's behaviors about `domain-modeling` and the `[order]` line, and rule 1's rows for merge, `push --delete` and `gh pr merge`.
- `plan/plan-45/task-4-demos/01-after-it-opens.spec.md`: every file this Task changes, and how. Made with the spec playbook. Every rule and example is a requirement.
- Practice run 2 of the plan, and run 4's comment and "merge it" parts.
- Plan Must-haves 1, 4 (the `gh pr merge` part) and 6, with their **Verify by**.

## Current Delta
- `skills/cross-map/SKILL.md` steps 2.1 and 3.1 do not look at PRs; `map-pr.md` "After It Opens" is one line (45.3).
- `skills/cross-map/playbooks/plan.md` says nothing about an open Map PR.
- `skills/domain-modeling/SKILL.md` "Record words where they wait" compares only with other unfinished plans, and only while a plan is written.
- The hook refuses `git merge`, `push --delete`, `gh pr merge` and writes to `.git/cross/…`.
- `docs/branches.md` (after plan 43) names Job Branches, not the Map PR.

## How 
- Every item of the plan's `How` about the catch-up, comments, "merge it", record numbers when main moves, and how other chats see waiting words.
- The files and their contents: rules 1 to 7 of `task-4-demos/01-after-it-opens.spec.md`.
- This Task's Checks: text Checks for each file; hook unit Checks for each row of demo 03's table this Task opens, with a fake `gh` that answers `pr view --json headRefName`; the fixture repo of 45.3 extended with a merged Map PR, a closed one, a Plan Branch holding a record number and main moving; a `domain-modeling` Check with a fixture whose open Map PR defines "Share Link" differently; practice runs 2 and 4.

### How out of scope
- Any other line of `domain-modeling` or `plan.md`.

## Context
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] What happens around a merge?: https://github.com/rosscarmen71/cross-stack/issues/48
- [map] Plan: Merges: https://github.com/rosscarmen71/cross-stack/issues/87
- [map] Plan: Interviews: https://github.com/rosscarmen71/cross-stack/issues/78
- [map] Plan: PRs you can review: https://github.com/rosscarmen71/cross-stack/issues/86
- [auto-yes] Catch-up, kept PRs reopened, comments, "merge it", renumbering, how other chats see waiting words: see the plan's `Context`. 🟡 "merge it" in a map chat, record numbers, and how other chats see waiting words.

## Other Specs
- `skills/domain-modeling/SKILL.md` is a shared part: this Task adds one bullet and changes nothing else in it.
