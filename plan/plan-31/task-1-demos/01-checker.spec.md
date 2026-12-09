# Spec: The checker, the list and the rules file

## Behaviors
- **Given** the plan template, **when** a new plan is made from it, **then** a `## Depends-on Plans` section sits right under the status line, above `## Goal`, with a note: one line per plan as `- plan <id> (<title>): <why it is needed>`, or `- none`; only plans whose output this plan uses, or plans the user names; never plans that only edit the same files.
- **Given** the plan template's status list, **when** it is read, **then** it has `queued` between `approved` and `in progress`: "the user asked to run it, and it has to wait for a plan it needs or for a plan being built that edits the same file".
- **Given** `skills/cross-plan/plans-that-wait.md`, **when** it is read, **then** it has one section for each of: run too early, queued, a plan being built shares a file, a paused plan shares a file, a needed plan was dropped, and the reminder, each saying what to tell the user, the choices with the recommended one first, and what each answer changes in which file.
- **Given** a fixture project for every row of `plan/plan-31/demos/03-tricky-cases.spec.md`'s Examples, **when** `tools/plan-waits check` or `reminders` runs on it, **then** it prints that row's answer and exit code.

## Rules
- Everything in `plan/plan-31/demos/03-tricky-cases.spec.md` holds.
- The rules file says "There is no start anyway" once, in its first section, and offers it nowhere.
- The fixture projects live in `test/fixtures/plan-31/`, each a small `plan/` folder. The tests make the git repo, its bare `origin` and its branches in a temp folder, and use a fake `gh` on the `PATH` for open PRs.

## Examples
| Input | Expected output |
|-------|-----------------|
| `tools/plan-waits check 31` in this project today | "no list" for plan 31 is not printed, because plan 31 has one; "needs plan 28: not done in main" and "needs plan 26: not done in main", exit 1 |
| `tools/plan-waits reminders` with nothing queued | Nothing printed, exit 0 |
| `tools/plan-waits check 99` (no such plan) | "No plan 99 in plan/", exit 2 |

## Not shown in the demo
n/a
