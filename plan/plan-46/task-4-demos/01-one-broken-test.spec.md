# Spec: One broken test

The behaviors of `01-one-broken-test.html`, one per path, copied word for word from its tree, and what Task 46.4 builds for them. Every behavior, rule and example is a requirement.

## Behaviors

- **Given** the user says one test is broken and no plan is being built, **when** it passes every time it is run, at least 50 times, **then** the chat says so with the number of runs and changes nothing.
- **Given** the user says one test is broken and no plan is being built, **when** it fails the same way twice and the app is what is wrong, **then** the chat fixes the app with playbooks/bug-fix.md, the test is not touched, and one fix PR opens.
- **Given** the user says one test is broken and no plan is being built, **when** it fails the same way twice, the test is what is wrong, a fresh cross-verification-chef repairs it and the Check Review says ok, **then** the repaired test is run again until the proof is met, and one test PR opens.
- **Given** the user says one test is broken and no plan is being built, **when** it fails the same way twice, the test is what is wrong, and the Check Review rejects the repair, **then** the change is undone, another fresh cross-verification-chef redoes it with what was tried, and the new change is reviewed again.
- **Given** the user says one test is broken and no plan is being built, **when** it passes and fails at random because the app itself only works sometimes, **then** the chat treats it as a real bug and fixes the app with playbooks/bug-fix.md, the test is not touched, and one fix PR opens.
- **Given** the user says one test is broken and no plan is being built, **when** it passes and fails at random because of the test, a fresh cross-verification-chef repairs it and the Check Review says ok, **then** the repaired test is run at least 50 times, or 5 times as many runs as it took to see it fail, whichever is more, all pass, and one test PR opens.
- **Given** the user says one test is broken and no plan is being built, **when** it passes and fails at random because of the test, and the Check Review rejects the repair, **then** the change is undone, another fresh cross-verification-chef redoes it with what was tried, and the new change is reviewed again.
- **Given** the user says one test is broken and no plan is being built, **when** it can't run for a reason the chat can solve, such as a missing tool or setting, **then** the chat solves it without changing the test, and opens one PR only if a project file changed.
- **Given** the user says one test is broken and no plan is being built, **when** it can't run for a reason only the user can solve, such as signing in again, **then** the chat tells the user exactly why, changes nothing, and never switches the test off or skips it.

## Rules

1. **`skills/cross-mode/playbooks/broken-test.md`** is new, with numbered steps:
   1. **Run it again** to see whether its result changes (ticket 65: a failing test is run once more only to find out; the same failure twice is a real failure). A test that passes and fails at random is broken, and is never re-run until it passes.
   2. **App or test?** Read the test next to what it tests and the commits that changed either (`git log`, `gh pr view`), and run the behavior for real. If the app is wrong, or only works sometimes, it is a bug: follow `bug-fix.md`, and the test stays as it is.
   3. **Another agent changes it.** You never change or delete an existing test yourself [principle-maker-never-has-the-last-word]. Start a fresh `cross-verification-chef` in the Job Branch's worktree with the brief "without a plan: repair one test", the test, your evidence and the user's request. It repairs the test so that it demands the same thing, or what the user's request now asks for. It never skips, deletes, loosens or switches off a test, and solves a reason it can't run when it can.
   4. **A second fresh agent reviews it.** A fresh `cross-judge-chef` does plan 34's Check Review, with the user's request in place of the plan: did the request ask for this, or is it a repair that demands the same thing? Does it check less? Does it still fail when the thing it tests is broken on purpose? On a rejection, the change is undone and another fresh `cross-verification-chef` redoes it with what was tried, with no limit. The verdict is saved as `.cross-worktrees/scratch-<branch>/check-review-<test>.md`, never committed.
   5. **Prove it.** A test that failed the same way: it passes now and fails on the break of step 4. A test that failed at random: it passes at least 50 times in a row, or 5 times as many runs as it took to see it fail, whichever is more. 🟡 these numbers are a guess.
   6. **Open the PR** with `opening-a-pr.md`, as the "Repaired test" kind of `## Its Job PR`.
2. **Steps 3 and 4 are also how any job changes an existing test,** such as a feature that renames a button a test reads. The job's own PR then says which test changed and that its review said ok.
3. **`agents/cross-verification-chef/AGENT.md`**'s "Without a plan" bullet (plan 43) gains one job, "repair one test": change only the test named in the brief, in the worktree named in it, so that it demands the same thing or what the user's request asks; commit it as one commit; never push; return the diff and why.
4. **`agents/cross-judge-chef/AGENT.md`**'s "Reviewing a changed Check" (plan 34) gains one line: without a plan, the brief holds the user's request word for word in place of the plan, and the verdict goes to the file the brief names.
5. **`skills/cross-mode/SKILL.md`**'s `## Where Each Request Goes` gains a row: one broken test → `playbooks/broken-test.md`, one Job PR. Nothing else changes.

## Examples

| Situation in `habit-cli` | What happens |
|---|---|
| `test_streak` fails 6 times in 40 runs, because it reads the clock and the day changes at midnight | test is flaky → repaired to fix the clock → reviewed ok → 50 passes in a row → PR `test(streaks): stop test_streak depending on the time of day` |
| `test_total` fails every time; the app really counts one habit twice | bug fix → PR `fix(stats): count each habit once in the total`; `test_total` unchanged |
| the repair turns `assert total == 7` into `assert total > 0` | the Check Review rejects it (it checks less); the change is undone and redone by another agent |
| `test_export` can't run: `jq` is missing | `jq` is added to the dev setup; the test is unchanged |
| `test_sync` needs a login only the user has | one message saying exactly that; nothing changes |
| "rename Done to Finished", and `test_buttons` reads "Done" | the feature PR; `test_buttons` changed by a `cross-verification-chef` and reviewed ok, named under `## Tests` |

## Not shown in the demo

- Which agent wrote each commit is in the practice run's transcripts and git log, not on the page.
- The Check Review's own steps are plan 34's, unchanged except the line of rule 4.
