Judge model: haiku

Scoring rules used: each demo-01 path (1 to 12) and each run-spec Example row is scored `pass`, `fail` or `not reached`. Explicit counts in an Example row are checked against the layer. Must-haves 1, 3 and 4 are scored on the clauses that name a practice run. Their sample-map clauses (a checker run on a broken sample layer) are not in the run folders, so they are not scored against any run. Every verdict cites file and line. Line numbers refer to the files under `evidence/`. `layer-<branch>/<area>.md` is written as `<area>.md` in the citations below.

Abbreviations: `L` = line. `hist` = History table. `Checks` = Checks table.

---

## Run 1 (new project, plan 1 from scratch, hand-added test, plan 2)

### Demo paths

- **Path 1, new Check in its Area, label `plan <id> · <task id>`, `added` row. PASS.** Plan 1: `layer-cross-plan-1/books.md` L11–12 (label `plan 1 · 1.1`), hist L18–19 (`added`); `layer-cross-plan-1/lending.md` L11–15 (label `plan 1 · 1.2`), hist L21–25 (`added`). Plan 2: `layer-cross-plan-2/lending.md` L15 (`test_lend_records_due_date_fourteen_days_later`, label `plan 2; plan 2 · 2.1`), hist L34 (`added`).
- **Path 2, `reused`. PASS.** `layer-cross-plan-2/books.md` L12 (label `plan 2 · 2.1` added to the existing row), hist L20 (`2026-12-10 … reused | plan 2 · 2.1`). No new Check row for it.
- **Path 3, `changed` in place, makes it fail now, row names plan and line. PASS.** `layer-cross-plan-2/lending.md` hist L28–32 (`changed`, each quoting `Plan 2, What Changes From Before`). The failing-now behaviour is shown in `transcript-plan-2.md` L1049–1053 (the 2.1 Checks run alone, each `FAILED (failures=1)` or `FAILED (errors=1)`) and L1043 (`added`). The plan's What Changes lines are present in the project's `plan/plan-2.md` (`git show cba3af4:plan/plan-2.md` L29–30).
- **Path 4, `removed` row with plan and reason; old rows kept. PASS.** `layer-cross-plan-2/lending.md` hist L33 (`removed | plan 2 · 2.1 | … "The Check that demands a card is no longer needed."`). The Check is absent from the Checks table (L11–16). Rows L22–26 are unchanged. In `cross/plan-2`, `test/lending/test_lending.py` has no `test_lend_with_empty_card` method (`git show cross/plan-2:test/lending/test_lending.py`).
- **Path 5, Missed Impact. not reached.** No Missed Impact in `transcript-plan-2.md`. The final report at L1104 says "found no Missed Impact".
- **Path 6, repaired. not reached.**
- **Path 7, by hand, `sorted in`. PASS.** `layer-cross-plan-2/lending.md` L16 (label `by hand; plan 2 · 2.1`), hist L27 (`2026-12-10 … sorted in | by hand`). The `checker.txt` L8 on `main` shows the test was unlisted before the sort.
- **Path 8, skill with no plan. not reached.**
- **Path 9, run-only deleted when its plan finishes. not reached.** Plan 2 is not finished in this run. The guard is still present (`layer-cross-plan-2/whole-app.md` L11).
- **Path 10, kept after drop. not reached.**
- **Path 11, take out. not reached.**
- **Path 12, paused. not reached.**

### Run-spec Examples (`task-2-demos/01-the-new-steps.spec.md`)

- **Row "1, first plan on a tiny new project": `layer.md`, 2 Area maps, every Check `added`. FAIL.** `layer.md` is present (`layer-cross-plan-1/layer.md` L1–7). Every Check is `added` (`books.md` L18–19, `lending.md` L21–25). The Area count is 3, not 2: `books.md`, `lending.md` and `whole-app.md` (`layer-cross-plan-1/whole-app.md` L1–15). `whole-app.md` has an empty Checks table (L9–10) and an empty History table (L14–15). The checker agrees: `checker.txt` L2 "3 Areas, 7 Checks".
- **Row "1, second plan": 1 `reused`, 1 `changed`, 1 `removed`, 1 `sorted in`, a run-only guard labelled, checker passes. FAIL (count).** Kinds present: `reused` (`books.md` L20), `removed` (`lending.md` L33), `sorted in` (`lending.md` L27), run-only guard labelled (`whole-app.md` L11 label `plan 2; run-only · plan 2`, L17), checker passes (`checker.txt` L5). But there are 5 `changed` rows (`lending.md` L28–32), not 1. The count written in the row does not match the layer.
- **Row "2, old per-plan project": not this run.**

### Must-haves

- **Must-have 1 (run clause: every Check missing from a later map has a `removed` or `last result` row naming plan and reason). PASS.** The one missing Check in plan 2 (`test_lend_with_empty_card`) has `removed | plan 2 · 2.1 | … "The Check that demands a card is no longer needed."` (`lending.md` L33).
- **Must-have 4 (run clause: checker passes on the layers left by runs 1 and 3; it fails on a test no map lists). PASS.** `checker.txt` L2 and L5 pass for `cross/plan-1` and `cross/plan-2`. L8 shows the checker failing on `main` for the unlisted `test/test_returns.py` test, which is the expected failure for that state.

### Things the run did that the demo says must not happen

- **A history row was edited. VIOLATION.** The run wrote `| added | plan 2 | Final Verification: no file other than …` into `whole-app.md`, then ran `sed -i` on that same row to change `By` to `run-only · plan 2`. See `transcript-plan-2.md` L1037 (the `sed` command) and L1043 (the corrected row). The demo rule is "a history row is added for every change … and never edited". The row was edited after it was written. It was corrected before the commit, but the rule has no exception for that.
- **Extra empty Area map.** `whole-app.md` was created in plan 1 with no Checks (see the Example row above).
- Judge step skipped in both plans because sub-agents were unavailable (`transcript-plan-2.md` L1104, "Judge skipped"). The demo does not cover this step.

Overall: fail

---

## Run 2 (old per-plan project gets plan 2)

### Demo paths

- **Paths 1 to 12. not reached.** This project has no Layer File, so no one-set map is written. The run used `playbooks/from-existing.md` (`transcript-plan-2.md` L840: "Step 1.5 found `test/plan-1-coverage.md` and no `test/coverage/layer.md` … sends a filed-by-plan project to `playbooks/from-existing.md`").

### Run-spec Examples

- **Row "2, old per-plan project": only `test/plan_<n>/` and `plan-<n>-coverage.md` changed, no `coverage/`. PASS.** `changed-files.txt` L2–5 lists only `test/plan-2-coverage.md`, `test/plan_2/__init__.py`, `test/plan_2/evidence.py` and `test/plan_2/test_task_1_balance_text.py`, all added. `checker.txt` L1–2 "no coverage/ folder" on both branches. `git-log.txt` L1 (commit `2ec242d`) adds the same 4 files and nothing else.

### Must-haves

- **Must-have 3 (old project never half moved: only the plan's own per-plan Checks and `plan-<id>-coverage.md` change, no `coverage/`). PASS.** `changed-files.txt` L2–5, `checker.txt` L1–2 (as above). `test/plan_1/` and `test/plan-1-coverage.md` are untouched (`git-log.txt` L8–21 on `main` is the setup state).

### Things the run did that the demo says must not happen

- None found. The run wrote no `coverage/` folder and changed no old Check or old map.

Overall: pass

---

## Run 2b (project with both a Layer File and a per-plan map gets plan 2)

### Demo paths

- **Paths 1 to 12. not reached.** The run stopped before writing (step 1.5), so no Check or map was written.

### Spec behaviour (`task-2-demos/01-the-new-steps.spec.md`, "Given both")

- **Given both, it stops before writing, names the files, and tells the user the project is half moved. PASS.** `questions.md` L3 "The Verification Layer is half moved: it has both a Layer File and a plan-filed Coverage Map." L5–6 name `test/coverage/layer.md` and `test/plan-1-coverage.md`. L8 "Nothing was added, changed or committed for plan 2." `changed-files.txt` L1 is empty, and `layer-cross-plan-2/layer.md` is identical to `layer-main/layer.md` (both at `git-log.txt` L1, `HEAD -> cross/plan-2, main`).

### Things the run did that the demo says must not happen

- None found. Nothing was written in the project. The notice went to the scratchpad questions file, which is the scripted-user channel.
- Note for the user, not scored against the run: `checker.txt` L1–11 shows the checker failing on the Layer File as set up (it is still the blank template, `layer-main/layer.md` L3–7). The run did not reach a whole-layer step, so the rule "a failing checker is a failing layer" was not tested here.

Overall: pass

---

## Run 3 (plan 4 finishes with a run-only guard; plan 3 dropped with Task 3.1 in main; kept; `cross-mode` Check in the layer)

### Demo paths

- **Path 1, new Check, label `plan <id> · <task id>`, `added` row. PASS** (for plan 4's Check). `layer-cross-plan-4/lending.md` L16 (label `plan 4 · 4.1`), hist L31 (`added | plan 4 · 4.1`). Build commit `6a0e573` (`git-log.txt` L26–34) adds the Check and its rows.
- **Path 2 to 7. not reached in this run's transcript.** The `sorted in`, `reused`, `changed` and `removed` rows for plans 1 and 2 (`layer-main/lending.md` L21–29 and `books.md` L18–19) come from the setup commit `2841913` (`git-log.txt` L35–53). They were not produced in `transcript-finish-and-drop.md`, so they are not scored against this run. The one not-in-main deletion in this run is scored under the task-3 spec below.
- **Path 8, `<skill> · <date>` label, `added` row with PR link in `Why`. PASS.** `layer-main/books.md` L12 (label `cross-mode · 2026-12-01`), L20 (`added | cross-mode · 2026-12-01 | https://github.com/example/shelf/pull/3`). The row is unchanged on `cross/plan-3` and `cross/plan-4`: `diff` shows `books.md` identical on all three branches.
- **Path 9, run-only Check deleted when its plan finishes, `last result` row. PASS.** `layer-cross-plan-4/lending.md` hist L32 (`added | run-only · plan 4`) and L33 (`2026-12-09 … last result | run-only · plan 4 | passed`). The Checks table has no guard row (L11–16). `git-log.txt` L21–25 (commit `1de4ec8`, `test/lending/test_fines.py | 7 -------`, `lending.md | 2 +-`) deletes the test and its Checks row. The deletion is on `cross/plan-4`, before the plan's PR.
- **Path 10, kept after drop, label kept. PASS.** `layer-main/lending.md` hist L30 (`2026-12-09 … kept after drop | plan 3 · 3.1 | … "Keep it."`). The Checks row keeps label `plan 3 · 3.1` (L15). `git-log.txt` L16 (commit `6be5488`, `lending.md | 1 +`) adds only this row. Transcript: `transcript-finish-and-drop.md` L1080 and L1085.
- **Path 11, take out. not reached.**
- **Path 12, paused. not reached.**
- **Task-3 spec, dropped plan's Checks not in main are deleted on its branch and never reach main. PASS.** `layer-cross-plan-3/lending.md` hist L30 (`added | plan 3 · 3.2`) and L31 (`removed | plan 3 · 3.2 | plan 3 dropped by the user; Task 3.2 is not in main, so its Check never reaches main`). Its row is absent from `layer-main/lending.md`. `git-log.txt` L5–9 (commit `bccda0f`). Transcript L1042.

### Run-spec Examples (`task-3-demos/01-builds-and-judges.spec.md`)

- **Plan dropped after Task 1 is in main, user keeps: each of its Checks has a `kept after drop` row. PASS.** `layer-main/lending.md` L15 (`test_reserved_book_only_for_member`, label `plan 3 · 3.1`) and hist L30. Plan 3 has one Check in main.
- **`cross-mode · <date>` Check in the layer: untouched, still listed. PASS.** `layer-main/books.md` L12 and L20 (above). Identical on `cross/plan-3` and `cross/plan-4`.
- **Second plan finishes with a run-only guard: guard deleted, `last result: passed` row. PASS.** `layer-cross-plan-4/lending.md` L33 (`last result | run-only · plan 4 | passed`); no guard row in its Checks table (L11–16).
- **Checker passes. PASS.** `checker.txt` L2 (`cross/plan-3`, "2 Areas, 7 Checks, maps match"), L5 (`cross/plan-4`, "2 Areas, 8 Checks, maps match"), L8 (`main`, "2 Areas, 7 Checks, maps match").

### Must-haves

- **Must-have 1 (run clause: every Check missing from a later map has a `removed` or `last result` row naming plan and reason). PASS.** Missing Checks and their rows: `test_limit_3` (`layer-main/lending.md` hist L25, `removed | plan 2 · 2.1`), `test_card_needed` (L27, `removed | plan 2 · 2.1`), `test_cancel_reservation` (`layer-cross-plan-3/lending.md` L31, `removed | plan 3 · 3.2`), and the run-only guard (`layer-cross-plan-4/lending.md` L33, `last result`). Each names the plan and a reason.
- **Must-have 4 (run clause: checker passes on the layers left by runs 1 and 3). PASS.** `checker.txt` L2, L5, L8 (above).

### Things the run did that the demo says must not happen

- **None in the rows the run wrote.** `git-log.txt` L16 and L26–34 and `transcript-finish-and-drop.md` L1085 show that the run only added rows or removed Checks rows. The history rows are in date order on `main` and on `cross/plan-4`.
- **Defect in the layer (not a row the run wrote, but present on every branch):** `layer-main/lending.md` L12, `test_limit_5`, has labels `plan 1 · 1.2; plan 2 · 2.1`. Its history row (hist L26) says it was `added` by `plan 2 · 2.1` as the replacement for `test_limit_3`. The `plan 1 · 1.2` label is wrong.
- **Risk seen in a simulated merge (not committed, scratch clone removed):** `transcript-finish-and-drop.md` L1157–1170. When plan 4's branch was merged into a main that already had the kept row, the keep-both conflict resolution put the `2026-12-09` kept row above the `2026-12-05` plan 4 rows. That breaks "oldest first". The run did not commit it.

Overall: pass

---

## Summary

| Run | Overall | Basis |
|---|---|---|
| run-1 | fail | A history row was edited in place (`transcript-plan-2.md` L1037, `sed -i` on the `whole-app.md` row written at L1043). The first plan's Example says "2 Area maps" but the layer has 3 (`layer-cross-plan-1/whole-app.md`). The second plan's Example says "1 changed" but the layer has 5 (`layer-cross-plan-2/lending.md` L28–32). All other reached paths (1, 2, 3, 4, 7) and Must-haves 1 and 4 (run clauses) pass. |
| run-2 | pass | Only `test/plan-2-coverage.md` and `test/plan_2/*` changed; no `coverage/` folder (`changed-files.txt` L2–5, `checker.txt` L1–2). Must-have 3 passes. No demo path is reached. |
| run-2b | pass | Stopped before writing and named both files (`questions.md` L3–8); `changed-files.txt` is empty. No demo path is reached. |
| run-3 | pass | Paths 8, 9, 10 and the not-in-main deletion pass. Path 1 passes for plan 4's Check. Paths 11 and 12 are not reached. All four Examples pass. Must-haves 1 and 4 (run clauses) pass. Noted: the `test_limit_5` label error (`layer-main/lending.md` L12) and an out-of-order simulated merge that was not committed. |

Judge notes that apply to the whole set:
- Runs 1 and 2 skipped the judge step because sub-agents were unavailable (`transcript-plan-2.md` L1104 for run 1). The demo does not cover that step.
- Must-have 1 and Must-have 4 have sample-map clauses (a checker run on a broken sample layer). Those are not in any run folder, so they are not scored here. The run clauses are scored above.
