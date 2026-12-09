# Spec: The smaller picture in a PR (the Layer Snapshot)

What `03-the-smaller-picture.html` shows, in full. 🟡 What the smaller picture shows was left open by [What does the picture of the layer look like?](https://github.com/rosscarmen71/cross-stack/issues/42) and decided in this plan on the user's yes in advance. The options weighed are in `sketch-01-what-the-smaller-picture-shows.html`.

## Behaviors

- **Given** a Task's own verification passed, **when** the judge writes its verdict, **then** under plan 36's `Tests in plain words` block it adds a `Layer Snapshot` block: the Markdown that `show-layer --snapshot --since <Baseline verdict>` prints from the whole-layer Run Record of that verification. The Baseline is the verdict the judge already picks (the latest earlier verdict on an ancestor commit, or `baseline.md`).
- **Given** the builder writes its Task PR's description, **when** it fills `## Tests`, **then** it copies the judge's `Tests in plain words` block and, under it, the `Layer Snapshot` block, both word for word. The builder never sees a Check, and the snapshot names none.
- **Given** the final verification passed, **when** the Plan PR is written, **then** `## Checked together` holds the final verdict's `Layer Snapshot`, compared with `baseline.md`, the run made from `main` when the build started, headed "All your tests, the whole plan together", and its touched parts are marked "← this plan".
- **Given** the snapshot, **when** it is drawn, **then** it is: one heading line (when it ran, the short commit, how many approved things in how many parts), one Markdown table with one row per part, and the list "Already there before this PR, not caused by it".
- **Given** the table, **when** its rows are ordered, **then** the parts this PR touched come first, in bold and marked "← this PR"; then every other part with a problem, worst first; then one row "<n> other parts: <names>" adding up the parts where everything works and nothing changed.
- **Given** a part, **when** its row is written, **then** it has the part's worst sign, its name, its four counts (`·` for zero) and a `Since <base branch>` cell: the change per sign since the Baseline, such as `+12 ✓ new` or `+3 ✓ · −3 ?`, or `no change`.
- **Given** problems the PR did not cause (things not ✓ at the base and still not ✓, outside this Task's own Checks), **when** the list is written, **then** they are grouped like the Layer View's problems (three or more in one part with one reason make one line), worst first, at most 5 lines, then "and <n> more. See them all: say "show me my tests", or run `python3 tools/show-layer`."
- **Given** nothing is wrong anywhere, **when** the snapshot is written, **then** the list is replaced by "Nothing else needs you." and the table holds the touched parts and one "other parts" row.
- **Given** the Baseline has no `Layer Snapshot` (a verdict from before this plan), **when** the snapshot is written, **then** the `Since` column is left out and one line says "No earlier run to compare with."
- **Given** a part's counts at the Baseline, read from the Baseline's `Layer Snapshot`, **when** `Since` is written, **then** it gives the change per sign, such as `+3 ✓ · −3 ?`, and a thing counts as "not caused by this PR" when the Baseline's `Checks` lines show its Check not passing too.
- **Given** a finished build, **when** the Execution Agent writes the final report, **then** its last line is `See all your tests: <path>`, a Layer View built from the final verification's Run Record and the Plan Branch's maps, written to `<evidence folder>/layer-view/plan-<id>.html` in the folder the user started the build from.

## Rules

- The snapshot never repeats the `Tests in plain words` block: it names no thing that block names, only counts them.
- Nothing in it is folded (no `<details>`), as for every PR part.
- It is Markdown only: a table and a list, no image, so it reads the same in GitHub, in email and to a screen reader.
- Only `✓ Works` counts as passed. A crashed, skipped or never-run Check counts as `?`.
- The judge writes it. It is part of the verdict, so a PR Review (plan 36) checks it like any other part: words the user would have to look up are sent back.
- The same block, made the same way, goes into the PR of a fix to an approved Task (plan 36 rule 12).
- A PR made without a plan (`/cross-mode`, `/cross-map`, `/cross-verification`) may reuse it. That is [Plan: PRs without a plan](https://github.com/rosscarmen71/cross-stack/issues/94).

## Examples

| Input | Expected output |
|-------|-----------------|
| Task 39.2 adds 12 Checks in a new part, `cross-verification`; the rest is this project's real run of 2026-12-09 | The first block of `03-the-smaller-picture.html` |
| A Task changes one older Check, which was ✓ and stays ✓ | Its part's row shows `no change` in `Since`; the change itself is in `Older tests changed` above |
| A Task repairs 3 Checks that crashed before | That part's row shows `+3 ✓ · −3 ?` |
| The project has no problems | `Nothing else needs you.` |

## Not shown in the demo

- The `cross-verification` part, its 12 Checks and the commit hashes are made up. Every other number is this project's real run of 2026-12-09, sorted into plan 33's parts.
- The judge's words above the snapshot are an example of plan 36's block, faded in the demo because this plan does not change them.
- The demo's `Since` cells are made up from what Task 39.2 would add. The real ones come from the Baseline verdict.
