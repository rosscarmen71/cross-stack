# Sub-plan: Every verdict saved

**plan-id:** 55  ·  **task-id:** 55.2  ·  **Date:** 2026-12-12  ·  **Status:** in progress


**depends-on:** 55.1

**After this you can:** Find one numbered file in `verdicts/` for every verdict a run got, written by its judge.


## Goal
Every verdict a judge gives is written by that judge to `plan/plan-<id>/verdicts/<name>-<n>.md` before it replies, never replaced; the Execution Agent only fills a gap.

## Why
- **Why the user wants this:** Inherited from plan 55: the map "Faster, cheaper verification" wants to cut verification time and tokens with no lost catch; this Task removes work that is thrown away.
- **Why this result:** 3 of plan 6's 4 verdicts were never saved and later judges rebuilt them; every round kept, because later judges cite earlier proofs.
- **Why this approach:** The judge writes it, because the cause was a relay that never happened (plan 55 How).


## Out of scope
- The judge's step order (55.1), the final verification's waits (55.3).

## Permissions
- Inherited from plan 55's Permissions.


## Final State
Judges write numbered verdict files; briefs name the file; the Execution Agent no longer saves or replaces verdicts except a missing one; "the last verdict" is the highest number.

### Final Verification
- `plan/plan-55/task-2-demos/01-verdict-files.spec.md`: the behaviors, rules and examples of this Task. Playbook: spec.
- `plan/plan-55/demos/01-a-run-before-and-after.html`, moment 4.
- The judge has a step before **Reply**: write the verdict, word for word, to `<project root>/plan/plan-<id>/verdicts/<name>-<n>.md` with a quoted heredoc, `<n>` = 1 + the highest existing number for `<name>` (1 when none), never over an existing file. "You change nothing" lists `plan/plan-<id>/verdicts/`. "Old problems at the start" writes with `<name>` `old-problems-start`.
- `handle-verification.md` "Run A Verification" step 3 lists "the verdict name": the `with` entry's id inside a Task (every verification point and its own verification), the entry id for a judge-run entry and its fix rounds, `merged-<short commit>` after merged Task PRs.
- `SKILL.md`'s `One writer` rule, `handle-verification.md` step 2 and "After The User Merges Task PRs" step 4 no longer save or replace a verdict: the Execution Agent checks the file is there for every verdict it receives, and only when it is not, saves it as the next `<n>` and adds a dated `road map evolution` line.
- No text in `/cross-execute` or the judge says to replace, overwrite or delete a verdict file.
- "The last verdict" of an entry is defined once, as its highest `<n>`, and the PR review in `AGENT.md` and `shipping.md` use it.
- `test/helpers/plan_35_edits.py`'s `One writer` block holds the new line, and plan 26, 28 and 31's Checks that undo plan 35 pass.


## Current Delta
- `SKILL.md:173`, `handle-verification.md:72,101`: the Execution Agent saves `<entry id>.md`, replacing the older one.
- `AGENT.md:17`: the judge may not write `verdicts/`.
- `handle-verification.md:19-25`: the brief names no verdict file.
- `AGENT.md:118`, `shipping.md`: "the last verdict" with no rule for numbered files.
- `test/helpers/plan_35_edits.py:116-120`: pins the current `One writer` line.


## How 
- As plan 55 How, "The judge writes its verdict", "The brief names the file", "The last verdict" and "Old Checks".
- `docs/plan-files.md`: the `verdicts/` entry names `<name>-<n>.md` and who writes it.

### How out of scope
- Renaming verdicts of past plans.


## Context
- [how] Decided by the agent under the user's yes to all recommendations.


## Other Specs
- `baseline.md`, `checks-<task id>.md`, `pr-<task id>.md`, `needs-human.md` and `<entry id>-team.md` keep their names and writers.
