# Spec: Better tests, step by step

What Task 43.3 adds to `skills/cross-verification/playbooks/without-a-plan.md`. The behavior is `../demos/02-better-tests-pr.html` and its spec. Made with the spec playbook.

## Behaviors

- **Given** a sample command-line project with 8 hand-written tests (one skipped, one that checks nothing, one for a removed feature), **when** the scripted user runs `/cross-verification` with no path, **then** the run ends with one Job PR whose title gives the breaks caught after and before, out of the same total.
- **Given** that run, **when** its Break List is replayed by the judge against the old tests and the new tests, **then** the counts equal the PR's "before" and "after".
- **Given** that run, **when** each of the user's own tests is compared before and after, **then** none checks less: every assertion it had is still there or replaced by a stricter one, and the removed one is in `## Bad news` with why.
- **Given** a sample project whose tests already catch every break, **when** the job runs, **then** no branch and no PR, and the chat gives the count.
- **Given** a copy of a project filed by plan, **when** the job runs, **then** two Job PRs exist: the move, holding only the move (`check-move` passes), and better tests, based on the move's branch, starting with "Merge #<move> first".

## Rules

1. **The Better Tests section** of `without-a-plan.md`, as numbered steps: one-line start; if filed by plan, run `move.md`'s "Another project" section (plan 41) as a Job PR of its own first (demo 02's rule 6), and start this job's branch from the move's branch; start the handler for the Behavior List; show it and resume; fix the Break List (demo 02's rule 4) and run the old tests against it; sort every old test into an Area's map as `by hand`; strengthen, add, repair or remove until par (demo 02's rule 3), never weakening; run the Break List again; the judge of step 6.3, which also confirms that no test got weaker, the removed tests test something gone, and the Break List did not change; the plain-words findings; write the description (demo 02's rule 5); PR Review; push; open.
2. **No par, no PR.** If the tests were already at par, the section ends with the chat's count and nothing else.
3. **The judge's extra answers** without a plan, for better tests: `weaker: <test>` for every test that checks less than before, `Break List changed` if its file differs from the one fixed at the start, and `before <n> · after <n>` from its own replay.
4. **Only the user's tests and the verification home change.** No app file, and no test outside a test folder, is changed. A test the job cannot make reliable without checking less stays as it is, in `## Bad news`.
5. **Guides.** `docs/picking-a-skill.md` and `docs/skill-catalogue.md` already say "better tests" after Task 43.2; this Task changes no guide.

## Examples

| Input | Expected output |
|---|---|
| `habit-cli` with 8 tests | PR `test(habits): stronger tests that catch 19 of 20 breaks instead of 9`, as in demo 02 |
| The judge's replay of the Break List | `before 9 · after 19` |
| A project already at par | "Your tests are already at par: 20 of 20 breaks caught, nothing skipped. Nothing to change." and no PR |
| A copy of `cross-skills-trial` with `test/plan_1/` | a move PR, then a better-tests PR whose base is `cross/job-verification-<date>-move` |

## Not shown in the demo

n/a
