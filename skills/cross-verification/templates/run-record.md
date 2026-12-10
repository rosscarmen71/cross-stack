# Run Record

The one file every run of a one-set Verification Layer leaves behind, for the Layer View and the Layer Snapshot to read (decision record 0013). It is written by a small runner in the project's own framework, which only listens to results: no Check runs differently because of it. For Python's `unittest`, copy `./runners/unittest-record-run.py` unchanged to `<verification home>/record_run.py`. For any other framework, write a runner that meets this page, and point the Layer File's `Run all` at it.

## The runner

- **Command:** `<runner> [--twice] [--task <task id>] [--limit <seconds>]`, run from the project root. It collects and runs exactly what the framework's own whole-layer command runs, and prints the framework's own output, then one last line `Run Record: <path of run-record.json, relative to the project root>`.
- **Exit code:** `0` when the framework's own run would exit 0, else `1`. With `--twice`, `1` when either run is not successful.
- **`--limit`:** seconds each Check may run, `300` by default. A Check over the limit is stopped and recorded as timed out.
- **`--twice`:** runs the same Checks a second time, in reverse order where the framework allows it. Two equal results keep the first run's entry.
- **`--task <id>`:** runs only the Checks whose Coverage Map `Labels` hold `plan <p> · <id>`, as `check-coverage-maps --task` lists them. Only their entries are replaced; every other entry of the previous record stays as it was, with its own `ran_at` and `commit`.
- **Where:** `<evidence folder>/run-record.json`, the folder from the Layer File's `**Evidence:**` line. It is written to a temporary file in the same folder, then renamed, so a reader never sees half a record. A copy goes to `<evidence folder>/runs/<started, as YYYYMMDD-HHMMSS>-<7-character commit>.json`. When git does not already ignore the Evidence folder and it has no `.gitignore`, the runner writes one there holding `*`, so the record never reaches a commit.
- **A project filed by plan** gets no runner and no record.

## Fields

The file is JSON, UTF-8.

| Field | What it holds |
|---|---|
| `format` | `1` |
| `project` | the project root's folder name |
| `commit` | the full hash of `HEAD` when the run started, `""` outside git |
| `files.changed` | the paths `git status --porcelain --untracked-files=all` listed at the start (renames by their new path), sorted; `[]` outside git |
| `files.fingerprint` | the hex SHA-256 described below; `""` outside git |
| `started`, `finished` | ISO 8601 with the local time zone, to the second, such as `2026-12-09T14:03:11+01:00` |
| `whole_run` | the `started` of the last run of every Check: a whole run sets it to its own `started`, a `--task` run keeps the previous value (`""` when there is none) |
| `command` | the command line as run |
| `checks` | one entry per Check the run collected, in the order they were collected |

**Fingerprint.** Feed SHA-256, in this order: each line of `git ls-files -s` (run from the project root), sorted, each followed by `\n`; then, for each path of `files.changed` in sorted order, the path followed by `\n`, and the file's bytes when it is a file. So an edit that is not committed changes it. The Layer View computes it the same way to tell whether files changed since the run.

Each Check entry, every field always present:

| Field | What it holds |
|---|---|
| `id` | the Check as the Coverage Map's `Check` column and the Layer File's `List all` write it, such as `test/cross_plan/test_plan_view.py::PlanView.test_heading` |
| `result` | `pass`, `fail`, `could-not-run`, `untrusted` or `needs-human` |
| `reason` | plain words that start with what happened, empty for `pass` and `fail` (see below) |
| `message` | for `fail`, the first 300 characters of the Check's own failure message; for `needs-human`, its message; else `""` |
| `evidence` | the Coverage Map's `Evidence` cell for the Check, else `""`; for `needs-human`, the folder of the picture its message names, relative to the project root and ending in `/` |
| `seconds` | how long it ran, rounded to 3 places |
| `ran_at` | when it started, in the same form as `started` |
| `commit` | the run's `commit` |
| `catches`, `misses` | the text after `Catches:` and `Misses:` in the Check's description (the docstring in Python), else `""` |

## Results

| What happened | `result` | `reason` | `message` |
|---|---|---|---|
| passed, or failed as it was marked to | `pass` | `""` | `""` |
| assertion failed with a message that starts `needs-human:` | `needs-human` | `""` | the message |
| any other assertion failed | `fail` | `""` | the Check's own message, without the framework's prefix such as `1 != 2 : ` |
| passed, but was marked to fail | `fail` | `""` | `passed but was marked as expected to fail` |
| skipped with `could not run: <tool> not found` | `could-not-run` | `missing tool: <tool>` | `""` |
| any other skip | `could-not-run` | `skipped: <skip reason>` | `""` |
| a program it starts is not installed | `could-not-run` | `missing tool: <program>` | `""` |
| raised an error | `could-not-run` | `crashed: <ErrorType>: <detail>`, the detail being the file name for a missing file, such as `crashed: KeyError: 'h1'` | `""` |
| ran longer than `--limit` | `could-not-run` | `timed out: over <limit> seconds` | `""` |
| never ran because a class or module setup failed | `could-not-run` | `crashed: <ErrorType>: <detail> in <setup name>` | `""` |
| `--twice`, and the two results differ | `untrusted` | `<first>, then <second>`, each one of `passed`, `failed`, `could not run`, `needed your eye` | `""` |
| `needs-human`, and the user's yes still holds | `pass` | `you said yes on <YYYY-MM-DD>` | the message |

A failing subtest or parameter case makes its whole Check `fail` with the first failing case's message.

**The user's yes.** It holds when a line of any `plan/*/verdicts/needs-human.md` holds the Check's `id`, the word `yes`, a date and a commit, and no file of the Check's Task changed since that commit, committed or not. The Check's Task is the first `plan <p> · <t>` label of its Coverage Map row, and its files are the paths in the `File scope` cell of row `<t>` of `plan/plan-<p>.md`'s Road Map. With no such label or row, any changed file voids the yes.

## Rules

- Only `pass` counts as passed.
- A Check's Area, requirement and labels are never copied into the record. The view reads them from the Coverage Maps, so the two cannot drift.
- Writing the record never changes how a Check runs or what it checks.
- The judge's run during a build writes a record like any other run, in the worktree it runs in.
