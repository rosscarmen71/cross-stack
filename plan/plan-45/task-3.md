# Sub-plan: One PR for each map

**plan-id:** 45  ·  **task-id:** 45.3  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 45.1, 45.2

**After this you can:** settle two tickets on a map in two chats and find both chats' words and records in one PR on GitHub, with a table linking each ticket, that only you can merge.
**Worth attacking:** a second PR opened for the same map when two chats end at once, and an entry the user said no to, or a stray file from their folder, slipping into the branch.

## Goal
At the end of a `/cross-map` chat, the words and records the user said yes to are added, as one commit, to the map's one open Map PR, or a new one is opened, after the PR Review, and the ticket's answer links it. The hook allows exactly that.

## Why
- **Why the user wants this:** "`/cross-map`: one PR for each map. Each chat adds its decision records and glossary words to it" ([Grill: Which skills make a PR without a plan?](https://github.com/rosscarmen71/cross-stack/issues/70)); today the files pile up in the user's folder (ADR 0042: 25).
- **Why this result:** demo 01's spec and demo 02's spec: one PR per map, only what the user said yes to, nothing from their folder, "what was decided and new words, each with a link" (ticket 70's sample).
- **Why this approach:** the Map PR is a Job PR, so `job-pr` (plan 43) does the look, the review and the opening, and `/cross-map` adds one short section and one playbook (`principle-shaping-or-settled-work`). The smallest version that works comes first: opening and adding, before what happens after it opens (45.4).

>Note: the `why` field is inherited from the plan's `why` field, plus any reasons specific to this `Task`.

## Out of scope
- What happens after the Map PR opens: the catch-up, merges, closing, comments, "merge it", main moving, renumbering, and other chats seeing waiting words (45.4). Until 45.4 is built, `map-pr.md`'s "After It Opens" is one line pointing to job-pr's, and the user merges and cleans up by hand.
- Plan tickets: their words wait in the plan.
- Everything in the plan's `out of scope`.

## Permissions
- The plan's permissions. Old Checks that pin the hook's refusal of `gh pr create`, its commit and push rules, or its message may be changed to allow `cross/job-map-…` as demo 03's table says; nothing else in them may be loosened.

>Note: the `permissions` field holds the plan's `Permissions`, plus any rule that narrows them for this `Task`. A `Sub-plan` never allows what its plan forbids.


## Final State
`skills/cross-map/SKILL.md` has the new commit rule and an `## Its Job PR` section, `playbooks/map-pr.md` holds the map's steps, `grill.md` and `templates/ticket.md` point to them, the hook allows the commit, push, PR opening and scratch writes of demo 03's table, and the guides say a map's decisions go into one PR per map.

### Final Verification
- `plan/plan-45/demos/01-the-map-pr.html` (+ `.spec.md`): moments 1 and 2, rules 1 to 8, and the examples about opening and adding. Made with the interactive-prototype playbook. 🟡 the look.
- `plan/plan-45/demos/02-what-a-chat-does-with-its-words.html` (+ `.spec.md`): all 9 paths and rules 1 to 7, except path 7's keep-or-drop question and path 8's reopening, which 45.4 adds.
- `plan/plan-45/task-3-demos/01-map-pr-steps.spec.md`: every file this Task changes, and how. Made with the spec playbook. Every rule and example is a requirement.
- `plan/plan-45/demos/03-today-and-after.spec.md` rule 1: the rows for writes, commits, pushes and `gh pr create`.
- Practice run 1 of the plan: two grill chats give one Map PR with 2 commits, 2 Decisions rows and the Words rows of what the user said yes to; the third chat's "no" leaves its head commit unchanged; each PR Review verdict in the scratch folder ends in `ok` and is older than the push it allowed.
- Practice run 4's no-remote copy: a local Job Branch, no push, no PR, and the chat names the branch.
- Plan Must-haves 1, 2, 3 and 4 (the hook and "no product code" parts), with their **Verify by**.

## Current Delta
- `skills/cross-map/SKILL.md` L28 (as 45.2 leaves it): "Never commit anything else, and never open a PR. Plans, ADRs and glossary entries stay uncommitted for the user." No `## Its Job PR`, no `playbooks/map-pr.md`.
- `skills/cross-map/playbooks/grill.md` step 4 writes up "as `domain-modeling` says" (to the user's folder with no plan); "Never" says "Commit the ADR or glossary entry".
- `skills/cross-map/templates/ticket.md` L46: `**Files:** <links to the files it made, or "none">`.
- The hook refuses commits and pushes on `cross/job-map-…`, `gh pr create`, and writes to `.git/info/exclude` and `.cross-worktrees/scratch-…`.
- `README.md` L26, `docs/skill-catalogue.md` L8 and `docs/picking-a-skill.md` L13 say nothing about a PR.

## How 
- Every item of the plan's `How` about the Map PR being a Job PR, when, finding it, the branch and worktree, writing, record numbers at the time of writing, title and parts, checking, the ticket's answer, and without GitHub.
- The files and their contents: rules 1 to 9 of `task-3-demos/01-map-pr-steps.spec.md`.
- This Task's Checks: text Checks for each file; hook unit Checks for each row of demo 03's table that this Task opens; a fixture repo with a bare `origin` and a fake `gh` on `PATH` (as plans 20 and 38 have) that walks paths 1 to 6 and 9 of demo 02; practice runs 1 and 4 (no-remote part).

### How out of scope
- Any line of `job-pr`, plan 36's template or `cross-judge-chef` (`map-pr.md` only says what to put in their place).
- The hook's merge, `push --delete` and `gh pr merge` rules, and writes to `job-pr-events.md` (45.4).

## Context
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] Plan: PRs without a plan: https://github.com/rosscarmen71/cross-stack/issues/94
- [map] Plan: PRs you can review: https://github.com/rosscarmen71/cross-stack/issues/86
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] How should the planning interview behave?: https://github.com/rosscarmen71/cross-stack/issues/45
- [auto-yes] The look, the title, when a chat adds, finding the PR, parallel chats, one commit per chat, no job checker, record numbers, links in the answer: see the plan's `Context`. 🟡 the look, the title and the 10-second wait.

## Other Specs
- `docs/skill-catalogue.md` and `README.md` may also be changed by plan 46 ([Plan: /cross-mode: everyday jobs](https://github.com/rosscarmen71/cross-stack/issues/96)); plans sharing a file are built one at a time, so this Task changes only the `/cross-map` lines named in its spec.
