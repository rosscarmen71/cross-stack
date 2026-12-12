# Count whether plan 55's fixes happened: `judge-counts`

`judge-counts` is a terminal command that reads what a replay of a `/cross-execute` run left behind and counts whether plan 55's three fixes happened: judges skip the breaks and the hunt on a red round, every verdict is saved as its own file, and the final verification waits for the questions the PR waits for. It also counts the breaks on each green round, to show nothing is caught less. It reads files and Claude Code's saved chat logs only, so no agent counts its own work.

- [When to use it](#when-to-use-it)
- [What a replay folder needs](#what-a-replay-folder-needs)
- [Count the replays](#count-the-replays)
- [Reading the table](#reading-the-table)
- [How each count is worked out](#how-each-count-is-worked-out)
- [If something goes wrong](#if-something-goes-wrong)

## When to use it

| You want to | Use |
|---|---|
| See the counts of one replay | `tools/judge-counts benchmark/plan-6-evonics/run-4` |
| Set an "after" replay beside the "before" ones, and see whether plan 55 is done | `tools/judge-counts benchmark/plan-6-evonics/run-4 --before benchmark/plan-6-evonics/run-1 --before benchmark/plan-6-evonics/run-2 --before benchmark/plan-6-evonics/run-3` |
| Put that table in the benchmark file | add `--write benchmark/plan-6-evonics.md` |

It needs Python 3 and nothing else. Run it from the root of this repo. It reads the logs with [`meter`](meter.md)'s own reader, so keep `tools/meter` beside it.

## What a replay folder needs

A replay folder is the folder `tools/replay` makes (plan 54, Task 54.3), such as `benchmark/plan-6-evonics/run-1/`. `judge-counts` reads three things in it:

| Path in the replay folder | What it is | Where it comes from |
|---|---|---|
| `replay.json` | The plan id (`plan`), the chat (`session`) and the column's name (`label`) | `replay` writes it |
| `logs/` | The run's saved chat logs, as `meter --logs` reads them | Copy `~/.cross-replays/<benchmark>-<run>/home/.claude/projects` here |
| `project/plan/plan-<id>/` | The plan's folder at the end of the run: `verdicts/` and `execution-queue.md` | Copy it from the throwaway repo's default branch after the Plan PR is merged, or from the workspace's `project/` when the replay ran with `--keep` |

When `logs/` or `project/` is missing, it looks in the replay's workspace, `~/.cross-replays/<benchmark>-<run>/`, which `replay` keeps after a run. Copy both into the replay folder before you commit it, so the counts can be made again later.

## Count the replays

1. Copy the logs and the plan folder into each replay folder, as the table above says.
2. Run it with the "after" replay first and each "before" replay after `--before`:

   ```sh
   tools/judge-counts benchmark/plan-6-evonics/run-4 \
     --before benchmark/plan-6-evonics/run-1 \
     --before benchmark/plan-6-evonics/run-2 \
     --before benchmark/plan-6-evonics/run-3 \
     --write benchmark/plan-6-evonics.md
   ```

3. It prints the table. With `--write`, it also puts it in the benchmark file under the heading `## Plan 55: judges' order and records`: below the lines `replay` wrote the first time, and in place of the old table every later time. Nothing else in the file changes.

## Reading the table

```md
| Count | Before, run 1 | Before (middle) | After plan 55 | Holds? |
|---|---|---|---|---|
| Red verdicts with a break or try | 4 of 4 | 4 of 4 | 0 of 3 | yes |
| Runs of each break | no-product-code-changes 5 · units-kept 3 | — | docs-only 1 · no-product-code-changes 3 · units-kept 3 | — |
| Verdicts given · verdict files | 7 · 2 | 7 · 2 | 7 · 7 | yes |
| Final verifications started under an open ship-held question | 1 | 1 | 0 | yes |
| Breaks per green round | 2, 2 (2 per green round) | 2 per green round | 2, 2, 3 (2.3 per green round) | yes |

**Plan 55's counts:** hold.
```

- One column per "before" replay, named by its `label`, then their middle value (the average), then the replay counted.
- **Holds?** applies plan 55's done-rule to the last column: red verdicts with a break or try is 0; verdicts given equals verdict files; final verifications started under an open question is 0; breaks per green round is at least the "before" middle value. Runs of each break is shown, never judged.
- The last line says `hold.`, `do not hold: <the counts that failed>.`, or `not decided, because <why>.`, such as no "before" replay given. The money in the benchmark file never decides it.

## How each count is worked out

**Verdicts.** A verdict is the reply of a `cross-judge-chef` agent briefed for a verification: PR reviews, reviews of a changed Check and testers (`as a tester`) are left out. Its text is the judge's last message that holds a `- **Result:**` line. A judge whose reply has no such line gave no verdict, and the table says so.

**Red verdicts with a break or try.** A verdict is red when its Result is `problem` or `pass with expected failures`, so every failure left is not a proven old problem with `needed: no`. It has a break or try when its `Breaks` or `Beyond the Checks` line names anything other than `none` or `skipped: …`. The cell reads `<red with a break or try> of <red>`.

**Runs of each break.** Every break a verdict names in its `Breaks` line, by its folder under `breaks/` (or its Non-negotiable when no folder is named), counted over all verdicts. A judge reuses the same folder for the same break, so the folders alone cannot show how often a break ran.

**Verdicts given · verdict files.** Verdicts given is the number of verdicts above. Verdict files are the `.md` files in `plan/plan-<id>/verdicts/`, leaving out `baseline.md`, `checks-*.md`, `pr-*.md`, `needs-human.md` and `*-team.md`. A replay made before plan 55 is counted the same way, so its files under the old names (`V2.md`, `merged-<commit>.md`) count too.

**Final verifications started under an open ship-held question.** From `execution-queue.md`: the final verification is the `verification` entry run by `judge` that the ship entry waits for. A ship-held question is a `Q<k>` in the ship entry's `waits-for`, or a record of kind `older behavior` or `only you`; `news` records never count. From the logs: a question is open from the first write of its `### Q<k>` heading to the queue file until the first write of its `**Answer:**` line, or to the end of the run without one. Each judge whose brief names the final verification's id and that started while such a question was open counts once.

**Breaks per green round.** A green round is a verdict that is not red and fills in `Tests in plain words`, which a judge does only at a Task's own verification and at the final verification, where breaks are run. A verdict without that line counts when it names a break. The cell lists the breaks of each green round, then their average. The middle value is the average of the "before" averages.

## If something goes wrong

`judge-counts` always exits 0. A count it cannot make says `not counted, because <reason>` in its cell, and never a number that leaves something out.

| The cell says | What to do |
|---|---|
| `the replay folder … was not found` or `replay.json was not found` | Check the folder's path |
| `the chat logs of the replay were not found` | Copy the workspace's `home/.claude/projects` to `<replay folder>/logs/` |
| `<n> lines of the chat logs could not be read` | A log file is cut short or damaged. Every count from the logs is left out, because a lost line might hold a verdict |
| `the verdicts folder … was not found` or `… execution-queue.md was not found` | Copy the plan's folder to `<replay folder>/project/plan/plan-<id>/` |
| `the time Q<k> was asked (or answered) is not in the logs` | The logs do not hold the write that added the question or its answer, so whether the final verification started too early is unknown |
| `<before label> is not counted` in the middle column | Fix that replay first: the middle value never leaves a replay out |
