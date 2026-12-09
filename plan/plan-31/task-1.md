# Sub-plan: The checker and the rules

**plan-id:** 31  ·  **task-id:** 31.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** 


## Goal
Add `tools/plan-waits`, the read-only command that works out which plans a plan waits for and which plans share its files, the `## Depends-on Plans` section and the `queued` status in the plan template, and `skills/cross-plan/plans-that-wait.md`, the one rules file both skills point to.

## Why
- **Why the user wants this:** a plan cannot run before the plans it depends on, and a plan that is refused must leave no mess behind.
- **Why this result:** the same facts give the same questions in `/cross-plan` and `/cross-execute`.
- **Why this approach:** facts such as overlapping globs, chains and loops are checked by tested code, not by an agent reading files by hand. The rules are written once.

## Out of scope
- Any change to `skills/cross-plan/SKILL.md` or `skills/cross-execute/SKILL.md` (Tasks 31.2 and 31.3).
- Everything in the plan's `Out of scope`.

## Permissions
- Live runs happen only in a throwaway project in a temporary folder. No plan file in this project changes, except plan 31's own.


## Final State
`tools/plan-waits check` and `reminders` give every answer in demo 03's Examples, write nothing, and every new plan has a `Depends-on Plans` section and can be `queued`.

### Final Verification
- `plan/plan-31/task-1-demos/01-checker.spec.md`. The template section and status, the rules file's six sections, and the checker against fixture projects. Made with the spec playbook.
- `plan/plan-31/demos/03-tricky-cases.spec.md`: every behavior, rule and example, one test per example row.
- **Must-have 3** of the plan: no command changes any file or git ref other than `origin`'s remote-tracking refs. **Verify by:** hashes of every fixture file and `git for-each-ref` before and after each command.
- The template's existing lines stay word for word, in order. The `## Context` section and its note are unchanged.



## Current Delta
- `tools/` has `show-plan` and `show-prototype`, and nothing that reads other plans.
- `skills/cross-plan/templates/plan.md` has no `Depends-on Plans` section and no `queued` status.
- No rules file exists for plans that wait.



## How 
- `tools/plan-waits`: an executable Python 3 file, standard library only, with a docstring like `tools/show-plan`'s. Run from anywhere inside a project. Subcommands `check <id> [--tasks <ids>]` and `reminders`, each with `--json`. Exit codes 0, 1 and 2 as demo 03 says.
- Its words, as the plan's `How` defines them: done in main, being built, overlap, chain front, loop. Git and `gh` are run with a short timeout. A failure of either prints its one line and the command goes on.
- It parses the Road Map table's `File scope` column (entries split on `<br>`, backticks removed) and `plan/plan-<id>/file-scopes/*.txt`.
- The template gains `## Depends-on Plans` under the status notes and above `## Goal`, with its own `>Note:`, and `queued` in the status list.
- `skills/cross-plan/plans-that-wait.md` holds the six rules from the plan's `How`, each as: when, what to say, the choices with the recommended one first, what each answer changes. It opens with how to run the checker and what its exit codes mean.
- Tests in `test/plan_31/test_task_1_checker.py` use fixture `plan/` folders in `test/fixtures/plan-31/`, a temp git repo with a bare `origin`, and a fake `gh` script on the `PATH`.

### How out of scope
- Making the checker fix anything, or write a status.



## Context
- [order] Built once plans 26 and 28 are in main.
- [decisions] Every choice here is the agent's recommendation, taken as approved with the user's blanket yes.
