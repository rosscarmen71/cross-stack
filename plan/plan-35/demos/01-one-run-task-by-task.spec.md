# Spec: One run, Task by Task

The full text behind `01-one-run-task-by-task.slides.html`.

## Rules

1. **Two times Checks are written.** At the start of a run (step 2 of `/cross-execute`), a Verification Handler writes only the plan's own Checks: the plan's `final verification` items that no Task covers. Just before each Task, a `checks` entry writes that Task's Checks. Every Check still fails first, except a guard Check.
2. **A `checks` entry.** One for every Task in the run. Its label is `checks` and its id is `C<n>`. `covers` is `Checks of Task <task id>`, `files` is empty, `waits-for` is what the Task would wait for, and `run by` is `handler`. The Task's `waits-for` is the `checks` entry instead.
3. **What a `checks` entry does.** The Execution Agent starts a fresh Verification Handler (`cross-verification-chef`). The Handler creates the Task's branch `cross/plan-<id>-task-<n>` from the tip of the Plan Branch in its worktree, following `new-branch.md`. It runs `/cross-verification` for that one Sub-plan in that worktree, judge included, and commits the Checks there as `test(<task id>): write the Task's Checks`. It returns the red-first result and the paths the layer now occupies.
4. **After a `checks` entry.** The Execution Agent saves its red-first result as `plan/plan-<id>/verdicts/checks-<task id>.md`, with the first line `Commit: <commit>`. It rewrites `verification-layer-paths.txt` from every path returned so far, before it starts the Task. The builder then works in the branch and worktree that already exist.
5. **A Task's PR** holds its Checks, its Builder Tests and its code. The plan's own Checks reach the project only through the Plan PR.
6. **Baseline.** For each Check, the judge uses the latest result it had on a commit that is an ancestor of the one it verifies. That result can come from `baseline.md`, a `checks-<task id>.md` or a verdict.
7. **When taking in the Plan Branch conflicts only in Verification Layer files** (two Tasks added Checks to the same Coverage Map), the builder starts a Verification Handler to resolve it. The Handler keeps every row from both sides, history rows in date order, and replies with only its commit and `done` or `stopped`.
8. **Where Builder Tests live.** If the project already keeps fast tests next to its code (such as `foo.test.ts` beside `foo.ts`, or Go's `_test.go`), and that place is outside the Verification Layer, they go there. Otherwise they go in `<project root>/builder-tests/`, in the project's own test framework. The Verification Handler decides this the first time it builds a layer that has none, and never moves it later.
9. **Where that is written down.** A one-set project's Layer File gains `**Builder tests:** <folder or glob>` and `**Run builder tests:** <command>`. In a project filed by plan, the plan's Coverage Map header gains the same two lines. `verification-layer-paths.txt` gains one line `builder-tests: <command>`. The `List all` command never prints a Builder Test, and a test in that place is never sorted in as `by hand`.
10. **The builder-tests command runs only Builder Tests.** When the Handler sets it up, it runs it and confirms that no Check runs.
11. **The hook.** A builder may write files in the Builder Tests place, because the Execution Agent adds it to every Task's file list. It may run a command that starts with a `builder-tests:` command when every path it names is outside the layer. Everything else stays as today, and a path in the layer is always refused, even inside the Builder Tests place.
12. **The builder writes Builder Tests** as `tdd` does: one small test, see it fail, then the code. It does this for every Actionable Item that adds or changes behavior a small fast test can reach. Changes only to wording get none. A test that is meant to pass from the start is marked as a guard: its name contains `guard`.
13. **The judge runs both kinds** at every verification. Its verdict gains `**Builder Tests:** <command> · <n> passed, <n> failed · <n> new, <n> fail without the work`.
14. **Honest Builder Tests.** At a Task's own verification, and at the final one, the judge looks at every Builder Test added or changed since the Task's branch left the Plan Branch:
    * A new one that is not a guard is run on the code from before the Task, in a throwaway worktree. If it passes there, it is a `problem` · `hollow builder test`.
    * One that was deleted, skipped or loosened, when the Sub-plan does not ask for that, is a `problem` · `weakened builder test`.
15. **Never a trade.** The result is `pass` only when every Target Check passes, every Baseline Check that passed still passes, and every Builder Test passes and is honest. Passing Builder Tests never make up for a failing Check.

## Examples

| Situation | What happens |
|---|---|
| Plan 7 has three Tasks. 7.2 depends on 7.1 | `C1` and `C3` start right away. `C2` starts once `V1` is done, so the Checks for 7.2 are written with 7.1 in the code |
| `C2` finds that a Check for 7.2 already passes and is not a guard | `/cross-verification` treats it as it does today: the Check is fixed so that it fails for the right reason, or reported. The Task does not start until `C2` is done |
| The Handler of a `checks` entry stops (its judge dispute stays open) | `C<n>` becomes `needs-human`. Its Task and everything that waits for it do not start. The rest of the run goes on |
| The builder runs `python3 -m pytest` | Refused, as today |
| The builder writes `builder-tests/test_times.py` and runs `python3 -m pytest builder-tests -q` | Allowed |
| The builder adds `def test_times(): assert True` | The judge runs it on the code from before the Task. It passes there: `hollow builder test`, a `problem` |
| The builder deletes a Builder Test from Task 7.1 while it builds 7.2, and the Sub-plan of 7.2 does not ask for that | `weakened builder test`, a `problem` |
| Every Builder Test passes but a Check of 7.2 fails | `problem`, as today |
| A project filed by plan (this one) | The same steps. The two Builder Tests lines go in `plan-<id>-coverage.md`, and Builder Tests go in `builder-tests/` because the whole of `test/` is hidden |
