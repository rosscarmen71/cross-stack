# Spec: The Run Record

The one file a run of the Verification Layer leaves behind, which the Layer View and the Layer Snapshot read (decision record 0013). It has no screen, so this spec is its demo: every visual playbook is impractical for a file format. Demos 01 to 04 show what is drawn from it.

## Behaviors

- **Given** a one-set project whose Layer File's `Run all` command runs the project's runner, **when** the whole layer runs, **then** `<evidence folder>/run-record.json` is written with one entry per Check the run collected, and a copy is kept as `<evidence folder>/runs/<started, as YYYYMMDD-HHMMSS>-<short commit>.json`.
- **Given** a Check that passes, **when** it is recorded, **then** its `result` is `pass`.
- **Given** a Check whose assertion fails, **when** it is recorded, **then** its `result` is `fail` and its `message` is the first 300 characters of the failure message, such as `expected the page to have a heading, found none`.
- **Given** a Check that raises an error, is skipped, cannot find a tool it needs, or runs longer than the runner's time limit, **when** it is recorded, **then** its `result` is `could-not-run` and its `reason` says which, in plain words, such as `crashed: KeyError: 'h1'` or `skipped: run-scoped guard of a finished plan`. It never counts as a pass.
- **Given** a needs-human Check (plan 34), **when** it runs to the end, **then** its `result` is `needs-human` and its `evidence` holds the picture it saved. If `plan/*/verdicts/needs-human.md` holds the user's yes for that Check on a commit after which none of the files of the Task that the Check's item belongs to changed, its `result` is `pass` and its `reason` is `you said yes on <date>`.
- **Given** the runner is called with `--twice`, **when** a Check's two results differ, **then** its `result` is `untrusted` and its `reason` holds both results, such as `passed, then failed`. The second run goes in reverse order where the framework allows it.
- **Given** the runner is called for only some Checks (such as `--task 39.2`), **when** it finishes, **then** only those Checks' entries change, every other entry keeps its result with its own `ran_at` and `commit`, and the record's `whole_run` keeps the time of the last whole-layer run.
- **Given** a Check whose docstring has a line `Catches: …` and a line `Misses: …`, **when** it is recorded, **then** those two lines are stored as `catches` and `misses`. Otherwise both are empty.
- **Given** a one-set project with Checks and no runner (moved earlier, or built before this plan), **when** `/cross-verification` next runs there, **then** it adds the runner in the project's own framework, changes the Layer File's `Run all` command to use it, and commits both with its other work.
- **Given** a project still filed by plan, **when** its layer runs, **then** nothing is recorded, and nothing about it changes.

## Rules

- The file is JSON, UTF-8, written by the project's own runner (Python standard library only for Python projects). It lives in the evidence folder, which git ignores, so it never reaches a commit or a PR.
- Top level: `format` (`1`), `project` (folder name), `commit` (full hash of `HEAD` at the start), `files` (`changed`: the paths `git status --porcelain` listed at the start; `fingerprint`: a SHA-256 of the sorted output of `git ls-files -s` plus every changed file's bytes), `started`, `finished` (ISO 8601 with time zone), `whole_run` (the `started` of the last run of every Check), `command` (the command line that ran), and `checks` (a list).
- Each Check entry: `id` (as the Coverage Map's `Check` column writes it), `result` (`pass`, `fail`, `could-not-run`, `untrusted` or `needs-human`), `reason` (empty for `pass` and `fail`), `message`, `evidence` (its Evidence folder, relative to the project root), `seconds`, `ran_at`, `commit`, `catches`, `misses`.
- Only `pass` counts as passed.
- Area, requirement and labels are never copied into the Run Record. The view takes them from the Coverage Maps, so the two cannot drift (decision record 0013).
- Writing the Run Record never changes how a Check runs or what it checks. The runner only listens to results.
- The judge's run during a build writes a Run Record like any other run, in the worktree it runs in.

## Examples

| Input | Expected output |
|-------|-----------------|
| `test/cross_plan/test_plan_2_task_2_plan_view.py::…test_heading_is_the_plan_title` raises `KeyError: 'h1'` | `"result": "could-not-run", "reason": "crashed: KeyError: 'h1'"` |
| `test/cross_plan/test_plan_3_task_3_samples.py::Sample1.…` asserts that a file deleted on 2026-12-08 exists | `"result": "fail", "message": "plan/plan-3/task-3-demos/01-cross-plan-revision-loop.html does not exist"` |
| A Check passes, then fails, in a `--twice` run | `"result": "untrusted", "reason": "passed, then failed"` |
| A `needs-human` Check for "the Plan View looks right in Safari", no yes yet | `"result": "needs-human", "evidence": "test/evidence/cross-plan/safari/"` |
| The user said yes to it on 2026-12-20, and nothing in its Task's files changed since | `"result": "pass", "reason": "you said yes on 2026-12-20"` |
| The user edits `README.md` after the run | Nothing in the Run Record changes. The Layer View warns that files changed since |

## Not shown in the demo

- n/a. This spec is the demo.
