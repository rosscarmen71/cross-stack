# Spec: What tools/plan-waits works out

## Behaviors
- **Given** a project with a `plan/` folder, **when** `plan-waits check <id>` runs, **then** it prints, for that plan: a missing list, each needed plan not done in main (with the front of its chain), each needed plan that is `discarded` with no answer, any loop, each plan being built that shares files (with the files), and each `paused` plan that shares files (with the files), and exits 0 when nothing stands in the way, 1 when something does, and 2 when it cannot read the project. A paused plan that shares files is printed but does not stand in the way.
- **Given** `--tasks 31.2`, **when** `check` runs, **then** it compares the file scopes of 31.2 and of every unfinished Task 31.2 depends on, directly or through others, and no other Task's.
- **Given** a project, **when** `plan-waits reminders` runs, **then** it prints every `queued` plan whose check now exits 0, with what it waited for, and every unfinished plan whose list names a `discarded` plan on a line that is not struck through.
- **Given** `--json` on either command, **when** it runs, **then** the same facts are printed as one JSON object, with the same exit code.
- **Given** any command, **when** it runs, **then** no file in the project changes, and no git ref other than `origin`'s remote-tracking refs (from the fetch) changes.

## Rules
- **Done in main:** the plan's file on the latest default branch says `done`. It fetches `origin` quietly first. With no remote, or a failed fetch, it reads the local default branch and prints one line: "Could not reach origin: read the local `<branch>`."
- **Being built:** status `in progress` in the project folder, or an open PR whose head is `cross/plan-<id>`. Without a working `gh`, it prints one line, "Could not check open PRs", and goes by status alone.
- **Files a plan edits:** every entry in its Road Map's `File scope` column, plus every line of `plan/plan-<id>/file-scopes/*.txt`.
- **Overlap:** the same path; a folder (ending in `/`, or an existing folder) and a path inside it; or two patterns whose fixed start, up to the first `*`, `?` or `[`, is the same or one starts with the other. When in doubt, it overlaps.
- **The list:** read from `## Depends-on Plans`. A line `- plan <id> (...)` counts. A line struck through as `~~plan <id> ...~~` counts as answered and is skipped. `- none` is an empty list. No section means a missing list.
- **Chain front:** following unfinished needed plans from the plan, the first one whose own needed plans are all done in main. With two fronts, all are named, in id order.
- **Loop:** any cycle in the lists of unfinished plans that includes the plan checked, printed as `31 → 32 → 31`.
- Python 3 standard library only. It never writes, never pushes and never opens a page.

## Examples
| Input | Expected output |
|-------|-----------------|
| Plan 31 lists plan 28; plan 28's file on origin's main says `done` | Nothing stands in the way: exit 0 |
| Plan 31 lists plan 28; plan 28 says `done` in the folder but `approved` on main (not merged) | "needs plan 28: not done in main", exit 1 |
| 31 needs 30, 30 needs 29, 29 needs nothing; none in main | Front of the chain: plan 29 |
| 31 needs 30 and 29; 30 needs 28; none in main | Fronts: plan 28, plan 29 |
| Plan 29 `in progress`, scopes `skills/cross-plan/SKILL.md` | Shares `skills/cross-plan/SKILL.md` with plan 29, being built; exit 1 |
| Plan 29 `approved`, open PR from `cross/plan-29`, same file | Being built, as above |
| Plan 29 `paused`, same file | Paused plan 29 shares the file; exit 0 |
| Plan 29 `approved`, no PR, same file | Nothing; exit 0 |
| Scopes `skills/cross-plan/` and `skills/cross-plan/SKILL.md` | Overlap |
| Scopes `test/plan_*/` and `test/plan_31/x.py` | Overlap |
| Scopes `docs/workflow.md` and `docs/workflow-old.md` | No overlap |
| Plan 31 has no `## Depends-on Plans` | "no list", exit 1 |
| Plan 31 lists plan 19, which is `discarded`, line not struck | "needs plan 19, which was dropped, with no answer", exit 1 |
| Plan 31 lists 32, plan 32 lists 31 | Loop `31 → 32 → 31`, exit 1 |

## Not shown in the demo
n/a
