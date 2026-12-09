# Spec: Two judges, and the Results Page

## Behaviors
- **Given** a Saved Result and a Quality List, **when** `skill-runs judge <skill folder> --kind <kind>` runs, **then** it first runs every line that names a function in `script-checks.py`, and starts the judges only for the other lines.
- **Given** the lines left for judges, **when** they are judged, **then** two fresh `claude -p` calls run in an empty folder, one with `--model opus` and one with `--model sonnet`, with only `Read` allowed and `templates/quality-judge.md` as their brief, and each returns, for every line, `pass`, `fail`, `can't tell` or `n/a`, a quote from the result, and one sentence on why.
- **Given** what the judges are given, **when** it is built, **then** it holds the request, the Saved Result with every model name and model id removed, and the Quality List, and nothing about which model made the result.
- **Given** a judge's answer, **when** its quote is not found word for word in the conversation or the diff, **then** the answer is dropped and the verdict says so.
- **Given** a line, **when** the two answers left agree, **then** that is what the line counts as.
- **Given** a line, **when** the answers left disagree, or one is `can't tell`, or both were dropped, **then** the line is `needs-human` with the reason.
- **Given** a request, **when** every line is `pass` or `n/a`, **then** the request passes; any `fail` fails it; otherwise it is `needs-human`.
- **Given** verdicts saved for a Saved Result and Quality List that have not changed, **when** `skill-runs judge` runs again, **then** it reuses them and starts no judge.
- **Given** a request that failed on built code, at a Task's own verification or the final verification, on an earlier fingerprint, **when** the skill has a new fingerprint, **then** `skill-runs check` runs that request fresh until it has 3 passes in a row or a failure, and the other two once.
- **Given** a skill folder, **when** `skill-runs check <skill folder> --lines 1,3` runs, **then** it runs or reuses, judges or reuses, and exits 0 if lines 1 and 3 pass on all 3 requests, 1 with "expected …, found …" for each failure or run that did not finish, and 3 with `needs-human: <kind> line <n>` for the rest.
- **Given** a skill folder with verdicts, **when** `skill-runs page <skill folder>` runs, **then** it writes `<evidence folder>/skill-runs/<skill>/results.html` as demo 02 shows, and prints its path.
- **Given** a request that needed 3 runs in a row, **when** its tab is shown, **then** it shows the latest run in full and lists the earlier runs below it, each one click away.
- **Given** a Quality List line without a source, or with a source not found in the plan, its Sub-plans or their demos and specs, or a skill folder missing a kind, **when** `skill-runs lint <skill folder>` runs, **then** it names each and exits 1.

## Rules
- Judges never see the Quality List's sources, the model that made the result, earlier verdicts or the other judge's answers.
- The decision rule is code in `skill-runs`, not a judge's opinion: no third judge is ever started.
- A failure before the build or in a break on purpose never starts the 3-in-a-row rule.
- Verdicts are saved as `script.json`, `judge-1.json`, `judge-2.json` and `decided.json` next to the Saved Result, with the models used.
- The Results Page is one self-contained file with no network request, and shows every turn, never folded.

## Examples
| Input | Expected output |
|-------|-----------------|
| hand-made result A: clearly meets every line | both judges `pass` with quotes found; request passes |
| hand-made result B: asks "how" in its first question | both judges `fail` line 3 with that question as the quote; request fails |
| hand-made verdict where Judge 1's quote was edited so it is not in the result | Judge 1's answer dropped; Judge 2's answer decides the line |
| hand-made result D: the vague word is asked about only indirectly | Judge 1 `pass`, Judge 2 `fail`, both quotes found → `needs-human` |
| `check --lines 2` with line 2 failing on `hard` | exit 1, "hard line 2: expected every question to have a recommended answer, found Q2 with none" |

## Not shown in the demo
- The judges' exact brief is `templates/quality-judge.md`, written in this Task.
- What the page looks like is demo 02 of the plan; this spec covers how it is made.
