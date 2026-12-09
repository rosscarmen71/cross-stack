# Sub-plan: Better tests, as a PR you can review

**plan-id:** 43  ·  **task-id:** 43.3  ·  **Date:** 2026-12-09  ·  **Status:** approved

**depends-on:** 43.2

**After this you can:** run `/cross-verification` in a project with weak tests and get one PR showing how many deliberate breaks they catch before and after; in a project filed by plan, a move PR first and this one on top.
**Worth attacking:** a "stronger" test that quietly checks less, a Break List quietly changed between before and after, and a removed test whose subject still exists.

## Goal
`/cross-verification` run with no plan in a project that has tests brings them up to par, measured by one Break List before and after, never weakening a test, and opens one Job PR; in a project filed by plan it opens a move PR first and builds the better tests on top of it.

## Why
- **Why the user wants this:** "bringing an existing one up to par" (ticket 70).
- **Why this result:** demo 02's spec. The better-tests sample showed "how many deliberate breaks the tests catch, before and after" (ticket 70). A move is all at once and in a PR of its own (ticket 64).
- **Why this approach:** a Break List fixed before any change makes the before and after honest; `move.md` (plan 33, with plan 41's "Another project" section) is reused, not copied; the judge replays the breaks itself because the maker never has the last word.

## Out of scope
- Fixing bugs the better tests find (they stay red and are reported).
- Moving a project's tests at the next plan build ([Plan: Move your other projects' tests](https://github.com/rosscarmen71/cross-stack/issues/88)).
- Fixing one broken test (`/cross-mode`).

## Permissions
- Practice runs happen only in a test home folder, throwaway copies, and the public `cross-pr-sandbox` repo that plan 36 makes, which holds only made-up projects. They never touch the user's real `~/.claude`, this project's GitHub repo, or the user's other projects. The copy of a project filed by plan is a made-up one shaped like `cross-skills-trial`, never the real one.
- Branches on GitHub may be deleted only in `cross-pr-sandbox`, and only branches a practice run made.
- Old Checks that freeze the text of a skill, agent, hook, tool or guide this plan changes may be changed to allow this plan's lines. No other old Check may be loosened.

## Final State
`without-a-plan.md`'s "Better Tests" section works as demo 02 shows, and a project already at par gets no PR.

### Final Verification
- `plan/plan-43/demos/02-better-tests-pr.html` (+ `.spec.md`): every rule and example. Made with the interactive-prototype playbook. 🟡 the look and the meaning of "par".
- `plan/plan-43/task-3-demos/01-better-tests-steps.spec.md`: every rule and example. Made with the spec playbook.
- Practice runs 2 and 3 of the plan, up to the PRs being opened (what happens after is Task 43.4), and run 4's project already at par (no PR, the chat gives the count).
- Plan Must-haves 2, 4 (run 2) and 5, with their **Verify by**.
- In run 3, `check-move` passes on the move PR, and the better-tests PR's base is the move's branch, with "Merge #<move> first" as its first line. Moving it once the move is merged is Task 43.4's.

## Current Delta
- After 43.2, `without-a-plan.md`'s "Better Tests" is one line pointing to this Task.

## How 
- Rules 1 to 5 of `task-3-demos/01-better-tests-steps.spec.md`, and demo 02's rules 3, 4, 6 and 7.
- This Task's Checks: text Checks for the section, and the practice-run parts above, filed by the Verification Handler in `test/cross_verification/` with `test/coverage/cross-verification.md`, fixtures in `test/fixtures/plan-43/`.

### How out of scope
- Changing `move.md` or `check-move` (plans 33 and 41).

## Context
- [map] Grill: How do existing Checks move into the new set?: https://github.com/rosscarmen71/cross-stack/issues/64
- [map] Plan: Move this project's tests: https://github.com/rosscarmen71/cross-stack/issues/82
- [map] Plan: Move your other projects' tests: https://github.com/rosscarmen71/cross-stack/issues/88
- [auto-yes] What "par" means, the Break List, the move first, and no PR when already at par: see the plan's `Context`. 🟡 "par" and the move first.

## Other Specs
- none
