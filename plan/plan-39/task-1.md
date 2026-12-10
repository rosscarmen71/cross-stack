# Sub-plan: Every run leaves a Run Record

**plan-id:** 39  ·  **task-id:** 39.1  ·  **Date:** 2026-12-09  ·  **Status:** in progress

>Note: the `task id` has the form `<plan-id>.<n>`. The `status` options are the same as in `templates/plan.md`.

**depends-on:** none


## Goal
Every run of a one-set Verification Layer writes one Run Record that says how each Check did, why when it did not pass, and on which commit and files it ran, and the Coverage Maps and Layer File hold what the page needs besides: the approved things with no Check, how the parts fit together, and what each new Check catches and misses. After this Task the user can run this project's tests with `python3 test/record_run.py` and read the result of every Check in one file.

## Why
- **Why the user wants this:** inherited from the plan: the layer can only be understood by reading piles of files, and the user wants to see it.
- **Why this result:** the picture can only be as honest as what it reads. A crash, a skip or a Check that changes its result must reach it as "not passed, and why" ([Grill: What happens when a Check can't be trusted or fails on its own?](https://github.com/rosscarmen71/cross-stack/issues/65)), and it must work "also for projects that already have Checks" ([Plan: The picture of your tests](https://github.com/rosscarmen71/cross-stack/issues/92)).
- **Why this approach:** decision record 0013: one standard file written by a small runner in the project's own framework, with the part and requirement kept only in the Coverage Map.

## Out of scope
- The page, the `show-layer` tool and the `show-tests` skill (39.2).
- The judge, the verdict, the PR template and the link after a build (39.3).
- Writing `Catches:` and `Misses:` into the Checks this project already has.
- Fixing or removing any Check that fails or crashes today.

## Permissions
- Inherited from the plan.
- No existing Check's code changes in this Task. Only the maps' new `Not tested` tables, the Layer File's `Areas` table and `Run all` line, and the new runner are added in this project's test folder.


## Final State
`/cross-verification` writes a Run Record runner for any one-set project that lacks one, and a `Not tested` table, an `Areas` table and `Catches:`/`Misses:` lines as it works. This project's `test/record_run.py` writes `test/evidence/run-record.json` exactly as demo 05 says, and its maps hold the 19 old `uncovered` rows under `Not tested` and its Layer File the 8 parts with what each uses. `check-coverage-maps` checks the two new tables.

### Final Verification
- `plan/plan-39/demos/05-the-run-record.spec.md`: every behavior, rule and example holds for `test/record_run.py` and for the reference runner.
- `plan/plan-39/task-1-demos/01-one-run-of-each-kind.spec.md`: a sample project with one Check of each kind and the Run Record it must leave, entry by entry. Made with the spec playbook, because a file has no screen.
- `python3 test/record_run.py && check-coverage-maps test` in this project runs exactly the Checks that `python3 -m unittest discover -s test -t .` runs, with the same results, and leaves `test/evidence/run-record.json` with one entry per Check and a copy in `test/evidence/runs/`.
- `git status --porcelain` lists nothing new after a run: the Run Record and its copies are ignored by git.
- `skills/cross-verification/templates/coverage-map.md` has a `## Not tested` table (`Requires today`, `Why not`, `Labels`) and `templates/layer.md` an `## Areas` table (`Area`, `What it is`, `Uses`); `check-coverage-maps` exits 1 on a sample map where either is malformed or `Uses` names an Area that does not exist, and 0 on this project.
- This project's maps hold one `Not tested` row for each of the 19 `uncovered` rows of the old per-plan maps at the commit before plan 33's move, in the Area plan 33 gave that plan's Task, and the Layer File lists the 8 parts with the `Uses` of demo 01's map.
- `/cross-verification` (SKILL.md, `from-scratch.md`, `one-set.md`) says: add the runner and point `Run all` to it when a one-set project has none; fill `Not tested` and `Areas`; write `Catches:` and `Misses:` for every Check it adds or changes.
- **Non-negotiable 1, for the file:** on the sample project, only the passing Check, and the needs-human Check once its yes is recorded, have `"result": "pass"`.

## Current Delta
- Nothing writes a Run Record, and `templates/run-record.md` and `templates/runners/` do not exist.
- Plan 32's `templates/coverage-map.md` and `templates/layer.md` have no `Not tested` or `Areas` table, and its `check-coverage-maps` does not know them.
- This project's 19 `uncovered` rows live only in the old maps, which plan 33 deletes.
- `/cross-verification` never writes a runner, nor what a Check catches and misses.

## How 
- The plan's How items on the Run Record, this project's runner, the two templates and catches and misses apply.
- The reference runner subclasses `unittest.TextTestResult`, records each outcome as demo 05 says, takes `--twice`, `--task <id>` and the time limit (`--limit <seconds>`, default 300 per Check), and then writes the file atomically (a temporary file, then a rename).
- The fingerprint is a SHA-256 of `git ls-files -s` plus the bytes of every path `git status --porcelain` lists, so an edit that is not committed changes it.
- `test/record_run.py` is the reference runner copied unchanged, with the project's start folder `test`.
- The `Not tested` rows are written from `git show <commit before the move>:test/plan-<n>-coverage.md`. Their `Why not` is the old row's reason, and their label `plan <n>` or `plan <n> · <n>.<task>`.

### How out of scope
- Runners for frameworks other than `unittest`. The Verification Handler writes one when a project needs it, against `templates/run-record.md`.

## Context
- [map] Plan: The picture of your tests: https://github.com/rosscarmen71/cross-stack/issues/92
- [map] What does the picture of the layer look like?: https://github.com/rosscarmen71/cross-stack/issues/42
- [map] Grill: What happens when a Check can't be trusted or fails on its own?: https://github.com/rosscarmen71/cross-stack/issues/65
- [auto-yes] Where an approved thing with no Check lives → a `Not tested` table in each Coverage Map 🟡 (see the plan's context).
- [auto-yes] Where catches and misses come from → two lines in a Check's description 🟡 (see the plan's context).

>Note: the `context` field holds one-line, tagged facts the user gave that fit no other field of this `Sub-plan` but could affect decisions. Write one tagged line per entry, in the form `- [tag] text`. The tag is the part of the `Task` the fact could affect, such as `[scope]`, `[demos]` or `[how]`. Entries come from the extraction table shown after every user message with more than one point, plus any plan `context` entry that applies to this `Task`. It is not a scratch pad: never put notes, open questions or the agent's own ideas here.



## Other Specs
- `plan/plan-39/demos/04-which-sign.spec.md`: the results the runner records are the inputs of that tree.
