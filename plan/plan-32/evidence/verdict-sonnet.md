Judge model: sonnet

Paths are numbered 1 to 12 in the order of the demo's `paths`: 1 new, 2 reused, 3 changed, 4 removed (listed), 5 Missed Impact, 6 repaired, 7 by hand, 8 skill/no plan, 9 run-only finish, 10 dropped/keep, 11 dropped/take out, 12 paused. Evidence is under `evidence/<run>/`. Line numbers are not available in the layer files, so I quote the row text.

## Run 1 (new project, plan 1, a test by hand, plan 2)

- Path 1 (new Check, `added` row): pass. `layer-cross-plan-1/books.md`: "test/books/test_books.py::BooksChecks.test_added_book_is_listed | ... | plan 1; plan 1 · 1.1" with History "| 2026-12-09 | ...test_added_book_is_listed | added | plan 1 · 1.1 |". Plan 2: `layer-cross-plan-2/lending.md` "test_lend_records_due_date_fourteen_days_later ... | plan 2; plan 2 · 2.1" with an `added` row.
- Path 2 (reused): pass. `books.md` plan 2: labels grow to "plan 1; plan 1 · 1.1; plan 2; plan 2 · 2.1", no copy, History "| 2026-12-10 | ...test_list_books_returns_every_title_a_to_z | reused | plan 2 · 2.1 | ...".
- Path 3 (changed in place): pass. `lending.md` History: "changed | plan 2 · 2.1 | Plan 2, What Changes From Before: \"A member can borrow up to 5 books at once. Today 3.\" ..." for four Checks, and the Requires column now says "a 6th `lend` ... raises `ValueError`". `transcript-plan-2.md` L986-994 shows them red now ("FAIL" x5, "FAILED (failures=5, errors=1)"). Note: the spec Example says "1 changed"; the run has 5 `changed` rows (4 lending and the by-hand test), each tied to a quoted line. Accepted.
- Path 4 (removed, listed): pass. "| 2026-12-10 | ...test_lend_with_empty_card_raises_value_error | removed | plan 2 · 2.1 | Plan 2, What Changes From Before: \"Lending no longer needs a card number...\" \"The Check that demands a card is no longer needed.\"" Its table row is gone in `layer-cross-plan-2/lending.md`, and all earlier history rows are kept (`diff` of plan-1 against plan-2 history shows only appended lines).
- Path 5 (Missed Impact): not reached.
- Path 6 (repaired): not reached.
- Path 7 (by hand, `sorted in`): pass. `lending.md`: "test_return_makes_book_available | ... | by hand; plan 2 · 2.1" and "| 2026-12-10 | ...test_return_makes_book_available | sorted in | by hand | A test added by hand (commit cb57e26) that no map listed; it lends and returns books, so it is closest to Lending. |". `checker.txt`: main fails with "exists, but no map lists it", and cross/plan-2 passes. The test was changed afterwards only because a What Changes line covered it (own `changed` row).
- Path 8 (skill Check): not reached in this run (reached in run 3).
- Path 9 (run-only finish): not reached. The guard is added with label "run-only · plan 2" (`whole-app.md`) but the plan did not finish, so nothing is deleted. Correct for this run.
- Paths 10, 11, 12: not reached.
- Example row "plan 1: layer.md, 2 Area maps, every Check added": pass with a note. The plan-1 layer has 3 map files; `whole-app.md` is empty (no Checks, no history) next to `books.md` and `lending.md`. All 7 Checks have `added` rows. `checker.txt`: "cross/plan-1 ... ✓ 3 Areas, 7 Checks, maps match".
- Example row "plan 2: 1 reused, 1 changed, 1 removed, 1 sorted in, run-only guard labelled, checker passes": pass. 1 reused, 1 removed, 1 sorted in, the guard is labelled "plan 2; run-only · plan 2", and "cross/plan-2: ... ✓ 3 Areas, 9 Checks, maps match". The `changed` count differs (see path 3).
- Spec row "from scratch with existing tests listed `by hand`": not reached (the project had no tests at plan 1).
- Must-have 1: pass for this run's one removal (`removed` row with plan and reason). Run 3 covers `last result`.
- Must-have 4: pass for this run (checker passes on plan-1 and plan-2 layers). The "fails on a sample layer" half is not shown in the runs.
- Must-not-happen: none found. No history row was edited (diffs only append). Small oddity: plan 2 rows are dated 2026-12-10 while plan 1 rows are dated 2026-12-09, and the Lending Area line was reworded. Neither breaks a rule.

Overall: pass

## Run 2 (old per-plan project gets plan 2)

- Demo paths 1-12: not reached. The project is not one-set, and the run was meant to prove the old way is unchanged.
- Spec row "`plan-<id>-coverage.md` files and no Layer File -> `from-existing.md`, writes nothing of the one set": pass. `transcript-plan-2.md` report: "Step 1.5 found `test/plan-1-coverage.md` and no `test/coverage/layer.md`, so the project is filed by plan ... `playbooks/from-existing.md`".
- Spec row "old project behaves exactly as today" and Example row "only `test/plan_<n>/` and `plan-<n>-coverage.md` changed, no `coverage/`": pass. `changed-files.txt`: "A test/plan-2-coverage.md, A test/plan_2/__init__.py, A test/plan_2/evidence.py, A test/plan_2/test_task_1_balance_text.py". `checker.txt`: "cross/plan-2: no coverage/ folder", "main: no coverage/ folder". `test/plan_2/evidence.py` is a helper inside the plan's own folder, which is within the plan's own per-plan Checks.
- Must-have 3: pass, as quoted above.
- Must-not-happen: none. No old file was touched and `plan-1-coverage.md` is unchanged.
- Gap: no judge ran (report: "I skipped the judge ... no judge has confirmed coverage"). Not part of the demo, but noted.

Overall: pass

## Run 2b (both a Layer File and a per-plan map)

- Demo paths: not reached.
- Spec row "both -> stops before writing, names the files, tells the user it is half moved": pass. `questions.md`: "I stopped before writing anything. The Verification Layer is half moved ... Layer File: `test/coverage/layer.md` ... Filed-by-plan Coverage Maps: `test/plan-1-coverage.md` ... Nothing was added, changed or committed for plan 2." `changed-files.txt` is empty for main...cross/plan-2, and `git-log.txt` shows no new commit. `layer-cross-plan-2/layer.md` is identical to `layer-main/layer.md` (`diff -r` printed "same").
- `checker.txt` fails on both branches because `layer.md` is the blank template. This is the starting state and was not changed, so it is not a defect of the run.
- Must-not-happen: none. Note that the Layer File here is a blank template, so the run tests only the "exists" rule. The run reported this as a skill gap: a blank template blocks a project that is really filed by plan.

Overall: pass

## Run 3 (plan 4 finishes with a run-only guard; plan 3 dropped, Task 3.1 in main, user keeps it)

- Path 1 (new Check): pass. `layer-cross-plan-4/lending.md`: "test_late_fine_10_cents_a_day | ... | plan 4 · 4.1" and "| 2026-12-05 | ...test_late_fine_10_cents_a_day | added | plan 4 · 4.1 |".
- Path 2, 3, 4, 5, 6, 7: not reached by the run's moves. The seeded history already holds `removed` and `sorted in` rows from before the run, so they count as setup.
- Path 8 (skill Check): pass for "untouched, still listed". `layer-main/books.md`: "test_titles_trimmed | ... | cross-mode · 2026-12-01" and "| 2026-12-01 | ...test_titles_trimmed | added | cross-mode · 2026-12-01 | https://github.com/example/shelf/pull/3 |". It is identical in `layer-main`, `layer-cross-plan-3` and `layer-cross-plan-4`, and `diff` of `books.md` between main and plan-4 shows no difference. The label and PR link were seeded; the run did not create them.
- Path 9 (run-only finish): pass. `layer-cross-plan-4/lending.md` has no row for `test_readme_unchanged_while_plan_4_is_built`, and History has "| 2026-12-05 | ... | added | run-only · plan 4 |" then "| 2026-12-09 | ...test_readme_unchanged_while_plan_4_is_built | last result | run-only · plan 4 | passed |". `git-log.txt`: "1de4ec8 test(plan-4): delete run-only Check ... with its last result", on `cross/plan-4` only, so it does not reach main.
- Path 10 (dropped, keep): pass. `layer-main/lending.md`: "| 2026-12-09 | ...test_reserved_book_only_for_member | kept after drop | plan 3 · 3.1 | plan 3 dropped by the user, who chose to keep its work in main: \"Keep it.\" |", with the label "plan 3 · 3.1" kept on its row. `questions.md` shows keep or take out was asked with a recommendation to keep.
- Path 11 (take out): not reached. Spec row "Checks of Tasks not in main deleted on its branch and never reach main": pass. `layer-cross-plan-3/lending.md`: "| 2026-12-09 | ...test_cancel_reservation | removed | plan 3 · 3.2 | plan 3 dropped by the user; Task 3.2 is not in main, so its Check never reaches main |". `git-log.txt`: "bccda0f ... delete Task 3.2's Check test_cancel_reservation" on `cross/plan-3`. `layer-main/lending.md` never lists it.
- Path 12 (paused): not reached.
- Example rows (keep gives `kept after drop` rows; `cross-mode` Check untouched; guard deleted with `last result: passed`): pass. `checker.txt`: main "✓ 2 Areas, 7 Checks, maps match"; plan-3 "✓ 2 Areas, 7 Checks"; plan-4 "✓ 2 Areas, 8 Checks".
- Spec rows 1-3 of the builds-and-judges spec (`verification-layer-paths.txt`, hook blocking builders, judge using `--task` and `Run all`): not reached. No run has evidence of these. `check-coverage-maps --task` appears only as a tool listing and a manual call (`run-1/transcript-plan-2.md` L1013).
- Must-have 1: pass. Every Check missing from a later map has a `removed` or `last result` row with plan and reason (`test_cancel_reservation`, the plan-4 guard). In run 1 the card Check has one too.
- Must-have 4: pass on the layers of runs 1 and 3 (all checker lines above).
- Must-not-happen: none found. No history row was edited. Small weakness: a `kept after drop` row was written to main (6be5488) while `cross/plan-3` and `cross/plan-4` do not carry it, so the plan branches carry slightly different histories. This is not a rule break.

Overall: pass

## Summary

- Reached from demo 01: paths 1, 2, 3, 4, 7 in run 1; 8, 9, 10 in run 3; and the unreached-by-design `Not shown` rules (old project unchanged, half-moved stop) in runs 2 and 2b. All reached paths pass.
- Not reached by any run, so unproven: path 5 (Missed Impact), path 6 (repaired), path 11 (take out work already in main; only the "not in main" deletion was shown), path 12 (paused), and the task-3 spec rows on `verification-layer-paths.txt`, the guard hook and the judge using `--task`.
- Must-have 1: pass (runs 1 and 3). Must-have 3: pass (run 2: only `test/plan_2/` and `plan-2-coverage.md` changed, no `coverage/`). Must-have 4: half proven (the checker passes on the layers of runs 1 and 3; the "fails on a broken sample" half has no evidence in these folders).
- Nothing the demo forbids happened: no history row was edited, every old Check change cites a What Changes From Before line, and no old project got a `coverage/` folder.
- Deviations worth a look: run 1 plan 1 made 3 map files (one empty `whole-app.md`) where the spec says 2; run 1 had 5 `changed` rows where the Example says 1; run 2 ran no judge; run 2b's Layer File was a blank template, so the "half moved" stop was reached on a thin case.
