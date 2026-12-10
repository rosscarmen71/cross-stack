# Spec: Bringing a project's tests up to par

The full text behind `02-better-tests-pr.html`. It adds to the shared rules of `01-first-tests-pr.spec.md` (Part A), which hold here too. Every rule and every example is a requirement.

🟡 The look was picked by the agent on the user's yes in advance and stays 🟡 until the user has looked at it. What "up to par" means (rule 3) is the agent's reading of the user's words in ticket 70, "bringing an existing one up to par", and is 🟡 too (guess, no research).

## Behaviors

- **Given** a project that has tests, **when** the user runs `/cross-verification` with no plan or Sub-plan path, **then** it says in one line that it will bring the tests up to par and open one PR, and starts straight away.
- **Given** the better-tests job, **when** the Behavior List is ready, **then** a Break List of one deliberate break per thing on it is fixed before any test changes, and the existing tests are run against every break to give the "before" count.
- **Given** the tests are changed, **when** the job is done, **then** the same Break List is run again against the new tests, measured the same way, to give the "after" count, and both counts are in `## What you'll see`.
- **Given** an existing test, **when** the job changes it, **then** it only ever checks more than before (`principle-never-weaken-a-check`), and the job's checker confirms that no test got weaker.
- **Given** an existing test that checks something the project no longer has, **when** the job finds it, **then** it is removed, and the removal is the first line of `## Bad news` with why.
- **Given** a skipped test, a test that checks nothing, or a test that passes when it crashes, **when** the job finds it, **then** it is made to really run and check, or, if it cannot be, it is listed in `## Bad news` with why.
- **Given** a test that passes or fails at random, **when** the job finds it, **then** only what makes it unreliable is changed, never what it checks; if that cannot be fixed, it is listed in `## Bad news`.
- **Given** the tests are already at par (every break caught, nothing skipped or empty, all sorted into parts), **when** the job ends, **then** there is no branch and no PR, and the chat says so with the count.
- **Given** a project whose Checks are filed by plan (`test/plan_<n>/`), **when** the better-tests job starts, **then** it first moves them into one set with `move.md`'s "Another project" section (plans 33 and 41) as a Job PR of its own holding only the move, then builds the better tests on top of it in a second Job PR whose first line is `> **Merge #<move PR> first.** This PR is built on #<move PR>, which moves your tests into one set and changes nothing else.`
- **Given** the user comments on the PR asking for a change, **when** the build notices, **then** the change goes into the same PR, the PR Review runs again, and a reply below the comment shows before and after (`03-after-a-job-pr-opens.spec.md`).

## Rules

1. **The job's name.** In the chat and the title it is "better tests", never "audit" or "refactor".
2. **What is kept.** The user's own tests stay in their files and folders (ticket 64, item 4). New tests go in the verification home. Every test, old and new, is listed in a Coverage Map of its Area, old ones labelled `by hand` and new ones `cross-verification · <yyyy-mm-dd>` (plan 32).
3. **Par.** The tests are at par when all five hold:
   1. every thing on the Behavior List that can be tested has at least one Check that uses the project as a person would (plan 34);
   2. every break on the Break List is caught, except the ones `## Not included` names with a reason;
   3. no test is skipped, checks nothing, or counts a crash or a missing tool as a pass (plan 34);
   4. every test is in a Coverage Map of its Area, with one Layer File (plan 32);
   5. every run leaves a Run Record (plan 39), so "show me my tests" works.
4. **The Break List.** One break per thing on the Behavior List: the smallest change to the app that makes that thing wrong for a person (such as "a deleted habit still shows"), applied only in a throwaway copy outside the worktree. It is fixed before any test changes and never edited after, so the before and after are measured the same way. A break counts as caught when at least one test fails on it. Kept in the scratch folder, never committed.
5. **Its parts.** Title `test(<scope>): stronger tests that catch <after> of <n> breaks instead of <before>`. `## Bad news`: removed tests with why, tests that now fail because they found a real bug, and a slower test run with both times. `## What you'll see`: the table of breaks caught, number of tests, how a crash counts, and what "show me my tests" shows, before and after. `## What changed`: one row per break whose result changed, by Area, with "before", "after" and how (new test, made stronger, runs again), rows with no change summed up per Area; then one line on the user's own tests: kept, made stronger, removed, and "None was made weaker". `## Tests`: the checker's findings, the list of older tests changed, and the Layer Snapshot. `## Not included`: every break still missed, with why.
6. **The move first.** In a project filed by plan, the move follows `move.md`'s "Another project" section and its PR keeps plan 41's Move PR body order, with the Job PR's title, `## Why` and last line. Its branch is `cross/job-verification-<date>-move`, and the better-tests branch starts from it, with its PR based on it, as plan 38's rule 16 does for Task PRs. When the move PR is merged, the better-tests PR is moved onto the default branch, takes it in once, is checked again, and loses its first line.
7. **The same agents.** As for first tests: one `cross-verification-chef` in the Job Branch's worktree with the brief "without a plan: better tests" (or "without a plan: move" for the move), then a fresh checker, then the PR Review.

## Examples

| Situation | What happens |
|---|---|
| `habit-cli`: 8 hand-written tests, one skipped, one that checks nothing, one about a feature removed in 2.0 | PR #31 as in the demo: 9 of 20 breaks caught before, 19 of 20 after, 27 tests, the old-format CSV test removed and first under `## Bad news` |
| A project whose tests already catch every break and are sorted into parts | No PR. The chat says: "Your tests are already at par: 20 of 20 breaks caught, nothing skipped. Nothing to change." |
| A new test reveals that the weekly report counts Sunday twice | The test stays red, and `## Bad news` says so with the test's name. The bug is not fixed |
| `cross-skills-trial`, filed by plan in `test/plan_1/` | First a move PR #30 from `cross/job-verification-2026-12-09-move`, then the better-tests PR #31 based on it, starting with "Merge #30 first" |
| The user merges #30 | #31 is moved onto `main`, takes it in, is checked again, and loses its first line |
| The user comments "also test the empty list" on #31 | A new test in the same PR, a reply below the comment with before and after, the PR Review again, and the description updated |
| Making a test reliable would mean checking less | It is left as it is and listed under `## Bad news` as "passes or fails at random" |

## Not shown in the demo

- The project, the 20 breaks and every number are made up.
- How the Break List's copies are made and thrown away: in a folder under the system's temp folder, deleted after each run.
- The move PR (#30) itself: its look is plan 41's Move PR.
