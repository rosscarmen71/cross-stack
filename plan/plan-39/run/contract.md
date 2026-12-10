# Plan 39 run contract

The undecided choices of plan 39, fixed once by the Execution Agent (`Undecided choices: hands-off`) so the Verification Handlers and the builders follow the same names. Where the plan, a Sub-plan or a demo spec says something, it wins over this file. Nothing here changes what the plan asks for.

## Run Record runner (Task 39.1)

- **Files.** Reference runner `skills/cross-verification/templates/runners/unittest-record-run.py`. This project's copy is `test/record_run.py`, byte for byte the same.
- **Where it runs.** The start folder is the folder the runner file is in. The project root is that folder's parent. The runner `chdir`s to the project root and discovers with `unittest.TestLoader().discover(<start folder name>, top_level_dir=".")`, so it runs exactly what `python3 -m unittest discover -s test -t .` runs. It sets `sys.dont_write_bytecode = True`.
- **Command line.** `python3 <start>/record_run.py [--twice] [--task <task id>] [--limit <seconds>]`. `--limit` defaults to `300` seconds per Check.
- **Output.** It prints unittest's own text output, as `unittest` would with the default verbosity (a `TextTestRunner` with a `TextTestResult` subclass), then one last line `Run Record: <path of run-record.json, relative to the project root>`.
- **Exit code.** `0` when unittest would exit 0 (`wasSuccessful()`), else `1`. With `--twice`, `1` when either run is not successful.
- **Evidence folder.** The `**Evidence:**` line of `<start>/coverage/layer.md`, else `<start>/evidence/`. If that folder has no `.gitignore` and `git check-ignore` says it is not ignored, the runner writes `<evidence>/.gitignore` holding `*`.
- **Files written.** `<evidence>/run-record.json`, written to a temporary file in the same folder and renamed, and a copy `<evidence>/runs/<started as YYYYMMDD-HHMMSS>-<7-char commit>.json`.
- **Check id.** `<module path with "." replaced by "/">.py::<class __qualname__>.<method name>`, as the Layer File's `List all` prints it.
- **Results.** Fields and values as demo 05's Rules. How each outcome is recorded:

| What happened | `result` | `reason` | `message` |
|---|---|---|---|
| success, or an expected failure | `pass` | `""` | `""` |
| assertion failure whose message starts `needs-human:` | `needs-human` | `""` | the message |
| any other assertion failure | `fail` | `""` | the first 300 characters of the Check's own message: `str(exception)`, and when it holds `" : "` (unittest's long message form) only the part after the first `" : "` |
| unexpected success | `fail` | `""` | `passed but was marked as expected to fail` |
| skip whose reason matches `could not run: <tool> not found` | `could-not-run` | `missing tool: <tool>` | `""` |
| any other skip | `could-not-run` | `skipped: <skip reason>` | `""` |
| `FileNotFoundError` raised inside `subprocess` (a frame of `subprocess.py` in the traceback) for a name with no `/` | `could-not-run` | `missing tool: <name>` | `""` |
| any other error | `could-not-run` | `crashed: <ExceptionType>: <detail>` where `<detail>` is the exception's `filename` for an `OSError` that has one, else `str(exception)` | `""` |
| ran longer than `--limit` (a `SIGALRM` timer in the runner) | `could-not-run` | `timed out: over <limit> seconds` | `""` |
| collected but never run because a class or module fixture failed | `could-not-run` | `crashed: <ExceptionType>: <detail> in <setUpClass or setUpModule>` | `""` |
| `--twice` and the two results differ | `untrusted` | `<first>, then <second>` with the words `passed`, `failed`, `could not run`, `needed your eye` | `""` |

- **Subtests.** One entry per Check. A failing subtest makes the Check `fail` with the first failing subtest's message.
- **`--twice`.** The second run is the same collected Checks in reverse order. Equal results keep the first run's entry.
- **needs-human yes.** A `needs-human` Check becomes `pass` with `reason` `you said yes on <YYYY-MM-DD>` when a line of any `plan/*/verdicts/needs-human.md` holds the Check id, the word `yes`, a date `YYYY-MM-DD` and a commit (7 to 40 hex characters), and no file of the Check's Task changed since that commit, committed or not. The Check's Task is the first `plan <p> · <t>` label of its row in a Coverage Map. Its files are the paths in the `File scope` cell of row `<t>` of `plan/plan-<p>.md`'s Road Map (split on `<br>`, backticks removed, only entries that look like paths). With no such label or row, any changed file voids the yes.
- **`evidence`.** The Coverage Map's `Evidence` cell for the Check, else `""`. For a `needs-human` Check whose message names an existing file, that file's folder, relative to the project root, ending in `/`.
- **`catches` and `misses`.** The text after `Catches:` and after `Misses:` on the Check method's docstring lines, stripped. Otherwise `""`.
- **`--task <id>`.** Runs only the Checks whose Coverage Map `Labels` hold a label `plan <p> · <id>` (the same rule `check-coverage-maps --task` uses). Those entries are replaced; every other entry of the previous record is kept as it was. `whole_run` keeps the previous value (`""` when there is none). A whole run sets `whole_run` to its own `started`.
- **Times.** ISO 8601 with the local time zone, to the second (`datetime.now().astimezone().isoformat(timespec="seconds")`). `seconds` is a number rounded to 3 places.
- **`command`.** The command line as run, `python3 ` followed by `sys.argv` joined with spaces.
- **`files.fingerprint`.** SHA-256 over the sorted lines of `git ls-files -s`, then, for each path `git status --porcelain` lists (sorted, renames by their new path), the path and the file's bytes if it exists. The same function is used by `show-layer` to compare with now.
- **Outside git.** `commit` is `""`, `files` is `{"changed": [], "fingerprint": ""}`, and the run still writes the record.

## The two new tables (Task 39.1)

- **Coverage Map** `## Not tested`, after `## Checks` and before `## History`:

```md
## Not tested

| Requires today | Why not | Labels |
|---|---|---|
| <what was approved, in one line> | <why no Check covers it, in plain words> | <labels, as in Checks> |
```

- **Layer File** `## Areas`, after the bold lines:

```md
## Areas

| Area | What it is | Uses |
|---|---|---|
| <the Coverage Map's file name without .md> | <one plain line> | <other Areas, comma separated, each `<area>: <a few words>`, or `—` for none> |
```

- **`check-coverage-maps`** prints one `✗` line per problem, naming the file, the table (`Not tested` or `Areas`) and, for `Uses`, the missing Area. Both tables are optional: a map or Layer File without one passes. An Areas table, when present, lists every Coverage Map's Area exactly once.
- **This project.** The Layer File's `## Areas` lists every Area that has a Coverage Map (11 on this base, not demo 01's 8), with demo 01's `Uses` words for the edges it shows, and `—` for `guides` and `whole-app`. `Run all` becomes `` `python3 test/record_run.py && skills/cross-verification/tools/check-coverage-maps test` ``.

## The page (Task 39.2)

- **Command.** `skills/cross-verification/tools/show-layer [<project folder>] [--no-open] [--out <path>] [--record <path>] [--plan <plan id>] [--snapshot --since <verdict file>]`. The folder defaults to the current folder. `tools/show-layer` at the stack's root runs it with the same arguments, as `tools/show-plan` does.
- **Finding the layer.** The verification home is the first folder, `test/`, then `tests/`, then any other top-level folder, that holds `coverage/layer.md`. With none: when a tracked file matches `*-coverage.md` or a `plan_<n>/` folder of tests, the project is filed by plan; otherwise it has no layer.
- **Exit codes and lines.**
  - `0`: stdout is two lines. Line 1 is the headline: `Your tests in <project>, as of their last run (<when>): <n> things you approved · ✓ <n> work · ✗ <n> broken · ? <n> don't know · ◉ <n> need your eye.`, followed, when stale, by ` <n> files changed since then, so it may be out of date; say "run my tests" to update.` With no Run Record, line 1 is `Your tests in <project> have not run yet: <n> things you approved, all ? not run yet. Run them with: <Run all command>`. Line 2 is the page's absolute path.
  - `2`: one line, `This project has no tests the stack knows of. Set them up with /cross-verification?`
  - `3`: one line, `Your tests here are still filed by plan, so they can't be drawn yet. Plan: Move your other projects' tests moves them.`
- **Page.** Written to `--out`, else `<evidence folder>/layer-view.html`; opened with `open` on macOS or `xdg-open` elsewhere unless `--no-open`. It never runs a Check and never writes inside the project except that one file.
- **Data block.** `<script type="application/json" id="layer-data">` holds the prototype's schema: `project`, `commit` (7 characters), `ranHuman`, `runCmd`, `staleTxt` (`""` when not stale), `plans`, `areas` (`id`, `name`, `what`), `map` (`pos`, `edges` as `[from, to, words]`, `note`), `items`, `unlisted`. Added fields: `stale` (true or false), `notRun` (true when there is no Run Record), and on each item `catches` and `misses`. Each item has the prototype's fields, `sign` one of `ok`, `bad`, `dk`, `eye`, and `short` holding the `? Don't know` reason (`no Check: …`, `couldn't run: …`, `can't be trusted: …`, `not run yet`).
- **DOM.** The prototype's ids stay: `proj`, `lastRan`, `planSel`, `stale`, `staleTxt`, `runCmd`, `tiles`, `probs`, `probHint`, `probList`, `map`, `mapPanel`, `tablePanel`, `tbody`, `areaPanel`, `areaTitle`, `areaList`, `card`, `ov`. Signs use the classes `sign ok|bad|dk|eye` and `word ok|bad|dk|eye`. The demo controls (`demoBox`, `demoNote`, `optStale`) are gone. A no-Run-Record banner has id `notRun`. The "tests ran that no map lists" line has id `unlisted`.

## The snapshot (Task 39.3)

- `show-layer --snapshot --since <verdict file> [--record <path>] [--touched <area>,<area>] [--title "<heading words>"] [--marker "<words>"]` prints demo 03's Markdown to stdout and writes no file. `--touched` defaults to the Areas whose Coverage Maps differ from the merge base with the branch named in the verdict; `--title` defaults to `All your tests after this PR` and `--marker` to `← this PR`. The Plan PR's block uses `--title "All your tests, the whole plan together" --marker "← this plan"`.
- `--since` reads the verdict's `- **Layer Snapshot:**` table for per-part counts, and its `- **Checks:**` lines (or `baseline.md`'s `Check | Kind | Result` table) for which Checks were not passing. The `Since` header names the branch from the verdict's `- **Verified:**` line, or `main` for `baseline.md`.
- With no Run Record, it prints `Layer Snapshot: none, the layer has no runner yet` and exits 0.

## Commits

- Each agent stages and commits only its own paths: `git add <paths>` then `git commit -m "<message>" -- <paths>`. If `.git/index.lock` exists, wait a few seconds and retry.
- Messages follow the repo's style (`feat(39.1): …`, `test(39.1): …`) and end with the line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
