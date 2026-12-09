# Sub-plan: A project's first tests, as a PR you can review

**plan-id:** 43  ·  **task-id:** 43.2  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 43.1

**After this you can:** run `/cross-verification` in a small project with no tests and get one PR on GitHub listing what is tested and what isn't, each test proven by a break, reviewed before you see it, which only you can merge.
**Worth attacking:** a test that passes without really looking would let a first-tests PR claim "24 of 24 noticed" with no proof; and a job that slips one app file or one stray file from the user's folder into the branch.

## Goal
The shared rules for every PR without a plan exist in one part, `job-pr`, and `/cross-verification` uses them first: run with no plan in a project with no tests, it writes the project's first tests, proves each by breaking what it tests, and opens one Job PR after a fresh check and the PR Review.

## Why
- **Why the user wants this:** `/cross-verification` should help "a new project that has no Verification Layer yet" (ticket 70), and only cross skills make PRs (ADR 0042).
- **Why this result:** demo 01's spec, Parts A and B. The shared look copies the plan PRs' (ticket 70); the user decides from the description (ticket 47); the first-tests sample listed "what is tested and what isn't".
- **Why this approach:** one part so later skills add only their own lines; a Verification Handler in a worktree from main on GitHub so the job can't touch the app or pick up the user's other files; a fresh judge and the PR Review because the maker never has the last word (ticket 40). The smallest working version first: first tests, before better tests and before watching the PR (ticket 47: "the first Task is the smallest version that works").

## Out of scope
- What happens after the PR opens (43.4). Until 43.4 is built, `job-pr`'s "After It Opens" is one line pointing to it, and the user merges and cleans up by hand.
- Better tests and the move (43.3).
- `/cross-mode`'s and `/cross-map`'s own Job PRs (later plans).

## Permissions
- Practice runs happen only in a test home folder, throwaway copies, and the public `cross-pr-sandbox` repo that plan 36 makes, which holds only made-up projects. They never touch the user's real `~/.claude`, this project's GitHub repo, or the user's other projects.
- Old Checks that freeze the text of a skill, agent, hook, tool or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.

## Final State
`skills/job-pr/` holds the shared rules and the template, `/cross-verification` without a plan writes first tests as one Job PR, the Verification Handler can do such a job and cannot merge or push to main, and the PR Review can review a Job PR.

### Final Verification
- `plan/plan-43/demos/01-first-tests-pr.html` (+ `.spec.md`): rules 1 to 14 and 16 to 21, and every example but the ones about after the PR opens. Made with the interactive-prototype playbook. 🟡 the look.
- `plan/plan-43/task-2-demos/01-the-shared-rules-and-first-tests.spec.md`: every file this Task changes, and how. Made with the spec playbook. Every rule and example is a requirement.
- Practice run 1 of the plan, up to the PR being opened: one Job PR on `recipe-box` that matches demo 01's spec, 23 tests passing and the egg bug's test red, its `pr-review.md` ending in `ok` and older than the PR.
- Plan Must-haves 1 (the hook part), 2, 3, 4 (run 1) and 8, with their **Verify by**.
- Practice run 4's no-remote project: no push, no PR, and the chat names the local branch.
- `test/test_doors.py` (plan 21) and plan 23's Check for the work-like-a-professional line pass with `job-pr` in the tree.

## Current Delta
- No `skills/job-pr/`; no shared rules for PRs without a plan.
- `/cross-verification` requires a plan (`SKILL.md` L28) and "Red first" (L22); no `without-a-plan.md`.
- `cross-verification-chef` has no mode for a job and no `guard-main.py`; `guard-main.py` (plan 38) knows three agents.
- Plan 36's "Reviewing A PR" needs a Sub-plan or plan.
- `rules/cross-doors.md` L40 does not list `job-pr`; `README.md` L28, `docs/skill-catalogue.md` L10 and `docs/picking-a-skill.md` L16 describe `/cross-verification` only for a plan.

## How 
- Every item of the plan's `How` about the part, the Job Branch, who does what, the Behavior List, proof by breaking and the guard.
- The files and their contents: rules 1 to 10 of `task-2-demos/01-the-shared-rules-and-first-tests.spec.md`.
- This Task's Checks: text Checks for each file, a fixture repo with a bare `origin` and a fake `gh` for the hook, and practice runs 1 (to the open PR) and 4, filed by the Verification Handler in `test/cross_verification/`, `test/job_pr/` and their maps, fixtures in `test/fixtures/plan-43/`.

### How out of scope
- Changing plan 36's template, never-OK rules or "Reviewing A PR" beyond the one line of rule 8.
- Changing steps 2 to 7 of `/cross-verification` for a plan.

## Context
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] What goes in each PR, and how does it read?: https://github.com/rosscarmen71/cross-stack/issues/47
- [map] Plan: PRs you can review: https://github.com/rosscarmen71/cross-stack/issues/86
- [map] Plan: Tests you can trust: https://github.com/rosscarmen71/cross-stack/issues/83
- [auto-yes] Every choice about the look, the part, the branch, the Behavior List, bugs found and proof by breaking: see the plan's `Context`. 🟡 the look, the last line, the name `Job PR`, the Behavior List shown without waiting, what may stay untested, and bugs kept red.

## Other Specs
- none
