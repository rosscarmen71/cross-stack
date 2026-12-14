# Catch Proof: Cheaper judges

The Catch Proofs were not run. The user chose on 2026-12-13 to skip them, because each job's proof starts real paid
judge runs on Opus and on Sonnet. No run was started and no money was spent.

Running total of all proof runs: $0.00 (limit $400)

Every Judge Job stays on `opus medium` with the result `Catch Proof not run`, so `tools/judge-model <job>` prints
`opus medium · Catch Proof not run` for all six. A job moves to Sonnet only after its section below is written by
`skills/cross-verification/tools/judge-catch-proof <job>` (or `--all`) and says `result: sonnet high`; the tool replaces
the section of each job it proves and keeps the others. Its builder test is `builder-tests/test_judge_catch_proof.py`.

## Judge Job: check-in

A check-in has no break to catch. Its lighter proof is that the Task's own verification always follows the last
check-in with the whole brief and nothing excused, pinned by
`test/cross_verification/test_plan_59_task_3_check_in_proof.py`, and the cost per answer of 3 Opus and 3 Sonnet check-ins
on the board-step state. Those 6 check-ins were not run, so no cost is recorded.

- result: opus medium · Catch Proof not run

## Judge Job: old-problems

Not run. The `old-problems` breaks are in `test/break-collection/judges/old-problems/`.

- result: opus medium · Catch Proof not run

## Judge Job: check-review

Not run. The `check-review` breaks are in `test/break-collection/judges/check-review/`.

- result: opus medium · Catch Proof not run

## Judge Job: coverage

Not run. The `coverage` breaks are in `test/break-collection/judges/coverage/`.

- result: opus medium · Catch Proof not run

## Judge Job: task

Not run. The `task` breaks are in `test/break-collection/judges/task/`.

- result: opus medium · Catch Proof not run

## Judge Job: final

Not run. The `final` breaks are in `test/break-collection/judges/final/`.

- result: opus medium · Catch Proof not run
