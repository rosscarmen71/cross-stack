# Sub-plan: Research in the ticket, and a second look at errand facts

**plan-id:** 45  ·  **task-id:** 45.2  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none

**After this you can:** read a map's research in full in its ticket with no branch made, and see an errand's fact re-checked by a fresh agent before it is called done.

## Goal
Research for a map goes into its ticket in full, and `/cross-map` never makes or pushes a `research/…` branch again. An errand's own fact that a decision waits on is re-checked by a fresh read-only agent before the errand is done.

## Why
- **Why the user wants this:** "All of its text and sources go in the map's ticket. There is no separate file and no side branch. The user chose this over a short version in the ticket, knowing that this project is public and anyone can read it" ([Grill: Which skills make a PR without a plan?](https://github.com/rosscarmen71/cross-stack/issues/70)). "`/cross-map`: a fresh agent re-checks a fact the skill found alone, if a decision depends on it. Nobody does this today" ([Grill: Which steps follow the two agent principles?](https://github.com/rosscarmen71/cross-stack/issues/66), decision 3).
- **Why this result:** later chats keep the detail (ADR 0042), and the agent that found a fact never has the last word on it (`principle-maker-never-has-the-last-word`).
- **Why this approach:** the report is posted exactly as `/cross-research` returns it to an agent caller, using the splitting rule `trackers/github.md` already has for long messages, so no new format is invented. The re-checker is the read-only `Explore` agent that "Pass that rule on" already names, so the hook's gap for agents is not widened.

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- Switching research on: `research.md`'s "Switched off" note stays word for word.
- `/cross-research` itself.
- Re-checking facts found in grill chats (ticket 66 names only `errand.md` step 4).
- The Map PR (45.3, 45.4). This Task leaves `SKILL.md`'s "never open a PR" as it is.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions. Old Checks that pin the hook's `research/…` rules (`test_commit_on_a_research_or_prototype_branch_is_allowed`, `test_explicit_research_and_prototype_branches_are_allowed`, `test_fresh_unborn_repo_on_a_research_branch`, `test_reason_names_research_and_prototype_branches`) may be changed so that `research/…` is refused and `prototype/…` still allowed; nothing else in them may be loosened.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`research.md` calls `/cross-research` with no `Save:`, posts the report in the ticket in full and makes no branch; `SKILL.md` has no "Files On Their Own Branch" and commits only prototype files; the trackers keep only prototype branch links; `errand.md` step 4 asks for a fresh `Explore` re-check and names `principle-maker-never-has-the-last-word`; the hook refuses `research/…` commits and pushes.

### Final Verification
- `plan/plan-45/task-2-demos/01-research-and-rechecks.spec.md`: every file this Task changes, and how. Made with the spec playbook. Every rule and example is a requirement.
- `plan/plan-45/demos/03-today-and-after.slides.html` slides 3 and 4 (+ the spec's first five behaviors and rule 4), and the `research/…` rows of its hook table.
- Plan Must-haves 5 (the hook part) and 7, with their **Verify by**: practice run 3 of the plan.
- Plan Must-have 8 for every file this Task changes.

## Current Delta
- `skills/cross-map/SKILL.md` L28 commits research files on their own branch; L184–204 "Files On Their Own Branch" says how.
- `skills/cross-map/playbooks/research.md` steps 2 to 4 make the branch, pass `Save:`, and commit and push the file; "Leaves Behind" links the file.
- `skills/cross-map/playbooks/errand.md` step 4: "checked the result", by the same agent.
- `skills/cross-map/trackers/github.md` L56–58 and `trackers/local.md` L49–51 say "`SKILL.md` says how to make the branch".
- `agents/hooks/guard-cross-map.py` L48–49 and L61 allow and name `research/…` branches.

## How 
- **`SKILL.md`:** L28 becomes "**Commit only prototype files**, on the branch `/cross-prototype` makes for them, which is never merged. Never commit anything else, and never open a PR. Plans, ADRs and glossary entries stay uncommitted for the user." The section "Files On Their Own Branch" (L184–204) is deleted. No other line changes.
- **`playbooks/research.md`:** step 2 is deleted and the steps renumbered; the call has no `Save:` line; step "It succeeds" becomes: post the report text, unchanged, as a comment headed `## Research findings`, split as `trackers/github.md` "Longer than one comment" says (in a local map, appended to the ticket file); then close the ticket as before. "Leaves Behind" **Found:** "the facts as the answer, with a link to the first `## Research findings` comment". The "Switched off" note and "Never" stay word for word.
- **`playbooks/errand.md`** step 4 becomes: "The errand is done when you have done all of it and a fresh read-only agent (`Explore`) has re-checked each fact you found yourself that a decision waits on, or when the user says their checklist is done (`principle-maker-never-has-the-last-word`). Give the re-checker only the fact to check and where it can be seen, never your result or your reasons. If it finds something different, the errand is not done: show the user both results, and look again. Facts the user brings back are theirs, and are not re-checked." "Leaves Behind" **Done:** gains ", and who re-checked each fact".
- **Trackers:** the heading "Files that go on their own branch" becomes "Prototype files", and "`SKILL.md` says how to make the branch" becomes "`/cross-prototype` makes the branch". The local tracker's sentence about a folder that is not a git repository stays.
- **Hook:** `RESEARCH_BRANCH` and `PUSH_TARGET` allow only `prototype/…` (45.3 adds `cross/job-map-…`); `GIT_RULE` becomes "cross-map commits only prototype files, to a branch of their own (prototype/...)." (45.3 rewrites it again). `ALLOWED_PATHS` keeps `research/`, because a saved report on the user's own "save that" stays local.
- **This Task's Checks:** text Checks for each changed line; hook unit Checks for every `research/…` row of demo 03's table; a text Check that `errand.md` step 4 names the principle and `Explore`.

### How out of scope
- Any other line of the files above.
- Starting research in a practice run: research is switched off; it is checked by its text only.

## Context
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [map] Plan: The other shared rules: https://github.com/rosscarmen71/cross-stack/issues/75
- [auto-yes] Research in the ticket and the errand re-check: see the plan's `Context`.

## Other Specs
- Runs in parallel with 45.1: they share no file. 45.3 changes `SKILL.md` L28, the hook's branch rules and its message again.
