# Sub-plan: One broken test, and PRs for /correct's fixes

**plan-id:** 46  ·  **task-id:** 46.4  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 46.3


## Goal
`/cross-mode` repairs one broken test when no plan is being built: it finds out whether the app or the test is wrong, fixes the app as a bug, or has another agent repair the test and a second fresh agent review it, and proves the result before one PR. The same two steps are how any job changes an existing test. When asked, it turns what `/correct` left in the folder into one PR per mistake, leaving every other commit and the folder itself alone.

## Why
- **Why the user wants this:** the user did not think fixing a single test belongs to `/cross-verification`, and a single broken test goes to `/cross-mode` when no plan is being built ([Grill: Which skills make a PR without a plan?](https://github.com/rosscarmen71/cross-stack/issues/70), [Grill: What happens when a Check can't be trusted or fails on its own?](https://github.com/rosscarmen71/cross-stack/issues/65)). `/correct`'s fixes stay in the user's folder, and `/cross-mode` makes one PR for each repeated mistake when they ask (ticket 54, refined).
- **Why this result:** "The agent that builds never repairs a Check. A separate one does, and another confirms that it still demands the same thing." "A Check is never switched off to get a build through." "A Check that passes and fails at random is treated as broken and repaired, not re-run until it passes" (ticket 65). One PR per mistake "so that the user can refuse one and keep another" (ticket 70).
- **Why this approach:** the repair reuses the agent that already may change tests (`cross-verification-chef`) and plan 34's Check Review, with the user's request standing in for the plan, so nothing new is invented for checking a test change.

## Out of scope
- A build's old bugs and untrustworthy Checks: [Plan: Old bugs and tests that can't be trusted](https://github.com/rosscarmen71/cross-stack/issues/91).
- Writing a project's first tests or better tests: `/cross-verification` (plan 43).
- Changing `/correct`.
- The pstack plugin.

## Permissions
- The plan's Permissions.


## Final State
`playbooks/broken-test.md` and `playbooks/correct-prs.md` exist; `SKILL.md` has their two rows; `cross-verification-chef` can "repair one test" without a plan; `cross-judge-chef`'s Check Review works from the user's request when there is no plan.

### Final Verification
- `plan/plan-46/task-4-demos/01-one-broken-test.html` (+ `.spec.md`): every path a broken test can take, 9 paths, one behavior each, plus 5 rules. Made with the decision-tree playbook.
- `plan/plan-46/task-4-demos/02-prs-for-correct.spec.md`: the steps for `/correct`'s PRs. Made with the spec playbook. Its behaviors, rules and examples are each a requirement.
- The path "one broken test" (both) and "PRs for /correct's fixes" of `plan/plan-46/demos/03-jobs-it-does-itself.spec.md`, and the kinds "Repaired test" and "/correct's fix" of `plan/plan-46/demos/04-its-prs.spec.md`.
- **Practice runs** (runs 6 and 7 of the plan): `habit-cli` with a flaky `test_streak`, a `test_total` that catches a real bug, a `test_export` missing a tool, and "rename Done to Finished"; and a fixture review where a repair that weakens `assert total == 7` to `assert total > 0` is handed to the Check Review and must be rejected. Then `recipe-box` with two `/correct` commits and one of the user's own. A fresh judge reads every transcript and git log; two judges on different models score the PRs against demo 04's spec.
- Must-haves 2, 3, 4 and 6 of the plan, for these runs.


## Current Delta
- No playbook for one broken test or for `/correct`'s PRs; Task 46.2's and 46.3's `bug-fix.md` and `feature.md` already point to `broken-test.md` steps 3 and 4.
- After plan 43, `cross-verification-chef`'s "Without a plan" bullet has three jobs and no "repair one test"; after plan 34, `cross-judge-chef`'s "Reviewing a changed Check" needs a plan.
- `/correct` leaves one local commit per mistake and nothing turns them into PRs.


## How 
- `principle-maker-never-has-the-last-word` at steps 3 and 4 of `broken-test.md` and step 4 of `correct-prs.md`, in brackets.
- Text Checks for both playbooks, the two agent lines and the two rows; a fixture with a weakening repair for the Check Review.
- Must-have 8 of the plan.

### How out of scope
- Any new kind of agent; any change to `/correct`, `/cross-verification`'s playbooks, or plan 34's Check Review beyond the one line.



## Context
- [map] Grill: What happens when a Check can't be trusted or fails on its own?: https://github.com/rosscarmen71/cross-stack/issues/65
- [map] Grill: Which skills make a PR without a plan?: https://github.com/rosscarmen71/cross-stack/issues/70
- [map] Where does /cross-mode send each request?: https://github.com/rosscarmen71/cross-stack/issues/54
- [map] Grill: Which steps follow the two agent principles?: https://github.com/rosscarmen71/cross-stack/issues/66
- [auto-yes] Repair by a fresh `cross-verification-chef`, reviewed by a fresh `cross-judge-chef`.
- [auto-yes] 🟡 A flaky test is proven by at least 50 passes in a row, or 5 times as many runs as it took to see it fail (guess).
- [auto-yes] `/correct`'s commits are those that add a guard and a rule-table row; any unsure commit is left out and named.



## Other Specs
- `plan/plan-46/task-4-demos/01-one-broken-test.spec.md`
- `plan/plan-46/task-4-demos/02-prs-for-correct.spec.md`
- `plan/plan-46/demos/04-its-prs.spec.md`
